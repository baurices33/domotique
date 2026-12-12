# Phase P0 : points à faire confirmer par l'électricien

Fiche à imprimer pour la visite de repérage (tâche 11 de `docs/p0-inventaire.md`).
Les réponses sont à reporter dans `inventaire/installation.yaml` et `inventaire/radiateurs.yaml`,
puis vérifiées avec `python3 outils/verifier_inventaire.py --strict`.

> Ne rien noter ici qui identifie le logement : ni PRM, ni adresse, ni numéro de série du compteur.

## Hypothèses de travail à confirmer

La conception actuelle part de trois hypothèses. Chacune doit être confirmée (ou corrigée) avant la
phase P5, car elles conditionnent la partie 230 V et le délestage.

| # | Hypothèse | Ce qu'elle conditionne | Où la saisir |
|---|---|---|---|
| H1 | Installation **monophasée** | Une seule carte ESP-Pilot-8 alimentée par la même phase que les 8 radiateurs ; `phase: L1` partout | `reseau.type`, `radiateurs.yaml` → `phase` |
| H2 | Puissance souscrite **9 kVA**, seuil de délestage **8100 VA** (90 %) | `input_number.puissance_max_delestage` ; pause de la recharge e-208 au-delà de 7290 VA (90 % du seuil) | `contrat.puissance_souscrite_kva` |
| H3 | TIC du Linky à passer en **mode standard** | Réglage de `esphome/linky-tic.yaml` (9600 bauds au lieu de 1200) | `linky.mode_tic` |

## Radiateurs relevés (plaques signalétiques)

7 radiateurs pour 8 zones : le **bureau n'a pas encore de chauffage** (zone 6 réservée), et deux
chambres ont chacune un De'Longhi identique.

| # | Marque / modèle | Référence | Puissance | Année | Remarque fil pilote |
|---|---|---|---|---|---|
| R1a | De'Longhi Venezia (chambre) | CARO610I | 1000 W | ? | Notice à vérifier (4 ou 6 ordres) |
| R1b | De'Longhi Venezia (chambre), identique à R1a | CARO610I | 1000 W | ? | Idem R1a |
| R2 | Constructeur NF n°229 (marque à identifier) | 1145.7.BB.02 | 2000 W | 2013 | Probable, à vérifier |
| R3 | Sauter Horizontal | RWMGH, code 447017 | 2000 W | ? | Probable (gamme électronique), à vérifier |
| R4 | Constructeur NF n°229 (marque à identifier) | P9301 ET10 | 1000 W | 1999 | **Douteux** : modèle ancien, fil pilote peut-être absent ou non raccordé |
| R5 | Constructeur NF n°229 (marque à identifier) | 1145.5.BB.02 | 1500 W | 2013 | Probable, à vérifier |
| R6 | De'Longhi Alicante Pratique (sèche-serviettes) | TB150T2V | 1500 W | ? | Probable (version digitale), à vérifier |
| | **Total** | | **10 000 W** | | |

**À compléter** : la pièce de chaque radiateur (à confirmer), à reporter dans `inventaire/radiateurs.yaml`.

**Conséquence pour le délestage** : 10 kW de radiateurs, c'est **plus que les 9 kVA** souscrits
et nettement au-dessus du seuil de 8100 VA, avant même la Green'Up (2,3 à 3,2 kW), le chauffe-eau
et la cuisson. Le délestage n'est donc pas une option de confort : il sera sollicité chaque hiver
par grand froid. Un futur radiateur dans le bureau aggraverait encore l'écart.

## 1. À confirmer par l'électricien (tableau ouvert) ⚡

### Radiateurs
- [ ] Nombre de circuits de chauffage au tableau (7 radiateurs, bureau sans chauffage) ; prévoir l'attente d'un circuit et d'un fil pilote pour le bureau ?
- [ ] Pour chaque radiateur : le fil pilote (fil noir) est-il présent **et raccordé** jusqu'au tableau ? (R4, de 1999, en priorité)
- [ ] Correspondance radiateur → pièce → fil pilote au tableau

### Réseau (H1)
- [ ] Monophasé confirmé ? (si triphasé : phase L1/L2/L3 de **chaque** circuit de radiateur, et du circuit Green'Up)
- [ ] Les 8 fils pilotes et leurs radiateurs sont-ils sur la **même phase** que celle qui alimentera la carte ? (obligatoire : le signal fil pilote est référencé au neutre et à la phase du radiateur)

### Puissance et délestage (H2)
- [ ] Calibre et réglage du disjoncteur de branchement (AGCP) cohérents avec 9 kVA ?
- [ ] Avis sur un seuil de délestage logiciel à 8100 VA, sachant que les radiateurs totalisent 10 kW à eux seuls
- [ ] Radiateurs (10 kW) + Green'Up (2,3 à 3,2 kW) + chauffe-eau et cuisson : un délestage logiciel par radiateur suffit-il, ou faut-il un délesteur matériel en secours ? Un passage à 12 kVA serait-il plus raisonnable ?

### Fils pilotes
- [ ] Arrivée des 8 fils pilotes : bornier commun ou fils en attente dans le tableau ?
- [ ] Repérage pièce par pièce (zone 1 à 8, voir `radiateurs.yaml`)
- [ ] Un ou plusieurs radiateurs par fil pilote ?

### Protections
- [ ] Type et calibre de chaque interrupteur différentiel (AC / A / F)
- [ ] Circuit Green'Up : circuit dédié ? disjoncteur (calibre) ? différentiel **type A ou F** attendu (AC déconseillé pour un VE)

### Place et câblage
- [ ] Place disponible : environ 11 modules (ESP-Pilot-8 ≈ 9 + disjoncteur fil pilote + sous-compteur) ; sur quelle rangée ?
- [ ] Un câble Ethernet peut-il arriver au tableau, séparé des conducteurs 230 V ?
- [ ] Avis sur le principe d'ESP-Pilot-8 (montrer `docs/03-esp-pilot-8.md`) et accord pour le contrôle avant mise sous tension (phase P5)

## 2. À faire soi-même, sans l'électricien

### Contrat (H2)
- [ ] Vérifier la puissance souscrite sur la facture ou sur l'écran « PREF » du Linky (9 kVA attendus)

### Mode TIC (H3)
- [ ] Lire le mode actuel sur le Linky (écran « MODE TIC : HISTORIQUE » ou « STANDARD »)
- [ ] S'il est historique : demander le passage en mode **standard** au **fournisseur** (EDF), pas à
      l'électricien ni à Enedis directement. La demande est faite à distance et n'est pas urgente :
      le firmware fonctionne dans les deux modes.
- [ ] Une fois le passage fait, régler `esphome/linky-tic.yaml` (mode standard, 9600 bauds) et noter
      `linky.mode_tic: standard`

## Après la visite

1. Reporter les réponses dans `inventaire/`.
2. Si une hypothèse tombe (triphasé, autre puissance), le signaler dans l'ADR 0008 et revoir
   `docs/03-esp-pilot-8.md` (un bus par phase) ou le seuil `puissance_max_delestage`.
3. Lancer `python3 outils/verifier_inventaire.py --rapport`.
