# Vente Papayes — Ferme Betterdigs

Caisse simple pour vendre les papayes au kilo, installable sur Android comme application (PWA), fonctionne hors ligne.

- `index.html` — toute l'application (vente, journal, corrections, rapport WhatsApp, réglages).
- `manifest.webmanifest`, `icons/` — installation et icônes.
- `sw.js` — fonctionnement hors ligne après la première ouverture.

Adresse une fois GitHub Pages actif sur `main` :
`https://badian3117.github.io/Blast-predictor/papayes/`

## Utilisation

1. **Réglages** : prix du kilo (600 FCFA par défaut), thème clair/sombre, nom du vendeur, numéro WhatsApp qui reçoit le rapport.
2. **Vente** : taper le nombre de kilos → **Valider** affiche le total → si le client accepte, **Valider la vente** enregistre la vente avec la date et l'heure. Toucher le pavé après le premier appui oblige à revalider le total.
3. **Journal & rapport** : liste des ventes du jour (ou d'une autre date), **Corriger** une quantité ou **annuler** une vente (l'historique de correction est gardé et apparaît dans le rapport), **Envoyer le rapport WhatsApp**, export CSV pour Excel.

## Points importants

- Chaque vente garde le prix du moment : changer le prix ne modifie pas les ventes passées.
- Les données restent **dans le téléphone** (stockage du navigateur). Effacer les données de Chrome efface les ventes : utiliser **Réglages → Télécharger une sauvegarde** régulièrement. Un seul téléphone = une seule caisse (pas de synchronisation entre appareils).
- Les montants sont arrondis au franc près.
