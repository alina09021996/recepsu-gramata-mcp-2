# Recepšu grāmata (Flask + PostgreSQL + MCP)

Tīmekļa lietotne recepšu pārvaldībai ar PostgreSQL datubāzi un lasīšanas MCP serveri.

## Funkcionalitāte
- Recepšu saraksts ar meklēšanu pēc nosaukuma, apraksta vai sastāvdaļas un filtrēšanu pēc kategorijas.
- Receptes skats ar dinamisku sastāvdaļu pārrēķinu izvēlētajam porciju skaitam.
- Jaunas receptes pievienošana un esošas receptes rediģēšana ar ievades validāciju.
- MCP serveris (`mcp_server.py`) ar 3 lasīšanas rīkiem: `meklet_receptes`, `iegut_recepti`, `parrekinat_porcijas`.

## Palaide lokāli
1. Uzstādiet atkarības:
   ```bash
   pip install -r requirements.txt
   ```
2. Nokopējiet `.env.example` uz `.env` un norādiet `DATABASE_URL` (PostgreSQL).
3. Inicializējiet datubāzi un palaidiet lietotni:
   ```bash
   python db.py
   python app.py
   ```

 ## Dokumentācija un ekrānuzņēmumi
- [Tehniskais apraksts](docs/TEHNISKAIS_APRAKSTS.md)
- [Lietotāja pamācība](docs/LIETOTAJA_PAMACIBA.md)
- [Izmantotās uzvednes](uzvednes.md)
- [MCP pārbaudes ekrānuzņēmumi](docs_ekranuznemumi/)
