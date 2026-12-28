/* Divadlo G – spoločný skript: menu a výpis termínov z data.js */
(function () {
  var D = window.DIVADLO_G || { predstavenia: [], vstupenky: {}, inscenacie: {} };
  var ROOT = document.documentElement.getAttribute("data-root") || "";
  var DN = ["ne", "po", "ut", "st", "št", "pi", "so"];
  var DNL = ["nedeľa", "pondelok", "utorok", "streda", "štvrtok", "piatok", "sobota"];
  var MN = ["jan", "feb", "mar", "apr", "máj", "jún", "júl", "aug", "sep", "okt", "nov", "dec"];

  function esc(s) {
    return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }
  function parse(d) { var p = d.split("-"); return new Date(+p[0], +p[1] - 1, +p[2], 12); }
  function today() { var t = new Date(); return new Date(t.getFullYear(), t.getMonth(), t.getDate(), 0); }

  var upcoming = (D.predstavenia || [])
    .filter(function (p) { return p && p.datum && parse(p.datum) >= today(); })
    .sort(function (a, b) { return (a.datum + (a.cas || "")).localeCompare(b.datum + (b.cas || "")); });

  var V = D.vstupenky || {};
  function tixHref(p) {
    if (p && p.vstupenky) return p.vstupenky;
    if (/^https?:/.test(V.online || "")) return V.online;
    return ROOT + "program.html";
  }
  // najbližší termín inscenácie s odkazom na online predaj
  function nextTix(id) {
    return upcoming.filter(function (x) { return x.vstupenky && (!id || x.inscenacia === id); })[0];
  }
  function playName(id) { var i = (D.inscenacie || {})[id]; return i ? i.nazov : id; }
  function playHref(id) { var i = (D.inscenacie || {})[id]; return i && i.stranka ? ROOT + i.stranka : ""; }
  function ext(h) { return /^https?:/.test(h) ? ' target="_blank" rel="noopener"' : ""; }

  function rowHTML(p) {
    var d = parse(p.datum);
    var tag = p.typ ? '<span class="tag">' + esc(p.typ) + "</span>" : "";
    var meta = [DNL[d.getDay()] + " " + d.getDate() + ". " + (d.getMonth() + 1) + ". " + d.getFullYear(), p.cas, p.miesto, p.cena ? "vstupné " + p.cena : ""]
      .filter(Boolean).map(esc).join(" · ");
    var h = tixHref(p);
    return '<li class="show"><div class="date">' + d.getDate() + "." + (d.getMonth() + 1) + "." +
      "<small>" + DN[d.getDay()] + " · " + esc(p.cas || "") + "</small></div>" +
      '<div><h3>' + (playHref(p.inscenacia) ? '<a href="' + playHref(p.inscenacia) + '">' + esc(playName(p.inscenacia)) + "</a>" : esc(playName(p.inscenacia))) + tag + "</h3>" +
      '<p class="meta">' + meta + "</p></div>" +
      '<a class="btn sm" href="' + esc(h) + '"' + ext(h) + ">Vstupenky</a></li>";
  }
  function miniHTML(p) {
    var d = parse(p.datum);
    var tix = p.vstupenky ? '<br><a class="mini-tix" href="' + esc(p.vstupenky) + '"' + ext(p.vstupenky) + ">Vstupenky</a>" : "";
    return '<div class="mini-show"><b>' + d.getDate() + ". " + (d.getMonth() + 1) + ". " + d.getFullYear() + "</b><span>" +
      esc([DN[d.getDay()], p.cas, p.typ].filter(Boolean).join(" · ")) + tix + "</span></div>";
  }
  var EMPTY = '<div class="empty">Ďalšie termíny pripravujeme. Sledujte náš <a href="https://www.facebook.com/divadlog" target="_blank" rel="noopener">Facebook</a>.</div>';

  // výpisy programu
  document.querySelectorAll("[data-program]").forEach(function (el) {
    var only = el.getAttribute("data-inscenacia");
    var limit = +el.getAttribute("data-limit") || 0;
    var mini = el.getAttribute("data-program") === "mini";
    var chipsEl = el.getAttribute("data-chips") ? document.getElementById(el.getAttribute("data-chips")) : null;
    var filter = only || "all";

    function render() {
      var list = upcoming.filter(function (p) { return filter === "all" || p.inscenacia === filter; });
      if (limit) list = list.slice(0, limit);
      if (!list.length) { el.innerHTML = EMPTY; return; }
      el.innerHTML = mini ? '<div class="mini-shows">' + list.map(miniHTML).join("") + "</div>"
        : '<ul class="shows">' + list.map(rowHTML).join("") + "</ul>";
    }
    if (chipsEl) {
      var ids = Object.keys(D.inscenacie || {});
      chipsEl.innerHTML = [["all", "Všetko"]].concat(ids.map(function (k) { return [k, playName(k)]; }))
        .map(function (o) { return '<button type="button" class="chip" data-f="' + esc(o[0]) + '" aria-pressed="' + (o[0] === filter) + '">' + esc(o[1]) + "</button>"; }).join("");
      chipsEl.addEventListener("click", function (e) {
        var b = e.target.closest(".chip"); if (!b) return;
        filter = b.getAttribute("data-f");
        chipsEl.querySelectorAll(".chip").forEach(function (c) { c.setAttribute("aria-pressed", String(c === b)); });
        render();
      });
    }
    render();
  });

  // „najbližšie hráme“ pri plagátoch
  document.querySelectorAll("[data-next]").forEach(function (el) {
    var p = upcoming.filter(function (x) { return x.inscenacia === el.getAttribute("data-next"); })[0];
    if (p) { var d = parse(p.datum); el.textContent = "Najbližšie " + DN[d.getDay()] + " " + d.getDate() + ". " + (d.getMonth() + 1) + ". " + d.getFullYear(); el.hidden = false; }
  });

  // tlačidlá a údaje o vstupenkách
  document.querySelectorAll("[data-tix]").forEach(function (a) {
    var id = a.getAttribute("data-tix");
    var h = id ? (nextTix(id) || {}).vstupenky || "" : "";
    if (!h) h = a.getAttribute("data-tix-fallback") || tixHref(null);
    a.setAttribute("href", h);
    if (/^https?:/.test(h)) { a.target = "_blank"; a.rel = "noopener"; }
  });
  // odkaz na stránku predstavenia na webe MsKS
  document.querySelectorAll("[data-msks]").forEach(function (a) {
    var i = (D.inscenacie || {})[a.getAttribute("data-msks")];
    if (i && i.msks) { a.setAttribute("href", i.msks); a.target = "_blank"; a.rel = "noopener"; a.hidden = false; }
  });
  document.querySelectorAll("[data-tix-field]").forEach(function (el) {
    var v = V[el.getAttribute("data-tix-field")];
    if (v) {
      if (/^https?:/.test(v)) el.innerHTML = '<a href="' + esc(v) + '" target="_blank" rel="noopener">' + esc(v.replace(/^https?:\/\//, "")) + "</a>";
      else if (/^\+?[\d ]{9,}$/.test(v)) el.innerHTML = '<a href="tel:' + v.replace(/ /g, "") + '">' + esc(v) + "</a>";
      else el.textContent = v;
    }
  });

  // mobilné menu
  var btn = document.querySelector(".menu-toggle"), menu = document.getElementById("menu");
  if (btn && menu) {
    btn.addEventListener("click", function () {
      var open = menu.classList.toggle("open");
      btn.setAttribute("aria-expanded", String(open));
    });
    menu.addEventListener("click", function (e) { if (e.target.closest("a")) { menu.classList.remove("open"); btn.setAttribute("aria-expanded", "false"); } });
  }
  var head = document.querySelector(".site-head");
  if (head) {
    var onScroll = function () { head.classList.toggle("scrolled", window.scrollY > 8); };
    window.addEventListener("scroll", onScroll, { passive: true }); onScroll();
  }
  var y = document.getElementById("rok"); if (y) y.textContent = new Date().getFullYear();
})();

/* fotogaléria: filmový pás s náhľadmi, šípky, počítadlo a zobrazenie na celú obrazovku.
   Funguje pre ľubovoľný počet fotiek, ovládanie sa dopĺňa samo. */
(function () {
  function button(cls, label, text) {
    var b = document.createElement("button");
    b.type = "button"; b.className = cls; b.setAttribute("aria-label", label); b.textContent = text;
    return b;
  }
  document.querySelectorAll("[data-gallery]").forEach(function (g) {
    var box = g.querySelector(".g-main"), main = box && box.querySelector("img");
    if (!main) return;
    function fail() { box.classList.add("err"); }
    main.addEventListener("error", fail);
    main.addEventListener("load", function () { box.classList.remove("err"); });
    if (main.complete && !main.naturalWidth) fail();

    var thumbs = Array.prototype.slice.call(g.querySelectorAll(".g-th"));
    var urls = thumbs.length ? thumbs.map(function (t) { return t.getAttribute("data-src"); }) : [main.getAttribute("src")];
    var alt = main.alt, now = 0, many = urls.length > 1;
    thumbs.forEach(function (t) {
      t.querySelector("img").addEventListener("error", function () { t.hidden = true; });
    });

    /* okno na celú obrazovku */
    var dlg = document.createElement("dialog"), big = document.createElement("img");
    var canZoom = typeof dlg.showModal === "function";
    dlg.className = "g-full"; dlg.setAttribute("aria-label", alt);
    var close = button("g-close", "Zavrieť", "×");
    dlg.appendChild(big); dlg.appendChild(close);

    /* filmový pás: posun prstom, ťahaním myšou alebo šípkami na okrajoch */
    var film = g.querySelector(".g-scroll");
    var calm = window.matchMedia && matchMedia("(prefers-reduced-motion:reduce)").matches;
    function slide(x) { film.scrollTo({ left: x, behavior: calm ? "auto" : "smooth" }); }
    if (film) {
      var back = button("g-nav g-prev", "Posunúť pás doľava", "‹"), fwd = button("g-nav g-next", "Posunúť pás doprava", "›");
      var edges = function () {
        back.hidden = film.scrollLeft < 4;
        fwd.hidden = film.scrollLeft > film.scrollWidth - film.clientWidth - 4;
      };
      back.addEventListener("click", function () { slide(film.scrollLeft - film.clientWidth * .8); });
      fwd.addEventListener("click", function () { slide(film.scrollLeft + film.clientWidth * .8); });
      film.parentNode.appendChild(back); film.parentNode.appendChild(fwd);
      film.addEventListener("scroll", edges, { passive: true });
      window.addEventListener("resize", edges); edges();

      var from = null, start = 0, dragged = false;
      film.addEventListener("dragstart", function (e) { e.preventDefault(); });
      film.addEventListener("mousedown", function (e) {
        dragged = false;
        if (e.button === 0) { from = e.clientX; start = film.scrollLeft; }
      });
      window.addEventListener("mousemove", function (e) {
        if (from === null) return;
        if (!dragged && Math.abs(e.clientX - from) > 5) { dragged = true; film.classList.add("is-drag"); }
        if (dragged) film.scrollLeft = start - (e.clientX - from);
      });
      window.addEventListener("mouseup", function () { from = null; film.classList.remove("is-drag"); });
      /* po ťahaní sa nemá vybrať fotka, na ktorej sa myš pustila */
      film.addEventListener("click", function (e) {
        if (dragged) { e.stopPropagation(); e.preventDefault(); dragged = false; }
      }, true);
    }

    var counters = [];
    function controls(parent) {
      if (!many) return;
      var prev = button("g-nav g-prev", "Predchádzajúca fotka", "‹"), next = button("g-nav g-next", "Ďalšia fotka", "›");
      var c = document.createElement("span"); c.className = "g-count"; c.setAttribute("aria-live", "polite");
      prev.addEventListener("click", function () { show(now - 1); });
      next.addEventListener("click", function () { show(now + 1); });
      parent.appendChild(prev); parent.appendChild(next); parent.appendChild(c); counters.push(c);
    }
    function show(i) {
      now = (i + urls.length) % urls.length;
      main.src = urls[now];
      main.alt = many ? alt + " " + (now + 1) + " z " + urls.length : alt;
      if (dlg.open) { big.src = urls[now]; big.alt = main.alt; }
      thumbs.forEach(function (t, k) { t.setAttribute("aria-pressed", String(k === now)); });
      if (film) {
        var t = thumbs[now].getBoundingClientRect(), f = film.getBoundingClientRect();
        slide(film.scrollLeft + t.left - f.left - (f.width - t.width) / 2);
      }
      counters.forEach(function (c) { c.textContent = (now + 1) + " / " + urls.length; });
    }
    function swipe(el) {
      var x = null, y = 0;
      el.addEventListener("touchstart", function (e) {
        x = e.touches.length === 1 ? e.touches[0].clientX : null; y = e.touches[0].clientY;
      }, { passive: true });
      el.addEventListener("touchend", function (e) {
        if (x === null || !many) return;
        var dx = e.changedTouches[0].clientX - x, dy = e.changedTouches[0].clientY - y; x = null;
        if (Math.abs(dx) > 40 && Math.abs(dx) > 1.5 * Math.abs(dy)) show(now + (dx < 0 ? 1 : -1));
      });
    }

    if (canZoom) {
      var open = button("g-open", "Zobraziť fotku na celú obrazovku", "");
      open.addEventListener("click", function () {
        big.src = urls[now]; big.alt = main.alt;
        dlg.showModal(); document.documentElement.classList.add("g-lock");
      });
      box.appendChild(open);
      document.body.appendChild(dlg);
      close.addEventListener("click", function () { dlg.close(); });
      dlg.addEventListener("click", function (e) { if (e.target === dlg) dlg.close(); });
      dlg.addEventListener("close", function () { document.documentElement.classList.remove("g-lock"); });
      controls(dlg); swipe(dlg);
    }
    controls(box); swipe(box);
    [g, dlg].forEach(function (el) {
      el.addEventListener("keydown", function (e) {
        if (!many || (e.key !== "ArrowLeft" && e.key !== "ArrowRight")) return;
        e.preventDefault(); show(now + (e.key === "ArrowRight" ? 1 : -1));
      });
    });
    thumbs.forEach(function (t, k) { t.addEventListener("click", function () { show(k); }); });
    show(0);
  });
})();
