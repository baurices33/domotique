# ADR-0003 : régulation par Versatile Thermostat

- **Statut :** Acceptée
- **Décision :** 8 VTherm `over_switch` (TPI, cycle de 5 min, Auto-TPI après 2 semaines), sous-jacent `switch.…_chauffe` d'ESP-Pilot-8 (marche = Confort, arrêt = Hors-gel). Presets, fenêtres, présence et délestage gérés par VTherm ; programmation et anticipation par le package `chauffage.yaml`.
- **Point ouvert (P6) :** cycle de 10-15 min pour les radiateurs à inertie.
- **Alternatives écartées :** thermostat générique HA (pas de TPI ni de délestage) ; Better Thermostat (orienté vannes thermostatiques).
