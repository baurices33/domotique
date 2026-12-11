# 6. Feuille de route, prototypage, tests et maintenance

## 6.1 Phases

```mermaid
gantt
  dateFormat  YYYY-MM-DD
  title Feuille de route indicative (sans contrainte de date)
  section Socle
  P0 Inventaire et décisions          :p0, 2027-01-04, 14d
  P1 Infrastructure HA + réseau       :p1, after p0, 14d
  section Mesure
  P2 Capteurs BLE + TIC Linky         :p2, after p1, 21d
  section Chauffage
  P3 Prototype ESP-Pilot-8 TBTS       :p3, after p1, 21d
  P4 Banc 230 V, 1 zone, 1 radiateur  :p4, after p3, 21d
  P5 PCB v1, contrôle pro, 8 zones    :p5, after p4, 42d
  P6 VTherm, réglages, programmation  :p6, after p5, 28d
  section Véhicule
  P7 e-208 API + sous-compteur        :p7, after p2, 21d
  P8 OBD WiCAN (expérimental)         :p8, after p7, 42d
  section Optimisation
  P9 Délestage, Tempo, tableaux       :p9, after p6, 28d
  P10 PV, prédiction, évolutions      :p10, after p9, 90d
```

| Phase | Contenu | Critère de sortie (« porte ») |
|---|---|---|
| **P0** | Répondre à `07-questions-ouvertes.md` : radiateurs, contrat, phases, année de l'e-208, fourreau vers le Linky, Ethernet au tableau | Toutes les informations bloquantes connues |
| **P1** | VM HAOS (`infra/proxmox`), VLAN IoT, Mosquitto, ESPHome, HACS (VTherm, Stellantis Vehicles), Git, sauvegardes | Restauration testée, accès distant par VPN |
| **P2** | Flasher 8 LYWSD03MMC (pvvx, BTHome v2 chiffré), 2 proxys BLE, câble TIC + passerelle ESPHome, passage du Linky en mode standard | 7 jours de mesures sans trou > 30 min ; TIC stable |
| **P3** | ESP-Pilot-8 sur breadboard **sans 230 V** : ESP32-POE-ISO, MCP23017, ULN2803, LED à la place des optos | Logique 6 ordres validée à l'analyseur logique, mode secours validé (débrancher HA) |
| **P4** | Une demi-zone sur plaque, transformateur d'isolement, différentiel 30 mA, charge de test, puis un radiateur sur rallonge de test | Les 6 ordres reconnus par le radiateur ; polarité notée |
| **P5** | Routage KiCad (règles du doc 3), fabrication, assemblage, test de mégohmmètre, **contrôle par l'électricien**, pose au tableau | Attestation de l'électricien, 8 zones testées |
| **P6** | 8 VTherm over_switch, presets, fenêtres auto, présence, Auto-TPI, programmation, anticipation | Écart à la consigne < 0,5 °C en régime établi, pas d'oscillation |
| **P7** | Stellantis Vehicles, sous-compteur Green'Up, automatisations `e208.yaml` | 10 charges arrêtées à la limite ±2 % |
| **P8** | WiCAN : PIDs SOC/SOH (D410/D860), consommation 12 V, MQTT | SOC OBD = SOC API ±1 %, pas de décharge 12 V anormale sur 2 semaines |
| **P9** | Délestage, Tempo (simulation sur données réelles), Grafana, tableau de bord mural | Aucun dépassement de puissance souscrite sur 1 mois |
| **P10** | PV + evcc, chauffe-eau, VMC, volets, modèle d'inertie / prédiction (voir 6.5) | — |

## 6.2 Plan de prototypage progressif d'ESP-Pilot-8

1. **v0 « logique »** : ESP32-POE-ISO + 2 cartes breakout MCP23017 + ULN2803 + 16 LED rouges = « optos ». Firmware complet.
2. **v0.5 « une zone 230 V »** : plaque à pastilles **dans un boîtier fermé**, 2 MOC3041M + 2 diodes + fusible + varistance, alimentée par transformateur d'isolement.
3. **v1 « demi-carte 4 zones »** : premier PCB, étage 230 V modulaire de 4 zones. Contrôle par l'électricien.
4. **v1.1 « 8 zones »** : deux demi-cartes, ou PCB complet.
5. **v2 (option)** : retour d'état par zone (opto d'entrée AC, type H11AA1/LTV-814), lecture BLE locale, connecteur de bypass.

## 6.3 Stratégie de tests

### Tests du firmware (à chaque version)
| Test | Méthode | Attendu |
|---|---|---|
| Ordres | Sélection de chaque ordre sur chaque zone | Sorties POS/NEG conformes à la table de vérité |
| Confort −1/−2 | Analyseur logique 15 min | Éco 3 s ou 7 s toutes les 300 s |
| Mode secours | Couper HA 20 min | `Secours actif`, programme local appliqué, voyants clignotants |
| Retour HA | Relancer HA | Ordres VTherm repris en moins de 5 min |
| Coupure secteur | Couper l'alimentation de l'ESP | Ordres restaurés au démarrage, heure lue dans la RTC |
| Boutons | Appui sur chaque bouton | Cycle des ordres, état remonté dans HA |

### Tests électriques (zone par zone, après pose, avec l'électricien)
| Test | Appareil | Attendu |
|---|---|---|
| Isolement primaire ↔ TBTS | Mégohmmètre 500 V DC | ≥ 1 MΩ (exigence minimale), viser > 100 MΩ |
| Forme du signal | Oscilloscope + **sonde différentielle** | Demi-alternances correctes par rapport à N |
| Réponse du radiateur | Observation du voyant ou de la chauffe du radiateur, 30 min par ordre | Conforme |
| Différentiel | Testeur de DDR | Déclenchement ≤ 30 mA |
| Repérage | Visuel | Étiquettes « fil pilote alimenté par QFx » sur chaque radiateur et au tableau |

### Tests fonctionnels HA
- Fenêtre ouverte (simulée) → VTherm coupe en moins de 2 min, reprise à la fermeture.
- Délestage : forcer `input_number.puissance_max_delestage` sous la consommation actuelle → recharge suspendue, radiateurs délestés par VTherm.
- Recharge : limite à 55 % sur une charge de test, vérifier l'arrêt par l'API **et** par la mesure.

## 6.4 Maintenance

| Fréquence | Tâche |
|---|---|
| Mensuelle | Mises à jour HA / ESPHome / HACS (lire les « breaking changes »), vérifier les sauvegardes |
| Saisonnière (octobre) | Piles des capteurs, recalage de 2 capteurs avec un thermomètre de référence, relance d'Auto-TPI si nécessaire, test des 8 zones en mode secours |
| Annuelle | Resserrage des bornes du tableau et de la prise Green'Up (électricien), thermographie de la prise pendant une charge, test de restauration complète |
| Après chaque modification | Commit Git + note dans `CHANGELOG.md` |

## 6.5 Évolutions (P10) : préparer dès maintenant

- **Nommage stable des entités** (`<domaine>.<piece>_<grandeur>`) et historique long dans InfluxDB : condition de tout futur modèle.
- **Inertie thermique** : identification d'un modèle RC du 1er ordre par pièce
  (`dT/dt = (P·η − (T − T_ext)/R) / C`) à partir des données VTherm (taux de marche) et des températures. Job Python (Kubernetes CronJob) qui renvoie R et C dans HA par MQTT. Il alimentera ensuite l'anticipation.
- **Prévision de consommation** : régression sur DJU + calendrier, puis modèle plus riche si les données le justifient.
- **IA locale** : un LLM local (Ollama) peut servir d'interface vocale via Assist de HA, mais **jamais dans la boucle de régulation**.
- **Photovoltaïque** : evcc + ESP routeur (projet PvBrain2) pour le chauffe-eau ; borne mode 3 pilotable si la recharge solaire devient un objectif.
- **Matériel** : chauffe-eau via contacteur HC existant + relais ESP ; VMC ; volets (Shelly ou ESPHome) ; station météo locale (ESP + capteurs) pour remplacer la météo internet.
