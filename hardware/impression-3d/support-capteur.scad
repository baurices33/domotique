// Support mural pour capteur Xiaomi LYWSD03MMC (BASSE TENSION UNIQUEMENT)
// Paramétrique OpenSCAD. Vérifier les dimensions sur votre capteur (≈ 43 × 43 × 12,5 mm).
// Matière : PETG. Pas de support d'impression nécessaire (poser à plat sur le dos).
// Installer à 1,5 m du sol, loin des radiateurs, fenêtres et rayonnement solaire.

capteur_l = 43.5;   // largeur intérieure
capteur_h = 43.5;   // hauteur intérieure
capteur_e = 13.0;   // épaisseur du capteur
paroi     = 2.0;
fond      = 2.5;
levre     = 2.0;    // retenue avant
ecart_mur = 6.0;    // lame d'air entre mur et capteur (mesure de l'air, pas du mur)
vis_d     = 3.5;

$fn = 48;

module corps() {
  difference() {
    // coque
    translate([-paroi, -paroi, 0])
      cube([capteur_l + 2*paroi, capteur_h + paroi, fond + ecart_mur + capteur_e + paroi]);
    // logement du capteur (ouvert en haut pour l'insertion)
    translate([0, 0, fond + ecart_mur])
      cube([capteur_l, capteur_h + 1, capteur_e]);
    // fenêtre avant (écran visible), en laissant une lèvre de retenue
    translate([levre, levre, fond + ecart_mur + capteur_e - 0.01])
      cube([capteur_l - 2*levre, capteur_h, paroi + 1]);
    // lame d'air ventilée derrière le capteur
    translate([4, -paroi - 1, fond])
      cube([capteur_l - 8, capteur_h + paroi + 2, ecart_mur]);
    // trous de vis + fraisage
    for (y = [capteur_h * 0.25, capteur_h * 0.75])
      translate([capteur_l / 2, y, -1]) {
        cylinder(d = vis_d, h = fond + 2);
        translate([0, 0, fond - 1.2]) cylinder(d1 = vis_d, d2 = vis_d + 3, h = 1.3);
      }
  }
}

corps();
