# Carte de visite Betterdigs — recto services / verso papayes

Format fini **85 × 55 mm**, fond perdu **3 mm** (fichier 91 × 61 mm). Texte à 4 mm minimum du bord de coupe.

| Fichier | Usage |
|---|---|
| `carte-visite-betterdigs-impression.pdf` | **À envoyer à l'imprimeur** (2 pages : recto, verso ; polices incorporées, logo et QR vectoriels) |
| `recto.png`, `verso.png`, `recto.jpg`, `verso.jpg` | Images 600 dpi au format fini (WhatsApp, réseaux sociaux, validation) |
| `logo-betterdigs-couleur.svg`, `logo-betterdigs-blanc.svg` | Logo vectorisé (fond clair / fond foncé) |
| `statut-whatsapp.jpg`, `statut-whatsapp.png` | Recto + verso sur une page 1080 × 1920 pour les statuts WhatsApp (source : `statut.html`) |
| `statut-1-creme`, `statut-2-soleil`, `statut-3-nuit` (.jpg/.png) | 3 variantes de statut WhatsApp (source : `statut-variantes.py`) |
| `carte.html`, `build.py`, `render.js` | Sources : `python3 build.py && node render.js` régénère tout |
| `vectoriser_logo.py` | Vectorisation du logo à partir de l'image fournie |

**QR codes** (vérifiés au décodage) :
- Recto : fiche contact (vCard) — Betterdigs SARL, +223 77 19 38 58, betterdigs19@yahoo.com, Magnambougou Bamako.
- Verso : ouvre WhatsApp vers +223 77 19 38 58 avec le message « Bonjour Betterdigs, je souhaite commander des papayes. »

**Conseils d'impression** : papier couché mat 350 g, pelliculage mat recto-verso, couleurs CMJN (vert ≈ C90 M30 Y75 K35, jaune ≈ C0 M25 Y100 K0). Demander un BAT (épreuve) avant tirage.
