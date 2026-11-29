# Web Divadla G Trebišov

Statický web divadla (HTML, CSS, JavaScript) pre **divadlog.sk**. Nepotrebuje databázu ani PHP.

| Priečinok | Čo obsahuje |
|---|---|
| `web/` | hotový web, presne toto sa nasadzuje |
| `web-zdroj/` | generátor stránok `generuj.py` a texty zo starého webu `stary_web.py` |
| `OBSAH.md` | ako dopĺňať termíny, fotky, plagáty a čo ešte chýba |

## Dve verzie: náhľad a produkcia

| Vetva | Kde beží | Na čo slúži |
|---|---|---|
| `develop` | náhľadová adresa `develop.<projekt>.pages.dev` | sem idú všetky zmeny, ukazuje sa kolegom |
| `main` | **divadlog.sk** | len odsúhlasené zmeny |

Postup:

1. Zmeny sa robia a commitujú do vetvy `develop` (priamo alebo cez vlastnú vetvu a pull request do `develop`).
2. Hosting do minúty zverejní novú verziu na náhľadovej adrese. Odkaz sa pošle kolegom.
3. Keď je to odsúhlasené, otvorí sa pull request **`develop` → `main`** a zlúči sa (Merge).
4. Hosting nasadí `main` na divadlog.sk. Ak treba vrátiť späť, v Cloudflare sa dá jedným klikom vrátiť predchádzajúce nasadenie (Rollback), alebo sa v GitHube urobí Revert pull requestu.

Náhľadové adresy Cloudflare automaticky označuje pre vyhľadávače ako neindexovať, takže Google náhľad nezobrazí.

## Úpravy stránok

HTML stránky sa negenerujú ručne, ale generátorom. Texty, obsadenie, ocenenia a podobne sa menia v `web-zdroj/generuj.py` (alebo `stary_web.py`), potom:

```bash
python3 web-zdroj/generuj.py
```

Výstup sa zapíše do `web/`. Bez parametra generátor píše do `web/` vedľa seba, inú cestu možno zadať ako prvý parameter.

Pätička (spodná časť všetkých stránok) je samostatne v `web-zdroj/paticka.html`. Stačí ju upraviť tam a pregenerovať, generátor ju vloží do každej stránky.

Výnimky, ktoré sa upravujú priamo: `web/js/data.js` (termíny a vstupenky), `web/css/styl.css`, `web/js/web.js` a obrázky v `web/img/`.

Pri každom pull requeste beží v GitHube kontrola **Kontrola webu**, ktorá overí, že HTML vo `web/` zodpovedá generátoru (nikto nezabudol pregenerovať, alebo neupravil HTML ručne).

## Nastavenie hostingu (Cloudflare Pages)

Raz na začiatku:

1. Účet na dash.cloudflare.com (zdarma).
2. **Workers & Pages → Create → Pages → Connect to Git**, prihlásiť GitHub a vybrať tento repozitár.
3. Nastavenie buildu:
   - Production branch: `main`
   - Framework preset: `None`
   - Build command: *(prázdne)*
   - Build output directory: `web`
4. **Settings → Builds & deployments → Preview deployments**: zapnúť pre vetvu `develop` (alebo pre všetky vetvy).
5. **Custom domains**: pridať `divadlog.sk` a `www.divadlog.sk` (podrobne nižšie).

### Doména divadlog.sk

Dnes doména smeruje na Google Sites. Prepnutie:

- Najjednoduchšie: v Cloudflare **Add a domain → divadlog.sk** (plán Free). Cloudflare načíta súčasné DNS záznamy a dá dva nameservery. Tie sa zadajú u registrátora domény namiesto súčasných. Potom sa v projekte Pages pridá vlastná doména a Cloudflare si záznamy nastaví sám.
- Ak sa nameservery meniť nedajú: u registrátora sa pre `www` nastaví CNAME na `<projekt>.pages.dev` a koreňová doména `divadlog.sk` sa presmeruje na `www.divadlog.sk`.

Pozor na existujúce záznamy (napr. MX pre e-mail): tie musia zostať.

### Ochrana vetvy main v GitHube

**Settings → Branches → Add branch ruleset** pre `main`: zapnúť *Require a pull request before merging* a *Require status checks to pass* (kontrola *Stránky zodpovedajú generátoru*). Tak sa na produkciu nedostane nič bez pull requestu.
