#!/usr/bin/env python3
"""Vérification de l'inventaire de la phase P0 et calcul des décisions qui en découlent.

Usage :
    python3 outils/verifier_inventaire.py              # rapport sur la sortie standard
    python3 outils/verifier_inventaire.py --rapport    # écrit aussi docs/p0-rapport.md
    python3 outils/verifier_inventaire.py --strict     # code retour 1 s'il manque une info bloquante

Dépendance : PyYAML (pip install pyyaml).
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import yaml

RACINE = Path(__file__).resolve().parent.parent
INV = RACINE / "inventaire"

# (fichier, chemin pointé, libellé, bloquant pour quelle phase)
CHAMPS = [
    ("installation", "contrat.puissance_souscrite_kva", "Puissance souscrite", "P9 délestage"),
    ("installation", "contrat.option_tarifaire", "Option tarifaire", "P7/P9"),
    ("installation", "reseau.type", "Monophasé / triphasé", "P5 conception 230 V"),
    ("installation", "linky.mode_tic", "Mode TIC du Linky", "P2"),
    ("installation", "linky.modele_port_usb_facade", "Linky à port USB ?", "P2"),
    ("installation", "linky.fourreau_libre", "Fourreau vers le Linky", "P2"),
    ("installation", "tableau.modules_libres", "Modules libres au tableau", "P5 conception 230 V"),
    ("installation", "tableau.ethernet_au_tableau", "Ethernet au tableau", "P3 choix ESP32"),
    ("installation", "tableau.fils_pilotes_reperes", "Fils pilotes repérés", "P5 conception 230 V"),
    ("installation", "greenup.differentiel_type", "Type de différentiel Green'Up", "P7"),
    ("vehicule", "vehicule.annee_modele", "Année-modèle e-208", "P7 stratégie de recharge"),
    ("vehicule", "vehicule.batterie_kwh_brut", "Capacité batterie", "P7"),
    ("vehicule", "vehicule.limite_80_native_presente", "Limite 80 % native", "P7 stratégie de recharge"),
    ("vehicule", "vehicule.services_connectes_actifs", "Services connectés actifs", "P7"),
    ("infrastructure", "proxmox.version", "Version Proxmox", "P1"),
    ("infrastructure", "kubernetes.cni_networkpolicy", "NetworkPolicy supportées", "P1"),
    ("infrastructure", "git.url_depot", "URL du dépôt Git distant", "P1"),
]
CHAMPS_RADIATEUR = [("puissance_w", "P6 délestage/énergie estimée"), ("ordres", "P4 tests"),
                    ("technologie", "P6 réglage TPI"), ("marque", "P4")]


def charger(nom: str) -> dict:
    with open(INV / f"{nom}.yaml", encoding="utf-8") as f:
        return yaml.safe_load(f) or {}


def lire(d: dict, chemin: str):
    for cle in chemin.split("."):
        if not isinstance(d, dict):
            return None
        d = d.get(cle)
    return d


def duree_hc_h(plages: list[str]) -> float:
    total = 0.0
    for p in plages or []:
        debut, fin = p.split("-")
        h1, m1 = map(int, debut.split(":"))
        h2, m2 = map(int, fin.split(":"))
        minutes = (h2 * 60 + m2) - (h1 * 60 + m1)
        if minutes <= 0:
            minutes += 24 * 60
        total += minutes / 60
    return total


def analyser() -> tuple[list[str], list[str], list[str]]:
    data = {n: charger(n) for n in ("installation", "radiateurs", "vehicule", "infrastructure")}
    manquants, decisions, alertes = [], [], []

    for fichier, chemin, libelle, phase in CHAMPS:
        if lire(data[fichier], chemin) in (None, "", "inconnu"):
            manquants.append(f"| {libelle} | `inventaire/{fichier}.yaml` → `{chemin}` | {phase} |")

    zones = data["radiateurs"].get("zones", [])
    for z in zones:
        for champ, phase in CHAMPS_RADIATEUR:
            if z.get(champ) in (None, "", "inconnu"):
                manquants.append(f"| Zone {z['zone']} ({z['piece']}) : {champ} | `inventaire/radiateurs.yaml` | {phase} |")

    inst, veh, infra = data["installation"], data["vehicule"], data["infrastructure"]

    # --- Puissance et délestage ---
    kva = lire(inst, "contrat.puissance_souscrite_kva")
    puissances = [z.get("puissance_w") for z in zones if isinstance(z.get("puissance_w"), (int, float))]
    p_chauffage = sum(puissances)
    triphase = lire(inst, "reseau.type") == "triphase"
    if kva:
        seuil = int(kva * 1000 * 0.9)
        decisions.append(f"Seuil de délestage proposé : **{seuil} VA** (90 % de {kva} kVA) → "
                         "`input_number.puissance_max_delestage`." +
                         (" En triphasé, le Linky limite **par phase** (kVA/3) : prévoir un délestage par phase." if triphase else ""))
        if len(puissances) == len(zones) and zones:
            p_ve = (lire(inst, "greenup.puissance_observee_w") or 3600)
            total = p_chauffage + p_ve
            decisions.append(f"Chauffage installé : {p_chauffage} W ; avec la recharge : {total} W "
                             f"pour {kva * 1000:.0f} VA souscrits.")
            if total > kva * 1000:
                alertes.append(f"Chauffage + recharge ({total} W) > puissance souscrite : le délestage est "
                               "**indispensable** (recharge suspendue en premier).")

    # --- Fil pilote ---
    if triphase:
        phases = {z.get("phase") for z in zones}
        alertes.append(f"Installation triphasée, phases des radiateurs : {sorted(p for p in phases if p)}. "
                       "Le signal fil pilote de chaque zone doit venir de la phase du radiateur : "
                       "un bus 230 V par phase sur ESP-Pilot-8 (révision du schéma).")
    zones4 = [z["piece"] for z in zones if z.get("ordres") == 4]
    if zones4:
        decisions.append(f"Zones 4 ordres ({', '.join(zones4)}) : Confort −1/−2 non disponibles ; "
                         "VTherm n'utilise de toute façon que Confort et Hors-gel.")
    seche = [z["piece"] for z in zones if z.get("technologie") == "seche_serviettes"]
    if seche:
        decisions.append(f"Sèche-serviettes ({', '.join(seche)}) : vérifier la fonction « boost » et la "
                         "compatibilité fil pilote (certains n'acceptent que 4 ordres).")
    inertie = [z["piece"] for z in zones if str(z.get("technologie", "")).startswith("inertie")]
    if inertie:
        decisions.append(f"Radiateurs à inertie ({', '.join(inertie)}) : cycle TPI plus long (10-15 min) "
                         "et anticipation plus longue.")

    # --- Choix de l'ESP32 ---
    eth = lire(inst, "tableau.ethernet_au_tableau")
    if eth is True:
        poe = lire(inst, "tableau.switch_poe_disponible")
        decisions.append("ESP-Pilot-8 : **Olimex ESP32-POE-ISO** en Ethernet"
                         + (" alimenté en PoE (pas d'alimentation 230 V côté logique)." if poe else
                            " + injecteur PoE 802.3af (≈ 12 €) ou alimentation DIN classe II."))
    elif eth is False:
        alertes.append("Pas d'Ethernet au tableau : le Wi-Fi dans un tableau métallique est peu fiable. "
                       "Options : passer un câble (recommandé), CPL, ou antenne externe (ESP32-POE-ISO-EA en Wi-Fi).")

    # --- Linky ---
    usb = lire(inst, "linky.modele_port_usb_facade")
    fourreau = lire(inst, "linky.fourreau_libre")
    if fourreau is True:
        armé = " armé" if lire(inst, "linky.fourreau_enterre") else ""
        decisions.append(f"Mesure globale : **câble TIC filaire{armé}** (paire torsadée écrantée 0,5 mm, 25 m) "
                         "+ `esphome/linky-tic.yaml`.")
    elif fourreau is False:
        if usb is True:
            alertes.append("Pas de fourreau ET Linky à port USB : le ZLinky est incompatible. Options : "
                           "creuser une tranchée, ESP32 + LoRa au compteur (alimentation à prévoir), "
                           "ou mesure au tableau seule (Shelly/Modbus, sans index officiels).")
        else:
            decisions.append("Mesure globale : **LiXee ZLinky_TIC** (Zigbee2MQTT) + routeur Zigbee à mi-distance.")
    if lire(inst, "linky.mode_tic") == "historique":
        decisions.append("Demander au fournisseur le passage de la TIC en **mode standard** (plus d'étiquettes, "
                         "couleur Tempo). En attendant : `baud_rate: 1200`, `historical_mode: true`.")

    # --- Green'Up / véhicule ---
    if lire(inst, "greenup.differentiel_type") == "AC":
        alertes.append("Différentiel de type **AC** sur le circuit Green'Up : la norme demande un type A (ou F) "
                       "pour un circuit VE. À faire vérifier par l'électricien.")
    batt = lire(veh, "vehicule.batterie_kwh_brut")
    p_gu = lire(inst, "greenup.puissance_observee_w") or 3500
    plages = lire(inst, "contrat.plages_heures_creuses")
    if batt:
        utile = {50: 46.0, 51: 48.1, 54: 50.8}.get(batt, batt * 0.93)
        e = utile * 0.6 / 0.87
        h = e / (p_gu / 1000)
        msg = f"Recharge 20 → 80 % : ≈ {e:.1f} kWh au compteur, ≈ {h:.1f} h à {p_gu} W"
        if plages:
            d = duree_hc_h(plages)
            msg += f" pour {d:.1f} h d'heures creuses" + (" ✔" if h <= d else " ✘ (dépassement en HP)")
        decisions.append(msg + ". Capacités utiles approximatives : à vérifier pour 51/54 kWh.")
    annee = lire(veh, "vehicule.annee_modele")
    native = lire(veh, "vehicule.limite_80_native_presente")
    if native is True:
        decisions.append("Arrêt à 80 % : **limite native de la voiture** (sans cloud). L'API Stellantis ne sert "
                         "qu'aux autres limites (50-100 %) et au mode charge complète.")
    elif native is False:
        decisions.append(f"e-208 {annee or ''} sans limite native : arrêt par l'**API Stellantis**, vérifié "
                         "par la mesure locale ; contacteur Green'Up en secours seulement (validation pro).")

    if lire(infra, "kubernetes.cni_networkpolicy") is False:
        alertes.append("Le CNI n'applique pas les NetworkPolicy : `infra/kubernetes/networkpolicy.yaml` serait sans effet.")

    return manquants, decisions, alertes


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--rapport", action="store_true", help="écrire docs/p0-rapport.md")
    ap.add_argument("--strict", action="store_true", help="code retour 1 si des informations manquent")
    args = ap.parse_args()

    manquants, decisions, alertes = analyser()
    lignes = ["# Rapport de phase P0 (généré par outils/verifier_inventaire.py)", ""]
    lignes += ["## Informations manquantes", ""]
    if manquants:
        lignes += ["| Information | Où la saisir | Bloque |", "|---|---|---|", *manquants]
    else:
        lignes.append("Aucune : la phase P0 est complète. ✔")
    lignes += ["", "## Alertes", ""] + ([f"- ⚠ {a}" for a in alertes] or ["Aucune."])
    lignes += ["", "## Décisions déduites", ""] + ([f"- {d}" for d in decisions] or
                                                  ["Aucune pour l'instant (inventaire vide)."])
    texte = "\n".join(lignes) + "\n"
    print(texte)
    if args.rapport:
        (RACINE / "docs" / "p0-rapport.md").write_text(texte, encoding="utf-8")
    return 1 if (args.strict and manquants) else 0


if __name__ == "__main__":
    sys.exit(main())
