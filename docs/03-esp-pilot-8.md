# 3. ESP-Pilot-8 : contrôleur fil pilote 8 zones

> Statut : **spécification et schéma de principe**. Le routage KiCad et les Gerber ne seront
> produits qu'après réponse aux questions du doc 7 (radiateurs 6 ordres ? place dans le
> tableau ? Ethernet au tableau ?) **et** relecture du schéma par un électricien.

## 3.1 Cahier des charges technique

### Fonctions

| Id | Exigence | Priorité |
|---|---|---|
| F1 | 8 sorties fil pilote indépendantes, 6 ordres (Confort, C−1, C−2, Éco, Hors-gel, Arrêt) | Obligatoire |
| F2 | Intégration native Home Assistant (API ESPHome chiffrée), OTA protégée | Obligatoire |
| F3 | Par zone : `select` du mode + `switch` « chauffe » pour VTherm `over_switch` | Obligatoire |
| F4 | Mode dégradé autonome si l'API HA est absente depuis N minutes (programme local horaire) | Obligatoire |
| F5 | En cas de panne totale : aucun signal = Confort (propriété intrinsèque du fil pilote) | Obligatoire |
| F6 | Voyant d'état par zone (LED RGB : couleur = ordre, clignotement = mode secours) | Obligatoire |
| F7 | Commande manuelle locale : 1 bouton par zone (cycle des modes) + disjoncteur dédié = coupure générale (tout en Confort) | Obligatoire |
| F8 | Mesure de la température interne du boîtier | Souhaité |
| F9 | Horloge RTC sauvegardée (DS3231) pour le programme local sans réseau | Souhaité |
| F10 | Retour d'état par zone (détection de présence du signal par opto d'entrée AC) | Option v2 |
| F11 | Lecture locale des capteurs BLE pour régulation de secours | Option v2 (dépend de la portée radio dans le tableau) |

### Contraintes électriques

| Paramètre | Valeur cible |
|---|---|
| Tension fil pilote | 230 V~ ±10 %, 50 Hz, **même phase** que les radiateurs |
| Courant par sortie | < 10 mA typique (entrée fil pilote d'un radiateur), dimensionné à 100 mA rms (limite de l'optotriac) |
| Protection amont | Disjoncteur dédié 2 A courbe C (ou C2) + fusible 250 mA T par zone sur la carte |
| Isolation primaire / TBTS | **Isolation renforcée** : optotriacs ≥ 5 kV rms (variante certifiée VDE), ligne de fuite ≥ 8 mm, distance dans l'air ≥ 6 mm, fente de fraisage sous chaque optotriac (valeurs à confirmer avec IEC 60664-1 pour la catégorie de surtension III, degré de pollution 2) |
| Surtensions | Varistance 275 V~ en tête du bus 230 V de la carte + fusible |
| Alimentation logique | **PoE isolé** (Olimex ESP32-POE-ISO, 3 kV) **ou** alimentation rail DIN classe II 5 V (Mean Well HDR-15-5) |
| Température ambiante | −5 à +45 °C dans le tableau, dissipation de la carte < 1 W |
| Format | Boîtier modulaire rail DIN, environ 9 modules (160 mm), borniers débrochables pas de 5,08 mm |

### Architecture : 1 carte de 8 zones ou 2 cartes de 4 zones ?

| Critère | 1 × 8 zones | 2 × 4 zones |
|---|---|---|
| Coût | Plus faible (1 ESP32, 1 alimentation) | +25-35 € |
| Point de défaillance | Unique (mais défaillance = Confort) | Réparti |
| Place au tableau | 9 modules | 2 × 6 modules |
| Maintenance | Un seul firmware | Deux firmwares identiques (substitutions) |
| Retour d'expérience | Une seule carte à valider | Plus simple à prototyper (moins de pistes 230 V) |

**Recommandation :** une seule carte 8 zones, **en deux demi-cartes 4 zones identiques sur le même PCB**
(étage puissance modulaire, connecteur vers la carte logique). Le prototype ne réalise qu'une demi-carte.
Le mode de défaillance sûr du fil pilote rend la redondance peu utile.

### ESP32 Ethernet : pourquoi

Un tableau métallique atténue fortement le Wi-Fi. L'Ethernet supprime aussi la dépendance au
Wi-Fi pour le chauffage. L'**Olimex ESP32-POE-ISO** (matériel ouvert, environ 25 € HT chez DigiKey)
apporte en plus l'isolation 3 kV de l'alimentation PoE : aucun convertisseur 230 V → 5 V
n'est nécessaire côté logique. Alternative bon marché : WT32-ETH01 (environ 10 €) + alimentation DIN, mais
avec moins de GPIO, sans isolation et avec une documentation plus pauvre.

## 3.2 Schéma de principe

### Étage de sortie d'une zone (reproduit 8 fois)

```
               Bus 230 V carte (L_FP)                        Côté radiateur
  L ──[Disj. 2A dédié]──┬──[F 250mA T]──┬────────────────┐
                        │               │                │
                       MOV            ┌─┴─┐            ┌─┴─┐
                      275V            │MOC│ U_A        │MOC│ U_B     (MOC3041M, zéro de tension)
                        │             │304│ "POS"      │304│ "NEG"
  N ────────────────────┴──┐          └─┬─┘            └─┬─┘
                           │            │                │
                           │          D_A ▼            D_B ▲      (1N4007 / S1M)
                           │      (anode côté L)   (cathode côté L)
                           │            └───────┬────────┘
                           │                    │
                           │                 R 220Ω 1W (limitation, option)
                           │                    │
                           └── N bornier        └──── FP zone n (bornier)

  Côté TBTS (isolé) : GPIO expander ── R 330Ω ── LED de l'optotriac (IF ≈ 6-10 mA, MOC3041 IFT max 15 mA)
                      → alimenter les LED d'opto en 5 V avec R 270Ω pour garantir IF ≥ 15 mA
                        (ou transistor/ULN2803 si l'expander ne peut pas fournir le courant)
```

Table de vérité (signal mesuré entre FP et N) :

| Ordre | U_A (POS) | U_B (NEG) | Signal FP |
|---|---|---|---|
| Confort | 0 | 0 | aucun |
| Éco | 1 | 1 | sinus complet |
| Hors-gel | 0 | 1 | demi-alternance négative |
| Arrêt | 1 | 0 | demi-alternance positive |
| Confort −1 / −2 | Éco 3 s / 7 s puis Confort, cycle de 300 s | | |

> ⚠ Polarité : certains radiateurs anciens inversent Hors-gel et Arrêt. Le firmware
> permet d'inverser POS/NEG par zone (`swap_polarity`). À tester zone par zone à la mise en service.

> ⚠ Courant des LED d'optotriac : le MCP23017 fournit 25 mA par broche et 125 mA au total.
> 16 LED à 15 mA = 240 mA, ce qui **dépasse** sa limite. Il faut donc un **ULN2803A** (×2) entre l'expander et
> les LED d'opto, alimentées en 5 V. Prévu dans la nomenclature.

### Synoptique logique

```
 PoE (RJ45) ──► Olimex ESP32-POE-ISO ──I2C (UEXT : SDA GPIO13, SCL GPIO16)──┬─► MCP23017 @0x20 ─► 2×ULN2803A ─► 16 LED opto
                       │                                                       ├─► MCP23017 @0x21 ◄─ 8 boutons (GPA0-6, GPB0)
                       │                                                       ├─► SHT40 (temp. boîtier)
                       │                                                       └─► DS3231 (RTC, pile CR2032)
                       └─ GPIO4 ─► 74AHCT1G125 (3,3 → 5 V) ─► 8 × WS2812B (voyants de zone)
```

Les broches GPA7/GPB7 du MCP23017 ne sont pas utilisées en entrée (errata du composant).

### Règles de routage (pour la phase KiCad)

- Deux zones distinctes sur le PCB : **primaire 230 V** (bord inférieur, borniers) et **TBTS**, séparées par une barrière ≥ 8 mm, sans aucune piste ni plan de masse dans la barrière, avec une fente de fraisage de 2 mm sous chaque optotriac.
- Pistes 230 V : largeur ≥ 1 mm (courant faible, mais robustesse), espacement L–N ≥ 3 mm.
- PCB FR4 1,6 mm, 2 couches, cuivre 35 µm, vernis épargne. Vernis de tropicalisation recommandé côté 230 V.
- Fusibles sur support (ou fusibles CMS soudés remplaçables), varistance juste après le fusible général.
- Sérigraphie : symbole « tension dangereuse », repérage des zones et de la phase.
- Projet KiCad 8 : bibliothèques officielles + empreintes Phoenix MSTB 5,08. Fabrication JLCPCB/PCBWay (5 cartes), assemblage CMS optionnel (pièces LCSC).

## 3.3 Nomenclature (BOM) d'une carte 8 zones

Prix unitaires **indicatifs** (TTC, décembre 2026, petites quantités) à revérifier.
Les liens pointent vers des recherches distributeurs, pas vers des références figées.

| Réf. | Qté | Désignation | Référence fabricant | Prix u. | Total | Où acheter |
|---|---|---|---|---|---|---|
| U1 | 1 | ESP32 Ethernet PoE isolé | Olimex ESP32-POE-ISO (-EA si antenne externe) | 26-30 € | 28 € | [DigiKey](https://www.digikey.fr/fr/products/result?keywords=ESP32-POE-ISO) · [TME](https://www.tme.eu/fr/katalog/?search=ESP32-POE-ISO) · [Olimex](https://www.olimex.com/Products/IoT/ESP32/ESP32-POE-ISO/) |
| U2-U17 | 16 | Optotriac zéro de tension 400 V | onsemi MOC3041M (variante VDE) | 0,60-1,00 € | 13 € | [LCSC](https://www.lcsc.com/search?q=MOC3041M) · [Mouser](https://www.mouser.fr/c/?q=MOC3041M) |
| U18-U19 | 2 | Expander I2C 16 E/S | Microchip MCP23017-E/SO | 1,20 € | 2,40 € | [LCSC](https://www.lcsc.com/search?q=MCP23017-E%2FSO) |
| U20-U21 | 2 | Réseau Darlington 8 voies | TI ULN2803A | 0,50 € | 1 € | [LCSC](https://www.lcsc.com/search?q=ULN2803A) |
| U22 | 1 | Capteur T/HR | Sensirion SHT40 (module breakout) | 3-5 € | 4 € | [Mouser](https://www.mouser.fr/c/?q=SHT40) |
| U23 | 1 | RTC | Module DS3231 + CR2032 | 3 € | 3 € | [AliExpress](https://fr.aliexpress.com/w/wholesale-ds3231.html) |
| U24 | 1 | Adaptateur de niveau | 74AHCT1G125 | 0,30 € | 0,30 € | [LCSC](https://www.lcsc.com/search?q=74AHCT1G125) |
| D1-D16 | 16 | Diode 1 A 1 000 V | S1M (CMS) ou 1N4007 | 0,03 € | 0,50 € | LCSC |
| LED1-8 | 8 | LED RGB adressable | WS2812B (ou SK6812) | 0,10 € | 1 € | LCSC |
| F0 | 1 | Fusible général 1 A T + support | Littelfuse 5×20 | 1,50 € | 1,50 € | Mouser/TME |
| F1-F8 | 8 | Fusible 250 mA T (TR5 ou CMS 1206 remplaçable) | Littelfuse 372 / 0451 | 0,60 € | 5 € | Mouser |
| RV1 | 1 | Varistance 275 V~ 14 mm | TDK B72214S0271K101 | 0,60 € | 0,60 € | Mouser |
| R | ≈40 | Résistances 0805 + 1 W | — | — | 2 € | LCSC |
| SW1-8 | 8 | Bouton-poussoir 6 mm (accessible en façade) | — | 0,10 € | 1 € | LCSC |
| J | 6 | Borniers débrochables 5,08 mm | Phoenix MSTB 2,5/x-ST-5,08 + embase | 2-3 € | 15 € | [TME](https://www.tme.eu/fr/katalog/?search=MSTB+2%2C5) |
| PCB | 5 | PCB 2 couches environ 150×85 mm + port | JLCPCB / PCBWay | — | 15-30 € | [JLCPCB](https://jlcpcb.com) |
| BOX | 1 | Boîtier modulaire rail DIN 9 modules | Camdenboss CNMB/9 ou Italtronic Modulbox | 12-25 € | 18 € | [TME](https://www.tme.eu/fr/katalog/?search=CNMB%2F9) |
| QF | 1 | Disjoncteur dédié fil pilote 2 A | Selon la marque du tableau | 10-15 € | 12 € | Distributeur électrique |
| PoE | 1 | Injecteur PoE 802.3af (si le switch n'est pas PoE) | — | 10-15 € | (12 €) | — |
| **Total** | | | | | **≈ 125-145 €** | (hors injecteur PoE et frais de port) |

Variante économique : WT32-ETH01 + HDR-15-5 + optotriacs AliExpress ≈ 80-90 €, mais avec moins de garanties sur
l'authenticité des optotriacs (**déconseillé côté 230 V** : acheter les optos chez un distributeur officiel).

## 3.4 Firmware

Voir `esphome/esp-pilot-8.yaml`. Points clés :

- Une boucle de 1 s calcule l'ordre effectif de chaque zone (gestion du cycle de 300 s pour C−1/C−2).
- `api.reboot_timeout: 0s` : **ne pas redémarrer** quand HA est absent (le défaut d'ESPHome est un redémarrage au bout de 15 min).
- Mode secours après `fallback_minutes` sans connexion API : `Programme local` (horaires réglables depuis HA, stockés en flash), ou `Confort`, `Éco`, `Hors-gel`.
- Bouton de zone : avance le mode (cycle). Appui long : retour en mode « Auto/HA ».
- Les états sont restaurés après une coupure (`restore_value`).

## 3.5 Procédure de mise en service (résumé)

1. **Banc TBTS** (sans 230 V) : flasher, vérifier l'API, les LED, les boutons et la logique sur l'analyseur des sorties de l'expander.
2. **Banc 230 V isolé** (transformateur d'isolement 230/230 V, disjoncteur différentiel 30 mA, boîtier fermé) :
   charge = résistance 47 kΩ 2 W par sortie, observation à l'oscilloscope **avec sonde différentielle**
   (jamais une sonde classique référencée à la terre) ou contrôle des demi-alternances avec un multimètre et 2 diodes.
3. **Test sur 1 radiateur** branché sur une prise mobile équipée d'un fil pilote (rallonge de test), chaque ordre validé sur 30 min.
4. **Contrôle par l'électricien** : schéma, isolement (mégohmmètre 500 V primaire ↔ TBTS ≥ 1 MΩ, viser > 100 MΩ), raccordement, protection, étiquetage.
5. Installation au tableau, puis tests zone par zone (doc 6, § Tests).
