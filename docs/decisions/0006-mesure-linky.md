# ADR-0006 : mesure globale au Linky

- **Statut :** Proposée. **À trancher en P0** selon `linky.fourreau_libre` et `linky.modele_port_usb_facade`.
- **Option A (préférée) :** câble TIC filaire (paire torsadée écrantée 0,5 mm, armé si enterré, 500 m max selon Enedis) + `esphome/linky-tic.yaml`. Local, sans pile, aucune dépendance radio.
- **Option B :** LiXee ZLinky_TIC + routeur Zigbee intermédiaire + Zigbee2MQTT. Exclu si le Linky a un port USB en façade.
- **Option C :** mesure au tableau seule (Shelly/Modbus) : pas d'index officiels ni de couleur Tempo.
