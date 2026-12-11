# ESP-Pilot-8 : procédure de mise en service

⚠ Toute intervention sur le tableau se fait **hors tension** (disjoncteur général coupé,
vérification d'absence de tension au VAT) et, pour la première installation, **par ou sous le
contrôle d'un électricien**.

## A. Avant la pose (atelier)
1. Inspection visuelle du PCB : soudures, absence de résidus de flux côté 230 V, fentes d'isolement propres.
2. Mégohmmètre 500 V DC entre tous les points 230 V (court-circuités) et la masse TBTS : ≥ 1 MΩ exigé, > 100 MΩ attendu.
3. Flasher `esphome/esp-pilot-8.yaml` en USB, puis vérifier dans les journaux : 2 MCP23017 détectés (0x20, 0x21), SHT40 (0x44), DS3231 (0x68).
4. Test logique sans 230 V : chaque ordre sur chaque zone, contrôle des sorties au multimètre côté ULN2803.

## B. Banc 230 V (transformateur d'isolement + DDR 30 mA, boîtier fermé)
5. Charge de test 47 kΩ 2 W sur chaque sortie FP.
6. Sonde **différentielle** : vérifier Confort (0 V), Éco (sinus), Hors-gel (alternance −), Arrêt (alternance +).
7. Confort −1/−2 : relevé sur 10 min.

## C. Pose au tableau (électricien)
8. Disjoncteur dédié QF1 2 A, **sur la même phase** que les radiateurs.
9. Raccordement des 8 fils pilotes repérés ; N commun ; Ethernet (PoE) dans une goulotte séparée des conducteurs 230 V.
10. Étiquetage : « Fils pilotes alimentés par QF1 : couper QF1 avant toute intervention sur un radiateur ».

## D. Réception
11. Zone par zone : ordre Éco 30 min, puis Hors-gel, Arrêt et Confort. Noter la réaction du radiateur. En cas d'inversion Hors-gel/Arrêt, régler `SWAP[i] = true`.
12. Test du mode secours : mettre `Secours forcer (test)` à ON pendant 5 min ; vérifier le programme local et les voyants clignotants.
13. Test de panne : couper l'alimentation PoE, vérifier que les radiateurs passent en Confort (thermostat d'origine).
14. Consigner les résultats (date, valeurs du mégohmmètre, signature de l'électricien) dans `hardware/esp-pilot-8/rapport-mise-en-service.md`.
