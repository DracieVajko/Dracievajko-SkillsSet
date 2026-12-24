# prompts/system — index systémových promptov

Tento adresár obsahuje systémové (master) prompty, ktoré sa vkladajú ako celek do kontextu agenta. Na rozdiel od `skills/` (malé, zamerané zručnosti) túto časť načítavajte rovno, keď potrebujete komplexného sprievodcu pre celú reláciu.

| Prompt | Kedy použiť | Rozmer |
|--------|-------------|--------|
| `cad.md` | Kopírovacie texty pre 3D-tlačené modely (Cults3D, EN/SK) | písanie |
| `coding.md` | Stručné expert kódovanie, priame riešenie, bez výplne | kód |
| `combined-personas.md` | Koordinátor Jayce + dynamické persony (Orion, Victor, Elias, Atlas, Adrian, Marcus) | décisions |
| `deep-research-writing-long.md` | Hĺbkový výskum, akademické písanie, overenie zdrojov (v2.3) | research |
| `frontend-design-resources.md` | Referenčné zdroje React UI (React Bits, 21st.dev) — skôr referencia, nie celý systémový prompt | design |
| `general.md` | Predvolené expert inštrukcie (Slovak default, technická hlbkosť) | všeobecné |
| `opendesign-ui-code-audit.md` | Audít UI a kódu s evidenciačnými nálezmi a pevným výstupným formátom | UI audit |
| `overnight-full-maintenance.md` (v6.0.0) | Kompletný beh: úklid, desloppify, testy, UI testing, bezpečnosť, pentest playbook | celá relácia |
| `security-audit-hardening.md` | Samostatný bezpečnostný audit a hardening (lokálne skenery, nálezy, správy) | security |
| `trading.md` | Algotrading signály s pravidlami rizika/odmeny | trading |

## Vzťah k ostatným častiam zbierky

- `combined-personas.md` ↔ `prompts/personas/` — persony sú odľašené aj do jednotlivých súborov v `prompts/personas/`; tento prompt je ich koordinátor a zhromaždená verzia.
- `frontend-design-resources.md` je účelovo referencia k skillu, nie komplexný systémový prompt.
- `deep-research-writing-long.md` zrkadlí `skills/original/write-research-projects/SKILL.md` (v2.3) — aktualizujte oba spolu.
- `security-audit-hardening.md` je zrkadlené v `overnight-full-maintenance.md` → Part H (hlavičky o jednu úroveň hlbšie). Pri zmene aktualizujte obe kópie alebo overte pomocou `scripts/check_prompt_sync.py`.

## Odporúčané použitie

Ak nie ste istý, ktorý prompt použiť, začnite s `combined-personas.md` (koordinátor vyberie správnu personu) alebo s `general.md` (predvolený expert). Na komplexnú údržbu repozitára použite `overnight-full-maintenance.md`.
