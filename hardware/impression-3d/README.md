# Impression 3D (K2) : accessoires BASSE TENSION uniquement

| Fichier | Usage | Matière |
|---|---|---|
| `support-capteur.scad` | Support mural ventilé pour LYWSD03MMC | PETG |

À venir : boîtier ESP32-C3 + SHT40 déporté (capteur USB), boîtier de proxy BLE, gabarit
d'étiquetage du tableau.

**Aucune pièce imprimée ne doit servir de boîtier ou de support pour une partie 230 V**
(tenue au feu UL94-V0 non garantie, déformation thermique). ESP-Pilot-8 utilise un boîtier
modulaire DIN du commerce.

Export STL : `openscad -o support-capteur.stl support-capteur.scad`
