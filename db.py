"""PostgreSQL datubāzes pieslēgums, tabulu izveide un sākotnējo datu ielāde."""

from __future__ import annotations

import os
from dotenv import load_dotenv
import psycopg
from psycopg.rows import dict_row

from dati import RECEPTES

load_dotenv()


def get_database_url() -> str:
    url = os.getenv("DATABASE_URL", "").strip()
    if not url:
        raise RuntimeError("Nav iestatīts vides mainīgais DATABASE_URL.")
    if url.startswith("postgres://"):
        url = url.replace("postgres://", "postgresql://", 1)
    return url


def get_connection() -> psycopg.Connection:
    return psycopg.connect(get_database_url(), row_factory=dict_row)


def init_db() -> None:
    """Izveido tabulas un ielādē sākotnējās receptes, ja datubāze ir tukša."""
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                """
                CREATE TABLE IF NOT EXISTS receptes (
                    id SERIAL PRIMARY KEY,
                    nosaukums TEXT NOT NULL,
                    kategorija TEXT NOT NULL,
                    porcijas INTEGER NOT NULL CHECK (porcijas > 0),
                    laiks_min INTEGER NOT NULL CHECK (laiks_min > 0),
                    apraksts TEXT NOT NULL DEFAULT ''
                );
                """
            )
            cur.execute(
                """
                CREATE TABLE IF NOT EXISTS sastavdalas (
                    id SERIAL PRIMARY KEY,
                    recepte_id INTEGER NOT NULL REFERENCES receptes(id) ON DELETE CASCADE,
                    nosaukums TEXT NOT NULL,
                    daudzums DOUBLE PRECISION NOT NULL CHECK (daudzums >= 0),
                    mervieniba TEXT NOT NULL DEFAULT ''
                );
                """
            )

            cur.execute("SELECT COUNT(*) AS skaits FROM receptes;")
            row = cur.fetchone()
            if row and row["skaits"] == 0:
                for rec in RECEPTES:
                    cur.execute(
                        """
                        INSERT INTO receptes (nosaukums, kategorija, porcijas, laiks_min, apraksts)
                        VALUES (%s, %s, %s, %s, %s)
                        RETURNING id;
                        """,
                        (
                            rec["nosaukums"],
                            rec["kategorija"],
                            rec["porcijas"],
                            rec["laiks_min"],
                            rec["apraksts"],
                        ),
                    )
                    recepte_id = cur.fetchone()["id"]
                    for sast in rec["sastavdalas"]:
                        cur.execute(
                            """
                            INSERT INTO sastavdalas (recepte_id, nosaukums, daudzums, mervieniba)
                            VALUES (%s, %s, %s, %s);
                            """,
                            (
                                recepte_id,
                                sast["nosaukums"],
                                sast["daudzums"],
                                sast["mervieniba"],
                            ),
                        )
        conn.commit()


if __name__ == "__main__":
    init_db()
    print("Datubāze ir sagatavota un pārbaudīta.")