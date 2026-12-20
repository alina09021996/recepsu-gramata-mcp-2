# Lietotāja pamācība — Recepšu grāmata (MCP)

## 1. Tīmekļa lietotnes izmantošana
Tīmekļa lietotne **Recepšu grāmata** ļauj ērti pārvaldīt receptes pārlūkprogrammā:
- **Recepšu saraksts:** sākumlapā redzamas visas datubāzē saglabātās receptes.
- **Meklēšana un filtrēšana:** iespējams atrast receptes pēc nosaukuma vai sastāvdaļām.
- **Receptes pievienošana un rediģēšana:** atverot recepti, var mainīt tās nosaukumu, pagatavošanas laiku, aprakstu un sastāvdaļas (piemēram, atjaunināt *Skābeņu zupa* pagatavošanas laiku no 30 uz 40 minūtēm).
- **Dzēšana:** nevajadzīgas receptes var noņemt no datubāzes.

## 2. Darbs ar Claude caur MCP serveri
Lai izmantotu receptes sarunā ar Claude, pieslēdziet izvietoto MCP serveri (`recepsu-mcp-server`).

*Piezīme:* bezmaksas Render serveris neaktivitātes gadījumā aiziet miega režīmā, tāpēc pirmais vaicājums var aizņemt apmēram 50 sekundes vai vairāk.

### Pieejamie vaicājumi (MCP rīki)
1. **Meklēt receptes (`meklet_receptes`)**
   Piemērs: *"Atrodi receptes ar skābenēm"* vai *"Kādas zupas ir manā recepšu grāmatā?"*
2. **Skatīt konkrētu recepti (`iegut_recepti`)**
   Piemērs: *"Parādi receptes 'Skābeņu zupa' sastāvdaļas un pagatavošanas gaitu."*
3. **Pārrēķināt porcijas (`parrekinat_porcijas`)**
   Piemērs: *"Pārrēķini 'Skābeņu zupa' sastāvdaļas 6 porcijām."*

## 3. Biežākās situācijas un risinājumi
- **Lēna pirmā atbilde:** ja MCP serveris neatbild uzreiz, pagaidiet ~50 sekundes un atkārtojiet vaicājumu (Render pamodina serveri).
- **Dati neparādās uzreiz pēc izmaiņām:** pārliecinieties, ka izmaiņas tīmekļa lietotnē ir saglabātas, un atkārtoti pajautājiet Claude — MCP serveris nolasa aktuālos datus tieši no PostgreSQL datubāzes.
