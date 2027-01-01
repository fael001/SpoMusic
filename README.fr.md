# SpoMusic 0.2.1.6

[Español](README.md) · [English](README.en.md) · [Português (Brasil)](README.pt-BR.md) · [Français](README.fr.md) · [Русский](README.ru.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md)

![SpoMusic](art/word.png)

Application de bureau Windows indépendante, gratuite et libre, maintenue par FaelWTF sous licence GPL-3.0-only.

## Fonctionnalités

- Bibliothèque audio à interface graphite et violette, sélection de pistes, aperçu des métadonnées et des pochettes.
- Conversion et édition des tags de fichiers audio locaux (MP3, M4A, Opus, FLAC et WAV), suivi des fichiers et sauvegarde des tags.
- Consultation des métadonnées publiques de Spotify avec des sources autorisées uniquement, validation HTTPS et contrôle des correspondances.
- Huit langues avec préférence mémorisée : espagnol, anglais, portugais du Brésil, français, russe, japonais, chinois simplifié et traditionnel.

Utilisez exclusivement vos propres fichiers, des œuvres du domaine public ou du contenu que vous êtes autorisé à télécharger et convertir. Respectez les conditions de chaque plateforme. L'accès aux métadonnées ne confère aucun droit sur les enregistrements, pochettes ou paroles. SpoMusic n'est pas un service Spotify ou YouTube.

## Installation sous Windows

[Installateur officiel](https://github.com/fael001/SpoMusic/releases/download/v0.2.1.6/SpoMusic-Setup-0.2.1.6.exe) · [Sommes SHA-256](https://github.com/fael001/SpoMusic/releases/download/v0.2.1.6/SHA256SUMS.txt) · [Code source de l'application](https://github.com/fael001/SpoMusic/releases/download/v0.2.1.6/SpoMusic-0.2.1.6-fuentes.zip) · [Sources et compilation de l'installateur](https://github.com/fael001/SpoMusic/releases/download/v0.2.1.6/SpoMusic-Setup-0.2.1.6-fuentes.zip)

Windows x64, Internet (environ 145 Mo de dépendances vérifiées) et 650 Mo d'espace libre. Aucun Python préinstallé ni droit d'administrateur requis. Choisissez un dossier parent local accessible en écriture ; le programme crée un sous-dossier SpoMusic (chemin total de 80 caractères maximum), avec des raccourcis facultatifs et un désinstallateur. Aucun fichier existant n'est écrasé.

**L'installateur n'est pas signé numériquement.** Vérifiez la somme SHA-256 avant de l'exécuter et ne désactivez pas la protection Windows. Les binaires tiers sont téléchargés sur leurs sites officiels, avec vérification des sommes, sous leurs propres licences.

## Mises à jour

Dans Paramètres, recherchez les mises à jour manuellement ou activez/désactivez la vérification au démarrage. Le logiciel consulte la version stable officielle sur GitHub, affiche les notes en texte brut et ouvre la page officielle à votre demande ; il ne télécharge ni n'exécute automatiquement les mises à jour.

Pour mettre à jour : fermez SpoMusic, sauvegardez vos fichiers, vérifiez le nouvel installateur puis désinstallez l'ancienne version dans Applications installées de Windows. Les fichiers personnels nouveaux ou modifiés et les préférences sont conservés. Ne supprimez pas les dossiers résiduels ; choisissez un autre dossier parent accessible en écriture si besoin.

## Exécution depuis les sources

Windows x64 et Python 3.11 ou ultérieur. Dans PowerShell, depuis le dossier du projet :

```powershell
python -m venv .entorno
.\.entorno\Scripts\python.exe -m pip install -r requirements.lock.txt
.\.entorno\Scripts\python.exe consola.py diagnostico
.\.entorno\Scripts\python.exe fael.py
```

La version 0.2.1.6 a réussi 62 tests automatisés sous Windows ; les huit interfaces, l'installation, le lancement et la désinstallation ont été vérifiés. Les tests utilisent de l'audio synthétique et un transport simulé, sans enregistrement commercial.

## Licence et assistance

Copyright (C) 2026 FaelWTF (Rafael Teherán García). [GPL-3.0-only](LICENSE) ; [notices de tiers](THIRD_PARTY_NOTICES.md). Les marques et licences tierces restent la propriété de leurs titulaires. Les utilisations permises par GPL-3.0-only ne nécessitent pas d'autorisation supplémentaire.

[Version et notes](https://github.com/fael001/SpoMusic/releases/tag/v0.2.1.6) · [Historique](CHANGELOG.md) · [Signaler un problème](https://github.com/fael001/SpoMusic/issues). Indiquez version, système, étapes de reproduction et erreur ; ne partagez pas de mots de passe, d'identifiants, de chemins privés ou de données personnelles. Pour un signalement privé ou des permissions hors licence : **bmw16bmx@gmail.com**.

Cette documentation traduite est maintenue sur main ; le tag v0.2.1.6 et les sommes de sa publication préservent la compilation exacte publiée.
