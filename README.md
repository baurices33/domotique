# Maison-Énergie : gestion énergétique et domotique open source

Home Assistant · ESPHome · ESP32 · fil pilote 8 zones · Linky TIC · Peugeot e-208 · Proxmox / Kubernetes

> État : **phase P0, inventaire et décisions, en cours** (décembre 2026).
> → Commencer par [docs/p0-inventaire.md](docs/p0-inventaire.md), puis `python3 outils/verifier_inventaire.py`.
> Rien dans ce dépôt n'est un équipement secteur validé. Toute partie raccordée au 230 V
> (ESP-Pilot-8, commande Green'Up) doit être vérifiée par un électricien qualifié avant
> d'être raccordée au tableau (voir `docs/04-securite-fiabilite.md`).

## Sommaire

| # | Document | Contenu |
|---|----------|---------|
| 1 | [docs/01-etat-de-l-art.md](docs/01-etat-de-l-art.md) | Projets communautaires et produits du commerce, vérifiés ou non, avec sources |
| 2 | [docs/02-architecture.md](docs/02-architecture.md) | Faisabilité, architecture cible, schémas, choix argumentés |
| 3 | [docs/03-esp-pilot-8.md](docs/03-esp-pilot-8.md) | Cahier des charges, schéma de principe et nomenclature du contrôleur 8 zones |
| 4 | [docs/04-securite-fiabilite.md](docs/04-securite-fiabilite.md) | Isolation, normes, AMDEC, modes dégradés, cybersécurité |
| 5 | [docs/05-budget-roi.md](docs/05-budget-roi.md) | Budget révisé (base / complète / commercial) et retour sur investissement |
| 6 | [docs/06-feuille-de-route.md](docs/06-feuille-de-route.md) | Phases, prototypage progressif, tests, maintenance |
| 7 | [docs/07-questions-ouvertes.md](docs/07-questions-ouvertes.md) | Informations manquantes à fournir avant la conception secteur |
| P0 | [docs/p0-inventaire.md](docs/p0-inventaire.md) · [rapport](docs/p0-rapport.md) | Guide de relevé, tâches, rapport généré |
| ADR | [docs/decisions/](docs/decisions/README.md) | Registre des décisions d'architecture |

## Fichiers exploitables

```
esphome/
  esp-pilot-8.yaml          contrôleur 8 zones, 6 ordres, mode dégradé, voyants, boutons
  common/zone.yaml          paquet générique d'une zone (inclus 8 fois)
  linky-tic.yaml            passerelle téléinformation Linky (mode standard ou historique)
  ble-proxy.yaml            proxy Bluetooth ESP32 pour les capteurs BTHome
  capteur-piece-usb.yaml    capteur DIY ESP32-C3 + SHT40 alimenté en USB
  secrets.example.yaml
homeassistant/
  packages/chauffage.yaml   modes de la maison, programmation, anticipation, fenêtres
  packages/e208.yaml        limite de charge, coût, temps restant, anomalies, notifications
  packages/energie.yaml     compteurs HP/HC/Tempo, coûts, délestage
  dashboards/maison.yaml    tableau de bord (cartes natives, sans dépendance HACS)
infra/
  proxmox/                  création de la VM Home Assistant OS, sauvegardes
  kubernetes/               InfluxDB, Grafana, evcc (optionnel), NetworkPolicy, SOPS
inventaire/                 relevés de la phase P0 (installation, radiateurs, véhicule, infra)
outils/verifier_inventaire.py  contrôle de complétude et décisions déduites
.github/workflows/          CI : ESPHome (config + compilation), yamllint, gitleaks
hardware/
  esp-pilot-8/              schéma de principe, nomenclature (BOM), procédure de test
  impression-3d/            supports de capteurs et capots en OpenSCAD (basse tension uniquement)
```

## Principes directeurs

1. **Le chauffage ne dépend d'aucun serveur.** En l'absence de signal fil pilote, un
   radiateur passe en Confort et régule avec son propre thermostat. ESP-Pilot-8
   applique en plus un programme local si Home Assistant ne répond plus.
2. **Local d'abord.** TIC filaire, BLE/BTHome, ESPHome API, MQTT local. Le cloud
   Stellantis n'est utilisé que pour la voiture, faute d'alternative locale mûre, et
   les automatismes doivent continuer de fonctionner sans lui.
3. **Réutiliser avant de concevoir.** Versatile Thermostat pour la régulation,
   composant `teleinfo` officiel d'ESPHome, firmware pvvx pour les capteurs, intégration
   Stellantis Vehicles pour la voiture.
4. **Le mesuré et l'estimé sont toujours distingués** (suffixes `_mesure` / `_estime`).

## Démarrage rapide

```yaml
# configuration.yaml de Home Assistant
homeassistant:
  packages: !include_dir_named packages     # copier homeassistant/packages/ dans /config/packages/

influxdb:                                    # export long terme vers InfluxDB (Kubernetes)
  api_version: 2
  host: influxdb.maison.lan
  port: 8086
  ssl: false
  token: !secret influxdb_token
  organization: maison
  bucket: homeassistant
  include:
    entity_globs: ["sensor.linky_*", "sensor.greenup_*", "sensor.e208_*", "climate.*", "sensor.*temperature*"]
```

Les configurations ESPHome ont été validées avec `esphome config` (ESPHome 2026.11.3).
La compilation complète n'a pas encore été faite : elle reste à lancer sur votre poste
(`esphome compile esphome/esp-pilot-8.yaml`). Les packages Home Assistant n'ont été vérifiés
que pour la syntaxe YAML : lancer « Vérifier la configuration » dans HA après avoir adapté les
entités marquées `À ADAPTER`.
