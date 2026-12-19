"""Servera puses pārbaudes receptes formai."""

from __future__ import annotations

import math

VERTIBA_NAV_DERIGA = "nav_deriga"
VERTIBA_PARAK_LIELA = "parak_liela"

ZINOJUMS_PORCIJAS = "Porciju skaitam jābūt veselam skaitlim, kas lielāks par 0."
ZINOJUMS_LAIKS = "Gatavošanas laikam minūtēs jābūt veselam skaitlim, kas lielāks par 0."


def _teksts(vertiba) -> str:
    if vertiba is None:
        return ""
    return str(vertiba).strip()


def _unikali(kludas: list[str]) -> list[str]:
    redzetas: set[str] = set()
    rezultats: list[str] = []
    for kluda in kludas:
        if kluda not in redzetas:
            redzetas.add(kluda)
            rezultats.append(kluda)
    return rezultats


def validet_pozitivu_veselu(teksts, maksimums: int = 10000) -> tuple[int | None, str | None]:
    """Atgriež (skaitlis, kludas_kods). Kods ir None, ja vērtība der."""
    teksts = _teksts(teksts)
    if teksts.startswith("+"):
        teksts = teksts[1:]
    if not teksts or len(teksts) > 9 or not teksts.isdigit():
        return None, VERTIBA_NAV_DERIGA
    skaitlis = int(teksts)
    if skaitlis <= 0:
        return None, VERTIBA_NAV_DERIGA
    if skaitlis > maksimums:
        return None, VERTIBA_PARAK_LIELA
    return skaitlis, None


def _vards(nosaukums: str) -> str:
    if nosaukums:
        return f" «{nosaukums}»"
    return ""


def validet_recepti(
    nosaukums,
    kategorija,
    porcijas,
    laiks_min,
    apraksts,
    sast_nosaukumi: list,
    sast_daudzumi: list,
    sast_mervienibas: list,
) -> dict:
    kludas: list[str] = []
    lauki: set[str] = set()

    nosaukums = _teksts(nosaukums)
    kategorija = _teksts(kategorija)
    apraksts = _teksts(apraksts)

    if not nosaukums:
        kludas.append("Receptes nosaukums nedrīkst būt tukšs.")
        lauki.add("nosaukums")
    elif len(nosaukums) > 150:
        kludas.append("Receptes nosaukums ir pārāk garš. Atļautas ir 150 rakstzīmes.")
        lauki.add("nosaukums")

    if not kategorija:
        kludas.append("Norādiet kategoriju.")
        lauki.add("kategorija")
    elif len(kategorija) > 80:
        kludas.append("Kategorijas nosaukums ir pārāk garš. Atļautas ir 80 rakstzīmes.")
        lauki.add("kategorija")

    porciju_skaits, porciju_kods = validet_pozitivu_veselu(porcijas)
    if porciju_kods == VERTIBA_NAV_DERIGA:
        kludas.append(ZINOJUMS_PORCIJAS)
        lauki.add("porcijas")
    elif porciju_kods == VERTIBA_PARAK_LIELA:
        kludas.append("Porciju skaits ir pārāk liels.")
        lauki.add("porcijas")

    laiks, laika_kods = validet_pozitivu_veselu(laiks_min)
    if laika_kods == VERTIBA_NAV_DERIGA:
        kludas.append(ZINOJUMS_LAIKS)
        lauki.add("laiks_min")
    elif laika_kods == VERTIBA_PARAK_LIELA:
        kludas.append("Gatavošanas laiks ir pārāk liels.")
        lauki.add("laiks_min")

    if not apraksts:
        kludas.append("Ievadiet receptes aprakstu.")
        lauki.add("apraksts")
    elif len(apraksts) > 5000:
        kludas.append("Apraksts ir pārāk garš. Atļautas ir 5000 rakstzīmes.")
        lauki.add("apraksts")

    nosaukumu_saraksts = list(sast_nosaukumi or [])
    daudzumu_saraksts = list(sast_daudzumi or [])
    mervienibu_saraksts = list(sast_mervienibas or [])
    garums = max(len(nosaukumu_saraksts), len(daudzumu_saraksts), len(mervienibu_saraksts), 0)
    if garums > 40:
        kludas.append("Pārāk daudz sastāvdaļu. Atļautas ir 40.")
        lauki.add("sastavdalas")

    rindas: list[dict] = []
    saglabajamas: list[dict] = []
    ir_sast_kluda = False

    for indekss in range(garums):
        sast_nosaukums = _teksts(nosaukumu_saraksts[indekss] if indekss < len(nosaukumu_saraksts) else "")
        daudzuma_teksts = _teksts(daudzumu_saraksts[indekss] if indekss < len(daudzumu_saraksts) else "")
        mervieniba = _teksts(mervienibu_saraksts[indekss] if indekss < len(mervienibu_saraksts) else "")
        rindas.append(
            {
                "nosaukums": sast_nosaukums,
                "daudzums_teksts": daudzuma_teksts,
                "mervieniba": mervieniba,
            }
        )
        if not sast_nosaukums and not daudzuma_teksts and not mervieniba:
            continue

        rindas_kluda = False
        if not sast_nosaukums:
            kludas.append("Katrai sastāvdaļai jānorāda nosaukums.")
            rindas_kluda = True
        elif len(sast_nosaukums) > 120:
            kludas.append(f"Sastāvdaļas nosaukums «{sast_nosaukums[:40]}» ir pārāk garš.")
            rindas_kluda = True

        daudzums = None
        vards = _vards(sast_nosaukums)
        if not daudzuma_teksts:
            kludas.append(f"Norādiet daudzumu sastāvdaļai{vards}.")
            rindas_kluda = True
        else:
            try:
                daudzums = float(daudzuma_teksts.replace(",", "."))
            except ValueError:
                kludas.append(f"Sastāvdaļas{vards} daudzumam jābūt skaitlim.")
                rindas_kluda = True
            else:
                if not math.isfinite(daudzums):
                    kludas.append(f"Sastāvdaļas{vards} daudzumam jābūt parastam skaitlim.")
                    rindas_kluda = True
                    daudzums = None
                elif daudzums < 0:
                    kludas.append(f"Sastāvdaļas{vards} daudzums nedrīkst būt negatīvs.")
                    rindas_kluda = True
                    daudzums = None
                elif daudzums > 100000:
                    kludas.append(f"Sastāvdaļas{vards} daudzums ir pārāk liels.")
                    rindas_kluda = True
                    daudzums = None
                else:
                    daudzums = round(daudzums, 3)

        if not mervieniba:
            kludas.append(f"Norādiet mērvienību sastāvdaļai{vards}.")
            rindas_kluda = True
        elif len(mervieniba) > 40:
            kludas.append(f"Mērvienība sastāvdaļai{vards} ir pārāk gara.")
            rindas_kluda = True

        if rindas_kluda:
            ir_sast_kluda = True
        elif daudzums is not None:
            saglabajamas.append(
                {
                    "nosaukums": sast_nosaukums,
                    "daudzums": daudzums,
                    "mervieniba": mervieniba,
                }
            )

    if not saglabajamas and not ir_sast_kluda:
        kludas.append("Pievienojiet vismaz vienu sastāvdaļu.")
        lauki.add("sastavdalas")
    elif ir_sast_kluda or garums > 40:
        lauki.add("sastavdalas")

    kludas = _unikali(kludas)
    recepte = None
    if not kludas:
        recepte = {
            "nosaukums": nosaukums,
            "kategorija": kategorija,
            "porcijas": porciju_skaits,
            "laiks_min": laiks,
            "apraksts": apraksts,
        }

    return {
        "kludas": kludas,
        "lauki": lauki,
        "recepte": recepte,
        "sastavdalas": saglabajamas if not kludas else [],
        "rindas": rindas,
    }
