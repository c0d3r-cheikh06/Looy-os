# LOOY OS 0.1 (développement)
Live Debian 13 + XFCE, en français (AZERTY), avec l'installateur Calamares.

## Construire et publier
1. Créer un dépôt GitHub public et y pousser ce dossier (y compris `.github`).
2. Onglet Actions > build-iso > Run workflow.
3. L'ISO et son empreinte SHA-256 apparaissent dans Releases.

## Limites
- Démarrage et terminal testés en machine virtuelle (QEMU) ; installation sur disque pas encore testée.
- Installateur encore aux couleurs de Debian ; garder Internet connecté pendant l'installation.
- Pas encore de LOOY AI, de thèmes ni d'écran de démarrage.
- Tester dans une machine virtuelle avant tout ordinateur réel.

## Terminal en français
Taper `installer ssh` ou `je veux installer ssh` affiche `sudo apt install ssh` et demande confirmation.
Règles locales, sans IA. Pour l'instant, éviter les apostrophes (Bash les lit comme des guillemets).
