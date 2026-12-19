"""Sākotnējās receptes tukšai datubāzei."""

from __future__ import annotations

PAMATA_KATEGORIJAS = [
    "Brokastis",
    "Zupas",
    "Salāti",
    "Pamatēdieni",
    "Deserti",
]

RECEPTES = [
    {
        "nosaukums": "Pankūkas",
        "kategorija": "Brokastis",
        "porcijas": 4,
        "laiks_min": 25,
        "apraksts": (
            "Plānas pankūkas brokastīm vai saldai uzkodai. Miltus iejauc pienā un olās, "
            "pievieno cukuru un sāli, tad cep zeltainas no abām pusēm. Garšo ar ievārījumu, "
            "skābo krējumu vai ogām."
        ),
        "sastavdalas": [
            {"nosaukums": "piens", "daudzums": 500, "mervieniba": "ml"},
            {"nosaukums": "olas", "daudzums": 2, "mervieniba": "gab."},
            {"nosaukums": "kviešu milti", "daudzums": 200, "mervieniba": "g"},
            {"nosaukums": "cukurs", "daudzums": 1, "mervieniba": "ēd.k."},
            {"nosaukums": "sāls", "daudzums": 1, "mervieniba": "šķipsna"},
            {"nosaukums": "eļļa", "daudzums": 2, "mervieniba": "ēd.k."},
        ],
    },
    {
        "nosaukums": "Omlete",
        "kategorija": "Brokastis",
        "porcijas": 2,
        "laiks_min": 10,
        "apraksts": (
            "Ātra olu omlete ar pienu un lociņiem. Olas sakuļ ar pienu, sāli un pipariem, "
            "lej sakarsētā pannā ar sviestu un cep, līdz vidus vēl ir mīksts."
        ),
        "sastavdalas": [
            {"nosaukums": "olas", "daudzums": 4, "mervieniba": "gab."},
            {"nosaukums": "piens", "daudzums": 60, "mervieniba": "ml"},
            {"nosaukums": "sviests", "daudzums": 15, "mervieniba": "g"},
            {"nosaukums": "sāls", "daudzums": 1, "mervieniba": "šķipsna"},
            {"nosaukums": "melnie pipari", "daudzums": 1, "mervieniba": "šķipsna"},
            {"nosaukums": "lociņi", "daudzums": 10, "mervieniba": "g"},
        ],
    },
    {
        "nosaukums": "Kartupeļu pankūkas",
        "kategorija": "Brokastis",
        "porcijas": 4,
        "laiks_min": 40,
        "apraksts": (
            "Kraukšķīgas kartupeļu pankūkas. Sarīvē kartupeļus un sīpolu, sajauc ar olu, "
            "miltiem un sāli, tad cep eļļā līdz zeltainai garoziņai. Pasniedz ar skābo krējumu."
        ),
        "sastavdalas": [
            {"nosaukums": "kartupeļi", "daudzums": 800, "mervieniba": "g"},
            {"nosaukums": "olas", "daudzums": 1, "mervieniba": "gab."},
            {"nosaukums": "sīpoli", "daudzums": 1, "mervieniba": "gab."},
            {"nosaukums": "kviešu milti", "daudzums": 30, "mervieniba": "g"},
            {"nosaukums": "sāls", "daudzums": 1, "mervieniba": "tējk."},
            {"nosaukums": "eļļa", "daudzums": 4, "mervieniba": "ēd.k."},
            {"nosaukums": "skābais krējums", "daudzums": 150, "mervieniba": "g"},
        ],
    },
    {
        "nosaukums": "Vistu zupa",
        "kategorija": "Zupas",
        "porcijas": 6,
        "laiks_min": 60,
        "apraksts": (
            "Dzidra vistas zupa ar dārzeņiem un nūdelēm. Fileju vāra kopā ar burkāniem, "
            "sīpolu un kartupeļiem, beigās pievieno vermiceles un dilles."
        ),
        "sastavdalas": [
            {"nosaukums": "vistas fileja", "daudzums": 400, "mervieniba": "g"},
            {"nosaukums": "burkāni", "daudzums": 2, "mervieniba": "gab."},
            {"nosaukums": "sīpoli", "daudzums": 1, "mervieniba": "gab."},
            {"nosaukums": "kartupeļi", "daudzums": 3, "mervieniba": "gab."},
            {"nosaukums": "vermiceles", "daudzums": 80, "mervieniba": "g"},
            {"nosaukums": "sāls", "daudzums": 1, "mervieniba": "tējk."},
            {"nosaukums": "dilles", "daudzums": 15, "mervieniba": "g"},
            {"nosaukums": "ūdens", "daudzums": 2, "mervieniba": "l"},
        ],
    },
    {
        "nosaukums": "Biešu zupa",
        "kategorija": "Zupas",
        "porcijas": 6,
        "laiks_min": 90,
        "apraksts": (
            "Sātīga biešu zupa, ko daudzi pazīst kā boršču. Gaļu un dārzeņus vāra lēni, "
            "bietēm pievieno tomātu pastu, lai buljons kļūst sarkans. Bļodiņā liek karoti skābā krējuma."
        ),
        "sastavdalas": [
            {"nosaukums": "liellopu gaļa", "daudzums": 400, "mervieniba": "g"},
            {"nosaukums": "bietes", "daudzums": 300, "mervieniba": "g"},
            {"nosaukums": "kāposti", "daudzums": 300, "mervieniba": "g"},
            {"nosaukums": "kartupeļi", "daudzums": 3, "mervieniba": "gab."},
            {"nosaukums": "burkāni", "daudzums": 1, "mervieniba": "gab."},
            {"nosaukums": "sīpoli", "daudzums": 1, "mervieniba": "gab."},
            {"nosaukums": "tomātu pasta", "daudzums": 2, "mervieniba": "ēd.k."},
            {"nosaukums": "skābais krējums", "daudzums": 150, "mervieniba": "g"},
            {"nosaukums": "ūdens", "daudzums": 2.5, "mervieniba": "l"},
            {"nosaukums": "sāls", "daudzums": 1, "mervieniba": "tējk."},
        ],
    },
    {
        "nosaukums": "Tomātu zupa",
        "kategorija": "Zupas",
        "porcijas": 4,
        "laiks_min": 35,
        "apraksts": (
            "Krēmīga tomātu zupa ar baziliku. Sīpolu un ķiploku apcep, pievieno tomātus un buljonu, "
            "vāra 15 minūtes un sablendē. Beigās iejauc krējumu."
        ),
        "sastavdalas": [
            {"nosaukums": "tomāti", "daudzums": 800, "mervieniba": "g"},
            {"nosaukums": "sīpoli", "daudzums": 1, "mervieniba": "gab."},
            {"nosaukums": "ķiploki", "daudzums": 2, "mervieniba": "daiviņas"},
            {"nosaukums": "dārzeņu buljons", "daudzums": 700, "mervieniba": "ml"},
            {"nosaukums": "krējums", "daudzums": 100, "mervieniba": "ml"},
            {"nosaukums": "baziliks", "daudzums": 10, "mervieniba": "g"},
            {"nosaukums": "olīveļļa", "daudzums": 2, "mervieniba": "ēd.k."},
            {"nosaukums": "sāls", "daudzums": 0.5, "mervieniba": "tējk."},
        ],
    },
    {
        "nosaukums": "Skābeņu zupa",
        "kategorija": "Zupas",
        "porcijas": 4,
        "laiks_min": 30,
        "apraksts": (
            "Pavasara skābeņu zupa ar olu un krējumu. Kartupeļus izvāra, pievieno sakapātas skābenes "
            "un vāra vēl dažas minūtes. Šķīvī liek pusīti vārītas olas un karoti krējuma."
        ),
        "sastavdalas": [
            {"nosaukums": "skābenes", "daudzums": 200, "mervieniba": "g"},
            {"nosaukums": "kartupeļi", "daudzums": 3, "mervieniba": "gab."},
            {"nosaukums": "olas", "daudzums": 2, "mervieniba": "gab."},
            {"nosaukums": "krējums", "daudzums": 100, "mervieniba": "ml"},
            {"nosaukums": "ūdens", "daudzums": 1.2, "mervieniba": "l"},
            {"nosaukums": "sāls", "daudzums": 1, "mervieniba": "tējk."},
        ],
    },
    {
        "nosaukums": "Cēzara salāti",
        "kategorija": "Salāti",
        "porcijas": 2,
        "laiks_min": 20,
        "apraksts": (
            "Vistas salāti ar grauzdiņiem un parmezānu. Vistu apcep, maizi apgrauzdē ar ķiploku, "
            "salātus sola ar citronu un olīveļļu. Pirms ēšanas pārkaisa ar sieru."
        ),
        "sastavdalas": [
            {"nosaukums": "romiešu salāti", "daudzums": 200, "mervieniba": "g"},
            {"nosaukums": "vistas fileja", "daudzums": 200, "mervieniba": "g"},
            {"nosaukums": "parmezāns", "daudzums": 40, "mervieniba": "g"},
            {"nosaukums": "baltmaize", "daudzums": 80, "mervieniba": "g"},
            {"nosaukums": "ķiploki", "daudzums": 1, "mervieniba": "daiviņa"},
            {"nosaukums": "olīveļļa", "daudzums": 3, "mervieniba": "ēd.k."},
            {"nosaukums": "citronu sula", "daudzums": 1, "mervieniba": "ēd.k."},
            {"nosaukums": "olas", "daudzums": 1, "mervieniba": "gab."},
        ],
    },
    {
        "nosaukums": "Grieķu salāti",
        "kategorija": "Salāti",
        "porcijas": 4,
        "laiks_min": 15,
        "apraksts": (
            "Svaigi dārzeņu salāti ar fetas sieru un olīvām. Gurķus, tomātus un sīpolu sagriež, "
            "pievieno sieru un olīvas, aplej ar olīveļļu un oregano."
        ),
        "sastavdalas": [
            {"nosaukums": "gurķi", "daudzums": 2, "mervieniba": "gab."},
            {"nosaukums": "tomāti", "daudzums": 3, "mervieniba": "gab."},
            {"nosaukums": "sarkanie sīpoli", "daudzums": 1, "mervieniba": "gab."},
            {"nosaukums": "fetas siers", "daudzums": 150, "mervieniba": "g"},
            {"nosaukums": "olīvas", "daudzums": 80, "mervieniba": "g"},
            {"nosaukums": "olīveļļa", "daudzums": 3, "mervieniba": "ēd.k."},
            {"nosaukums": "oregano", "daudzums": 1, "mervieniba": "tējk."},
        ],
    },
    {
        "nosaukums": "Makaroni ar sieru",
        "kategorija": "Pamatēdieni",
        "porcijas": 4,
        "laiks_min": 25,
        "apraksts": (
            "Krēmīgi makaroni siera mērcē. Makaronus novāra, no sviesta, miltiem un piena "
            "pagatavo mērci un izkausē tajā sieru. Sajauc un uzreiz pasniedz."
        ),
        "sastavdalas": [
            {"nosaukums": "makaroni", "daudzums": 400, "mervieniba": "g"},
            {"nosaukums": "siers", "daudzums": 150, "mervieniba": "g"},
            {"nosaukums": "piens", "daudzums": 300, "mervieniba": "ml"},
            {"nosaukums": "sviests", "daudzums": 30, "mervieniba": "g"},
            {"nosaukums": "kviešu milti", "daudzums": 20, "mervieniba": "g"},
            {"nosaukums": "sāls", "daudzums": 0.5, "mervieniba": "tējk."},
        ],
    },
    {
        "nosaukums": "Plovs",
        "kategorija": "Pamatēdieni",
        "porcijas": 6,
        "laiks_min": 70,
        "apraksts": (
            "Rīsu plovs ar gaļu un burkāniem. Gaļu un dārzeņus apcep ar ķimenēm, pievieno rīsus "
            "un ūdeni, tad vāra zem vāka, līdz rīsi uzsūc buljonu."
        ),
        "sastavdalas": [
            {"nosaukums": "rīsi", "daudzums": 400, "mervieniba": "g"},
            {"nosaukums": "cūkgaļa", "daudzums": 500, "mervieniba": "g"},
            {"nosaukums": "burkāni", "daudzums": 2, "mervieniba": "gab."},
            {"nosaukums": "sīpoli", "daudzums": 2, "mervieniba": "gab."},
            {"nosaukums": "ķiploki", "daudzums": 3, "mervieniba": "daiviņas"},
            {"nosaukums": "eļļa", "daudzums": 4, "mervieniba": "ēd.k."},
            {"nosaukums": "ķimenes", "daudzums": 1, "mervieniba": "tējk."},
            {"nosaukums": "ūdens", "daudzums": 700, "mervieniba": "ml"},
            {"nosaukums": "sāls", "daudzums": 1, "mervieniba": "tējk."},
        ],
    },
    {
        "nosaukums": "Kotletes krējuma mērcē",
        "kategorija": "Pamatēdieni",
        "porcijas": 4,
        "laiks_min": 50,
        "apraksts": (
            "Mīkstas gaļas kotletes skābā krējuma mērcē. Maltajai gaļai pievieno izmērcētu maizi, "
            "olu un sīpolu, veido kotletes un apcep. Tad pārlej ar krējumu un sautē, līdz mērce sabiezē."
        ),
        "sastavdalas": [
            {"nosaukums": "malta gaļa", "daudzums": 500, "mervieniba": "g"},
            {"nosaukums": "olas", "daudzums": 1, "mervieniba": "gab."},
            {"nosaukums": "sīpoli", "daudzums": 1, "mervieniba": "gab."},
            {"nosaukums": "baltmaize", "daudzums": 50, "mervieniba": "g"},
            {"nosaukums": "piens", "daudzums": 80, "mervieniba": "ml"},
            {"nosaukums": "skābais krējums", "daudzums": 200, "mervieniba": "g"},
            {"nosaukums": "kviešu milti", "daudzums": 20, "mervieniba": "g"},
            {"nosaukums": "sāls", "daudzums": 1, "mervieniba": "tējk."},
        ],
    },
    {
        "nosaukums": "Cepta vista ar kartupeļiem",
        "kategorija": "Pamatēdieni",
        "porcijas": 4,
        "laiks_min": 75,
        "apraksts": (
            "Cepeškrāsnī cepta vista ar ķiplokiem un kartupeļiem. Stilbiņus un kartupeļu daivas "
            "sajauc ar eļļu, papriku un sāli un cep apmēram stundu. Rozmarīns dod aromātu."
        ),
        "sastavdalas": [
            {"nosaukums": "vistas stilbiņi", "daudzums": 800, "mervieniba": "g"},
            {"nosaukums": "kartupeļi", "daudzums": 800, "mervieniba": "g"},
            {"nosaukums": "ķiploki", "daudzums": 3, "mervieniba": "daiviņas"},
            {"nosaukums": "eļļa", "daudzums": 3, "mervieniba": "ēd.k."},
            {"nosaukums": "paprika", "daudzums": 1, "mervieniba": "tējk."},
            {"nosaukums": "sāls", "daudzums": 1, "mervieniba": "tējk."},
            {"nosaukums": "rozmarīns", "daudzums": 2, "mervieniba": "zariņi"},
        ],
    },
    {
        "nosaukums": "Pelēkie zirņi ar speķi",
        "kategorija": "Pamatēdieni",
        "porcijas": 4,
        "laiks_min": 90,
        "apraksts": (
            "Tradicionāli pelēkie zirņi. Zirņus izmērcē un izvāra mīkstus, speķi apcep ar sīpoliem "
            "līdz zeltainam un sajauc ar zirņiem. Pasniedz karstu."
        ),
        "sastavdalas": [
            {"nosaukums": "pelēkie zirņi", "daudzums": 300, "mervieniba": "g"},
            {"nosaukums": "speķis", "daudzums": 150, "mervieniba": "g"},
            {"nosaukums": "sīpoli", "daudzums": 2, "mervieniba": "gab."},
            {"nosaukums": "sāls", "daudzums": 1, "mervieniba": "tējk."},
            {"nosaukums": "ūdens", "daudzums": 1.2, "mervieniba": "l"},
        ],
    },
    {
        "nosaukums": "Biezpiena sacepums",
        "kategorija": "Deserti",
        "porcijas": 6,
        "laiks_min": 45,
        "apraksts": (
            "Mīksts biezpiena sacepums ar rozīnēm. Biezpienu sastrādā ar olām, cukuru, mannu un krējumu, "
            "iemaisa rozīnes un cep, līdz virsa ir zeltaina."
        ),
        "sastavdalas": [
            {"nosaukums": "biezpiens", "daudzums": 500, "mervieniba": "g"},
            {"nosaukums": "olas", "daudzums": 3, "mervieniba": "gab."},
            {"nosaukums": "cukurs", "daudzums": 100, "mervieniba": "g"},
            {"nosaukums": "manna", "daudzums": 3, "mervieniba": "ēd.k."},
            {"nosaukums": "krējums", "daudzums": 100, "mervieniba": "g"},
            {"nosaukums": "vaniļas cukurs", "daudzums": 1, "mervieniba": "paciņa"},
            {"nosaukums": "rozīnes", "daudzums": 50, "mervieniba": "g"},
        ],
    },
    {
        "nosaukums": "Šokolādes kūka",
        "kategorija": "Deserti",
        "porcijas": 8,
        "laiks_min": 55,
        "apraksts": (
            "Sulīga kakao kūka ar šokolādes glazūru. Mīklu sajauc, cep apmēram 35 minūtes "
            "un atdzisušu kūku pārlej ar izkausētu šokolādi."
        ),
        "sastavdalas": [
            {"nosaukums": "kviešu milti", "daudzums": 200, "mervieniba": "g"},
            {"nosaukums": "cukurs", "daudzums": 180, "mervieniba": "g"},
            {"nosaukums": "kakao", "daudzums": 40, "mervieniba": "g"},
            {"nosaukums": "olas", "daudzums": 3, "mervieniba": "gab."},
            {"nosaukums": "piens", "daudzums": 200, "mervieniba": "ml"},
            {"nosaukums": "eļļa", "daudzums": 80, "mervieniba": "ml"},
            {"nosaukums": "cepamais pulveris", "daudzums": 2, "mervieniba": "tējk."},
            {"nosaukums": "šokolāde", "daudzums": 100, "mervieniba": "g"},
        ],
    },
    {
        "nosaukums": "Ābolu pīrāgs",
        "kategorija": "Deserti",
        "porcijas": 8,
        "laiks_min": 60,
        "apraksts": (
            "Mīksts ābolu pīrāgs ar kanēli. Mīklu samīca no miltiem, sviesta, cukura un olas, "
            "virsū liek ābolu šķēles ar kanēli un cep, līdz āboli ir mīksti."
        ),
        "sastavdalas": [
            {"nosaukums": "kviešu milti", "daudzums": 300, "mervieniba": "g"},
            {"nosaukums": "sviests", "daudzums": 150, "mervieniba": "g"},
            {"nosaukums": "cukurs", "daudzums": 120, "mervieniba": "g"},
            {"nosaukums": "olas", "daudzums": 1, "mervieniba": "gab."},
            {"nosaukums": "āboli", "daudzums": 5, "mervieniba": "gab."},
            {"nosaukums": "kanēlis", "daudzums": 1, "mervieniba": "tējk."},
            {"nosaukums": "cepamais pulveris", "daudzums": 1, "mervieniba": "tējk."},
        ],
    },
]
