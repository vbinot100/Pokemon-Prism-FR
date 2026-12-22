# Installer la bêta 6

## 1. Préparer la bonne base

1. Utiliser une copie personnelle de Pokémon Cristal anglais (USA), compatible avec le patch officiel de RainbowDevs.
2. Préparer Pokémon Prism **0.95.0254** au moyen du [site officiel](https://rainbowdevs.com/title/prism/) et des [instructions officielles](https://rainbowdevs.com/prism-setup).
3. Vérifier la ROM anglaise obtenue : 2 097 152 octets et CRC32 `2E883C15`. Ne pas prendre une ROM déjà traduite ou une autre version de Prism.

## 2. Appliquer le patch

Lorsque sa diffusion est autorisée, récupérer le fichier `Prism_FR_b0254_beta6.bps` dans la release correspondante. Ouvrir [Rom Patcher JS](https://www.marcrobledo.com/RomPatcher.js/).

- ROM file : sélectionner la ROM **Prism anglaise** vérifiée.
- Patch file : sélectionner le BPS de traduction.
- Vérifier que la source correspond à l'empreinte attendue.
- Appliquer le patch et sauvegarder le résultat sous un nouveau nom, par exemple `Prism_FR_b0254_beta6.gbc`.

Le CRC32 du résultat doit être `BCB065A1`. Ne jamais ignorer une erreur de checksum ni empiler les bêta : chaque version s'applique directement à la base anglaise.

## 3. Jouer

Sur émulateur : ouvrir le nouveau fichier GBC. RainbowDevs recommande notamment BGB, SameBoy et Emulicious.

Sur FPGBC/Game Boy Color : transférer le fichier GBC sur une cartouche flash compatible selon les instructions du fabricant, puis le lancer. La compatibilité de la bêta 6 sur FPGBC reste à confirmer ; les éventuels problèmes de flashcart ou de firmware doivent être distingués des problèmes de traduction.

## 4. Préserver la sauvegarde

Sauvegarder dans le jeu, si possible dans un Centre Pokémon, hors séquence scénarisée, puis quitter normalement et copier le fichier de sauvegarde sur un autre support. Ne pas écraser la sauvegarde d'origine. Le transfert entre bêta de la traduction n'a pas été validé exhaustivement. Pour tester, travailler sur une copie de la sauvegarde selon la procédure de l'émulateur/cartouche, en conservant le fichier initial et l'ancienne ROM. Une nouvelle partie est conseillée pour un test de référence. Un save state d'une autre ROM n'est pas un substitut à une sauvegarde dans le jeu.

## Empreintes vérifiées

| Fichier | CRC32 | SHA-256 |
|---|---|---|
| Base Prism anglaise | 2E883C15 | dea0729edbc5923f1af1fbd9c79e56cd7ff255642bca12f7fb146d506196077d |
| Patch BPS bêta 6 | 62D50887* | cfb59a9166649be94c80231096d43a8bf4e1b7af19ea70e0d9ed200a6c769f58 |
| Résultat FR | BCB065A1 | 0ef0d9008599c500a6a5f51eeeb7b57765349eab94d656c4a9f67ff78df3bb39 |

*Checksum interne BPS calculé en excluant les quatre derniers octets. La taille du patch est de 555 994 octets.

Vérification hors ligne facultative avec Python 3 (depuis la racine du dépôt) :
```sh
python tools/verifier.py --base pokeprism.gbc --patch Prism_FR_b0254_beta6.bps --resultat Prism_FR_b0254_beta6.gbc
```
Le script ne modifie aucun fichier. Les trois arguments sont indépendants.
