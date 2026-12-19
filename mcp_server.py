"""MCP serveris recepšu grāmatas datubāzes lasīšanai."""

from __future__ import annotations

import os
from dotenv import load_dotenv
from mcp.server.fastmcp import FastMCP
from mcp.server.transport_security import TransportSecuritySettings

from db import get_connection

load_dotenv()

mcp = FastMCP(
    "recepsu-gramata",
    host="0.0.0.0",
    port=int(os.environ.get("PORT", "8000")),
    transport_security=TransportSecuritySettings(
        enable_dns_rebinding_protection=False,
    ),
)


@mcp.tool()
def meklet_receptes(vaicajums: str = "", kategorija: str = "") -> list[dict] | dict:
    """Meklē receptes pēc nosaukuma, apraksta, sastāvdaļas vai kategorijas.
    Lieto šo rīku, kad lietotājs jautā par pieejamajām receptēm, kategorijām vai vēlas atrast recepti pēc sastāvdaļas."""
    meklet = vaicajums.strip()
    kat = kategorija.strip()

    with get_connection() as conn:
        with conn.cursor() as cur:
            nosacijumi = []
            parametri = []

            if kat:
                nosacijumi.append("r.kategorija = %s")
                parametri.append(kat)

            if meklet:
                nosacijumi.append(
                    """
                    (
                        r.nosaukums ILIKE %s
                        OR r.apraksts ILIKE %s
                        OR EXISTS (
                            SELECT 1 FROM sastavdalas s
                            WHERE s.recepte_id = r.id AND s.nosaukums ILIKE %s
                        )
                    )
                    """
                )
                like_val = f"%{meklet}%"
                parametri.extend([like_val, like_val, like_val])

            where_sql = f"WHERE {' AND '.join(nosacijumi)}" if nosacijumi else ""
            cur.execute(
                f"""
                SELECT r.id, r.nosaukums, r.kategorija, r.porcijas, r.laiks_min
                FROM receptes r
                {where_sql}
                ORDER BY r.nosaukums ASC;
                """,
                parametri,
            )
            rezultati = [dict(r) for r in cur.fetchall()]
            if not rezultati:
                return {"pazinojums": "Netika atrasta neviena recepte ar norādītajiem kritērijiem."}
            return rezultati


@mcp.tool()
def iegut_recepti(recepte_id: int) -> dict:
    """Atgriež pilnu receptes informāciju un tās sastāvdaļas pēc ID.
    Lieto šo rīku, kad zini receptes ID un nepieciešams redzēt aprakstu, gatavošanas soļus vai sastāvdaļas."""
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT * FROM receptes WHERE id = %s;", (recepte_id,))
            recepte = cur.fetchone()
            if not recepte:
                return {"pazinojums": f"Recepte ar ID {recepte_id} netika atrasta."}

            cur.execute(
                "SELECT nosaukums, daudzums, mervieniba FROM sastavdalas WHERE recepte_id = %s ORDER BY id ASC;",
                (recepte_id,),
            )
            sastavdalas = [
                {
                    "nosaukums": s["nosaukums"],
                    "daudzums": float(s["daudzums"]),
                    "mervieniba": s["mervieniba"],
                }
                for s in cur.fetchall()
            ]
            rez = dict(recepte)
            rez["sastavdalas"] = sastavdalas
            return rez


@mcp.tool()
def parrekinat_porcijas(recepte_id: int, merka_porcijas: int) -> dict:
    """Pārrēķina receptes sastāvdaļu daudzumus norādītajam porciju skaitam.
    Lieto šo rīku, kad lietotājs prasa cik sastāvdaļu vajag citam porciju skaitam."""
    if merka_porcijas <= 0:
        raise ValueError("Porciju skaitam jābūt lielākam par 0.")

    recepte = iegut_recepti(recepte_id)
    if "pazinojums" in recepte:
        return recepte

    koeficients = merka_porcijas / recepte["porcijas"]
    return {
        "id": recepte["id"],
        "nosaukums": recepte["nosaukums"],
        "sakotnejas_porcijas": recepte["porcijas"],
        "merka_porcijas": merka_porcijas,
        "sastavdalas": [
            {
                "nosaukums": s["nosaukums"],
                "daudzums": round(s["daudzums"] * koeficients, 3),
                "mervieniba": s["mervieniba"],
            }
            for s in recepte["sastavdalas"]
        ],
    }


if __name__ == "__main__":
    mcp.run(transport="streamable-http")
