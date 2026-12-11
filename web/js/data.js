/* =====================================================================
   DIVADLO G – TERMÍNY PREDSTAVENÍ A VSTUPENKY
   Toto je JEDINÝ súbor, ktorý treba upraviť pri novom termíne.

   Nový termín = skopírujte jeden riadok v zozname "predstavenia",
   zmeňte dátum (RRRR-MM-DD), čas a ďalšie údaje a uložte.
   Poradie nevadí, web si termíny zoradí sám a odohrané skryje.

   inscenacia: "v-zaveji" | "obcan" | "hrobka" | "adresa"
   typ:        "premiéra" | "repríza" | "derniéra" | "festival" | "zájazd" | ""
   vstupenky:  odkaz na online predaj konkrétneho termínu v systéme MsKS
               (nepovinné); ak je prázdny, tlačidlo vedie na všeobecný
               odkaz MsKS nižšie alebo na informácie o predaji
   ===================================================================== */

window.DIVADLO_G = {

  predstavenia: [
    { datum: "2026-12-27", cas: "16:00", inscenacia: "v-zaveji", typ: "premiéra",
      miesto: "Divadelná sála MsKS Trebišov", cena: "8 €",
      vstupenky: "https://kultura-trebisov.system.cinemaware.eu/wstep1.php?id=ff80f5a5ce78c7fda7e9c0a7ee535368c0a762da4a681c003c42e10c" },

    { datum: "2027-01-03", cas: "16:00", inscenacia: "v-zaveji", typ: "repríza",
      miesto: "Divadelná sála MsKS Trebišov", cena: "8 €",
      vstupenky: "https://kultura-trebisov.system.cinemaware.eu/wstep1.php?id=366d7bdadbd47ed0f4b085428b9e6fe709218d01d987db5ef85b4a62" },

    // Vzor ďalšieho termínu (odstráňte // na začiatku riadku):
    // { datum: "2027-02-14", cas: "17:00", inscenacia: "obcan", typ: "",
    //   miesto: "Divadelná sála MsKS Trebišov", cena: "8 €", vstupenky: "" },
  ],

  /* Predaj vstupeniek – MsKS Trebišov.
     Kým sú polia prázdne, web ukazuje žltú značku "doplniť". */
  vstupenky: {
    online: "Kliknite na tlačidlo Vstupenky pri termíne v programe.", // odkaz "https://..." na online predaj MsKS, alebo krátky text
    pokladna: "Predaj a predpredaj vstupeniek je zabezpečený v pokladni MsKS minimálne hodinu pred každým podujatím",
    adresaPokladne: "MsKS Trebišov, M. R. Štefánika 53, 075 25 Trebišov",
    telefon: "+421 903 645 827"   // telefón do pokladne
  },

  /* Názvy inscenácií pre program (meniť len pri novej inscenácii)
     msks: odkaz na stránku predstavenia na webe MsKS (nepovinné) */
  inscenacie: {
    "v-zaveji": { nazov: "V záveji", stranka: "",   // stránka je zatiaľ návrh, preto bez odkazu
                  msks: "https://msks.trebisov.sk/klient-355/kino-117/stranka-2891/film-846664" },
    "obcan":    { nazov: "Občan prvotriednej kvality", stranka: "inscenacie/obcan-prvotriednej-kvality.html" },
    "hrobka":   { nazov: "Hrobka s výhľadom", stranka: "inscenacie/hrobka-s-vyhladom.html" },
    "adresa":   { nazov: "Na správnej adrese", stranka: "inscenacie/na-spravnej-adrese.html" }
  }
};
