# Sauvegardes et reprise

## Trois couches indépendantes

| Couche | Outil | Fréquence | Rétention | Restauration |
|---|---|---|---|---|
| VM complète | vzdump → Proxmox Backup Server (ou NFS) | Quotidienne 03:30, mode snapshot | 7 j, 4 sem, 6 mois | `qmrestore` en 5-10 min |
| Configuration HA | Sauvegarde intégrée HA (chiffrée), vers un partage réseau (Paramètres > Système > Stockage) | Quotidienne | 14 | Nouvelle VM HAOS ou Raspberry Pi, « Restaurer depuis une sauvegarde » |
| Configuration versionnée | Ce dépôt Git (packages, dashboards, ESPHome) | À chaque modification | Historique Git | `git pull` |
| Données long terme | `influx backup` (CronJob Kubernetes) | Quotidienne | 30 | `influx restore` |

Règle 3-2-1 : au moins une copie hors site (disque USB tournant ou stockage objet chiffré, par exemple restic vers S3/B2).

## Tâche vzdump (Datacenter > Sauvegarde)

```
vzdump 110 --mode snapshot --compress zstd --storage pbs --notes-template '{{guestname}}' \
  --prune-backups keep-daily=7,keep-weekly=4,keep-monthly=6
```

## Plan B : Raspberry Pi à froid

1. Carte SD/SSD avec HAOS déjà flashée, conservée près du tableau.
2. En cas de panne prolongée de Proxmox : démarrer le Pi sur le VLAN serveurs, restaurer la dernière sauvegarde HA.
3. Les ESP (API ESPHome) se reconnectent seuls dès que l'IP de HA est joignable : ce sont eux qui
   acceptent la connexion de HA, il n'y a rien à reconfigurer côté ESP.

## Test de restauration (tous les 6 mois)

- Restaurer la VM dans un VMID de test **sans réseau** (`--net0 ... ,link_down=1`), vérifier le démarrage et la présence des entités.
- Noter la durée réelle dans `docs/06-feuille-de-route.md` (section Maintenance).
