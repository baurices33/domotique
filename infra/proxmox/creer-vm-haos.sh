#!/usr/bin/env bash
# Création de la VM Home Assistant OS sur Proxmox VE (à exécuter sur l'hôte Proxmox, en root).
# Méthode officielle : https://www.home-assistant.io/installation/proxmox
# Relire avant exécution. Les scripts communautaires « tteck/community-scripts » font la même
# chose, mais exécutent du code distant : ce script reste lisible et versionné.
set -euo pipefail

VMID="${VMID:-110}"
NOM="${NOM:-haos}"
STOCKAGE="${STOCKAGE:-local-lvm}"
PONT="${PONT:-vmbr0}"
VLAN="${VLAN:-20}"                 # VLAN serveurs
RAM="${RAM:-4096}"
CPU="${CPU:-2}"
DISQUE="${DISQUE:-48G}"
# Dernière version : https://github.com/home-assistant/operating-system/releases
HAOS_VERSION="${HAOS_VERSION:?Définir HAOS_VERSION, ex. HAOS_VERSION=17.0}"

IMG="haos_ova-${HAOS_VERSION}.qcow2"
URL="https://github.com/home-assistant/operating-system/releases/download/${HAOS_VERSION}/${IMG}.xz"

cd /var/lib/vz/template
[ -f "$IMG" ] || { wget -q --show-progress "$URL"; xz -d "${IMG}.xz"; }

qm create "$VMID" --name "$NOM" --ostype l26 \
  --machine q35 --bios ovmf \
  --efidisk0 "${STOCKAGE}:0,efitype=4m,pre-enrolled-keys=0" \
  --cores "$CPU" --cpu host --memory "$RAM" --balloon 0 \
  --net0 "virtio,bridge=${PONT},tag=${VLAN}" \
  --scsihw virtio-scsi-single --agent enabled=1 \
  --onboot 1 --startup order=1,up=30 \
  --tablet 0 --description "Home Assistant OS ${HAOS_VERSION} – maison-energie"

qm importdisk "$VMID" "$IMG" "$STOCKAGE" --format raw
DISK_ID=$(qm config "$VMID" | awk -F': ' '/^unused0/ {print $2}')
qm set "$VMID" --scsi0 "${DISK_ID},discard=on,ssd=1,iothread=1" --boot order=scsi0
qm resize "$VMID" scsi0 "$DISQUE"

# Option : passthrough d'un dongle Zigbee USB (remplacer l'identifiant vendor:product)
# qm set "$VMID" --usb0 host=10c4:ea60

echo "VM ${VMID} créée. Démarrer : qm start ${VMID}, puis http://<ip>:8123"
