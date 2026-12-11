# 2. Faisabilité et architecture cible

## 2.1 Faisabilité par sous-projet

| Sous-projet | Faisabilité | Niveau | Risque principal |
|---|---|---|---|
| Pilotage fil pilote 8 zones | **Élevée** : technique éprouvée | Opérationnel (DIY) | Conformité de l'équipement secteur DIY → validation professionnelle |
| Régulation pièce par pièce (VTherm) | Élevée | Opérationnel | Réglage TPI par pièce (Auto-TPI en aide) |
| Capteurs BLE BTHome | Élevée | Opérationnel | Révision matérielle B1.6 à éviter, portée BLE |
| Mesure globale Linky (TIC filaire) | Élevée | Opérationnel | Passage d'un câble de 20 m (fourreau) |
| Sous-comptage (Green'Up, chauffage) | Élevée | Opérationnel | Intervention dans le tableau → électricien |
| e-208 par l'API Stellantis | Moyenne | Opérationnel mais **fragile** | Dépendance cloud, ré-authentifications |
| e-208 en local (OBD/WiCAN) | Moyenne à faible | **Expérimental** | PIDs à valider, mise en veille du véhicule, batterie 12 V |
| Arrêt de charge sans cloud | Selon l'année-modèle | Opérationnel si limite native (2025+), sinon coupure d'alimentation | Coupure en charge : matériel adapté et validation obligatoires |
| Délestage dynamique | Élevée | Opérationnel | Bonne mesure de puissance en temps réel |

**Verdict :** le projet est réalisable pour un budget de base de 250 à 350 €, à condition
de (1) réutiliser la carte Fil_Pilote ou de s'en inspirer, (2) tirer la TIC en filaire et
(3) accepter l'API Stellantis pour la voiture en attendant une solution OBD locale validée.

## 2.2 Architecture d'ensemble

```mermaid
flowchart LR
  subgraph EXT[Extérieur, environ 20 m]
    LINKY[Compteur Linky<br/>bornes TIC I1/I2]
  end
  subgraph TAB[Tableau électrique]
    PILOT[ESP-Pilot-8<br/>ESP32 Ethernet<br/>16 optotriacs]
    TICGW[Passerelle TIC<br/>ESP32 / Denky D4]
    SUB[Sous-compteurs<br/>Green'Up + chauffage<br/>Modbus ou Shelly]
    CT[Contacteur Green'Up<br/>option, validé pro]
  end
  subgraph PIECES[8 pièces]
    BLE[8 × LYWSD03MMC<br/>BTHome v2 chiffré]
    RAD[8 radiateurs<br/>thermostat d'origine]
  end
  PROXY[2 × proxy BLE ESP32]
  subgraph SRV[Proxmox]
    HA[VM Home Assistant OS<br/>ESPHome · Mosquitto · VTherm<br/>Stellantis Vehicles]
  end
  subgraph K8S[Kubernetes]
    INFLUX[InfluxDB 2]
    GRAF[Grafana]
    EVCC[evcc, phase PV]
  end
  CAR[Peugeot e-208]
  CLOUD[(Cloud Stellantis)]
  WICAN[WiCAN, option]

  LINKY -- câble TIC paire torsadée --> TICGW
  PILOT -- fil pilote 230 V --> RAD
  BLE -. BLE .-> PROXY
  PROXY -- Wi-Fi API ESPHome --> HA
  PILOT -- Ethernet API ESPHome --> HA
  TICGW -- Ethernet/Wi-Fi --> HA
  SUB -- Modbus/HTTP --> HA
  HA -- statistiques --> INFLUX --> GRAF
  HA <-- HTTPS --> CLOUD <--> CAR
  CAR -. OBD .- WICAN -. MQTT .-> HA
  HA --> CT
```

### Segmentation réseau

```mermaid
flowchart TB
  INTERNET((Internet)) --- FW[Pare-feu / routeur<br/>OPNsense, pfSense ou équivalent]
  FW --- LAN[VLAN 10 LAN<br/>postes]
  FW --- SRVV[VLAN 20 Serveurs<br/>Proxmox, K8s, HA]
  FW --- IOT[VLAN 30 IoT<br/>ESP32, Shelly, WiCAN<br/>pas d'accès Internet]
  FW --- GUEST[VLAN 40 Invités]
```

Règles de flux :

- IoT → Serveurs : **uniquement** vers HA (6053/tcp n'est pas nécessaire dans ce sens : c'est HA qui se connecte aux ESP), MQTT 8883/1883 vers Mosquitto, NTP vers le routeur, DNS vers le routeur.
- Serveurs → IoT : HA vers ESPHome 6053/tcp, OTA 3232/tcp, Shelly 80/tcp.
- IoT → Internet : **interdit** (exception temporaire pour la mise à jour d'un firmware Shelly).
- mDNS entre VLAN : relais mDNS (Avahi reflector) ou ajout manuel des appareils par IP dans HA.
- HA → Internet : sortant seulement (cloud Stellantis, mises à jour, HACS). Accès distant par **VPN WireGuard/Tailscale**, sans port ouvert.

## 2.3 Choix d'hébergement : comparaison

| Critère | **A. HAOS en VM Proxmox** (recommandé) | B. HA Container dans Kubernetes | C. HAOS sur Raspberry Pi |
|---|---|---|---|
| Support officiel | Oui | Conteneur oui, Kubernetes non | Oui |
| Add-ons (ESPHome, Mosquitto, Z2M) | Oui, en un clic | Non : tout redéployer soi-même | Oui |
| Sauvegardes | Intégrées + snapshot Proxmox / PBS | À construire (volumes + base) | Intégrées |
| BLE / USB (dongle Zigbee) | Passthrough USB simple | Difficile (nœud dédié, privilégié) | Natif |
| mDNS / découverte | OK (pont réseau) | Nécessite `hostNetwork` | OK |
| GitOps | Partiel (config dans Git, add-on Git pull) | Complet (Flux/Argo) | Partiel |
| Résilience | HA de Proxmox si cluster, sinon restauration rapide | Replanification automatique (mais un seul replica, état local) | Point de défaillance unique |
| Complexité | Faible | **Élevée** | Faible |

**Décision :** HAOS en VM Proxmox pour le cœur domotique (HA, ESPHome, Mosquitto,
éventuellement Zigbee2MQTT). Kubernetes pour les services **non critiques et volumineux**
(InfluxDB, Grafana, evcc, Node-RED si besoin). Le Raspberry Pi sert de **plan B à froid** :
carte SD avec HAOS prête et sauvegarde restaurable en moins de 30 minutes, ou hôte pour
une passerelle TIC USB.

## 2.4 Chaîne de commande du chauffage et modes dégradés

```mermaid
flowchart TD
  S[Capteur BLE pièce] --> VT[VTherm TPI<br/>dans HA]
  P[Programmation / mode maison] --> VT
  W[Fenêtre, présence, T° ext.] --> VT
  D[Délestage : puissance Linky] --> VT
  VT -- switch Zone N chauffe --> E[ESP-Pilot-8]
  E -- ordre fil pilote --> R[Radiateur<br/>thermostat d'origine = limiteur]
```

| Panne | Comportement | Confort |
|---|---|---|
| Internet coupé | Aucun impact sur le chauffage. e-208 : plus de SOC par le cloud, la recharge continue selon le dernier ordre | ✔ |
| Wi-Fi coupé | Capteurs BLE perdus (proxys Wi-Fi). VTherm passe en sécurité (« safety mode » : taux de marche réduit configurable) | ≈ |
| HA / Proxmox / Kubernetes arrêtés | ESP-Pilot-8 détecte l'absence de l'API (15 min) et applique un **programme local** (Confort 6 h-22 h, Éco la nuit, selon l'horloge SNTP/RTC) | ≈ |
| Réseau entier coupé + ESP redémarré sans horloge | Mode secours configuré (par défaut **Confort** : thermostats d'origine) | ≈ |
| ESP-Pilot-8 en panne / non alimenté | Aucun signal = **Confort** sur thermostats d'origine | ✔ |
| Défaut d'un optotriac (court-circuit) | Ordre bloqué (Éco ou Hors-gel ou Arrêt sur une zone). Détectable par la boucle de retour (option) ou par la température. Interrupteur de bypass par zone | ⚠ |

## 2.5 Recharge de l'e-208 : stratégie

```mermaid
flowchart TD
  A[Voiture branchée] --> B{Heures creuses ?<br/>Tempo rouge ?}
  B -- non --> W[Attendre<br/>charge différée intégrée à la voiture<br/>ou arrêt via API]
  B -- oui --> C[Charge]
  C --> E{SOC ≥ limite ?}
  E -- oui --> F[Arrêt : 1) limite native 2025+ 2) API Stellantis 3) contacteur validé]
  C --> G{Puissance maison > seuil ?}
  G -- oui --> H[Délestage : chauffage d'abord en Confort −2/Éco,<br/>puis pause de la recharge]
```

Hiérarchie des moyens d'arrêt, du plus propre au plus brutal :

1. **Fonctions intégrées à la voiture** (sans cloud) : charge différée programmée dans l'écran de bord pour caler
   le début sur les heures creuses ; limite 80 % AC sur les modèles 2025+.
2. **API Stellantis** (intégration Stellantis Vehicles) : arrêt/reprise de la charge et limite personnalisée de 50 à 100 %.
3. **Coupure d'alimentation de la Green'Up** par un contacteur modulaire adapté (catégorie AC-1/AC-7a,
   ≥ 25 A, calibre cohérent avec le disjoncteur et le différentiel type A/F existants), commandé
   par une bobine 230 V via un relais de faible puissance. **Uniquement après validation par un électricien**, et
   à n'utiliser qu'en secours : certaines voitures passent en défaut après une coupure en charge et
   ne reprennent pas seules. À tester avec le câble mode 2 Legrand d'origine.
4. **Long terme (option)** : une borne mode 3 pilotable localement (OCPP, Modbus ou EVSE ouverte) rendrait
   evcc pleinement utile avec le photovoltaïque. Pas nécessaire au départ.

Données locales : WiCAN branché sur l'OBD n'est à envisager qu'après validation des PIDs (D410/D860)
et mesure de l'impact sur la batterie 12 V (réveil du véhicule).

## 2.6 Flux de données et stockage

- **Recorder HA** (SQLite par défaut, ou MariaDB) : 10 à 30 jours de détail, statistiques long terme natives (tableau Énergie).
- **InfluxDB 2** (Kubernetes) : historique illimité, intégration `influxdb` de HA en push, avec filtre d'entités.
- **Grafana** : analyses (comparaisons annuelles, signature thermique kWh ↔ degrés-jours unifiés).
- Pour de futurs modèles prédictifs (inertie, consommation) : export Parquet hebdomadaire depuis InfluxDB vers un notebook ou un job Kubernetes.

## 2.7 GitOps, secrets et sauvegardes

| Élément | Outil | Emplacement |
|---|---|---|
| Configuration HA (packages, dashboards) | Git + add-on « Studio Code Server » ou `git pull` | ce dépôt, dossier `homeassistant/` |
| Firmwares ESPHome | Git + tableau de bord ESPHome | dossier `esphome/` |
| Manifests Kubernetes | Flux CD ou Argo CD | dossier `infra/kubernetes/` |
| Secrets HA / ESPHome | `secrets.yaml` **hors Git** (`.gitignore`), sauvegardés dans un coffre (Vaultwarden/KeePassXC) | — |
| Secrets Kubernetes | **SOPS + age** (chiffrés dans Git) ou External Secrets | `*.sops.yaml` |
| Sauvegarde HA | Sauvegarde intégrée quotidienne, chiffrée, vers partage SMB/NFS + copie hors site | NAS |
| Sauvegarde VM | vzdump / Proxmox Backup Server quotidien, rétention 7 j / 4 sem / 6 mois | PBS |
| InfluxDB | `influx backup` en CronJob | PVC + copie hors site |

## 2.8 Supervision

- Entités de diagnostic ESPHome (`uptime`, `status`, IP, signal) + automatisation « appareil hors ligne depuis plus de 10 min ».
- Batterie des capteurs BTHome < 20 % → notification.
- Âge de la dernière mesure de chaque capteur > 30 min → alerte et VTherm en mode sécurité.
- Uptime Kuma (Kubernetes) pour HA, MQTT, InfluxDB et Grafana.
- Température dans le boîtier ESP-Pilot-8 (capteur SHT40 interne) avec alerte au-delà de 50 °C.
