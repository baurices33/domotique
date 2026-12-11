# ADR-0001 : Home Assistant OS en VM Proxmox

- **Statut :** Acceptée
- **Contexte :** l'infrastructure Proxmox et Kubernetes existe. Seuls HAOS et HA Container sont supportés ; Kubernetes n'est pas une méthode officielle.
- **Décision :** HAOS en VM Proxmox (add-ons ESPHome, Mosquitto, Z2M ; sauvegardes intégrées). Kubernetes héberge InfluxDB, Grafana et evcc. Le Raspberry Pi sert de secours à froid.
- **Conséquences :** GitOps partiel pour HA (config dans Git, déploiement manuel ou par add-on) ; aucune dépendance du chauffage au cluster.
- **Alternatives écartées :** HA Container dans Kubernetes (complexité BLE/mDNS/USB, pas d'add-ons) ; HAOS sur Pi seul (point unique de défaillance, pas de snapshots).
