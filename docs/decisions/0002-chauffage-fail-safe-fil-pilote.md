# ADR-0002 : le chauffage ne dépend d'aucun serveur

- **Statut :** Acceptée
- **Contexte :** exigence de fonctionnement acceptable sans Proxmox, Kubernetes, Wi-Fi ni Internet.
- **Décision :** (1) Propriété du fil pilote : pas de signal = Confort sur thermostat d'origine ; (2) ESP-Pilot-8 en Ethernet, sans Wi-Fi ; (3) programme local après 15 min sans API HA, heure tenue par une RTC DS3231 ; (4) `reboot_timeout: 0s` ; (5) le thermostat de chaque radiateur reste réglé en limiteur haut.
- **Conséquences :** en mode secours, la régulation est moins fine (pas de capteur pièce), mais sûre.
