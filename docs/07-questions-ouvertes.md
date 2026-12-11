# 7. Informations manquantes (à compléter avant la phase P5)

Cochez et complétez. Les réponses **bloquantes** conditionnent la conception de la partie 230 V.

## Installation électrique
- [ ] **(bloquant)** Monophasé ou triphasé ? Si triphasé : phase de chaque radiateur
- [ ] Puissance souscrite (kVA) et option : Base / HP-HC / Tempo ; horaires HC
- [ ] Modèle du Linky (port USB en façade ? Iskra/Itron/Landis+Gyr = incompatible ZLinky) et mode TIC actuel (historique/standard)
- [ ] **(bloquant)** Existe-t-il un fourreau libre entre le compteur et la maison ? Enterré ?
- [ ] Marque/gamme du tableau, place libre (nombre de modules), rangée disponible
- [ ] **(bloquant)** Un câble Ethernet peut-il arriver au tableau ? Switch PoE disponible ?
- [ ] Protection du circuit Green'Up (calibre, type de différentiel A/AC/F)
- [ ] Les 8 fils pilotes sont-ils repérés au tableau ? Un ou plusieurs radiateurs par fil ?

## Radiateurs (pour chacun des 8)
| Pièce | Marque / modèle | Puissance (W) | 4 ou 6 ordres ? | Thermostat (molette / électronique) | Surface (m²) |
|---|---|---|---|---|---|
| | | | | | |

## Véhicule
- [ ] **(bloquant pour la recharge)** Année-modèle de l'e-208 (limite 80 % native depuis la mise à jour 2025 ?), batterie 50 / 51 / 54 kWh, chargeur embarqué 7,4 ou 11 kW
- [ ] Abonnement aux services connectés Peugeot actif ? (nécessaire pour l'API)
- [ ] Câble Green'Up d'origine Legrand ou câble Peugeot ? Puissance réellement observée ?
- [ ] Kilométrage annuel et usage (trajets longs fréquents ?)

## Infrastructure
- [ ] Version de Proxmox, présence de Proxmox Backup Server, NAS
- [ ] Distribution Kubernetes (k3s, Talos…), CNI (NetworkPolicy supportées ?), LoadBalancer (MetalLB ?), outil GitOps
- [ ] Routeur/pare-feu (VLAN possibles ?), points d'accès Wi-Fi
- [ ] Hébergeur Git (GitHub, GitLab, Gitea local)

## Projets cités introuvables
- [ ] Liens vers MaxPilot, Ecophot ECO-DOMO-30, Socorel FP8, « Heater Control ESP32-C3 », LionFlow, EscoEvObdScanner
