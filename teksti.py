"""Īsi palīgi latviešu tekstam: skaitļi, daudzumi un kārtošana."""

from __future__ import annotations


def ir_vienskaitlis(skaits: int) -> bool:
    skaits = abs(int(skaits))
    return skaits % 10 == 1 and skaits % 100 != 11


def skaits_ar_vardiem(skaits: int, vienskaitlis: str, daudzskaitlis: str) -> str:
    vards = vienskaitlis if ir_vienskaitlis(skaits) else daudzskaitlis
    return f"{skaits} {vards}"


def formatet_daudzumu(vertiba) -> str:
    skaitlis = round(float(vertiba), 3)
    if abs(skaitlis - round(skaitlis)) < 1e-9:
        return str(int(round(skaitlis)))
    teksts = f"{skaitlis:.3f}".rstrip("0").rstrip(".")
    return teksts.replace(".", ",")


def kartot_atslega(teksts: str) -> str:
    """Sakārto burtus aptuveni latviešu alfabēta secībā."""
    aizvietojumi = str.maketrans(
        {
            "ā": "a~",
            "č": "c~",
            "ē": "e~",
            "ģ": "g~",
            "ī": "i~",
            "ķ": "k~",
            "ļ": "l~",
            "ņ": "n~",
            "š": "s~",
            "ū": "u~",
            "ž": "z~",
            "Ā": "a~",
            "Č": "c~",
            "Ē": "e~",
            "Ģ": "g~",
            "Ī": "i~",
            "Ķ": "k~",
            "Ļ": "l~",
            "Ņ": "n~",
            "Š": "s~",
            "Ū": "u~",
            "Ž": "z~",
        }
    )
    return teksts.translate(aizvietojumi).casefold()


def iss_apraksts(teksts: str, garums: int = 140) -> str:
    viens = " ".join((teksts or "").split())
    if len(viens) <= garums:
        return viens
    saisinats = viens[:garums].rsplit(" ", 1)[0]
    return (saisinats or viens[:garums]).rstrip() + "…"


def atrastas_teksts(skaits: int) -> str:
    if skaits == 0:
        return "Nav atrasta neviena recepte"
    if ir_vienskaitlis(skaits):
        return f"Atrasta {skaits} recepte"
    return f"Atrastas {skaits} receptes"


def kategorijas_klase(nosaukums: str) -> str:
    atbilst = {
        "brokastis": "kat-brokastis",
        "zupas": "kat-zupas",
        "salāti": "kat-salati",
        "pamatēdieni": "kat-pamat",
        "deserti": "kat-deserti",
    }
    return atbilst.get((nosaukums or "").casefold(), "kat-cita")


def parrekinat_sastavdalas(sastavdalas: list[dict], no_porcijam: int, uz_porcijam: int) -> list[dict]:
    koeficients = uz_porcijam / no_porcijam
    rezultats = []
    for sastavdala in sastavdalas:
        kopija = dict(sastavdala)
        kopija["daudzums"] = float(sastavdala["daudzums"]) * koeficients
        rezultats.append(kopija)
    return rezultats
