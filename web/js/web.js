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

/* fotogaléria: klik na náhľad ukáže veľkú fotku */
(function () {
  document.querySelectorAll("[data-gallery]").forEach(function (g) {
    var main = g.querySelector(".g-main img");
    function fail() { main.parentNode.classList.add("err"); }
    if (main) { main.addEventListener("error", fail); if (main.complete && !main.naturalWidth) fail(); main.addEventListener("load", function () { main.parentNode.classList.remove("err"); }); }
    g.querySelectorAll(".g-th img").forEach(function (im) { im.addEventListener("error", function () { im.parentNode.hidden = true; }); });
    g.addEventListener("click", function (e) {
      var b = e.target.closest(".g-th"); if (!b || !main) return;
      main.src = b.getAttribute("data-src");
      g.querySelectorAll(".g-th").forEach(function (t) { t.setAttribute("aria-pressed", String(t === b)); });
    });
  });
})();
