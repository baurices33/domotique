# ADR-0007 : stratégie d'arrêt de la recharge

- **Statut :** Proposée. **À trancher en P0** selon `vehicule.annee_modele` et `limite_80_native_presente`.
- **Ordre de préférence :** (1) fonctions intégrées à la voiture (charge différée, limite 80 % AC sur les modèles mis à jour en 2025) ; (2) API Stellantis (intégration Stellantis Vehicles) vérifiée par la mesure locale ; (3) contacteur sur l'alimentation de la Green'Up, en secours, **après validation professionnelle**.
- **Constat P0 :** une charge 20 → 80 % demande environ 9-10 h à 3,2-3,5 kW, soit plus qu'une plage HC de 8 h (voir le rapport P0).
