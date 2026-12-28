# Web Divadla G Trebišov

Statický web (HTML, CSS, JavaScript). Nepotrebuje databázu ani server s PHP, stačí ho nahrať na ľubovoľný hosting.

## Ako pridať nový termín

Otvorte `js/data.js` v ľubovoľnom textovom editore, skopírujte jeden riadok v zozname `predstavenia`, zmeňte dátum (RRRR-MM-DD), čas a inscenáciu a uložte. Web termíny zoradí sám a odohrané automaticky skryje. Termín sa zobrazí na úvodnej stránke, v Programe aj na stránke inscenácie.

V tom istom súbore sa vyplní odkaz na online predaj MsKS a otváracie hodiny pokladne (časť `vstupenky`). Kým sú prázdne, web ukazuje žltú značku „doplniť“.

## Čo treba doplniť pred spustením

Všetky chýbajúce údaje sú na webe označené žltou značkou **doplniť**:

- odkaz na online predaj MsKS, adresa a otváracie hodiny pokladne, telefón
- plagát V záveji, fotky z inscenácií (originály vo vysokom rozlíšení). Portréty členov sú v `img/clenovia/` (súbor sa volá podľa mena bez diakritiky)
- finálne logo (teraz je zástupné `img/logo.svg`, stačí súbor nahradiť)
- 2 % z dane a podmienky partnerstva: na webe skryté, úlohy sú v TODO.md
- anotácie Občana, Hrobky, Na správnej adrese a archívu sú skrátené, plné znenie dodá súbor

## Štruktúra

- `index.html` úvod, `program.html` program a vstupenky, `repertoar.html` repertoár a archív
- `inscenacie/` stránky inscenácií
- `subor.html`, `historia.html` (história, ocenenia, odozvy, aktivity), `kontakt.html` (kontakt, vstupenky, podpora)
- `css/styl.css` vzhľad, `js/data.js` termíny, `js/web.js` správanie stránok

## Nasadenie

- **Netlify:** pretiahnite celý priečinok na app.netlify.com/drop, potom v nastaveniach pripojte doménu divadlog.sk.
- **GitHub Pages:** nahrajte súbory do repozitára, zapnite Pages (vetva main, koreň) a nastavte vlastnú doménu.
- **Klasický hosting:** nahrajte obsah priečinka cez FTP do koreňového adresára.

Doménu divadlog.sk potom stačí presmerovať z Google Sites na nový hosting (zmena DNS záznamov u registrátora).

## Fotky inscenácií

Fotky dajte do priečinka `img/inscenacie/<názov>/` (napr. `img/inscenacie/kengura/01.jpg`, `02.jpg` …). Fotiek môže byť ľubovoľný počet (odporúčame 12 až 20), zoradia sa podľa názvu súboru. Prvá sa zobrazí veľká, pod ňou je posuvný filmový pás s náhľadmi všetkých; medzi fotkami sa dá listovať šípkami a potiahnutím prsta a klik ich otvorí na celú obrazovku. Zmenšené náhľady (do 480 px) môžu byť v podpriečinku `nahlady/` s rovnakým názvom súboru. Názvy priečinkov: `v-zaveji`, `obcan`, `hrobka`, `adresa`, `kengura`, `divadelna-komedia`, `tak-sa-na-mna-prilepila`, `inferno`, `krutohlavci`, `caj-u-pana-senatora`, `pohreb`. Stránky potom pregenerujte príkazom `python3 generuj.py <cesta k web>` z priečinka `web-zdroj`.

## Plagáty

Plagát patrí do `img/plagaty/<názov>.jpg` (veľký, do 1400 px) a `img/plagaty/<názov>-maly.jpg` (do 640 px, pre karty). Názvy sú rovnaké ako pri fotkách. Kým plagát chýba, web ukazuje kreslený plagát vo farbe inscenácie.
