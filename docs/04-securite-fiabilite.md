# 4. Étude de sécurité et de fiabilité

## 4.1 Cadre réglementaire applicable en France (à faire confirmer)

| Texte | Ce qu'il implique ici |
|---|---|
| **NF C 15-100** (installations BT) | Tout ajout au tableau (disjoncteur fil pilote, sous-compteurs, contacteur Green'Up) doit respecter la norme : protection, sections, repérage, différentiel 30 mA. Le circuit Green'Up est un circuit dédié avec protections spécifiques (différentiel de type A, voire F, selon le matériel). **Le fil pilote est un conducteur actif** : un radiateur dont le disjoncteur est coupé peut rester sous tension par son fil pilote. Étiquetage au tableau obligatoire, et coupure du disjoncteur fil pilote avant toute intervention sur un radiateur |
| Directive Basse Tension 2014/35/UE, CEM 2014/30/UE, RED 2014/53/UE | S'appliquent à la **mise sur le marché**. Un appareil fabriqué pour soi n'est pas « mis sur le marché », mais l'absence de marquage CE ne dispense pas de l'obligation de sécurité. **L'assureur habitation peut contester un sinistre impliquant un équipement non certifié** |
| EN 60730-1 (dispositifs de commande électriques automatiques) | Référentiel de conception à suivre pour ESP-Pilot-8 (isolation, échauffement, défaillances) |
| IEC 60664-1 / IEC 62368-1 | Distances d'isolement (lignes de fuite et distances dans l'air) |
| Consuel | Non requis pour une modification d'installation existante, mais un **contrôle par un électricien** avec attestation écrite est fortement recommandé |

> Position du projet : le DIY est réservé à la **partie TBTS** (logique, capteurs). La partie
> 230 V (étage de sortie) est conçue avec des marges conservatrices, mais **elle doit être relue et
> contrôlée par un électricien** avant mise en service. L'alternative certifiée (modules Qubino/NodOn,
> environ +300 €) reste disponible si le contrôle n'est pas concluant.

## 4.2 Isolation galvanique : chaîne de barrières

```
 Réseau 230 V ──► [optotriacs MOC3041M : isolation renforcée, ≥ 5 kV rms] ──► TBTS 5 V/3,3 V
                                                                                 │
 Alimentation : PoE ──► [transformateur Olimex POE-ISO 3 kV] ──► TBTS ◄──────────┘
                ou 230 V ──► [Mean Well HDR-15-5, classe II] ──► TBTS
 Ethernet : transformateurs magnétiques RJ45 (isolation fonctionnelle, environ 1,5 kV)
```

- Aucune masse TBTS n'est reliée à la terre ni au neutre.
- Le câble Ethernet sort du tableau : vérifier qu'aucun conducteur TBTS ne longe un conducteur 230 V
  sans double isolation (gaine séparée ou goulotte séparée).
- Les boutons et LED en façade sont TBTS, derrière le capot du tableau (non accessibles sans outil).

## 4.3 AMDEC simplifiée (ESP-Pilot-8 et recharge)

G = gravité (1-4), P = probabilité (1-4), C = criticité = G × P.

| Défaillance | Cause | Effet | G | P | C | Mesure |
|---|---|---|---|---|---|---|
| Optotriac en court-circuit | Surtension, vieillissement | Zone bloquée en Éco / Hors-gel / Arrêt (inconfort) | 2 | 2 | 4 | Fusible par zone, varistance, retour d'état (v2), alerte « T° pièce < consigne − 3 °C pendant 2 h » |
| Isolement primaire / TBTS défaillant | Erreur de conception ou de fabrication, pollution | **Choc électrique**, destruction de l'ESP | 4 | 1 | 4 | Isolation renforcée, fentes, test au mégohmmètre, contrôle pro, boîtier fermé |
| ESP32 planté / sans alimentation | Bug, alimentation | Tous les radiateurs en Confort (thermostats d'origine) | 1 | 2 | 2 | Watchdog matériel ESP-IDF, supervision HA |
| HA indisponible | Panne VM ou Proxmox | Plus de régulation fine | 1 | 2 | 2 | Mode secours local après 15 min |
| Capteur BLE muet / pile vide | Pile, portée | Régulation sur une mesure périmée | 2 | 3 | 6 | Mode sécurité VTherm (60 min), alerte batterie < 20 % |
| Mauvaise polarité fil pilote | Radiateur atypique | Hors-gel ↔ Arrêt inversés | 1 | 2 | 2 | Test de mise en service par zone, paramètre `SWAP` |
| Phase différente (installation triphasée) | Câblage | Ordres incohérents | 2 | 1 | 2 | Une carte (ou un bus) par phase, à vérifier |
| Échauffement prise / câble Green'Up | Contact dégradé, 16 A pendant 8 h | **Incendie** | 4 | 1 | 4 | Prise Green'Up (sonde intégrée), contrôle annuel du serrage, alerte « puissance réduite » (repli du câble), thermographie annuelle |
| Contacteur Green'Up collé | Coupure en charge répétée | Charge non interrompue | 2 | 2 | 4 | Contacteur AC-7a surdimensionné, usage en secours uniquement, alerte par la mesure locale |
| Voiture en défaut après coupure | EVSE du câble mode 2 | Voiture non chargée au matin | 2 | 2 | 4 | Préférer l'arrêt par l'API, alerte « pas de courant en HC » |
| Perte de l'API Stellantis | Changement d'API, jeton expiré | Plus de SOC ni d'arrêt à la limite | 2 | 3 | 6 | Limite native 2025+ ou charge différée embarquée, alerte, piste OBD |
| Polling OBD qui vide la batterie 12 V | WiCAN qui réveille les calculateurs | Voiture qui ne démarre plus | 3 | 2 | 6 | WiCAN en mode « sleep » sur tension, polling uniquement pendant la charge, essais encadrés |

Criticité ≥ 6 : traitée en priorité dans la feuille de route.

## 4.4 Dissipation thermique

- Optotriac : courant < 10 mA sous environ 1 V, soit quelques mW. La LED d'entrée consomme 15 mA × 1,3 V ≈ 20 mW. Pour 16 voies : < 0,4 W.
- ULN2803A : environ 1 V × 15 mA × 16 ≈ 0,25 W.
- ESP32-POE-ISO : environ 0,7-1 W. **Total < 2 W**, aucun dissipateur nécessaire. Le capteur SHT40 interne surveille le boîtier (alerte > 50 °C).
- La résistance série de 220 Ω (option) dissipe moins de 25 mW par voie.

## 4.5 Cybersécurité

| Menace | Mesure |
|---|---|
| Accès au réseau IoT | VLAN dédié sans Internet, Wi-Fi IoT WPA2/WPA3 distinct, isolation client |
| Prise de contrôle des ESP | API ESPHome **chiffrée** (Noise, clé 32 octets), OTA chiffrée par clé, `web_server` désactivé |
| Capteurs BLE usurpés | BTHome v2 **chiffré par bindkey** (pvvx) |
| Compte Stellantis | Mot de passe unique et 2FA si disponible. Jetons stockés dans HA uniquement. L'intégration ne peut pas déverrouiller la voiture |
| Accès distant | VPN (WireGuard/Tailscale) ; pas de redirection de port ; ou Nabu Casa (payant) |
| Secrets dans Git | `.gitignore`, SOPS/age pour Kubernetes, scan `gitleaks` en pré-commit |
| Mises à jour | HA mensuelles (après lecture des notes de version), ESPHome groupées, firmwares Shelly en local |
| Chaîne d'approvisionnement HACS | Limiter HACS à VTherm et Stellantis Vehicles, épingler les versions, lire les changelogs |

## 4.6 Fiabilité logicielle

- `api.reboot_timeout: 0s` sur tous les ESP critiques (évite les redémarrages en boucle quand HA est absent).
- Les automatisations critiques (délestage, arrêt de charge) vérifient leur effet par la **mesure locale** (puissance Green'Up).
- Environnement de test : une seconde instance HA (VM de test restaurée depuis la sauvegarde) pour valider les mises à jour majeures.
