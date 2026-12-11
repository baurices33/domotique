# Registre des décisions d'architecture (ADR)

Format : une décision par fichier, numérotée et jamais réécrite. Pour la changer, on crée
une nouvelle ADR qui la « remplace ».
Statuts : **Proposée** (en attente des données P0), **Acceptée**, **Rejetée**, **Remplacée par ADR-xxxx**.

| N° | Décision | Statut | Dépend de |
|---|---|---|---|
| [0001](0001-home-assistant-os-vm-proxmox.md) | Home Assistant OS en VM Proxmox ; Kubernetes pour les services non critiques | Acceptée | — |
| [0002](0002-chauffage-fail-safe-fil-pilote.md) | Le chauffage ne dépend d'aucun serveur (fail-safe Confort + secours local) | Acceptée | — |
| [0003](0003-regulation-versatile-thermostat.md) | Régulation par Versatile Thermostat `over_switch`, thermostat d'origine en limiteur | Acceptée | — |
| [0004](0004-capteurs-bthome-pvvx.md) | Capteurs LYWSD03MMC + pvvx en BTHome v2 chiffré, 2 proxys BLE | Acceptée | — |
| [0005](0005-esp32-ethernet-poe-iso.md) | ESP-Pilot-8 sur Olimex ESP32-POE-ISO en Ethernet | Proposée | Ethernet au tableau |
| [0006](0006-mesure-linky.md) | Mesure globale : TIC filaire, sinon ZLinky | Proposée | Fourreau, modèle de Linky |
| [0007](0007-strategie-arret-recharge.md) | Arrêt de recharge : limite native > API Stellantis > contacteur | Proposée | Année-modèle de l'e-208 |
| [0008](0008-esp-pilot-8-diy-vs-commercial.md) | ESP-Pilot-8 en DIY, avec contrôle pro (alternative : modules certifiés) | Proposée | Avis de l'électricien, phase(s) |
| [0009](0009-sous-comptage.md) | Sous-comptage Green'Up (+ chauffage) | Proposée | Place au tableau, budget |
