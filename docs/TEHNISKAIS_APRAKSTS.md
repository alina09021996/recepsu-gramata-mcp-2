# Tehniskais apraksts — Recepšu grāmata (MCP)

## 1. Projekta mērķis
Tīmekļa lietotne **Recepšu grāmata** ļauj saglabāt, skatīt, meklēt un pārvaldīt receptes un to sastāvdaļas datubāzē, kā arī nodrošina lasīšanas piekļuvi receptēm caur MCP (Model Context Protocol) serveri.

## 2. Arhitektūra un komponentes
- **Tīmekļa lietotne (`app.py`, `templates/`)** — Flask balstīta saskarne recepšu pārvaldībai.
- **Datu slānis (`db.py`, `dati.py`, `validacija.py`, `teksti.py`)** — savienojums ar PostgreSQL datubāzi, datu apstrāde un validācija.
- **MCP serveris (`mcp_server.py`)** — `FastMCP("recepsu-gramata")` serveris Streamable HTTP režīmā, izvietots platformā Render (`recepsu-mcp-server`).
- **Konfigurācija (`Procfile`, `render.yaml`, `requirements.txt`, `runtime.txt`)** — vides un izvietošanas iestatījumi.

## 3. Datubāzes struktūra
Datu glabāšanai tiek izmantota PostgreSQL datubāze (pieslēgums caur vides mainīgo `DATABASE_URL`):
- Tabula **`receptes`** — recepšu pamatinformācija (nosaukums, apraksts, pagatavošanas laiks u.c.).
- Tabula **`sastavdalas`** — sastāvdaļas, kas saistītas ar receptēm (attiecība 1:N).

## 4. MCP rīki (`mcp_server.py`)
MCP serveris nodrošina šādus rīkus datu lasīšanai un aprēķiniem:
- `meklet_receptes` — meklē receptes datubāzē pēc atslēgvārda vai kritērijiem.
- `iegut_recepti` — atgriež konkrētas receptes detalizētu informāciju un sastāvdaļas.
- `parrekinat_porcijas` — pārrēķina sastāvdaļu daudzumus atbilstoši norādītajam porciju skaitam.

## 5. Drošība un ierobežojumi
- Datubāzes pieslēguma dati tiek nodoti ar vides mainīgo `DATABASE_URL` (netiek glabāti kodā).
- MCP serveris ir paredzēts datu lasīšanai, bez tiešas datu dzēšanas vai rediģēšanas caur MCP.
- Bezmaksas Render instance neaktivitātes gadījumā aiziet miega režīmā, tāpēc pirmais pieprasījums var aizkavēties par 50 sekundēm vai vairāk.

## 6. Pārbaudes ekrānuzņēmumi
Pārbaudes ekrānuzņēmumi no Claude MCP savienojuma un rīku testiem ir saglabāti repozitorija mapē `docs_ekranuznemumi/` (`Claude_1.png`–`Claude_7.png`).
