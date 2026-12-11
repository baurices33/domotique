# Phase P0 : inventaire et décisions

**Objectif :** réunir toutes les informations qui conditionnent la conception, puis figer les
décisions dans `docs/decisions/`. Aucun achat ni aucune intervention électrique pendant cette phase.

**Durée estimée :** 2 à 4 heures sur place, plus 1 à 2 semaines d'observation (mode TIC, charge réelle).

**Critère de sortie :** `python3 outils/verifier_inventaire.py --strict` retourne 0 et les ADR « proposées » sont acceptées ou rejetées.

## Liste des tâches

| # | Tâche | Où saisir | Durée | Danger |
|---|---|---|---|---|
| 1 | Relever le contrat (facture ou espace client) | `installation.yaml` → `contrat` | 15 min | — |
| 2 | Lire le Linky : modèle, mode TIC, puissance souscrite | `installation.yaml` → `linky` | 10 min | — |
| 3 | Chercher un fourreau compteur → maison (regards, gaine aiguillée) | `linky.fourreau_*` | 30 min | — |
| 4 | Photographier le tableau **capot fermé** + étiquettes ; compter les modules libres | `tableau` | 15 min | — |
| 5 | Relever marque, modèle et puissance de chaque radiateur (plaque signalétique) | `radiateurs.yaml` | 45 min | — |
| 6 | Retrouver les notices → 4 ou 6 ordres | `radiateurs.yaml` → `ordres` | 30 min | — |
| 7 | Mesurer la puissance réelle de la Green'Up pendant une charge | `greenup.puissance_observee_w` | 10 min | — |
| 8 | Relever le véhicule (année, batterie, menus de charge) | `vehicule.yaml` | 15 min | — |
| 9 | Relever l'infrastructure (Proxmox, Kubernetes, NAS, Git) | `infrastructure.yaml` | 30 min | — |
| 10 | Prendre rendez-vous avec un électricien pour le repérage du tableau (tâche 11) | — | — | — |
| 11 | **Par l'électricien** : repérer les 8 fils pilotes, la/les phase(s), le type des différentiels, l'arrivée possible d'un Ethernet | `tableau`, `greenup` | 1 h | ⚡ |
| 12 | Lancer le script, relire le rapport, statuer sur les ADR | `docs/p0-rapport.md` | 30 min | — |

> ⚡ Les tâches qui demandent d'ouvrir le tableau ou de mesurer une tension sont confiées à
> l'électricien. Tout le reste se fait sans outil, à partir d'affichages, de plaques signalétiques et de notices.

## Procédures de relevé

### Linky : mode TIC et puissance souscrite
Appuyer plusieurs fois sur la touche ◄ ► (ou +/−) du Linky et noter les écrans qui défilent :
- « **MODE TIC : HISTORIQUE** » ou « **STANDARD** » ;
- « PUISSANCE SOUSCRITE » ou « PREF » (en kVA) ;
- le nom du tarif en cours (cela donne le libellé exact que la TIC enverra : utile pour `binary_sensor.heures_creuses`).

Port USB en façade ? Le noter : le module ZLinky est alors incompatible.
Si le mode est historique, la demande de passage en standard se fait **auprès du fournisseur**.
Ce n'est pas urgent : le firmware fonctionne dans les deux modes.

### Radiateurs : 4 ou 6 ordres
1. Plaque signalétique (souvent sur le côté ou en dessous) : marque, référence, puissance en W.
2. Chercher la notice avec la référence. Les mentions « 6 ordres », « Confort −1 / −2 » ou « fil pilote 6 ordres » sont décisives.
3. Pas de notice : noter `inconnu`. Le test pratique sera fait en phase P4 sur le banc (ordre Confort −1 : la LED Éco ou Confort du radiateur change-t-elle pendant 3 s toutes les 5 min ?).
4. Noter le type de thermostat (molette mécanique ou électronique à afficheur).

### Puissance réelle de la Green'Up (sans outil)
Pendant une charge établie, **tout le reste étant le plus stable possible** :
1. Lire la puissance instantanée sur le Linky (écran « PUISSANCE APPARENTE » en VA) avec la voiture en charge.
2. Mettre la charge en pause depuis l'application ou la voiture, attendre 1 min et relire.
3. Différence = puissance de la recharge (à ±200 VA près). Noter aussi le courant affiché par la voiture si elle l'indique.

### Véhicule
- Certificat d'immatriculation : date de première mise en circulation (case B).
- Écran central : menu Énergie / Charge. Existe-t-il « Limiter la charge à 80 % » ? Une « charge différée » est-elle programmée ?
- Application MyPeugeot : la voiture remonte-t-elle le niveau de charge à distance ? Si oui, les services connectés sont actifs (nécessaires pour l'API).

### Tableau (avec l'électricien)
À demander :
- monophasé ou triphasé ; si triphasé, phase de chaque circuit de radiateur ;
- arrivée des 8 fils pilotes (bornier commun ou fils en attente), repérage pièce par pièce ;
- type et calibre des différentiels, en particulier celui du circuit Green'Up (**type A ou F attendu**) ;
- possibilité d'amener un câble Ethernet au tableau, à séparer des conducteurs 230 V ;
- place pour environ 11 modules (ESP-Pilot-8 + disjoncteur fil pilote + sous-compteur) ;
- avis sur le principe d'ESP-Pilot-8 (montrer `docs/03-esp-pilot-8.md`) et accord pour le contrôle en phase P5.

## Après le relevé

```bash
python3 outils/verifier_inventaire.py --rapport     # génère docs/p0-rapport.md
git add inventaire docs/p0-rapport.md && git commit -m "P0 : inventaire"
```

Puis passer chaque ADR « Proposée » à « Acceptée » ou « Rejetée » (`docs/decisions/`).
