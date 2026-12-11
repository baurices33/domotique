# 1. État de l'art (recherche de décembre 2026)

## Légende

- **Vérifié** : source primaire consultée (dépôt, documentation officielle, fiche fabricant).
- **Partiel** : projet trouvé, mais certaines informations (licence, date) restent à confirmer sur le dépôt.
- **Introuvable** : aucune source trouvée sous ce nom. Merci de fournir un lien. Je n'invente pas de caractéristiques.

Maturité : **Opérationnel** (utilisé en production par la communauté), **Expérimental**
(fonctionne chez quelques utilisateurs, instable), **Théorique** (idée ou travail de rétro-ingénierie sans produit fini).

> Les dates et les nombres d'étoiles bougent vite. Avant de choisir, consultez l'onglet
> *Releases* et *Issues* de chaque dépôt. Les licences marquées « à confirmer » doivent être
> lues dans le fichier `LICENSE` avant toute réutilisation de code ou de circuit.

---

## 1.1 Projets cités dans le cahier des charges, mais introuvables

| Nom cité | Résultat de la recherche | Action proposée |
|---|---|---|
| MaxPilot | Aucun dépôt ni produit trouvé sous ce nom (GitHub, forum HACF) | Fournir le lien, sinon l'écarter |
| Ecophot ECO-DOMO-30 | Aucun résultat, fabricant inconnu des distributeurs domotiques consultés | Idem |
| Socorel FP8 | Aucun résultat | Idem |
| Heater Control ESP32-C3 (fil pilote) | Rien de spécifique au fil pilote. Seulement des contrôleurs de chauffage génériques ESP32-C3 | Idem |
| LionFlow (e-208) | Aucun résultat | Idem |
| EscoEvObdScanner | Aucun résultat | Idem |

Je ne les intègre donc pas aux comparatifs. Les alternatives vérifiées sont listées ci-dessous.

---

## 1.2 Fil pilote et chauffage

### Rappel de la norme du fil pilote (6 ordres)

Signal mesuré entre le fil pilote et le **neutre**, référencé à la phase qui alimente le radiateur :

| Ordre | Signal | Effet sur le radiateur |
|---|---|---|
| Confort | Aucun signal | Régule sur la consigne de son propre thermostat |
| Confort −1 °C | Sinus complet 3 s, puis rien pendant 4 min 57 s | Consigne Confort −1 °C |
| Confort −2 °C | Sinus complet 7 s, puis rien pendant 4 min 53 s | Consigne Confort −2 °C |
| Éco | Sinus complet en permanence | Consigne Confort −3,5 °C environ (selon le fabricant) |
| Hors-gel | Demi-alternance négative | Environ 7 °C |
| Arrêt (délestage) | Demi-alternance positive | Chauffe coupée |

Conséquence clé pour la sûreté : **un contrôleur en panne n'émet aucun signal, donc le
radiateur repasse en Confort sous son propre thermostat.** C'est le meilleur mode dégradé possible, et il est gratuit.
Les modes 4 ordres (Confort, Éco, Hors-gel, Arrêt) sont universels. Confort −1/−2 n'existent
que sur les radiateurs « 6 ordres » : à vérifier pour chacun des 8 radiateurs.

### Projets DIY

| Projet | Sources | Licence | Activité / maturité | Fonctions | Compatibilité / réutilisation |
|---|---|---|---|---|---|
| **Carte Fil_Pilote (+TIC)** de Dackara | [github.com/Dackara](https://github.com/Dackara) · [fil HACF](https://forum.hacf.fr/t/carte-fil-pilote-teleinfo/36148) | Présenté comme « Open Source, Open Hardware ». **Fichier de licence à confirmer** | Actif sur HACF (2024-2025). Opérationnel chez l'auteur | Carte de gestion centralisée des fils pilotes via I2C, code ESPHome et Gerber publiés, TIC en option. Conçue pour s'empiler sur la carte PvBrain, mais fonctionne avec tout ESP32/ESP8266 en I2C | **Meilleure base de réutilisation** pour ESP-Pilot-8. L'auteur rappelle que le 230 V du fil pilote doit venir de la même phase que le radiateur |
| **PvBrain2** (Bandit-17, SeByDocKy) | [github.com/SeByDocKy/pvbrain2](https://github.com/SeByDocKy/pvbrain2) | À confirmer | Actif | Carte ESP32 orientée routage photovoltaïque, support de la carte Fil_Pilote | Intéressant pour la future intégration PV |
| **Carte Fil Pilote ESP8266 V1.2** | [fil HACF](https://forum.hacf.fr/t/carte-fil-pilote-esp8266-v1-2/2438) | À confirmer | Ancien (ESP8266). Opérationnel | Carte multizone fil pilote | Utile pour comparer l'étage d'isolation, l'ESP8266 n'est plus recommandé |
| **ESP fil pilote SMD** | [openhardware.io/view/8293](https://openhardware.io/view/8293/ESP-fil-pilote-SMD-version) | Voir la page | Ancien | Module 1 zone, 4 ordres | Schéma d'interface réutilisable |
| **Carte Fil Pilote MySensors (C. Hallard)** | [openhardware.io/view/317](https://openhardware.io/view/317) · [schéma PDF](https://www.openhardware.io/dl/5881ffff64f0acc423f201e8/design/mySensors_FilPilote_nrf24.pdf) | Voir la page | Ancien, référence historique | Optotriacs + diodes, plusieurs zones | Topologie « 2 optotriacs + 2 diodes par zone » reprise dans ESP-Pilot-8 |
| **Denky D4** (C. Hallard) | [github.com/hallard/Denky-D4](https://github.com/hallard/Denky-D4) | À confirmer | Produit fini, maintenu | ESP32 + TIC Linky | Alternative clé en main pour la passerelle TIC |

### Produits du commerce (pour comparer)

| Produit | Technologie | Points vérifiés | Prix indicatif ×8 zones* |
|---|---|---|---|
| **Qubino ZMNHUD1** (rail DIN) | Z-Wave | 4 ou 6 ordres, se pose dans le tableau sur rail DIN ([domadoo](https://www.domadoo.fr/fr/peripheriques/3409-qubino-module-rail-din-fil-pilote-z-wave-zmnhud1-din-pilot-wire-3830062070461.html)) | 8 modules, plus de 400 € |
| **NodOn** module fil pilote | EnOcean (Zigbee selon les versions) | 6 ordres, limité à 1 500 W en tableau ([domadoo](https://www.domadoo.fr/en/devices/5134-nodon-enocean-pilot-wire-heating-module-3700313924693.html)) | Plus de 400 € |
| **Legrand gestionnaire 3 zones** | Filaire, autonome | Programmateur modulaire de tableau ([legrand.fr](https://www.legrand.fr/pro/catalogue/32051-gestionnaire-fil-pilote-3-zones/gestionnaire-modulaire-pour-chauffage-electrique-fil-pilote-pour-3-zones-6-modules)) | Plusieurs modules, pas d'intégration Home Assistant native |
| **Module KNX 2 canaux** | KNX | 120 mA par zone, fusible par voie ([knx.org](https://www.knx.org/devices/184/M-00B8_H-15022012.5F2-0_HP-5003-10-6ADD_CI-201-2/fr-FR/download)) | Infrastructure KNX nécessaire, coûteux |
| **GCE module diodes** | Passif | Génère les 4 ordres depuis le 230 V avec un relais ([gce-electronics](https://gce-electronics.com/en/sensors/314-module-diode-fil-pilote-.html)) | Peu cher, mais il faut 2 relais par zone |

\* Ordres de grandeur à revérifier, pas des devis.

**Conclusion fil pilote :** l'approche « ESP32 + optotriacs » est éprouvée depuis plus de 10 ans dans la
communauté française. Le DIY coûte 3 à 5 fois moins cher que 8 modules du commerce, mais les
modules commerciaux sont **certifiés CE** : c'est leur principal avantage. Une voie
intermédiaire consiste à utiliser des modules Qubino/NodOn Zigbee pour les zones critiques et le DIY ailleurs.

### Régulation : Versatile Thermostat (VTherm)

- Sources : [github.com/jmcollin78/versatile_thermostat](https://github.com/jmcollin78/versatile_thermostat) · [documentation des algorithmes](https://raw.githubusercontent.com/jmcollin78/versatile_thermostat/main/documentation/en/algorithms.md) · [Auto-TPI](https://raw.githubusercontent.com/jmcollin78/versatile_thermostat/main/documentation/en/feature-autotpi.md) · [over_switch](https://raw.githubusercontent.com/jmcollin78/versatile_thermostat/main/documentation/en/over-switch.md) · [fil du forum HA](https://community.home-assistant.io/t/versatile-thermostat-a-full-feature-thermostat-energy-door-window-presence-motion-preset-management/546761)
- Licence : MIT (voir le dépôt). Installation par HACS. **Très actif** : la version 10.0 introduit un mécanisme de plugins, et une version récente exige HA 2026.03 ou plus.
- **Opérationnel** : types `over_switch` (notre cas), `over_valve`, `over_climate` ; presets (frost, eco, comfort, boost, et variantes « absence ») ; détection d'ouverture par capteur ou automatique (pente de température) ; présence et mouvement ; **délestage** par capteur de puissance maison + puissance max ; « central configuration » ; estimation de l'énergie consommée si la puissance du radiateur est saisie.
- **Algorithme TPI** : taux de marche = `coef_int × (consigne − T_int) + coef_ext × (consigne − T_ext)`, borné entre 0 et 1, appliqué sur un cycle (par défaut 5 min). Valeurs par défaut : `coef_int = 0,6` et `coef_ext = 0,01`.
- **Auto-TPI** (récent, à considérer comme **expérimental**) : apprend `K_int` et `K_ext` par pièce lors de sessions d'apprentissage. Conçu en priorité pour les équipements tout-ou-rien, donc pour notre cas.
- **Limite** : VTherm ne propose pas « l'optimal start » (anticipation calculée de la relance). Je le complète par une automatisation (`homeassistant/packages/chauffage.yaml`).

**Mode d'emploi recommandé avec le fil pilote :** thermostat du radiateur réglé **haut**
(par exemple 23-24 °C, il sert alors de limiteur de sécurité), VTherm `over_switch` commande un
interrupteur ESPHome « Zone N chauffe » (marche = Confort, arrêt = Hors-gel). Le radiateur
devient un actionneur tout-ou-rien piloté par le TPI, avec ses protections d'origine intactes.

---

## 1.3 Capteurs de température

| Solution | Sources | Coût unitaire* | Autonomie | Avantages | Limites |
|---|---|---|---|---|---|
| **Xiaomi LYWSD03MMC + firmware pvvx en BTHome v2** | [pvvx/ATC_MiThermometer](https://github.com/pvvx/ATC_MiThermometer) · [ESPHome](https://esphome.io/components/sensor/atc_mithermometer/) · [guide](https://hackmd.io/@EnderDragonEP/ATC_Firmware_on_LYWSD03MMC) | 4-7 € | Environ 1 an sur CR2032 (selon l'intervalle) | Écran, local, chiffrement par bindkey possible, intégration BTHome native dans HA | **Éviter la révision matérielle B1.6 (depuis 2025-03)** : consommation élevée, écran peu contrasté (README pvvx). Le format ATC1441 est déprécié au profit de BTHome v2 |
| Sonoff SNZB-02D / Aqara | Zigbee2MQTT | 10-20 € | 1 an et plus | Maillage Zigbee, très répandu | Coordinateur Zigbee nécessaire, plus cher |
| **ESP32-C3 + SHT40 (DIY, USB)** | `esphome/capteur-piece-usb.yaml` | 6-9 € | Secteur USB | Précis, peut aussi servir de proxy BLE | Alimentation USB permanente, auto-échauffement à soigner (sonde éloignée) |
| ESP32 + SHT31 sur piles en deep-sleep | ESPHome `deep_sleep` | 8-12 € | Quelques mois | DIY total | Peu pratique, Wi-Fi gourmand |

\* Prix AliExpress constatés couramment, à revérifier.

**Choix : LYWSD03MMC (révision ≠ B1.6) en BTHome v2 chiffré**, relevés par **2 proxys BLE ESPHome**.
Option : l'ESP-Pilot-8 lui-même peut lire les capteurs en BLE pour une régulation locale de secours (voir doc 3).

---

## 1.4 Mesure d'énergie (Linky à 20 m)

| Solution | Sources | Maturité | Pour / contre |
|---|---|---|---|
| **Câble TIC (I1/I2) tiré jusqu'à la maison + interface ESPHome** | [ESPHome teleinfo](https://esphome.io/components/sensor/teleinfo/) · [docs Enedis](https://enedis.fr/media/2035/download) · [fil HACF « Linky mode standard »](https://forum.hacf.fr/t/esphome-linky-mode-standard/9432) | Opérationnel | Enedis admet un bus de **500 m maximum** ; paire torsadée écrantée 0,5 mm (câble téléphonique), **version armée si enterré**. 20 m ne posent pas de problème. Totalement local, aucune pile. Il faut un fourreau libre entre compteur et maison |
| **LiXee ZLinky_TIC** (Zigbee, alimenté par la TIC) | [zigbee2mqtt.io](https://www.zigbee2mqtt.io/devices/ZLinky_TIC.html) · [domadoo](https://www.domadoo.fr/fr/eco-energie/7492-lixee-module-tic-vers-zigbee-30-pour-compteur-linky-v2-v4000-0014-3770014375179.html) | Opérationnel | Aucun câble à tirer. Appareil Zigbee « end device » : à 20 m il faudra **un routeur Zigbee** (prise connectée) en limite de propriété ou une antenne externe. **Incompatible avec les Linky à port USB en façade** (Iskra/Itron/Landis+Gyr). Données plus complètes avec Zigbee2MQTT qu'avec ZHA |
| ESP32 + LoRa au compteur | DIY | Expérimental | Il faut une alimentation au compteur (la TIC fournit peu de puissance). Complexe pour un gain faible face au câble |
| **Denky D4** | [hallard/Denky-D4](https://github.com/hallard/Denky-D4) | Opérationnel | ESP32 + TIC prêt à l'emploi, posé côté maison au bout du câble TIC |
| hekmon/linkytic (intégration HA, série USB) | [github.com/hekmon/linkytic](https://github.com/hekmon/linkytic) | Opérationnel | Si l'on préfère un adaptateur USB-TIC sur le Raspberry Pi |

Mode **standard** (9600 bauds) recommandé : il donne plus d'étiquettes (tarif en cours,
registre de statut STGE avec couleur Tempo). Le compteur sort en **historique par défaut** :
le passage en standard se demande au fournisseur. Vérifiez le mode actuel en faisant défiler l'écran du Linky.

**Mesures au tableau (sous-comptage) :**

| Solution | Usage | Notes |
|---|---|---|
| Compteur Modbus RS485 monophasé (type Eastron SDM120M) + ESPHome `sdm_meter` | Green'Up, chauffage | Compteur certifié MID, très fiable, 1 module DIN |
| **Shelly Pro EM-50** (2 voies, monophasé) | Green'Up + chauffage | API locale (HTTP RPC, WebSocket, MQTT, Modbus TCP) ([us.shelly.com](https://us.shelly.com/products/shelly-pro-em-50)). Prix constaté autour de 120 $ |
| Shelly Pro 3EM | Triphasé ou 3 circuits | API locale, Ethernet, **sans relais**, environ 116 € TTC constatés ([doc Shelly](https://www.shelly.com/fr/blogs/documentation/shelly-pro-3em)) |
| Carte ATM90E32 (par ex. CircuitSetup 6 voies) + ESPHome | Par circuit | DIY avec pinces, très flexible, calibration nécessaire |

---

## 1.5 Peugeot e-208 (plate-forme e-CMP)

### Accès par l'API Stellantis (cloud)

| Projet | Sources | Licence | Activité | Fonctions vérifiées | Limites |
|---|---|---|---|---|---|
| **Stellantis Vehicles** (andreadegiovine) | [GitHub](https://github.com/andreadegiovine/homeassistant-stellantis-vehicles) · [forum HA](https://community.home-assistant.io/t/stellantis-vehicles-peugeot-citroen-ds-opel-vauxhall-integration-homeassistant/838675) | MIT | **Très actif** (version 2026.9.1) | SOC, autonomie, état de charge, **démarrage/arrêt de charge, limite de charge**, préconditionnement, klaxon. HACS | Utilise les identifiants de l'application mobile (pas d'API B2C officielle). Ré-authentification ponctuelle (rapports d'environ 2 fois par mois), dépendance totale au cloud |
| **PSA Car Controller** (flobz) | [GitHub](https://github.com/flobz/psa_car_controller) · [FAQ](https://raw.githubusercontent.com/flobz/psa_car_controller/master/FAQ.md) | GPL-3.0 (à confirmer) | **Peu actif** (dernière mise à jour confirmée : sept. 2024). Ruptures liées aux changements d'API (issue #733) | Historique de charges, statistiques, démarrage/arrêt, limite de charge, préconditionnement. Testé par l'auteur sur e-208 | **Remplacé dans les faits par Stellantis Vehicles** pour HA |
| **evcc**, véhicule « peugeot » | [docs.evcc.io](https://docs.evcc.io/fr/vehicles/peugeot) | MIT | Très actif | Lecture du SOC (rafraîchissement 15 min par défaut), jetons via `evcc token` | evcc a besoin d'un **chargeur pilotable** : la Green'Up mode 2 ne l'est pas (voir doc 2) |

### Accès local (OBD2 / CAN)

| Projet | Sources | Maturité pour e-208 | Remarques |
|---|---|---|---|
| **WiCAN / WiCAN Pro** (MeatPi) | [wican-fw](https://github.com/meatpiHQ/wican-fw) · [exemple SoC vers HA](https://github.com/meatpiHQ/wican-fw/wiki/EV-Battery-SoC-in-Home-Assistant-%E2%80%90-Example) · [Mouser](https://www.mouser.in/en/new/meatpi/meatpi-wican-pro-scanner/) | **Expérimental** | Matériel et firmware ouverts, ESP32, MQTT, auto-discovery HA, intégration HACS officielle. **Pas de profil e-208 officiel trouvé**, mais un tutoriel allemand décrit la lecture SOC/SOH d'une 208e avec WiCAN ([GoingElectric](https://www.goingelectric.de/forum/viewtopic.php?f=325&p=1485894)) |
| PIDs e-208 connus | [composant ESPHome BLE ELM327](https://community.home-assistant.io/t/custom-esphome-component-for-ble-elm327-obd2/1011293) | Expérimental | Exemple communautaire : **SOC = PID D410, SOH = PID D860** (à valider sur votre véhicule, l'en-tête UDS / l'ECU cible doit être confirmé) |
| **ABRP** (référence) | [ABRP](https://abrp.featurebase.app/p/connected-obd-soc-is-going-up-down-every-few-seconds) | Opérationnel | ABRP a ajouté le support OBD des 208/2008. Des SOC instables sont signalés sur les e-208 51 kWh 2024+ |
| **OBDb** | [github.com/OBDb](https://github.com/OBDb) | Théorique pour e-208 | Aucun jeu de signaux e-208 trouvé |
| **OVMS** | [openvehicles.com/node/2505](https://www.openvehicles.com/node/2505) · [liste ovmsdev](https://lists.openvehicles.com/archives/list/ovmsdev@lists.openvehicles.com/message/TJW2WUUJI2LLABVPHN3ORCJ3P6ICQTED) | **Théorique** | Pas de module véhicule e-CMP. Le module Fiat e-Doblo (plate-forme différente) est la base la plus proche |
| **PSA-RE** (prototux) | [github.com/prototux/PSA-RE](https://github.com/prototux/PSA-RE) | Théorique | Rétro-ingénierie de l'architecture électronique PSA, actif (mars 2026). Base documentaire, pas un outil |
| Battery-Emulator | [wiki e-CMP](https://github-wiki-see.page/m/dalathegreat/Battery-Emulator/wiki/Battery:-Stellantis-eCMP-(Citroen,-DS,-Opel,-Peugeot)) | Opérationnel (autre usage) | Décode la batterie e-CMP **hors véhicule** (seconde vie) : précieux pour les trames batterie |
| evDash | — | Introuvable pour e-208 | Aucune preuve de support e-208 trouvée |

### Limite de charge native

D'après le communiqué Peugeot d'avril 2025 relayé par [heise](https://heise.de/-10346154) et
[ArenaEV](https://www.arenaev.com/peugeot_e208_gets_a_range_upgrade_and_a_couple_of_new_features-news-4578.php),
les **e-208 mises à jour en 2025** proposent « limiter la charge à 80 % » en **AC**. Les
modèles antérieurs n'ont **pas** de limite native ([forum Peugeot](https://www.forum-peugeot.com/Forum/threads/fonction-de-limitation-%C3%A0-80-de-charge-sur-e-208.139194/latest)) :
la limite doit alors venir de l'API (Stellantis Vehicles) ou d'une coupure côté alimentation.
**→ L'année-modèle de votre voiture conditionne l'architecture de recharge.**

### Green'Up

Legrand annonce jusqu'à **16 A / 3,7 kW** « sous conditions », avec un repli à 2,3 kW
([Legrand](https://assets.legrand.com/pim/DOCUMENT/MM224004_Green-UP_BasseDef.pdf), [Automobile Propre](https://www.automobile-propre.com/dossiers/prise-greenup-voiture-electrique/)).
D'autres sources indiquent 3,2 kW : **mesurez-le** avec le sous-compteur. Le chargeur embarqué
de l'e-208 (7,4 ou 11 kW selon la version) n'est pas le facteur limitant.
Une recharge 20 → 80 % d'une batterie de 50 kWh brute (environ 46 kWh utiles) représente environ 27,6 kWh dans la batterie, soit environ 31,7 kWh au compteur (rendement d'environ 87 %) et **environ 9 à 10 h à 3,2-3,5 kW** : cela dépasse une plage d'heures creuses de 8 h. On peut viser 75 %, charger plus souvent, ou utiliser deux plages HC. (Calcul automatisé dans `outils/verifier_inventaire.py`.)
28 kWh, soit environ 8 h à 3,5 kW pertes comprises : **elle tient dans une plage d'heures creuses de 8 h**.

---

## 1.6 Infrastructure logicielle

- **Home Assistant** : seuls **Home Assistant OS** et **Home Assistant Container** restent des
  méthodes supportées depuis la dépréciation de Core et Supervised en 2025 ([blog HA](https://home-assistant.io/blog/2025/05/22/deprecating-core-and-supervised-installation-methods-and-32-bit-systems/)).
  **Kubernetes n'est pas une méthode officielle** (simple [demande de fonctionnalité](https://community.home-assistant.io/t/native-kubernetes-deployment-support-for-home-assistant/899759)).
  Il est possible d'exécuter le conteneur dans Kubernetes, mais sans add-ons, sans sauvegardes intégrées et
  avec les difficultés de découverte mDNS/BLE propres à Kubernetes. Proxmox fait l'objet d'une [page officielle](https://www.home-assistant.io/installation/proxmox).
- **ESPHome**, **Mosquitto**, **Zigbee2MQTT**, **InfluxDB**, **Grafana**, **Node-RED** : opérationnels, disponibles en add-ons HAOS ou en conteneurs.
- **Tempo** : la couleur du jour suivant est disponible localement dans le registre STGE de la TIC
  (mode standard) et par l'intégration HACS [hekmon/rtetempo](https://github.com/hekmon/rtetempo) (API RTE, cloud). La TIC suffit pour une solution locale.
