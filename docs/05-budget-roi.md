# 5. Budget réaliste et retour sur investissement

> Prix TTC indicatifs relevés ou estimés en décembre 2026, hors frais de port sauf mention contraire.
> Ce ne sont **pas des devis**. Les postes marqués (H) sont des hypothèses à confirmer.

## 5.1 Où acheter quoi

| Fournisseur | À utiliser pour | À éviter pour |
|---|---|---|
| **LCSC** (+ JLCPCB) | Composants CMS, MCP23017, ULN2803, diodes ; assemblage PCB JLCPCB | — |
| **Mouser / DigiKey / TME** | Optotriacs **d'origine**, fusibles, varistances, borniers Phoenix, Olimex (DigiKey ≈ 25 € HT) | Petits achats isolés (port offert seulement au-delà d'un seuil) |
| **JLCPCB / PCBWay** | 5 PCB 2 couches : environ 2-10 € + port 10-25 € | — |
| **AliExpress** | LYWSD03MMC, ESP32 de proxy, DS3231, alimentations USB | **Tout composant côté 230 V** (contrefaçons d'optotriacs) |
| **Distributeurs électriques FR** (Rexel, Sonepar, Legallais…) / GSB | Disjoncteurs, contacteurs, câble TIC armé, matériel de tableau de **la marque du tableau** | — |
| **Domadoo** | Comparaison avec le commerce (ZLinky, Qubino, NodOn) | — |

## 5.2 Scénario A : installation de base (chauffage piloté + capteurs)

| Poste | Votre hypothèse | Estimation révisée | Commentaire |
|---|---|---|---|
| Serveur HA (Proxmox existant) | 0 € | 0 € | |
| ESP32 Ethernet | 15 € | **28 €** | Olimex ESP32-POE-ISO (isolé, open hardware). WT32-ETH01 ≈ 10 € possible |
| Interfaces fil pilote 8 zones | 40 € | **25 €** | 16 MOC3041M d'origine + ULN2803 + MCP23017 + diodes + fusibles + varistance |
| PCB | 20 € | **20-30 €** | 5 cartes, port compris |
| Alimentation rail DIN | 20 € | **0-15 €** | 0 € avec PoE (switch PoE existant), sinon injecteur ≈ 12 € |
| Borniers et connectique | 15 € | **15 €** | Phoenix MSTB débrochables |
| Boîtier électrique | 15 € | **18 €** | Boîtier modulaire DIN 9 modules |
| Voyants, boutons, RTC, SHT40 | — | **10 €** | Non prévu au budget initial |
| Disjoncteur fil pilote 2 A | — | **12 €** | Non prévu, obligatoire |
| 8 capteurs de température | 80 € | **40-55 €** | LYWSD03MMC (≠ B1.6) |
| 2 proxys BLE ESP32 | 14 € | **14 €** | |
| Alimentations USB | 10 € | **10 €** | |
| Impression 3D | 5 € | **5 €** | PETG |
| Intégration e-208 (API) | 0 € | **0 €** | Stellantis Vehicles |
| **Sous-total matériel** | **234 €** | **≈ 200-235 €** | |
| Contrôle par un électricien (H) | — | **100-250 €** | 1 à 2 h sur place + attestation |
| **Total A** | | **≈ 300-485 €** | L'objectif de 250-350 € est tenable sans le contrôle pro, ou en le groupant avec la phase C |

## 5.3 Scénario B : extensions

| Poste | Votre hypothèse | Estimation révisée | Choix |
|---|---|---|---|
| Mesure globale (TIC filaire) | 80 € | **45-75 €** | 25 m de câble téléphonique armé (≈ 20-35 €) + interface TIC/ESP32 (≈ 15-40 €). ZLinky + routeur Zigbee ≈ 70-90 € si pas de fourreau |
| Mesure Green'Up | 35 € | **35 €** ou **120 €** | Eastron SDM120M Modbus + module RS485 (≈ 35 €, MID) / Shelly Pro EM-50 2 voies (Green'Up + chauffage, ≈ 120 €) |
| Interface OBD e-208 | 65 € | **45-90 €** | WiCAN (≈ 45 €) / WiCAN Pro (≈ 80-90 €). **Expérimental** |
| Détecteurs de fenêtres | 80 € | **0 €** puis 60-100 € | Commencer par la détection **automatique** de VTherm (pente de température), puis capteurs Zigbee/BLE uniquement là où elle échoue |
| Commande électrique Green'Up | 70 € | **60-90 € + pose pro** | Contacteur modulaire 25 A AC-7a + relais de commande + protection. Uniquement si l'API ne suffit pas |
| **Total B** | **330 €** | **≈ 185-400 €** | |

## 5.4 Scénario C : équivalent commercial (comparaison)

| Poste | Estimation |
|---|---|
| 8 modules fil pilote rail DIN Z-Wave/Zigbee certifiés (Qubino/NodOn) | 450-550 € |
| Clé Zigbee/Z-Wave | 30-40 € |
| 8 capteurs Zigbee | 80-120 € |
| ZLinky_TIC + routeur | 70-90 € |
| Shelly Pro EM-50 | 120 € |
| **Total C** | **≈ 750-920 €** (marquage CE, sans contrôle pro supplémentaire) |

**Lecture :** le DIY complet (A + B) revient à **≈ 500-800 €** contrôle pro compris, contre
**≈ 750-920 €** pour l'équivalent commercial. L'écart tient surtout aux 8 modules fil pilote.
Une solution mixte (ESP-Pilot-8 + mesure du commerce Shelly/ZLinky) offre le meilleur
compromis entre sécurité et coût.

## 5.5 Retour sur investissement (méthode)

Les économies ne peuvent pas être garanties. Elles se **mesurent** après une saison de référence.
Formule utilisée dans Grafana :

```
Économie chauffage (€) = (kWh_chauffage_ref / DJU_ref − kWh_chauffage / DJU) × DJU × prix_moyen
Économie VE (€)        = kWh_recharge × (part_HP_avant − part_HP_après) × (prix_HP − prix_HC)
```

(DJU = degrés-jours unifiés, calculés depuis la température extérieure : normalise selon la rigueur de l'hiver.)

### Exemple chiffré : hypothèses à remplacer par vos données

| Hypothèse | Valeur |
|---|---|
| Consommation chauffage annuelle | 6 000 kWh (H) |
| Prix moyen du kWh chauffage | 0,20 €/kWh (H) |
| Gain de la régulation pièce par pièce + programmation + fenêtres | 10 à 15 % (H : fourchette prudente pour un logement sans programmation centralisée) |
| Recharge annuelle | 2 500 kWh (≈ 15 000 km) (H) |
| Part HP évitée | 50 % (H) |
| Écart de prix HP − HC | 0,07 €/kWh (H) |

- Chauffage : 6 000 × 0,20 × 10-15 % ≈ **120-180 €/an**
- Recharge : 2 500 × 50 % × 0,07 ≈ **≈ 90 €/an** (0 € si la charge différée de la voiture est déjà calée sur les HC)
- Possible baisse de puissance souscrite grâce au délestage : **à évaluer** avec 1 mois de `SMAXSN`.

**Retour sur investissement indicatif du scénario A (≈ 300-485 €) : 1,5 à 4 saisons de chauffe.**
Tempo peut améliorer nettement le résultat si le délestage des jours rouges est bien maîtrisé : à simuler
avec un an de données TIC avant de changer de contrat.
