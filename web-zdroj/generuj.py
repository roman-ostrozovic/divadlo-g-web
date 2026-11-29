# Generátor statických stránok webu Divadla G (výstup: čisté HTML)
import os, json, re, unicodedata, sys

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "web")

def slug(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")

TODO = lambda t: f'<span class="todo">doplniť: {t}</span>'

# ---------------- dáta ----------------
MEMBERS = [
    ("Martina Lörincová", "vedúca súboru, herečka"),
    ("Tomáš Kříž", "dramaturgia, réžia, scéna, herec"),
    ("Ján Veselý", "réžia, scénografia"),
    ("Lenka Janoková", "herečka"),
    ("Katarína Kapitánová", "herečka"),
    ("Alica Ostrožovičová", "herečka"),
    ("Jana Suchá", "herečka"),
    ("Mária Ruttkayová", "herečka, kostýmy, texty"),
    ("Jakub Pilát", "herec"),
    ("Peter Sovák", "herec"),
    ("Peter Girman", "herec, scéna"),
    ("Roman Ostrožovič", "herec"),
]
ACTIVE = {m[0] for m in MEMBERS}
TONES = [("#BF3418", "#FFFFFF"), ("#2F5D50", "#F4EEE6"), ("#E3B23C", "#1A1615"), ("#1F3A5F", "#F7F4EF"), ("#DDD4C9", "#1A1615")]

PLAYS = [
  dict(id="v-zaveji", file="v-zaveji.html", title="V záveji", author="Peter Quilter", director="Tomáš Kříž",
       genre="Konverzačná komédia pre dvoch hercov", premiere="27. 12. 2026", year="2026", length="85 min",
       color="#1F3A5F", fg="#FFFFFF", art="zaveji", status="pripravujeme", draft=True,
       extra=[("Preklad", "Tomáš Kříž"), ("Scéna", "Tomáš Kříž, Peter Girman")],
       lead="Vonku zúri fujavica a vychádzať z domu je zakázané. Napriek tomu niekto vytrvalo búcha na dvere samotárskeho starého mládenca Patricka.",
       text=["Je to jeho excentrická a nespútaná susedka Judith, ktorá si súrne potrebuje požičať pár vajec. V jeho dome sa okamžite správa ako doma, a keďže ich snehová búrka oboch uväzní vnútri, dvaja úplne odlišní ľudia sú nútení stráviť spolu deň a noc plnú dlhých rozhovorov, pitia, tanca a nečakaných situácií.",
             "Konverzačnú komédiu britského dramatika Petera Quiltera v českej premiére uviedlo pražské Komorní divadlo Kalich ako komorný herecký koncert pre dvoch hercov v réžii Jakuba Nvotu."],
       cast=[("Patrick", "Roman Ostrožovič"), ("Judith", "Lenka Janoková")],
       awards=[], gallery_note="Plagát a fotky zo skúšok dodá súbor. Fotky z inscenácie pribudnú po premiére."),
  dict(id="obcan", file="obcan-prvotriednej-kvality.html", title="Občan prvotriednej kvality", author="Matej Balcar", director="Tomáš Kříž",
       genre="Konverzačná komédia · slovenská premiéra", premiere="8. 2. 2026", year="2026", length="100 min bez prestávky",
       color="#BF3418", fg="#FFFFFF", art="obcan", status="hráme",
       extra=[],
       lead="Obľúbený moderátor Dávid Marek otvorí vo svojej jubilejnej talkshow tému, ktorá sa nedá odbiť vtipom: kto je vlastne občan prvotriednej kvality?",
       text=["Z náhodných divákov sa stanú účastníci živej debaty a pred očami publika sa ukáže, aké krehké je spolužitie v demokracii. Komédia balansuje medzi humorom a znepokojivou aktuálnosťou.",
             "Túto českú hru uvádzame ako jediné divadlo na Slovensku."],
       cast=[("Dávid Marek", "Jakub Pilát"), ("Artur Strauss", "Peter Girman"), ("Dagmar Vývrtková", "Lenka Janoková"), ("Vlastimil Malý", "Tomáš Kříž"),
             ("Marta Makarenko", "Martina Lörincová"), ("Libor Smetana", "Peter Sovák"), ("Andrea", "Katarína Kapitánová"),
             ("Hlas réžie", "Mária Ruttkayová"), ("Hlas uvádzača", "Roman Ostrožovič")],
       awards=[("2026", "Zlaté pásmo s priamym postupom, XXVIII. Divadelný Trebišov"), ("2026", "Cena za herecký výkon pre Jakuba Piláta, XXVIII. Divadelný Trebišov"),
               ("2026", "Strieborné pásmo, 51. Belopotockého Mikuláš"), ("2026", "Cena za občiansky angažovanú dramaturgiu, 51. Belopotockého Mikuláš")],
       gallery_note=""),
  dict(id="hrobka", file="hrobka-s-vyhladom.html", title="Hrobka s výhľadom", author="Norman Robbins", director="Ján Veselý",
       genre="Detektívna komédia s hororovými prvkami", premiere="9. 2. 2025", year="2025", length="110 min bez prestávky",
       color="#2F5D50", fg="#F4EEE6", art="hrobka", status="hráme",
       extra=[],
       lead="Jeden dom, jedna rodina, jeden mŕtvy a dedičstvo vo výške sedem miliónov libier.",
       text=["Monument House skrýva množstvo tajomstiev, rodina Tombovcov má v žilách krv Borgiovcov a nebohý možno vôbec nie je taký mŕtvy, ako sa zdá. Detektívna komédia s hororovými prvkami a svojským humorom.",
             "Pre Divadlo G je to prvý titul tohto žánru a pre ochotnícky súbor poriadna výzva."],
       cast=[("Hamilton Penworthy, právny zástupca rodiny", "Peter Sovák"), ("Lucien Tomb, majiteľ domu", "Peter Girman"), ("Emily Tombová, jeho sestra", "Martina Lörincová"),
             ("Dora Tombová, sestra", "Jana Suchá"), ("Monika Tombová, sestra", "Katarína Kapitánová"), ("Marcus Tomb, brat", "Roman Ostrožovič"),
             ("Anna Franklinová, ošetrovateľka", "Lenka Janoková"), ("Agatha Hammondová, služobná", "Mária Ruttkayová"),
             ("Peregrine „Perry“ Potter, tajomník", "Tomáš Kříž"), ("Freda Mountjoyová alias Ermyntruda Ashová", "Alica Ostrožovičová")],
       awards=[("2025", "Zlaté pásmo s priamym postupom, XXVII. Divadelný Trebišov"), ("2025", "Strieborné pásmo, 50. Belopotockého Mikuláš"),
               ("2025", "Cena za kolektívny herecký výkon, 50. Belopotockého Mikuláš")],
       gallery_note=""),
  dict(id="adresa", file="na-spravnej-adrese.html", title="Na správnej adrese", author="Marc Camoletti", director="Ján Veselý",
       genre="Komédia omylov", premiere="26. 12. 2022", year="2022", length="95 min bez prestávky",
       color="#E3B23C", fg="#1A1615", art="adresa", status="hráme",
       extra=[],
       lead="Štyri ženy, každá s inými potrebami, žijú pod jednou strechou. Podajú si spoločný inzerát a jeho formulácia spustí lavínu zámen.",
       text=["Klasická komédia postavená na zámene postáv, v ktorej nikto nie je tým, za koho ho ostatní považujú."],
       cast=[("Georgette", "Martina Lörincová"), ("Maria-Louisa", "Katarína Kapitánová"), ("Jacqueline", "Lenka Janoková"), ("Jeanine", "Mária Ruttkayová"),
             ("Spartakus", "Peter Sovák"), ("Bertrand", "Peter Girman"), ("Bernard", "Roman Ostrožovič"), ("Jean", "Tomáš Kříž")],
       awards=[("2023", "1. miesto a priamy postup, XXV. Divadelný Trebišov"), ("2023", "Strieborné pásmo, 48. Belopotockého Mikuláš"),
               ("2023", "Najlepší ženský herecký výkon – Martina Lörincová, 48. Belopotockého Mikuláš"),
               ("2023", "Cena za ansámblovú hereckú súhru, XXIV. Festival Aničky Jurkovičovej")],
       gallery_note=""),
]

ARCHIVE = [
  ("2020", "Kengura", "Minoru Becujaku", "Edita Treščáková", "27. 9. 2020", "100 min",
   "Absurdná dráma nadväzujúca na Becketta o neľudskosti spoločnosti a jednotlivcov, ktorí ubližujú iným a ešte sa ospravedlňujú. Metafora, v ktorej divák napokon spozná aj sám seba.",
   [("Starec", "Peter Girman"), ("Muž z mestečka", "Ján Veselý"), ("Žena z mestečka", "Martina Lörincová"), ("Človek, ktorý tadiaľto len prechádza", "Roman Ostrožovič"),
    ("Prostitútka", "Lenka Janoková"), ("Pasák", "Peter Sovák"), ("Potetovaný chlapík", "Jakub Lučanský"), ("Milenka", "Katarína Kapitánová"), ("Poet", "Mária Ruttkayová")]),
  ("2019", "Divadelná komédia", "Bengt Ahlfors", "Viera Krajčová a kolektív", "marec 2019", "120 min",
   "Malomestský divadelný súbor po nevydarenej premiére skúša novú, nedopísanú hru. Komédia zo zákulisia plná malicherných hádok, sebairónie a hľadania zmyslu divadla.",
   [("Matilda, režisérka a riaditeľka", "Martina Lörincová"), ("Oscar, inšpicient", "Peter Girman"), ("Linda Molinová", "Mária Ruttkayová"), ("Per", "Tomáš Kříž"),
    ("Harry", "Peter Sovák"), ("Lotta", "Lenka Janoková"), ("Bengt, autor hry", "Jakub Pilát"), ("Pani Janssonová", "Katarína Kapitánová")]),
  ("2017", "Tak sa na mňa prilepila", "Georges Feydeau", "Viera Krajčová", "26. 12. 2017", "75 min",
   "Zdanlivo neškodný sukničkár sa má ženiť, no v skutočnosti je to notorický milovník. Hľadá niekoho, komu by svoju prilepenú známosť prenechal.",
   [("Bouzin", "Tomáš Kříž"), ("Generál Irrigua", "Peter Girman"), ("Bois-d'Enghien", "Roman Ostrožovič"), ("Lantery, notár", "Ján Sabovčík"), ("De Fontanet", "Anton Horňák"),
    ("Lucette", "Lenka Janoková"), ("Viviane", "Katarína Kapitánová"), ("Barónka Duvergerová", "Martina Lörincová"), ("Marceline", "Mária Ruttkayová")]),
  ("2017", "Inferno", "Leopold Lahola", "Viera Krajčová", "16. 4. 2017", "",
   "V letnej horúčave zničí zemetrasenie krajinu podobnú tej našej. Preživší majú málo zásob a otec sa musí rozhodnúť, ako nájsť svoju dcéru a čo mu dovolí svedomie.",
   [("Lucas, novinár", "Roman Ostrožovič"), ("Generál v. v.", "Peter Girman"), ("Stella", "Katarína Kapitánová"), ("Berti", "Tomáš Kříž"), ("Lola", "Lenka Janoková"),
    ("Rybár Koleno", "Jakub Pilát"), ("Šéflekárka", "Jana Suchá"), ("Marta", "Mária Ruttkayová"), ("Silvia", "Martina Lörincová")]),
  ("2016", "Krutohlavci", "Ferko Urbánek", "Július Galgan", "marec 2016", "",
   "Obraz ľudu v troch dejstvách o tom, či peniaze stratili moc, alebo chamtivosť zabíja lásku a úctu medzi ľuďmi.",
   [("Matej Podolský", "Pavel Urban"), ("Paľko", "Peter Sovák"), ("Tereza", "Mária Ruttkayová"), ("Ondrej Novák", "Peter Girman"), ("Mariša", "Martina Lörincová"),
    ("Katka", "Lenka Janoková"), ("Beta", "Katarína Kapitánová"), ("Ferdiš", "Tomáš Kříž"), ("Blažej", "Roman Ostrožovič"), ("Svíčková", "Jana Suchá")]),
  ("2015", "Čaj u pána senátora", "Ivan Stodola", "Július Galgan", "apríl 2015", "100 min",
   "Komédia a politická satira o kariérizme a honbe za mandátmi, ktorá z obyčajných ľudí robí snobov a prospechárov.",
   [("Baltazár Slivka", "Peter Girman"), ("Slivková", "Mária Ruttkayová"), ("Elena", "Katarína Kapitánová"), ("Dr. Hronec", "Tomáš Kříž"), ("Pani ministrová", "Martina Lörincová"),
    ("Tajomník", "Lenka Janoková"), ("Pyskuliak", "Peter Sovák"), ("Pyskuliaková", "Jana Suchá"), ("Kačka", "Roman Ostrožovič")]),
  ("2013", "Pohreb", "Ivan Holub", "Július Galgan", "december 2013", "",
   "Veselohra o medziľudských vzťahoch, peniazoch a hmotnom zabezpečení. Provokatívny titul, ktorý chce viac než len pobaviť.",
   [("Janko Slaninka, mäsiar", "Peter Girman"), ("Doktor", "Ján Sabovčík"), ("Marča, vdova", "Martina Lörincová"), ("Pišta", "Roman Ostrožovič, Tomáš Kříž"),
    ("Angela", "Iveta Mihaľová"), ("Inžinier Paľo", "Peter Sovák"), ("Ďuro, poštár", "Anton Horňák"), ("Irenka", "Lenka Janoková"), ("Smrť", "Mária Ruttkayová")]),
]

AWARDS = [
 ("2026", "Občan prvotriednej kvality", [("g", "Zlaté pásmo s priamym postupom", "XXVIII. Divadelný Trebišov"), ("x", "Cena za herecký výkon – Jakub Pilát", "XXVIII. Divadelný Trebišov"), ("s", "Strieborné pásmo", "51. Belopotockého Mikuláš"), ("x", "Cena za občiansky angažovanú dramaturgiu", "51. Belopotockého Mikuláš")]),
 ("2025", "Hrobka s výhľadom", [("g", "Zlaté pásmo s priamym postupom", "XXVII. Divadelný Trebišov"), ("s", "Strieborné pásmo", "50. Belopotockého Mikuláš"), ("x", "Cena za kolektívny herecký výkon", "50. Belopotockého Mikuláš")]),
 ("2023", "Na správnej adrese", [("g", "1. miesto a priamy postup", "XXV. Divadelný Trebišov"), ("s", "Strieborné pásmo", "48. Belopotockého Mikuláš"), ("x", "Najlepší ženský herecký výkon – Martina Lörincová", "48. Belopotockého Mikuláš"), ("x", "Cena za ansámblovú hereckú súhru", "XXIV. Festival Aničky Jurkovičovej")]),
 ("2021", "Kengura", [("x", "Účasť na celoštátnej prehliadke", "Scénická žatva 2021")]),
 ("2020", "Kengura", [("g", "Zlaté pásmo s postupom", "XXIII. Divadelný Trebišov")]),
 ("2019", "Divadelná komédia", [("g", "1. miesto a priamy postup", "XXII. Divadelný Trebišov"), ("s", "Strieborné pásmo", "45. Belopotockého Mikuláš")]),
 ("2018", "Tak sa na mňa prilepila", [("g", "Zlaté pásmo a priamy postup", "XXI. Divadelný Trebišov"), ("b", "Bronzové pásmo", "44. Belopotockého Mikuláš")]),
 ("2017", "Inferno", [("s", "2. miesto s odporúčaním", "XX. Divadelný Trebišov")]),
 ("2016", "Čaj u pána senátora", [("g", "1. miesto a priamy postup", "XIX. Divadelný Trebišov"), ("x", "Najlepší mužský herecký výkon – Peter Girman", "42. Belopotockého Mikuláš")]),
 ("2014", "Pohreb", [("s", "2. miesto s návrhom na postup", "XVII. Divadelný Trebišov")]),
]

ARCH_COLORS = {"Kengura": ("#5B3A6B", "#F4EEE6"), "Divadelná komédia": ("#2C4A6E", "#F4EEE6"), "Tak sa na mňa prilepila": ("#C2577A", "#FFFFFF"),
  "Inferno": ("#8A2A12", "#F7E3B0"), "Krutohlavci": ("#5E6B2F", "#F4EEE6"), "Čaj u pána senátora": ("#3E3A36", "#E3B23C"), "Pohreb": ("#26262B", "#E9E2D8")}
ARCH_GENRE = {"Kengura": "Absurdná dráma", "Divadelná komédia": "Komédia zo zákulisia", "Tak sa na mňa prilepila": "Komédia",
  "Inferno": "Dráma", "Krutohlavci": "Obraz ľudu v troch dejstvách", "Čaj u pána senátora": "Komédia a politická satira", "Pohreb": "Veselohra"}
ARCH_PLAYS = []
for (y, t, a, r, prem, ln, ann, cast) in ARCHIVE:
    c, fg = ARCH_COLORS[t]
    aw = [(yy, f"{x[1]}, {x[2]}") for yy, sh, items in AWARDS if sh == t for x in items]
    parts = ann.split(". ", 1)
    ARCH_PLAYS.append(dict(id=slug(t), file=slug(t) + ".html", title=t, author=a, director=r, genre=ARCH_GENRE[t] + " · archív",
        premiere=prem, year=y, length=(ln + " bez prestávky") if ln else "", color=c, fg=fg, art="archiv", status="archív", extra=[],
        lead=parts[0] + ("." if len(parts) > 1 else ""), text=[parts[1]] if len(parts) > 1 else [], cast=cast, awards=aw, gallery_note=""))
ALL_PLAYS = PLAYS + ARCH_PLAYS

# texty „O hre“ a obsadenie zo starého webu divadlog.sk (súbor stary_web.py vedľa generátora)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stary_web import STARY_WEB
def split_lead(paras):
    first, rest = paras[0], list(paras[1:])
    if len(first) > 260:
        m = re.search(r"(?<=[.?!…])\s+", first[40:])
        if m:
            i = 40 + m.start()
            return first[:i].strip(), [first[i:].strip()] + rest
    return first, rest
for p in ALL_PLAYS:
    if p["id"] in STARY_WEB:
        paras, cast = STARY_WEB[p["id"]]
        p["lead"], p["text"] = split_lead(paras)
        p["cast"] = cast
        p["stary_web"] = True
ARCHIVE = [(y, t, a, r, prem, ln, " ".join(STARY_WEB[slug(t)][0]) if slug(t) in STARY_WEB else ann, STARY_WEB[slug(t)][1] if slug(t) in STARY_WEB else cast)
           for (y, t, a, r, prem, ln, ann, cast) in ARCHIVE]

PRESS = [
 ("2025", "Bravó GRLZ · Belopotockého Mikuláš", "Recenzia: Hrobka s výhľadom", "https://www.nocka.sk/wp-content/uploads/2025/06/Belopotockeho-Mikulas-2025-Bravo-GRLZ-3.pdf"),
 ("2025", "TASR", "Víťazstvo na prehliadke Divadelný Trebišov získali domáci ochotníci", "https://www.teraz.sk/spravy/vitazstvo-na-prehliadke-divadelny-tre/869204-clanok.html"),
 ("2024", "Zoznam.sk", "Navždy odišiel uznávaný slovenský divadelník. Vychoval niekoľko generácií hercov", "https://kosice.zoznam.sk/obrovska-strata-navzdy-odisiel-uznavany-slovensky-divadelnik-vychoval-niekolko-generacii-hercov/"),
 ("2023", "Bravó! · Belopotockého Mikuláš", "Michal Babiak: Na správnej adrese", "https://drive.google.com/file/d/1CM45bEPtC7wixpDUi6mTLDqvCn4o0xD4/view?usp=sharing"),
 ("2021", "Scénická žatva", "Katka Hitzingerová: Kengura – neľudskosť spoločnosti aj jednotlivcov", "https://www.scenickazatva.eu/2021/kengura-neludskost-spolocnosti-aj-jednotlivcov/"),
 ("2019", "Bravó · Belopotockého Mikuláš", "Jozef Krasula: Divadelná komédia", "https://drive.google.com/file/d/1OUUR0w3DZSl0RbySpigPh-nXvk-wG9Sx/view?usp=sharing"),
 ("2018", "Gašparov trubač · Belopotockého Mikuláš", "Jozef Krasula: Tak sa na mňa prilepila", "https://drive.google.com/file/d/1DoumRoJHYOX4TD7azpOAIfM7nl0ga2O1/view?usp=sharing"),
 ("2018", "TV Východ · video", "Peter Ferko: V Trebišove sa hrá", "https://www.youtube.com/watch?v=8PFoqmuI6Q8"),
 ("2017", "Korzár", "Magda Haburová: Trebišovské Divadlo G po 57 ročníkoch vymenilo režiséra", "https://dolnyzemplin.korzar.sme.sk/c/20510429/trebisovske-divadlo-g-po-57-rocnikoch-vymenilo-%20rezisera.html"),
 ("2014", "STVR – Rádio Regina Východ", "Kristína Bertičová: Premiéra Divadla G z Trebišova", "https://reginavychod.stvr.sk/clanky/aktualne-na-vychode/19458/divadlo-g-z-trebisova"),
 ("2014", "trebisoviny.sk", "Martina Kužmová: Ochotníci z Divadla G odštartujú novú sezónu Pohrebom", "https://trebisoviny.sk/ochotnici-z-divadla-g-odstartuju-novu-sezonu-pohrebom/"),
 ("2004", "TASR · kultura.sme.sk", "Najstaršia ochotnícka scéna v SR, trebišovské Divadlo G, končí 45. sezónu", "https://kultura.sme.sk/c/1869461/najstarsia-ochotnicka-scena-v-sr-trebisovske-divadlo-g-konci-45-sezonu.html"),
]

ACTIVITIES = [
 ("08/2024", "Dožinky 2024: ukážka z Palárikovej hry Zmierenie alebo dobrodružstvo pri obžinkoch v Múzeu a kultúrnom centre južného Zemplína."),
 ("02/2024", "Galavečer k 65. výročiu vzniku divadla a 90. výročiu narodenia PhDr. Júliusa Galgana."),
 ("03/2023", "Beseda s mladými čitateľmi na Noci s Andersenom v Zemplínskej knižnici Trebišov."),
 ("11/2022", "Noc divadiel Trebišov: Preteky Divadla G."),
 ("11/2019", "Noc divadiel Trebišov: verejná generálka inscenácie Kengura."),
 ("05/2019", "Noc múzeí a galérií v kaštieli: „Dosky – nedosky, i tak sa dá“."),
 ("04/2019", "Výstava Diagnóza – divadelný ochotník k 60. výročiu súboru v Múzeu a kultúrnom centre južného Zemplína."),
 ("11/2018", "Noc divadiel Trebišov: ukážka z inscenácie Tak sa na mňa prilepila."),
]

# ---------------- plagáty (SVG) ----------------
def flakes(n, w, h, seed=7):
    s = seed; out = []
    for i in range(n):
        s = s * 16807 % 2147483647; x = s % w
        s = s * 16807 % 2147483647; y = s % h
        r = 1.5 + (i % 4) * 0.9
        out.append(f'<circle cx="{x}" cy="{y}" r="{r:.1f}"/>')
    return "".join(out)

def art(kind, big=False):
    return _art(kind, big)

def _art(kind, big):
    sh = "" if big else ' transform="translate(0 60)"'
    if kind.startswith("archiv"):
        c = kind.split(":")[1] if ":" in kind else "#3E3A36"
        return ('<svg viewBox="0 0 300 400" preserveAspectRatio="xMidYMax slice" aria-hidden="true">'
                f'<rect width="300" height="400" fill="{c}"/><g>'
                '<path d="M150 120 L60 400 H240 Z" fill="#FFFFFF" opacity=".10"/><ellipse cx="150" cy="372" rx="92" ry="16" fill="#FFFFFF" opacity=".18"/>'
                '<path d="M0 0 H70 Q60 120 78 230 Q52 320 66 400 H0Z" fill="#000" opacity=".28"/><path d="M300 0 H230 Q240 120 222 230 Q248 320 234 400 H300Z" fill="#000" opacity=".28"/>'
                '<path d="M0 0 H300 V26 Q225 46 150 30 Q75 46 0 26Z" fill="#000" opacity=".32"/></g></svg>')
    if kind == "zaveji":
        return ('<svg viewBox="0 0 300 400" preserveAspectRatio="xMidYMax slice" aria-hidden="true"><rect width="300" height="400" fill="#1F3A5F"/><g'+sh+'>'
                '<circle cx="240" cy="70" r="26" fill="#DCE7F2" opacity=".5"/>'
                '<path d="M60 400V214l90-62 90 62v186Z" fill="#14283F"/><path d="M48 222l102-78 102 78" fill="none" stroke="#F7F4EF" stroke-width="10" stroke-linejoin="round"/>'
                '<rect x="102" y="232" width="96" height="78" fill="#FFD27A"/><path d="M150 232v78M102 271h96" stroke="#14283F" stroke-width="5"/>'
                '<circle cx="128" cy="262" r="8" fill="#14283F"/><path d="M117 310v-30q11-10 22 0v30Z" fill="#14283F"/>'
                '<circle cx="172" cy="260" r="8" fill="#14283F"/><path d="M160 310l4-32q8-8 16 0l6 32Z" fill="#14283F"/>'
                '<path d="M0 334q60-40 128-10t112-14 60 6V400H0Z" fill="#FFFFFF"/><path d="M0 368q80-26 160 0t140-8V400H0Z" fill="#DCE7F2"/>'
                f'<g fill="#fff" opacity=".9" class="snow">{flakes(60, 300, 330)}</g></g></svg>')
    if kind == "obcan":
        return ('<svg viewBox="0 0 300 400" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><rect width="300" height="400" fill="#BF3418"/><g'+sh+'>'
                '<g transform="translate(160 250) rotate(-12)" fill="none" stroke="#F7F4EF"><circle r="96" stroke-width="10"/><circle r="78" stroke-width="3"/>'
                '<path d="M-46 4l30 30 62-66" stroke-width="16" stroke-linecap="round" stroke-linejoin="round"/></g></g></svg>')
    if kind == "hrobka":
        return ('<svg viewBox="0 0 300 400" preserveAspectRatio="xMidYMax slice" aria-hidden="true"><rect width="300" height="400" fill="#2F5D50"/><g'+sh+'>'
                '<circle cx="232" cy="150" r="30" fill="#E6EDE1"/><path d="M90 400V220a60 60 0 0 1 120 0v180Z" fill="#14231E"/>'
                '<rect x="128" y="206" width="44" height="54" rx="4" fill="#E6EDE1"/><path d="M150 206v54M128 233h44" stroke="#14231E" stroke-width="4"/>'
                '<path d="M0 378q75-30 150 0t150 0V400H0Z" fill="#14231E"/></g></svg>')
    if kind == "adresa":
        return ('<svg viewBox="0 0 300 400" preserveAspectRatio="xMidYMax slice" aria-hidden="true"><rect width="300" height="400" fill="#E3B23C"/><g'+sh+'>'
                '<g transform="translate(0 40)"><rect x="95" y="150" width="110" height="250" fill="#7A2414"/>'
                '<rect x="108" y="165" width="84" height="100" fill="none" stroke="#F7E3B0" stroke-width="4"/><rect x="108" y="280" width="84" height="100" fill="none" stroke="#F7E3B0" stroke-width="4"/>'
                '<circle cx="182" cy="275" r="6" fill="#F7E3B0"/><rect x="124" y="108" width="52" height="30" rx="3" fill="#1A1615"/>'
                '<text x="150" y="131" text-anchor="middle" font-family="Anton,Impact,sans-serif" font-size="22" fill="#E3B23C">13</text></g></g></svg>')
    return ""

# ---------------- spoločná kostra ----------------
NAV = [("repertoar.html", "Repertoár"), ("subor.html", "Súbor"), ("historia.html", "História a ocenenia"), ("kontakt.html", "Kontakt")]

def page(fname, title, desc, body, current=None, root=""):
    menu = "".join(
        f'<li><a href="{root}{h}"{" aria-current=page" if h == current else ""}>{t}</a></li>' for h, t in NAV)
    prog_cur = ' aria-current="page"' if current == "program.html" else ""
    robots = '<meta name="robots" content="noindex">\n' if any(fname == "inscenacie/" + q["file"] for q in PLAYS if q.get("draft")) else ""
    full_title = "Divadlo G Trebišov" if title is None else f"{title} | Divadlo G Trebišov"
    html = f"""<!doctype html>
<html lang="sk" data-root="{root}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{full_title}</title>
<meta name="description" content="{desc}">
{robots}<meta property="og:title" content="{full_title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta name="theme-color" content="#BF3418">
<link rel="icon" href="{root}img/logo.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Anton&amp;family=Manrope:wght@400;500;600;700;800&amp;display=swap" rel="stylesheet">
<link rel="stylesheet" href="{root}css/styl.css">
</head>
<body>
<a class="skip" href="#obsah">Preskočiť na obsah</a>
<header class="site-head">
  <div class="wrap">
    <a class="brand" href="{root}index.html" aria-label="Divadlo G Trebišov – domov">
      <img src="{root}img/logo.svg" alt="" width="46" height="46">
      <b>DIVADLO G<small>TREBIŠOV · OD 1959</small></b>
    </a>
    <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="menu">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>Menu
    </button>
    <ul class="menu" id="menu">
      {menu}
      <li><a class="btn" href="{root}program.html"{prog_cur}>Program a vstupenky</a></li>
    </ul>
  </div>
</header>
<main id="obsah">
{body}
</main>
<footer class="site-foot band tight">
  <div class="wrap">
    <div>
      <b class="n">DIVADLO G TREBIŠOV o. z.</b>
      <p>Tradičná ochotnícka scéna na Slovensku hrá v Trebišove od roku 1959.</p>
      <p style="margin-top:10px">Kapušanská 1882/37, 075 01 Trebišov</p>
    </div>
    <div>
      <h2>WEB</h2>
      <ul><li><a href="{root}program.html">Program a vstupenky</a></li><li><a href="{root}repertoar.html">Repertoár a archív</a></li><li><a href="{root}subor.html">Súbor</a></li><li><a href="{root}historia.html">História a ocenenia</a></li></ul>
    </div>
    <div>
      <h2>KONTAKT</h2>
      <ul><li><a href="mailto:divadlogtv@gmail.com">divadlogtv@gmail.com</a></li><li><a href="tel:+421903882911">+421 903 882 911</a></li><li><a href="{root}kontakt.html#vstupenky">Vstupenky v MsKS</a></li><li><a href="{root}kontakt.html#podpora">Podporte nás</a></li></ul>
    </div>
    <div>
      <h2>SLEDUJTE NÁS</h2>
      <ul><li><a href="https://www.facebook.com/divadlog" target="_blank" rel="noopener">Facebook</a></li><li><a href="https://www.youtube.com/@OZDivadloGTrebisov" target="_blank" rel="noopener">YouTube</a></li></ul>
    </div>
    <div class="base"><span>© <span id="rok">2026</span> Divadlo G Trebišov o. z. · IČO 51977745</span><span><a href="https://www.trebisov.sk" target="_blank" rel="noopener">S podporou mesta Trebišov</a> · domovská scéna MsKS Trebišov · <a href="https://sites.google.com/view/divadlog" target="_blank" rel="noopener">Pôvodný web</a></span></div>
  </div>
</footer>
<script src="{root}js/data.js"></script>
<script src="{root}js/web.js"></script>
</body>
</html>
"""
    path = os.path.join(OUT, fname)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(html)

def person_link(name, root):
    out = []
    for n in name.split(", "):
        base = n.replace(" a.h.", "").strip()
        if base in ACTIVE:
            out.append(f'<a href="{root}subor.html#{slug(base)}">{base}</a>' + n[len(base):])
        else:
            out.append(n)
    return ", ".join(out)

def poster_file(p):
    return os.path.exists(os.path.join(OUT, "img/plagaty", p["id"] + ".jpg"))

STAMP = '<span class="stamp" aria-hidden="true">Pripravujeme</span>'

def poster_card(p, root, kicker=None):
    if kicker: k = kicker
    elif p["status"] == "pripravujeme": k = f"Premiéra {p['premiere']}"
    elif p["status"] == "archív": k = f"Archív · {p['year']}"
    else: k = f"Premiéra {p['year']} · {p['length'].split(' ')[0]} min"
    title = p["title"].replace("prvotriednej", "prvo&shy;triednej")
    if poster_file(p):
        inner = f'<div class="poster has-img"><img src="{root}img/plagaty/{p["id"]}-maly.jpg" alt="Plagát: {p["title"]}" loading="lazy"></div>'
    else:
        inner = f'<div class="poster" style="background:{p["color"]};color:{p["fg"]}">{art(p["art"] if p["art"] != "archiv" else "archiv:" + p["color"])}<span class="pk">{k}</span><span class="pt">{title}</span></div>'
    if p.get("draft"):
        # návrh: karta nie je odkaz a plagát má pečiatku PRIPRAVUJEME
        inner = inner[:-len("</div>")] + STAMP + "</div>"
        open_tag, close_tag = '<div class="card is-draft">', "</div>"
    else:
        open_tag, close_tag = f'<a class="card" href="{root}inscenacie/{p["file"]}">', "</a>"
    return f"""{open_tag}
      {inner}
      <h3>{p['title']}</h3>
      <p>{p['author']} · réžia {p['director']}</p>
      <p class="next" data-next="{p['id']}" hidden></p>
    {close_tag}"""

def photo(n, root=""):
    f = os.path.join(OUT, "img/clenovia", slug(n) + ".jpg")
    return f'<img src="{root}img/clenovia/{slug(n)}.jpg" alt="" loading="lazy" width="480" height="480">' if os.path.exists(f) else ""

REMOTE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fotky-zo-stareho-webu.json")
REMOTE = json.load(open(REMOTE_FILE, encoding="utf-8")) if os.path.exists(REMOTE_FILE) else {}

def gallery_html(p, root):
    def thumb(u, f):
        t = os.path.join(OUT, "img/inscenacie", p["id"], "nahlady", f)
        return f"{root}img/inscenacie/{p['id']}/nahlady/{f}" if files and os.path.exists(t) else u
    d = os.path.join(OUT, "img/inscenacie", p["id"])
    files = sorted(f for f in os.listdir(d) if f.lower().endswith((".jpg", ".jpeg", ".webp", ".png"))) if os.path.isdir(d) else []
    remote = REMOTE.get(p["id"], [])
    if files or remote:
        src = [f"{root}img/inscenacie/{p['id']}/{f}" for f in files] if files else remote
        big = f'<div class="g-main"><img id="g-main" src="{src[0]}" alt="{p["title"]} – fotka z inscenácie" width="1600" height="1067" referrerpolicy="no-referrer"><p class="g-err">{TODO("fotky sa nepodarilo načítať zo starého webu, nahrať do img/inscenacie/" + p["id"] + "/")}</p></div>'
        th = "".join(f'<button type="button" class="g-th" data-src="{u}" aria-label="Fotka {i+1}"{" aria-pressed=true" if i == 0 else ""}><img src="{thumb(u, f)}" alt="" loading="lazy" referrerpolicy="no-referrer"></button>' for i, (u, f) in enumerate(zip(src, files or src))) if len(src) > 1 else ""
        return f'<div class="gallery photos" data-gallery style="--n:{max(4, min(len(src), 6))}">{big}{th}</div>'
    if p["gallery_note"]:
        return f'<div class="gallery"><div class="ph big">{TODO("plagát / fotka")} {p["gallery_note"]}</div></div>'
    return '<div class="gallery"><div class="ph big">' + TODO("fotky z inscenácie (originály vo vysokom rozlíšení)") + '</div>' + "".join(f'<div class="ph">Foto {i}</div>' for i in range(1, 5)) + "</div>"

def initials(n): return "".join(w[0] for w in n.split() if w[0].isalpha())[:2]

# ---------------- DOMOV ----------------
vz = PLAYS[0]
faces = "".join(f'<span style="background:{TONES[i%5][0]};color:{TONES[i%5][1]}" aria-hidden="true">{photo(m[0]) or initials(m[0])}</span>' for i, m in enumerate(MEMBERS[:11])) + '<span style="background:#1A1615;color:#F7F4EF" aria-hidden="true">+1</span>'
home = f"""
<section class="band hero" style="padding-top:clamp(24px,4vw,56px)">
  <div class="wrap">
    <div>
      <p class="kicker">Nová inscenácia · premiéra 27. 12. 2026</p>
      <h1>V záveji</h1>
      <p class="lead">Vonku zúri fujavica a von sa nesmie. Napriek tomu niekto búcha na dvere samotára Patricka: excentrická susedka Judith si prišla požičať ... Snehová búrka začína opäť naberať na obrátkach ...</p>
      <div class="pills"><span class="pill">Peter Quilter</span><span class="pill">preklad a réžia Tomáš Kříž</span><span class="pill">85 min</span><span class="pill">vstupné 8 €</span></div>
      <div class="actions"><a class="btn" href="program.html">Termíny a vstupenky</a><span class="btn ghost is-disabled" aria-disabled="true" title="Pripravujeme">O inscenácii</span></div>
    </div>
    <div class="hero-art">{art('zaveji', True)}<span class="badge">Hrajú Roman Ostrožovič a Lenka Janoková</span>{STAMP.replace('class="stamp"', 'class="stamp big"')}</div>
  </div>
</section>

<section class="band dark" id="program">
  <div class="wrap">
    <div class="row-head">
      <div class="stack" style="gap:10px"><h2>Najbližšie hráme</h2><p class="muted">Vstupenky predáva MsKS Trebišov.</p></div>
      <a class="btn ghost" href="program.html">Celý program</a>
    </div>
    <div data-program="list" data-limit="4"></div>
  </div>
</section>

<section class="band">
  <div class="wrap">
    <div class="row-head"><h2>Repertoár</h2><a href="repertoar.html" style="font-weight:800">Celý repertoár a archív →</a></div>
    <div class="posters">{''.join(poster_card(p, '') for p in PLAYS)}</div>
  </div>
</section>

<section class="band tight line-top">
  <div class="wrap stats">
    <div class="stat"><b>1959</b><span>vznik na Gymnáziu v Trebišove</span></div>
    <div class="stat"><b>57</b><span>rokov viedol súbor zakladateľ PhDr. Július Galgan</span></div>
    <div class="stat"><b>12</b><span>členov súčasného súboru</span></div>
    <div class="stat"><b>2</b><span>zlaté pásma z Divadelného Trebišova za posledné dva roky</span></div>
  </div>
</section>

<section class="band" style="background:#EFE9E0">
  <div class="wrap">
    <div class="row-head"><h2>Novinky</h2></div>
    <div class="news">
      <article><p class="when">November 2026</p><h3>Pripravujeme novú hru V záveji</h3><p>Komorná komédia pre dvoch hercov. Patricka hrá Roman Ostrožovič, Judith Lenka Janoková. Premiéra je 27. decembra, repríza 3. januára.</p></article>
      <article><p class="when">Jún 2026 · Liptovský Mikuláš</p><h3>Strieborné pásmo a cena za dramaturgiu</h3><p>Na 51. Belopotockého Mikulášovi sme boli medzi 13 najlepšími súbormi. Občan prvotriednej kvality získal strieborné pásmo a cenu za občiansky angažovanú dramaturgiu.</p><a href="historia.html" style="font-weight:800">Všetky ocenenia →</a></article>
      <article><p class="when">Apríl 2026 · Trebišov</p><h3>Zlaté pásmo z Divadelného Trebišova</h3><p>Na XXVIII. Divadelnom Trebišove sme získali zlaté pásmo s priamym postupom. Jakub Pilát dostal cenu za herecký výkon.</p><a href="inscenacie/obcan-prvotriednej-kvality.html" style="font-weight:800">O inscenácii →</a></article>
    </div>
  </div>
</section>

<section class="band">
  <div class="wrap troupe">
    <div class="stack">
      <h2>Ľudia za oponou</h2>
      <p class="lead">Sme ochotnícky súbor. Po práci hráme, režírujeme, šijeme kostýmy a staviame scénu. Všetko si robíme sami.</p>
      <div class="actions"><a class="btn ghost" href="subor.html">Spoznajte súbor</a></div>
    </div>
    <div class="faces">{faces}</div>
  </div>
</section>

<section class="band redband">
  <div class="wrap troupe">
    <div class="stack"><h2>Podporte Divadlo G</h2><p class="lead" style="color:#FBE3DC">Venujte nám 2 % z dane, staňte sa partnerom alebo nás pozvite hrať k vám. Pomôžete nám s kostýmami, scénou a cestami na festivaly.</p></div>
    <div class="actions" style="justify-content:flex-start"><a class="btn light" href="kontakt.html#podpora">Ako pomôcť</a><a class="btn ghost" href="kontakt.html">Kontakt</a></div>
  </div>
</section>
"""
page("index.html", None, "Divadlo G Trebišov – najstaršia ochotnícka scéna na Slovensku. Program, vstupenky, repertoár a súbor.", home)

# ---------------- PROGRAM ----------------
prog = f"""
<section class="band tight" style="padding-top:clamp(32px,5vw,64px)">
  <div class="wrap stack">
    <h1>Program</h1>
    <p class="lead">Všetky termíny, ktoré máme vypísané. Vstupenky na predstavenia v Trebišove predáva Mestské kultúrne stredisko Trebišov.</p>
  </div>
</section>
<section class="band" style="padding-top:0">
  <div class="wrap">
    <div class="chips" id="chips" role="group" aria-label="Filtrovať podľa inscenácie"></div>
    <div class="light-list" data-program="list" data-chips="chips"></div>
  </div>
</section>
<section class="band dark" id="vstupenky">
  <div class="wrap">
    <div class="row-head"><h2>Ako kúpiť vstupenky</h2></div>
    <div class="support" style="gap:20px">
      <div style="background:#2A2321;color:var(--bg)"><span class="big" style="color:#FFB39F">Online</span><p>Predaj cez web MsKS Trebišov.</p><p data-tix-field="online">{TODO('odkaz na online predaj MsKS')}</p></div>
      <div style="background:#2A2321;color:var(--bg)"><span class="big" style="color:#FFB39F">Pokladňa</span><p>Pokladňa MsKS Trebišov.</p><p data-tix-field="pokladna">{TODO('otváracie hodiny pokladne')}</p><p data-tix-field="adresaPokladne">{TODO('adresa pokladne')}</p></div>
      <div style="background:#2A2321;color:var(--bg)"><span class="big" style="color:#FFB39F">Zájazdy</span><p>Na festivaloch a zájazdoch predáva vstupenky usporiadateľ. Odkaz uvedieme pri termíne.</p></div>
    </div>
    <p class="muted small" style="margin-top:24px">Pre skupiny a školy radi pripravíme predstavenie aj mimo programu. Napíšte nám na <a href="mailto:divadlogtv@gmail.com">divadlogtv@gmail.com</a>.</p>
  </div>
</section>
"""
page("program.html", "Program a vstupenky", "Termíny predstavení Divadla G Trebišov a predaj vstupeniek v MsKS Trebišov.", prog, current="program.html")

# ---------------- REPERTOÁR ----------------
arch_html = ""
for (y, t, a, r, prem, ln, ann, cast) in ARCHIVE:
    rows = "".join(f"<dt>{role}</dt><dd>{person_link(n, '')}</dd>" for role, n in cast)
    arch_html += f"""<details class="arch" id="{slug(t)}">
      <summary><span class="yr">{y}</span><span class="t">{t}</span><span class="plus" aria-hidden="true">+</span><span class="a">{a} · réžia {r}</span></summary>
      <div class="body"><p>{ann}</p><p class="muted small">Premiéra {prem}{' · ' + ln if ln else ''}</p><dl class="cast">{rows}</dl></div>
    </details>"""
rep = f"""
<section class="band tight" style="padding-top:clamp(32px,5vw,64px)">
  <div class="wrap stack">
    <h1>Repertoár</h1>
    <p class="lead">Inscenácie, ktoré práve hráme, a archív. Kliknite na plagát a uvidíte obsadenie, ocenenia a najbližšie termíny.</p>
  </div>
</section>
<section class="band" style="padding-top:clamp(16px,2vw,32px)">
  <div class="wrap">
    <div class="row-head"><h2>Pripravujeme a hráme</h2></div>
    <div class="posters">{''.join(poster_card(p, '') for p in PLAYS)}</div>
  </div>
</section>
<section class="band line-top" id="archiv">
  <div class="wrap">
    <div class="row-head"><h2>Archív</h2><p class="muted">Inscenácie od roku 2013, ktoré už nehráme.</p></div>
    <div class="posters">{''.join(poster_card(p, '') for p in ARCH_PLAYS)}</div>
    <p class="muted small" style="margin-top:24px">Inscenácie spred roku 2013 doplníme z kroniky súboru.</p>
  </div>
</section>
"""
page("repertoar.html", "Repertoár", "Aktuálny repertoár a archív inscenácií Divadla G Trebišov.", rep, current="repertoar.html")

# ---------------- DETAIL INSCENÁCIE ----------------
for p in ALL_PLAYS:
    R = "../"
    facts = [("Autor", p["author"])] + ([("Preklad a réžia", p["director"])] if p["id"] == "v-zaveji" else [("Réžia", p["director"])]) + [("Premiéra", p["premiere"])] + ([("Dĺžka", p["length"])] if p["length"] else [])
    facts_html = "".join(f"<span><strong>{k}</strong>{v}</span>" for k, v in facts)
    cast_rows = "".join(f"<dt>{r}</dt><dd>{person_link(n, R)}</dd>" for r, n in p["cast"])
    cast_rows += f"<dt>Autor</dt><dd>{p['author']}</dd>"
    for k, v in p["extra"]:
        cast_rows += f"<dt>{k}</dt><dd>{person_link(v, R)}</dd>"
    cast_rows += f"<dt>Réžia</dt><dd>{person_link(p['director'], R)}</dd>"
    gallery = gallery_html(p, R)
    arch = p["status"] == "archív"
    awards = ""
    if p["awards"]:
        awards = '<h2 style="margin-top:28px;font-size:clamp(30px,3.4vw,44px)">Ocenenia</h2><ul class="awards">' + "".join(f'<li><span class="y">{y}</span><span>{t}</span></li>' for y, t in p["awards"]) + "</ul>"
    pool = ARCH_PLAYS if p["status"] == "archív" else PLAYS
    others = "".join(poster_card(o, R) for o in pool if o["id"] != p["id"])
    tx = "".join(f"<p>{t}</p>" for t in p["text"])
    note = "" if p["id"] == "v-zaveji" or p.get("stary_web") else '<p class="muted small">Anotácia je skrátená podľa súčasného webu, finálne znenie dodá súbor.</p>'
    if arch:
        side = f'<div class="panel outline"><h2>ARCHÍV</h2><p>Táto inscenácia sa už nehrá. Premiéru mala {p["premiere"]}.</p><a class="btn ghost sm" href="../program.html" style="align-self:flex-start">Čo hráme teraz</a></div>'
    else:
        side = f'<div class="panel outline"><h2>NAJBLIŽŠIE HRÁME</h2><div data-program="mini" data-inscenacia="{p["id"]}"></div><a class="btn" href="../program.html" style="align-self:flex-start">Program a vstupenky</a></div>'
    others_title = "Ďalšie z archívu" if arch else "Ďalšie inscenácie"
    poster_block = f'<a class="play-poster" href="../img/plagaty/{p["id"]}.jpg" target="_blank" rel="noopener"><img src="../img/plagaty/{p["id"]}.jpg" alt="Plagát inscenácie {p["title"]}"></a>' if poster_file(p) else ""
    body = f"""
<section class="band play-hero" style="background:{p['color']};color:{p['fg']}">
  <div class="wrap">
    <a class="back" href="../repertoar.html">← Repertoár</a>
    <p class="kicker" style="color:inherit">{p['genre']}</p>
    <h1>{p['title']}</h1>
    <div class="facts">{facts_html}</div>
  </div>
</section>
<section class="band tight"><div class="wrap">{gallery}</div></section>
<section class="band" style="padding-top:clamp(16px,2vw,32px)">
  <div class="wrap cols">
    <div class="prose">
      <h2 style="color:var(--ink)">O inscenácii</h2>
      <p class="first">{p['lead']}</p>
      {tx}
      {note}
      {awards}
    </div>
    <aside class="stack">
      {poster_block}
      <div class="panel"><h2>TVORCOVIA A OBSADENIE</h2><dl class="cast">{cast_rows}</dl></div>
      {side}
    </aside>
  </div>
</section>
<section class="band line-top">
  <div class="wrap"><div class="row-head"><h2>{others_title}</h2><a href="../repertoar.html#archiv" style="font-weight:800">Celý repertoár →</a></div><div class="posters">{others}</div></div>
</section>
"""
    page("inscenacie/" + p["file"], p["title"], f"{p['title']} ({p['author']}, réžia {p['director']}) v podaní Divadla G Trebišov.", body, current="repertoar.html", root=R)

# ---------------- SÚBOR ----------------
roles = {m[0]: [] for m in MEMBERS}
for p in PLAYS:
    for r, n in p["cast"]:
        for nn in n.replace(" a.h.", "").split(", "):
            if nn in roles: roles[nn].append([r, p["title"], "" if p.get("draft") else "inscenacie/" + p["file"]])
    for k, v in [("réžia", p["director"])] + p["extra"]:
        for nn in v.split(", "):
            if nn in roles: roles[nn].append([k.lower(), p["title"], "" if p.get("draft") else "inscenacie/" + p["file"]])
for (y, t, a, r, prem, ln, ann, cast) in ARCHIVE:
    for role, n in cast:
        for nn in n.replace(" a.h.", "").split(", "):
            if nn in roles: roles[nn].append([role, f"{t} ({y})", "inscenacie/" + slug(t) + ".html"])
    for nn in r.replace(" a kolektív", "").split(", "):
        if nn in roles: roles[nn].append(["réžia", f"{t} ({y})", "inscenacie/" + slug(t) + ".html"])

people = "".join(f"""<button type="button" class="person" id="{slug(n)}" data-i="{i}" aria-pressed="{'true' if i == 0 else 'false'}">
        <span class="face" style="background:{TONES[i%5][0]};color:{TONES[i%5][1]}" aria-hidden="true">{photo(n) or initials(n)}</span>
        <b>{n}</b><span class="r">{r}</span></button>""" for i, (n, r) in enumerate(MEMBERS))
members_json = json.dumps([{"n": n, "r": r, "p": roles[n], "f": ("img/clenovia/" + slug(n) + ".jpg") if photo(n) else ""} for n, r in MEMBERS], ensure_ascii=False)
subor = f"""
<section class="band tight" style="padding-top:clamp(32px,5vw,64px)">
  <div class="wrap stack">
    <h1>Súbor</h1>
    <p class="lead">Dvanásť ľudí, ktorí po práci hrajú, režírujú, šijú kostýmy a stavajú scénu. Kliknite na člena súboru a uvidíte všetky jeho roly.</p>
  </div>
</section>
<section class="band" style="padding-top:clamp(16px,2vw,32px)">
  <div class="wrap member-layout">
    <div class="people">{people}</div>
    <aside class="panel profile" aria-live="polite">
      <h2>PROFIL</h2>
      <div class="p-photo" id="p-photo" hidden></div>
      <h3 id="p-name"></h3>
      <p class="muted" id="p-role"></p>
      <div class="parts" id="p-parts"></div>
    </aside>
  </div>
</section>
<section class="band line-top">
  <div class="wrap troupe" style="align-items:start">
    <div class="stack"><h2>Boli u nás</h2><p class="lead">Viera Krajčová · Iveta Mihaľová · Edita Treščáková · A. Urbanová · Jakub Lučanský · L. Pavlikovský · Ján Sabovčík · Pavel Urban</p><p class="muted small">Zoznam podľa súčasného webu, celé mená doplní súbor.</p></div>
    <div class="stack"><h2>Na pamiatku</h2>
      <div class="panel"><strong style="font-size:20px">PhDr. Július Galgan († 2024)</strong><span class="muted">Zakladateľ divadla. Súbor viedol neuveriteľných 57 rokov a vychoval niekoľko generácií hercov.</span></div>
      <div class="panel"><strong style="font-size:20px">Anton Horňák († 2022)</strong><span class="muted">Herec v inscenáciách Pohreb, Čaj u pána senátora a Tak sa na mňa prilepila.</span></div>
    </div>
  </div>
</section>
<script>
{{
const M = {members_json};
const $ = id => document.getElementById(id);
const btns = document.querySelectorAll('.person');
function show(i) {{
  const m = M[i];
  btns.forEach(b => b.setAttribute('aria-pressed', String(+b.dataset.i === i)));
  const ph = $('p-photo'); ph.innerHTML = ''; ph.hidden = !m.f;
  if (m.f) {{ const im = document.createElement('img'); im.src = m.f; im.alt = 'Portrét: ' + m.n; ph.appendChild(im); }}
  $('p-name').textContent = m.n;
  $('p-role').textContent = m.r;
  const box = $('p-parts'); box.innerHTML = '';
  if (!m.p.length) {{ const p = document.createElement('p'); p.className = 'muted'; p.textContent = 'Roly doplníme z obsadení.'; box.appendChild(p); }}
  m.p.forEach(x => {{
    const a = document.createElement(x[2] ? 'a' : 'div'); a.className = 'part'; if (x[2]) a.href = x[2];
    const s = document.createElement('strong'); s.textContent = x[0];
    const t = document.createElement('span'); t.textContent = x[1];
    a.append(s, t); box.appendChild(a);
  }});
}}
btns.forEach(b => b.addEventListener('click', () => {{ show(+b.dataset.i); if (window.innerWidth < 860) $('p-name').scrollIntoView({{behavior:'smooth', block:'center'}}); history.replaceState(null, '', '#' + b.id); }}));
const h = location.hash.slice(1); const start = [...btns].findIndex(b => b.id === h);
show(start >= 0 ? start : 0);
}}
</script>
"""
page("subor.html", "Súbor", "Členovia umeleckého súboru Divadla G Trebišov a ich roly.", subor, current="subor.html")

# ---------------- HISTÓRIA ----------------
tl = ""
for y, show, items in AWARDS:
    lis = "".join(f'<li><span class="dot {c}" aria-hidden="true"></span><span><strong>{a}</strong> <em>· {f}</em></span></li>' for c, a, f in items)
    tl += f'<li class="tl"><div><span class="yy">{y}</span><a class="sh" href="inscenacie/{next(q['file'] for q in ALL_PLAYS if q['title'] == show)}">{show}</a></div><ul>{lis}</ul></li>'
press = "".join(f'<a href="{u}" target="_blank" rel="noopener"><span class="src">{s} · {y}</span><span class="ttl">{t}</span></a>' for y, s, t, u in PRESS)
acts = "".join(f'<li class="tl"><div><span class="yy" style="font-size:32px">{d}</span></div><ul><li>{t}</li></ul></li>' for d, t in ACTIVITIES)
hist = f"""
<section class="band tight" style="padding-top:clamp(32px,5vw,64px)">
  <div class="wrap troupe" style="align-items:end">
    <div class="stack"><h1>Od roku 1959</h1>
    <p class="lead">Divadlo G vzniklo na Gymnáziu v Trebišove, odtiaľ aj „G“. Zakladateľ PhDr. Július Galgan ho viedol 57 rokov. Dnes súbor vedie Martina Lörincová a kostýmy, scénu aj rekvizity si stále robíme sami.</p></div>
    <img class="hist-foto" src="img/historia/subor-01.jpg" srcset="img/historia/subor-01-maly.jpg 800w, img/historia/subor-01.jpg 1600w" sizes="(max-width: 900px) 100vw, 50vw" width="1600" height="1066" alt="Členovia Divadla G na javisku, veselá skupinová fotka">
  </div>
</section>
<section class="band dark">
  <div class="wrap eras">
    <div class="era"><span class="y">1959</span><strong>Vznik na gymnáziu</strong><span class="muted">Študentské divadlo pod vedením Júliusa Galgana.</span></div>
    <div class="era"><span class="y">1959 – 2016</span><strong>Galganova éra</strong><span class="muted">57 rokov s jedným vedúcim. Posledné réžie: Pohreb, Čaj u pána senátora, Krutohlavci.</span></div>
    <div class="era"><span class="y">2017</span><strong>Nová generácia režisérov</strong><span class="muted">Réžie preberá Viera Krajčová, neskôr Edita Treščáková, Ján Veselý a Tomáš Kříž.</span></div>
    <div class="era"><span class="y">2024</span><strong>65 rokov</strong><span class="muted">Galavečer k 65. výročiu súboru a 90. výročiu narodenia J. Galgana.</span></div>
  </div>
</section>
<section class="band" id="ocenenia">
  <div class="wrap">
    <div class="row-head"><h2>Ocenenia</h2>
      <div class="legend"><span><span class="dot g"></span>zlato / 1. miesto</span><span><span class="dot s"></span>striebro / 2. miesto</span><span><span class="dot b"></span>bronz</span><span><span class="dot x"></span>osobitná cena</span></div>
    </div>
    <ol class="timeline">{tl}</ol>
    <p class="muted small" style="margin-top:20px">Ocenenia spred roku 2014 doplníme z kroniky súboru.</p>
  </div>
</section>
<section class="band line-top" id="odozvy">
  <div class="wrap">
    <div class="row-head"><h2>Písali o nás</h2><p class="muted">Recenzie a reportáže 2004 – 2025</p></div>
    <div class="press">{press}</div>
  </div>
</section>
<section class="band line-top" id="aktivity" style="background:#EFE9E0">
  <div class="wrap">
    <div class="row-head"><h2>Divadelné aktivity</h2><p class="muted">Okrem predstavení</p></div>
    <ol class="timeline">{acts}</ol>
  </div>
</section>
"""
page("historia.html", "História a ocenenia", "História Divadla G Trebišov od roku 1959, ocenenia z festivalov a ohlasy v médiách.", hist, current="historia.html")

# ---------------- KONTAKT ----------------
kontakt = f"""
<section class="band" style="padding-top:clamp(32px,5vw,64px)">
  <div class="wrap contact">
    <div class="stack">
      <h1>Kontakt</h1>
      <div class="stack" style="gap:6px;font-size:18px">
        <strong style="font-size:21px">Divadlo G Trebišov o. z.</strong>
        <span>Kapušanská 1882/37, 075 01 Trebišov</span>
        <a href="mailto:divadlogtv@gmail.com" style="font-weight:800">divadlogtv@gmail.com</a>
        <span>Telefón: <a href="tel:+421903882911">+421 903 882 911</a></span>
      </div>
      <p class="muted">Štatutárka: Martina Lörincová · IČO 51977745 · DIČ 2121672410</p>
      <div class="actions"><a class="btn ghost sm" href="https://www.facebook.com/divadlog" target="_blank" rel="noopener">Facebook</a><a class="btn ghost sm" href="https://www.youtube.com/@OZDivadloGTrebisov" target="_blank" rel="noopener">YouTube</a></div>
      <div class="map">
        <svg viewBox="0 0 400 220" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><rect width="400" height="220" fill="#E9E2D8"/><path d="M-10 150 Q120 120 220 140 T420 110" stroke="#fff" stroke-width="16" fill="none"/><path d="M150 -10 L190 230" stroke="#fff" stroke-width="12"/><path d="M300 -10 L270 230" stroke="#fff" stroke-width="8"/><circle cx="182" cy="96" r="14" fill="#BF3418"/><circle cx="182" cy="96" r="5" fill="#fff"/></svg>
        <div class="label"><strong>Hráme v MsKS Trebišov</strong><br><a href="https://www.google.com/maps/search/?api=1&amp;query=MsKS+Trebi%C5%A1ov" target="_blank" rel="noopener">Otvoriť mapu</a></div>
      </div>
    </div>
    <div class="ticketbox" id="vstupenky">
      <h2>Vstupenky</h2>
      <p style="color:#DDD4C9;font-size:18px">Vstupenky na naše predstavenia v Trebišove predáva Mestské kultúrne stredisko Trebišov.</p>
      <div class="opt"><strong>Online</strong><span data-tix-field="online">{TODO('odkaz na online predaj MsKS')}</span></div>
      <div class="opt"><strong>Pokladňa MsKS Trebišov</strong><span data-tix-field="adresaPokladne">{TODO('adresa pokladne')}</span><span data-tix-field="pokladna">{TODO('otváracie hodiny')}</span><span data-tix-field="telefon">{TODO('telefón do pokladne')}</span></div>
      <div class="opt"><strong>Zájazdy a festivaly</strong><span>Vstupenky predáva usporiadateľ, odkaz uvedieme pri termíne.</span></div>
      <div class="actions"><a class="btn" data-tix href="#vstupenky">Kúpiť vstupenky v MsKS</a><a class="btn ghost" href="program.html">Program</a></div>
    </div>
  </div>
</section>
<section class="band redband" id="podpora">
  <div class="wrap stack" style="gap:32px">
    <h2>Podporte Divadlo G</h2>
    <div class="support">
      <div><span class="big">2 %</span><strong style="font-size:20px">z dane</strong><span>Venujte nám 2 % zo zaplatenej dane.<!-- TODO: overiť registráciu v zozname prijímateľov 2 % a pridať tlačivo (pozri TODO.md) --></span></div>
      <div><span class="big">Partner</span><strong style="font-size:20px">pre firmy</strong><span>Logo na plagátoch a webe, predstavenie pre zamestnancov.<!-- TODO: doplniť podmienky partnerstva (pozri TODO.md) --></span></div>
      <div><span class="big">Pozvite nás</span><strong style="font-size:20px">na zájazd</strong><span>Radi zahráme aj vo vašom meste, kultúrnom dome či škole. Napíšte nám.</span></div>
    </div>
    <p style="font-weight:800">Ďakujeme Mestu Trebišov za dlhodobú podporu.</p>
  </div>
</section>
"""
page("kontakt.html", "Kontakt a vstupenky", "Kontakt na Divadlo G Trebišov, predaj vstupeniek v MsKS Trebišov a možnosti podpory.", kontakt, current="kontakt.html")

# 404
page("404.html", "Stránka sa nenašla", "Stránka sa nenašla.", """
<section class="band"><div class="wrap stack"><h1>Opona padla</h1><p class="lead">Táto stránka neexistuje alebo sa presunula.</p><div class="actions"><a class="btn" href="/index.html">Na úvod</a><a class="btn ghost" href="/program.html">Program</a></div></div></section>""")
print("ok")
