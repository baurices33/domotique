# Journal des modifications

## [Non publié]

### Phase P0 : inventaire et décisions (en cours)
- Gabarits d'inventaire (`inventaire/*.yaml`) et guide de relevé (`docs/p0-inventaire.md`).
- Script `outils/verifier_inventaire.py` : informations manquantes, alertes, décisions déduites, rapport `docs/p0-rapport.md`.
- Registre des décisions `docs/decisions/` (4 ADR acceptées, 5 proposées).
- Intégration continue : validation et compilation ESPHome, yamllint, recherche de secrets (gitleaks).
- Correctif : durée d'une recharge 20 → 80 % réévaluée à 9-10 h sur la Green'Up (au lieu de 8 h).

### Phase étude
- État de l'art, architecture, spécification ESP-Pilot-8, sécurité, budget, feuille de route.
- Firmwares ESPHome (validés avec `esphome config` 2026.11.3), packages Home Assistant, tableau de bord, Proxmox, Kubernetes.
