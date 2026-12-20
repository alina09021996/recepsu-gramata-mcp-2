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


## 4. MI kļūdas un to labošana

1. **MCP servera režīms izvietošanai platformā Render**
   - **Kas bija nepareizi:** sākotnējā `mcp_server.py` versija nebija pielāgota Streamable HTTP režīmam, tāpēc serveri nebija ērti pievienot Claude kā attālinātu pielāgotu savienotāju platformā Render.
   - **Kā pamanīju:** pārbaudot servera palaišanu un pieslēgumu caur Render, radās savienojuma neatbilstība.
   - **Kā izlaboju:** atjaunināju `mcp_server.py` uz `FastMCP` Streamable HTTP režīmu un saglabāju izmaiņas ar atsevišķu commit (`Atjaunot MCP serveri Streamable HTTP režīmam`).

2. **Nepareizs mapes nosaukums ekrānuzņēmumiem GitHub**
   - **Kas bija nepareizi:** augšupielādējot ekrānuzņēmumus caur GitHub pārlūkprogrammas saskarni, izveidojās viena mape `docs_ekranuznemumi/` nevis apakšmape `docs/ekranuznemumi/`.
   - **Kā pamanīju:** atverot repozitorija sākumlapu, mapes nosaukumā redzēju pasvītrojumu (`_`) nevis slīpsvītru (`/`).
   - **Kā izlaboju:** dokumentācijā (`README.md`, `docs/TEHNISKAIS_APRAKSTS.md`) norādīju faktisko ceļu `docs_ekranuznemumi/`, lai visas saites darbotos korekti, un izveidoju atsevišķu mapi `docs/` teksta failiem.

3. **Sākotnējā `uzvednes.md` versijā trūka sadaļas par MI kļūdām**
   - **Kas bija nepareizi:** pirmajā `uzvednes.md` versijā bija apkopotas tikai izmantotās uzvednes, bet nebija prasītās sadaļas ar vismaz 3 MI kļūdām.
   - **Kā pamanīju:** salīdzinot repozitorija failus ar noslēguma darba prasību dokumentu (`Nosleguma_darba_prasibas.pdf`, punkts V7).
   - **Kā izlaboju:** papildināju failu `uzvednes.md` ar sadaļu par konstatētajām MI kļūdām un to novēršanu.
