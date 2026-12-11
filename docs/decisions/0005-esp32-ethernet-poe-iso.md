# ADR-0005 : Olimex ESP32-POE-ISO en Ethernet

- **Statut :** Proposée. **À trancher en P0** selon `tableau.ethernet_au_tableau`.
- **Si Ethernet possible :** ESP32-POE-ISO, alimenté en PoE (isolation 3 kV, pas d'alimentation 230 V côté logique).
- **Sinon :** (a) tirer un câble (préféré) ; (b) CPL ; (c) ESP32-POE-ISO-EA en Wi-Fi avec antenne hors du tableau + alimentation DIN classe II.
