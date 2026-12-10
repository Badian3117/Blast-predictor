# Vente Papayes — Ferme Betterdigs

Caisse simple pour vendre les papayes au kilo, installable sur Android comme application (PWA), fonctionne hors ligne.

- `index.html` — toute l'application (vente, journal, corrections, rapport WhatsApp, réglages).
- `manifest.webmanifest`, `icons/` — installation et icônes.
- `sw.js` — fonctionnement hors ligne après la première ouverture.
- `installer.html` — page d'installation à envoyer au vendeur (Android et iPhone).
- `android/` — application Android (WebView qui embarque `index.html`), compilée par GitHub Actions (`.github/workflows/papayes-android.yml`).

Adresse une fois GitHub Pages actif sur `main` :
`https://badian3117.github.io/Blast-predictor/papayes/`

## Installation

Page à envoyer au vendeur : `https://badian3117.github.io/Blast-predictor/papayes/installer.html`

- **Android** : APK téléchargeable à une adresse fixe, remplacée à chaque modification de `papayes/` sur `main` :
  `https://github.com/Badian3117/Blast-predictor/releases/download/papayes-android/papayes.apk`.
  Chaque build porte la même signature (clé `android/keystore/papayes.jks`) et un numéro de version croissant :
  la mise à jour s'installe par-dessus sans perdre les ventes. Ne jamais désinstaller.
- **iPhone** : Apple n'autorise l'installation d'une application hors App Store qu'avec un compte développeur payant.
  L'application s'installe donc depuis Safari : **Partager → Sur l'écran d'accueil**. Elle fonctionne ensuite hors ligne.

> La clé de signature est publique (dépôt public). Le risque est limité : quelqu'un devrait faire installer
> volontairement un faux APK sur le téléphone du vendeur. N'installez l'APK que depuis le lien ci-dessus.

## Utilisation

1. **Réglages** : prix du kilo (600 FCFA par défaut), thème clair/sombre, nom du vendeur, numéro WhatsApp qui reçoit le rapport.
2. **Vente** : taper le nombre de kilos → **Valider** affiche le total → si le client accepte, **Valider la vente** enregistre la vente avec la date et l'heure.
   - **Plusieurs pesées** : taper un poids puis **＋ Ajouter une pesée**, recommencer ; le total en kg s'affiche au fur et à mesure. ⌫ sur une pesée vide reprend la précédente, **C** efface tout.
   - **Monnaie** : après le premier **Valider**, toucher les billets donnés par le client (ils s'additionnent) ou taper le montant : « Monnaie à rendre » s'affiche (ex. 2 kg = 1 200 F, le client donne 2 000 → rendre 800). Facultatif.
3. **Journal & rapport** : liste des ventes du jour (ou d'une autre date), **Corriger** une quantité ou **annuler** une vente (l'historique de correction est gardé et apparaît dans le rapport), **Envoyer le rapport WhatsApp**, export CSV pour Excel.

## Points importants

- Chaque vente garde le prix du moment : changer le prix ne modifie pas les ventes passées.
- Les données restent **dans le téléphone** (stockage du navigateur). Effacer les données de Chrome efface les ventes : utiliser **Réglages → Télécharger une sauvegarde** régulièrement. Un seul téléphone = une seule caisse (pas de synchronisation entre appareils).
- Les montants sont arrondis au franc près.
