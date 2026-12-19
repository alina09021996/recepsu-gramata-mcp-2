"""Flask tīmekļa lietotne 'Recepšu grāmata'."""

from __future__ import annotations

import os
from dotenv import load_dotenv
from flask import Flask, flash, redirect, render_template, request, url_for

from dati import PAMATA_KATEGORIJAS
from db import get_connection, init_db
from validacija import validet_pozitivu_veselu, validet_recepti

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("FLASK_SECRET_KEY", "dev-secret-key-mainit-render")


def _formatet_daudzumu(vertiba: float) -> str:
    if vertiba is None:
        return ""
    if float(vertiba).is_integer():
        return str(int(vertiba))
    return f"{vertiba:.2f}".rstrip("0").rstrip(".").replace(".", ",")


app.jinja_env.filters["daudzums"] = _formatet_daudzumu


def _kategorijas_no_db(cur) -> list[str]:
    cur.execute("SELECT DISTINCT kategorija FROM receptes ORDER BY kategorija;")
    db_kat = [r["kategorija"] for r in cur.fetchall()]
    kopa = list(dict.fromkeys(PAMATA_KATEGORIJAS + db_kat))
    return kopa


def _tuksa_forma() -> dict:
    return {
        "nosaukums": "",
        "kategorija": PAMATA_KATEGORIJAS[0],
        "porcijas": "4",
        "laiks_min": "30",
        "apraksts": "",
        "rindas": [{"nosaukums": "", "daudzums_teksts": "", "mervieniba": ""} for _ in range(5)],
    }


@app.route("/")
def saraksts():
    meklet = request.args.get("q", "").strip()
    kategorija = request.args.get("kategorija", "").strip()

    with get_connection() as conn:
        with conn.cursor() as cur:
            kategorijas = _kategorijas_no_db(cur)

            nosacijumi = []
            parametri = []

            if kategorija:
                nosacijumi.append("r.kategorija = %s")
                parametri.append(kategorija)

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
                SELECT r.id, r.nosaukums, r.kategorija, r.porcijas, r.laiks_min,
                       COUNT(s.id) AS sastavdalu_skaits
                FROM receptes r
                LEFT JOIN sastavdalas s ON s.recepte_id = r.id
                {where_sql}
                GROUP BY r.id
                ORDER BY r.nosaukums ASC;
                """,
                parametri,
            )
            receptes = cur.fetchall()

    return render_template(
        "saraksts.html",
        receptes=receptes,
        kategorijas=kategorijas,
        meklet=meklet,
        izveleta_kategorija=kategorija,
    )


@app.route("/recepte/<int:recepte_id>")
def receptes_skats(recepte_id: int):
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT * FROM receptes WHERE id = %s;", (recepte_id,))
            recepte = cur.fetchone()
            if not recepte:
                return render_template("404.html"), 404

            cur.execute(
                "SELECT nosaukums, daudzums, mervieniba FROM sastavdalas WHERE recepte_id = %s ORDER BY id ASC;",
                (recepte_id,),
            )
            sastavdalas = cur.fetchall()

    porciju_teksts = request.args.get("porcijas", "").strip()
    merka_porcijas = recepte["porcijas"]
    porciju_kluda = None

    if porciju_teksts:
        sk, kods = validet_pozitivu_veselu(porciju_teksts, maksimums=1000)
        if kods is not None or sk is None:
            porciju_kluda = "Porciju skaitam jābūt veselam skaitlim, kas lielāks par 0."
        else:
            merka_porcijas = sk

    koeficients = merka_porcijas / recepte["porcijas"]
    parrekinatas = [
        {
            "nosaukums": s["nosaukums"],
            "daudzums": round(float(s["daudzums"]) * koeficients, 3),
            "mervieniba": s["mervieniba"],
        }
        for s in sastavdalas
    ]

    return render_template(
        "recepte.html",
        recepte=recepte,
        sastavdalas=parrekinatas,
        merka_porcijas=merka_porcijas,
        porciju_kluda=porciju_kluda,
    )


@app.route("/pievienot", methods=["GET", "POST"])
def pievienot():
    with get_connection() as conn:
        with conn.cursor() as cur:
            kategorijas = _kategorijas_no_db(cur)

    if request.method == "GET":
        return render_template(
            "forma.html",
            rezims="jauna",
            forma=_tuksa_forma(),
            kategorijas=kategorijas,
            kludas=[],
            lauki=set(),
        )

    rez = validet_recepti(
        request.form.get("nosaukums"),
        request.form.get("kategorija"),
        request.form.get("porcijas"),
        request.form.get("laiks_min"),
        request.form.get("apraksts"),
        request.form.getlist("sast_nosaukums"),
        request.form.getlist("sast_daudzums"),
        request.form.getlist("sast_mervieniba"),
    )

    if rez["kludas"]:
        rindas = rez["rindas"] or [{"nosaukums": "", "daudzums_teksts": "", "mervieniba": ""}]
        forma = {
            "nosaukums": request.form.get("nosaukums", ""),
            "kategorija": request.form.get("kategorija", ""),
            "porcijas": request.form.get("porcijas", ""),
            "laiks_min": request.form.get("laiks_min", ""),
            "apraksts": request.form.get("apraksts", ""),
            "rindas": rindas,
        }
        return (
            render_template(
                "forma.html",
                rezims="jauna",
                forma=forma,
                kategorijas=kategorijas,
                kludas=rez["kludas"],
                lauki=rez["lauki"],
            ),
            400,
        )

    rec = rez["recepte"]
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                """
                INSERT INTO receptes (nosaukums, kategorija, porcijas, laiks_min, apraksts)
                VALUES (%s, %s, %s, %s, %s)
                RETURNING id;
                """,
                (rec["nosaukums"], rec["kategorija"], rec["porcijas"], rec["laiks_min"], rec["apraksts"]),
            )
            jauns_id = cur.fetchone()["id"]
            for s in rez["sastavdalas"]:
                cur.execute(
                    """
                    INSERT INTO sastavdalas (recepte_id, nosaukums, daudzums, mervieniba)
                    VALUES (%s, %s, %s, %s);
                    """,
                    (jauns_id, s["nosaukums"], s["daudzums"], s["mervieniba"]),
                )
        conn.commit()

    flash("Recepte veiksmīgi pievienota!")
    return redirect(url_for("receptes_skats", recepte_id=jauns_id))


@app.route("/recepte/<int:recepte_id>/rediget", methods=["GET", "POST"])
def rediget(recepte_id: int):
    with get_connection() as conn:
        with conn.cursor() as cur:
            kategorijas = _kategorijas_no_db(cur)
            cur.execute("SELECT * FROM receptes WHERE id = %s;", (recepte_id,))
            recepte = cur.fetchone()
            if not recepte:
                return render_template("404.html"), 404

            cur.execute(
                "SELECT nosaukums, daudzums, mervieniba FROM sastavdalas WHERE recepte_id = %s ORDER BY id ASC;",
                (recepte_id,),
            )
            esosas_sast = cur.fetchall()

    if request.method == "GET":
        rindas = [
            {
                "nosaukums": s["nosaukums"],
                "daudzums_teksts": _formatet_daudzumu(s["daudzums"]).replace(",", "."),
                "mervieniba": s["mervieniba"],
            }
            for s in esosas_sast
        ]
        rindas.append({"nosaukums": "", "daudzums_teksts": "", "mervieniba": ""})
        forma = {
            "nosaukums": recepte["nosaukums"],
            "kategorija": recepte["kategorija"],
            "porcijas": str(recepte["porcijas"]),
            "laiks_min": str(recepte["laiks_min"]),
            "apraksts": recepte["apraksts"],
            "rindas": rindas,
        }
        return render_template(
            "forma.html",
            rezims="rediget",
            recepte_id=recepte_id,
            forma=forma,
            kategorijas=kategorijas,
            kludas=[],
            lauki=set(),
        )

    rez = validet_recepti(
        request.form.get("nosaukums"),
        request.form.get("kategorija"),
        request.form.get("porcijas"),
        request.form.get("laiks_min"),
        request.form.get("apraksts"),
        request.form.getlist("sast_nosaukums"),
        request.form.getlist("sast_daudzums"),
        request.form.getlist("sast_mervieniba"),
    )

    if rez["kludas"]:
        rindas = rez["rindas"] or [{"nosaukums": "", "daudzums_teksts": "", "mervieniba": ""}]
        forma = {
            "nosaukums": request.form.get("nosaukums", ""),
            "kategorija": request.form.get("kategorija", ""),
            "porcijas": request.form.get("porcijas", ""),
            "laiks_min": request.form.get("laiks_min", ""),
            "apraksts": request.form.get("apraksts", ""),
            "rindas": rindas,
        }
        return (
            render_template(
                "forma.html",
                rezims="rediget",
                recepte_id=recepte_id,
                forma=forma,
                kategorijas=kategorijas,
                kludas=rez["kludas"],
                lauki=rez["lauki"],
            ),
            400,
        )

    rec = rez["recepte"]
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                """
                UPDATE receptes
                SET nosaukums = %s, kategorija = %s, porcijas = %s, laiks_min = %s, apraksts = %s
                WHERE id = %s;
                """,
                (rec["nosaukums"], rec["kategorija"], rec["porcijas"], rec["laiks_min"], rec["apraksts"], recepte_id),
            )
            cur.execute("DELETE FROM sastavdalas WHERE recepte_id = %s;", (recepte_id,))
            for s in rez["sastavdalas"]:
                cur.execute(
                    """
                    INSERT INTO sastavdalas (recepte_id, nosaukums, daudzums, mervieniba)
                    VALUES (%s, %s, %s, %s);
                    """,
                    (recepte_id, s["nosaukums"], s["daudzums"], s["mervieniba"]),
                )
        conn.commit()

    flash("Izmaiņas veiksmīgi saglabātas!")
    return redirect(url_for("receptes_skats", recepte_id=recepte_id))


if __name__ == "__main__":
    init_db()
    app.run(debug=True, port=int(os.getenv("PORT", "5000")))