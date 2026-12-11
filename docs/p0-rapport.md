# Rapport de phase P0 (généré par outils/verifier_inventaire.py)

## Informations manquantes

| Information | Où la saisir | Bloque |
|---|---|---|
| Puissance souscrite | `inventaire/installation.yaml` → `contrat.puissance_souscrite_kva` | P9 délestage |
| Option tarifaire | `inventaire/installation.yaml` → `contrat.option_tarifaire` | P7/P9 |
| Monophasé / triphasé | `inventaire/installation.yaml` → `reseau.type` | P5 conception 230 V |
| Mode TIC du Linky | `inventaire/installation.yaml` → `linky.mode_tic` | P2 |
| Linky à port USB ? | `inventaire/installation.yaml` → `linky.modele_port_usb_facade` | P2 |
| Fourreau vers le Linky | `inventaire/installation.yaml` → `linky.fourreau_libre` | P2 |
| Modules libres au tableau | `inventaire/installation.yaml` → `tableau.modules_libres` | P5 conception 230 V |
| Ethernet au tableau | `inventaire/installation.yaml` → `tableau.ethernet_au_tableau` | P3 choix ESP32 |
| Fils pilotes repérés | `inventaire/installation.yaml` → `tableau.fils_pilotes_reperes` | P5 conception 230 V |
| Type de différentiel Green'Up | `inventaire/installation.yaml` → `greenup.differentiel_type` | P7 |
| Année-modèle e-208 | `inventaire/vehicule.yaml` → `vehicule.annee_modele` | P7 stratégie de recharge |
| Capacité batterie | `inventaire/vehicule.yaml` → `vehicule.batterie_kwh_brut` | P7 |
| Limite 80 % native | `inventaire/vehicule.yaml` → `vehicule.limite_80_native_presente` | P7 stratégie de recharge |
| Services connectés actifs | `inventaire/vehicule.yaml` → `vehicule.services_connectes_actifs` | P7 |
| Version Proxmox | `inventaire/infrastructure.yaml` → `proxmox.version` | P1 |
| NetworkPolicy supportées | `inventaire/infrastructure.yaml` → `kubernetes.cni_networkpolicy` | P1 |
| URL du dépôt Git distant | `inventaire/infrastructure.yaml` → `git.url_depot` | P1 |
| Zone 1 (Salon) : puissance_w | `inventaire/radiateurs.yaml` | P6 délestage/énergie estimée |
| Zone 1 (Salon) : ordres | `inventaire/radiateurs.yaml` | P4 tests |
| Zone 1 (Salon) : technologie | `inventaire/radiateurs.yaml` | P6 réglage TPI |
| Zone 1 (Salon) : marque | `inventaire/radiateurs.yaml` | P4 |
| Zone 2 (Cuisine) : puissance_w | `inventaire/radiateurs.yaml` | P6 délestage/énergie estimée |
| Zone 2 (Cuisine) : ordres | `inventaire/radiateurs.yaml` | P4 tests |
| Zone 2 (Cuisine) : technologie | `inventaire/radiateurs.yaml` | P6 réglage TPI |
| Zone 2 (Cuisine) : marque | `inventaire/radiateurs.yaml` | P4 |
| Zone 3 (Chambre 1) : puissance_w | `inventaire/radiateurs.yaml` | P6 délestage/énergie estimée |
| Zone 3 (Chambre 1) : ordres | `inventaire/radiateurs.yaml` | P4 tests |
| Zone 3 (Chambre 1) : technologie | `inventaire/radiateurs.yaml` | P6 réglage TPI |
| Zone 3 (Chambre 1) : marque | `inventaire/radiateurs.yaml` | P4 |
| Zone 4 (Chambre 2) : puissance_w | `inventaire/radiateurs.yaml` | P6 délestage/énergie estimée |
| Zone 4 (Chambre 2) : ordres | `inventaire/radiateurs.yaml` | P4 tests |
| Zone 4 (Chambre 2) : technologie | `inventaire/radiateurs.yaml` | P6 réglage TPI |
| Zone 4 (Chambre 2) : marque | `inventaire/radiateurs.yaml` | P4 |
| Zone 5 (Chambre 3) : puissance_w | `inventaire/radiateurs.yaml` | P6 délestage/énergie estimée |
| Zone 5 (Chambre 3) : ordres | `inventaire/radiateurs.yaml` | P4 tests |
| Zone 5 (Chambre 3) : technologie | `inventaire/radiateurs.yaml` | P6 réglage TPI |
| Zone 5 (Chambre 3) : marque | `inventaire/radiateurs.yaml` | P4 |
| Zone 6 (Bureau) : puissance_w | `inventaire/radiateurs.yaml` | P6 délestage/énergie estimée |
| Zone 6 (Bureau) : ordres | `inventaire/radiateurs.yaml` | P4 tests |
| Zone 6 (Bureau) : technologie | `inventaire/radiateurs.yaml` | P6 réglage TPI |
| Zone 6 (Bureau) : marque | `inventaire/radiateurs.yaml` | P4 |
| Zone 7 (SdB) : puissance_w | `inventaire/radiateurs.yaml` | P6 délestage/énergie estimée |
| Zone 7 (SdB) : ordres | `inventaire/radiateurs.yaml` | P4 tests |
| Zone 7 (SdB) : technologie | `inventaire/radiateurs.yaml` | P6 réglage TPI |
| Zone 7 (SdB) : marque | `inventaire/radiateurs.yaml` | P4 |
| Zone 8 (Entrée) : puissance_w | `inventaire/radiateurs.yaml` | P6 délestage/énergie estimée |
| Zone 8 (Entrée) : ordres | `inventaire/radiateurs.yaml` | P4 tests |
| Zone 8 (Entrée) : technologie | `inventaire/radiateurs.yaml` | P6 réglage TPI |
| Zone 8 (Entrée) : marque | `inventaire/radiateurs.yaml` | P4 |

## Alertes

Aucune.

## Décisions déduites

Aucune pour l'instant (inventaire vide).
