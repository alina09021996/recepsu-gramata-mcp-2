# Izmantotās uzvednes (Prompts) — Recepšu grāmata (MCP)

Šajā failā ir apkopotas galvenās uzvednes, kas tika izmantotas projekta izstrādes, dokumentācijas un MCP servera testēšanas laikā.

## 1. Izstrāde un izvietošana
- **Tīmekļa lietotne un datubāze:** palīdzība ar Flask lietotnes (`app.py`), PostgreSQL pieslēguma (`db.py`) un datu validācijas izveidi un pārbaudi.
- **MCP serveris:** `mcp_server.py` pielāgošana Streamable HTTP režīmam ar `FastMCP` un izvietošana platformā Render (`recepsu-mcp-server`).
- **GitHub struktūra:** palīdzība ar ekrānuzņēmumu augšupielādi (`docs_ekranuznemumi/Claude_1.png`–`Claude_7.png`) un dokumentācijas failu izveidi.

## 2. MCP rīku pārbaudes uzvednes (Claude)
1. **Meklēšana (`meklet_receptes`):**
   *"Atrodi receptes ar skābenēm"* / *"Kādas zupas ir manā recepšu grāmatā?"*
2. **Detalizēta informācija (`iegut_recepti`):**
   *"Parādi receptes 'Skābeņu zupa' sastāvdaļas un pagatavošanas gaitu."*
3. **Porciju pārrēķins (`parrekinat_porcijas`):**
   *"Pārrēķini 'Skābeņu zupa' sastāvdaļas 6 porcijām."*

## 3. Dokumentācija un prezentācija
- `docs/TEHNISKAIS_APRAKSTS.md` — tehniskās arhitektūras, datubāzes un MCP rīku apraksta sagatavošana.
- `docs/LIETOTAJA_PAMACIBA.md` — lietotāja instrukcijas izveide darbam ar tīmekļa lietotni un Claude MCP.
- Prezentācija (`.pptx`) — struktūras un slaidu teksta sagatavošana projekta aizstāvēšanai.
