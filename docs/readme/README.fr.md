<div align="center">

# ForeverGM Panel

**Repérez un lieu. Préparez une rencontre. Offrez aux joueurs une histoire à raconter.**

![ForeverGM Panel – Un maître de jeu invoque un dragon au-dessus d’une carte du monde](../../assets/forever-gm-panel.png)

<!-- languages:start -->
🌐 [English](../../README.md) · [Deutsch](README.de.md) · [Русский](README.ru.md) · **Français** · [Español](README.es.md)<br>
[Italiano](README.it.md) · [Português (Brasil)](README.pt-BR.md) · [한국어](README.ko.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md)
<!-- languages:end -->

**WoW Forever** · **ForeverCore** · **11 pages MJ** · **12 langues**

[**Télécharger Stable 1.3.0**](https://github.com/OxideGer/ForeverGMPanel/archive/refs/heads/ForeverGMPanel-stable.zip) · [**Télécharger Dev 1.3.2**](https://github.com/OxideGer/ForeverGMPanel/archive/refs/heads/ForeverGMPanel-dev.zip)

[**📖 Wiki**](https://github.com/OxideGer/ForeverGMPanel/wiki/FR-Home) · [Installation](#doc-installation) · [Créer une rencontre](#doc-build-an-encounter) · [Assistance aux joueurs](#doc-player-support) · [Gestion du serveur](#doc-server-management) · [Commandes](#doc-command-reference) · [Modifications](../../ForeverGMPanel/CHANGELOG.txt)

</div>

Imaginez vos joueurs arrivant à un carrefour familier. Ce soir, une barricade coupe la route, un garde crie un avertissement et un dragon attend de l’autre côté.

Avec **ForeverGM Panel**, inspectez le carrefour, essayez la barricade en taille réelle et donnez vie au garde depuis une seule fenêtre en jeu. Si un joueur a besoin d’aide en pleine action, son personnage, son équipement et ses sorts sont à quelques clics.

Le panneau offre aux maîtres de jeu sur **ForeverCore** une interface visuelle pour les commandes serveur. Cherchez par nom, examinez les modèles 3D et survolez les boutons pour lire leurs commandes.

<a name="doc-choose-your-build"></a>
## Choisir une version

| Version | Contenu |
| --- | --- |
| [**Stable 1.3.0**](https://github.com/OxideGer/ForeverGMPanel/tree/ForeverGMPanel-stable) | Version fournie avec le lanceur ForeverCore. Les 11 pages, les catalogues 3D, les outils de métier et les évènements mondiaux sont inclus. |
| [**Dev 1.3.2**](https://github.com/OxideGer/ForeverGMPanel/tree/ForeverGMPanel-dev) | Dernière version de cette branche. Confirmations plus visibles, paramètres de population fournis par le serveur et correction des commandes après la mort ou sous forme de fantôme. |

> [!IMPORTANT]
> **Votre serveur fixe les droits MJ.** L’extension envoie les mêmes commandes que vous pourriez taper vous-même. Il vous faut un serveur ForeverCore compatible et un compte autorisé pour chaque action. La page Bots utilise PlayerbotV2.

<a name="doc-installation"></a>
## Installation

1. Fermez WoW et téléchargez **Stable** ou **Dev** ci-dessus.
2. Décompressez le ZIP. Ouvrez le dossier du dépôt et copiez le dossier **intérieur** `ForeverGMPanel` dans `_forever_/Interface/AddOns/`. En cas de mise à jour, remplacez l’ancienne copie.
3. Vérifiez que le fichier se trouve ici : `_forever_/Interface/AddOns/ForeverGMPanel/ForeverGMPanel.toc`.
4. Lancez le jeu, activez **ForeverGM Panel** dans la liste des extensions et tapez **`/fgm`** ou cliquez sur le bouton de la minicarte.

**Première visite ?** Essayez `/fgm objects` et cherchez un décor connu. Faites glisser le modèle pour le tourner et utilisez la molette pour zoomer. Explorez le catalogue avant de placer quoi que ce soit dans le monde.

<a name="doc-build-an-encounter"></a>
## Créer une rencontre

### 🗺️ Trouvez le lieu idéal

Ouvrez **Téléportation** pour chercher parmi les destinations enregistrées du serveur ou rejoindre une capitale ou une zone Forever. Une fois l’approche trouvée, tournez-vous vers l’arrivée des joueurs et choisissez **Mémoriser ici**.

Votre favori personnel mémorise carte, coordonnées **et orientation**. Nommez-le *Entrée du carrefour* pour reprendre le même point de vue après chaque changement. Le favori reste local. Vous pouvez aussi envoyer un joueur vers une destination serveur enregistrée, même hors ligne.

### 🏗️ Voyez votre décor en taille réelle

Une barricade parfaite dans le visualiseur peut bloquer toute la route. **Objets du monde** permet de vérifier ses dimensions avant l’enregistrement.

1. Trouvez un objet par son nom, ouvrez vos favoris ou explorez les objets alentour.
2. Placez-vous à l’emplacement voulu et choisissez **Tester dans le monde (30 s)**.
3. Confirmez l’aperçu et faites-en le tour. La copie temporaire disparaît après 30 secondes.
4. Lorsque l’emplacement vous convient, placez une copie permanente. Ajustez la scène avec **Déplacer ici** et les commandes de rotation.

Vous pouvez aussi activer un objet, lister ses apparitions ou supprimer un exemplaire placé. Vérifiez l’exemplaire choisi avant de modifier une zone fréquentée.

### 🐉 Distribuez les rôles

Ouvrez **Créatures**, cherchez un garde et inspectez son modèle 3D. Gardez les personnages récurrents dans vos favoris. Pour retrouver un PNJ dans son cadre habituel, **S'y rendre** cherche une créature correspondante sur la carte actuelle puis se rabat sur un point enregistré.

| Situation | Commande |
| --- | --- |
| Répéter la rencontre | **Apparition temporaire** crée une créature temporaire à votre position. |
| Installer un gardien permanent | **Faire apparaître ici (enregistré)** enregistre une apparition persistante. Vérifiez le modèle dans la confirmation. |
| Prévenir les joueurs | Ciblez le garde et utilisez **Dire** ou **Crier** pour lui faire prononcer une réplique. |
| Jouer vous-même un rôle | **Métamorphose** change votre apparence à partir d’un identifiant visuel. **Annuler la métamorphose** rétablit votre apparence habituelle. |

### 🎪 Faites entrer la fête en ville

Ouvrez **Évènements** et choisissez **Événements actifs** pour voir les évènements en cours. Cherchez par nom ou utilisez les raccourcis pour **Foire de Sombrelune**, le **concours de pêche** et les fêtes saisonnières.

Examinez les détails avant de lancer ou d’arrêter un évènement. Les deux actions demandent confirmation. Après un changement, utilisez à nouveau **Événements actifs** pour actualiser la liste du serveur.

**Une idée pour commencer** — enregistrez un lieu de pêche, prévisualisez quelques décors sur la rive et confiez l’annonce d’ouverture à un PNJ temporaire. Consultez ensuite les détails du concours de pêche et décidez quand le lancer.

<a name="doc-player-support"></a>
## Assistance aux joueurs

### 🛡️ Outils MJ et joueurs

Un joueur est bloqué. Ouvrez **Outils MJ** pour le dégager, le faire descendre de monture, le ressusciter ou réparer son équipement. Passez à **Joueurs** pour examiner le personnage sélectionné en 3D avant d’agir.

- **Travaillez en coulisses.** Gérez mode MJ, visibilité, vol et insigne de chat. Réglez la vitesse et la taille avec les curseurs.
- **Examinez un problème de personnage.** Listez les auras actives, inspectez la cible et utilisez les réglages de niveau, d’or et de personnage.
- **Assurez la modération.** Précisez la durée et consignez le motif d’une mise en sourdine ou d’un bannissement.

Dans **Dev**, **Tuer**, **Retirer les auras**, **Recharges à zéro** et **Réapparition** ont leur propre section **À utiliser avec précaution**. Un petit **!** signale les commandes qui demandent actuellement confirmation.

### 🗡️ Objets · Choisissez la bonne récompense

Cherchez un objet par nom sur le serveur et filtrez par qualité ou type. Parcourez les armures, armes et montures puis essayez armes et armures sur votre personnage dans l’aperçu.

Gardez les prix dans vos **favoris** et consultez les objets distribués récemment à l’arrivée du gagnant suivant. Donnez un objet à votre personnage, à la cible ou à un personnage nommé, envoyez-le par courrier ou cherchez ses propriétaires.

### 📖 Sorts, talents et métiers

Cherchez dans les sorts du serveur ou parcourez le grimoire d’une classe. Sélectionnez un sort, vérifiez le destinataire et confirmez son apprentissage pour vous ou la cible. Vous pouvez aussi chercher un talent. Apprendre un sort ne change pas la répartition des points de talent.

**Vous testez une recette ?** Ouvrez **Sorts et talents → Métiers** et sélectionnez votre personnage, un joueur ou un bot. Recréez la compétence précise sans former un artisan depuis le début.

| Commande | Résultat |
| --- | --- |
| **Apprendre le métier** | Commencer au rang Apprenti avec 1 point. |
| **Fixer le niveau** | Choisir un niveau de 1 à 300. Les rangs nécessaires sont appris d’abord. |
| **Max (300)** | Apprendre tous les rangs jusqu’à Artisan et atteindre 300. |
| **Maximiser + toutes les recettes** | Ajouter toutes les recettes du métier connues du serveur. Indisponible pour les métiers de récolte et la pêche. |
| **Retirer le métier** | Supprimer le métier, la compétence et toutes ses recettes apprises. |

Le panneau demande confirmation et revérifie la cible avant d’envoyer une commande de métier.

<a name="doc-server-management"></a>
## Gestion du serveur

### 📣 Serveur · Coordonnez la maintenance

Consultez les informations et les requêtes, envoyez une annonce et programmez un redémarrage ou un arrêt différé. Si le groupe a besoin d’une minute pour finir, **Annuler le redémarrage / l'arrêt** interrompt le compte à rebours. La même page permet de recharger les données.

### 🤖 Bots · Gérez la population PlayerbotV2

Examinez les rapports et gérez la population du monde. Les commandes globales permettent de connecter, déconnecter, invoquer ou régler le niveau de tous les bots. Vérifiez leur portée avant de les utiliser sur un royaume fréquenté.

Dans **Dev**, l’ouverture de **Bots** interroge le serveur sur son réglage **POPULATION DU MONDE**. Choisissez **Config** pour redonner la main aux fichiers de configuration du serveur.

### ⌨️ Console · Gardez vos meilleures commandes

Exécutez une commande, retrouvez-la dans l’historique ou conservez-la pour la prochaine session. Si les mêmes vérifications reviennent avant chaque évènement, placez-les dans **COMMANDES ENREGISTRÉES**.

<a name="doc-whats-new-in-dev"></a>
## Nouveautés de Dev

| Version | Apport |
| --- | --- |
| **1.3.2** | **La résurrection fonctionne en fantôme.** Lorsque WoW bloque la parole après la mort, le panneau envoie les commandes par chuchotement à soi-même. Merci à Karrz pour le signalement et la correction. |
| **1.3.1** | Population de bots communiquée par le serveur, bouton **Config**, confirmations plus visibles et section **À utiliser avec précaution**. Les commandes d’évènements mondiaux sont regroupées dans **Évènements**. |
| **1.3.0 · Stable** | Introduction de la page **Évènements** avec raccourcis de fêtes, détection des évènements actifs et confirmation du lancement et de l’arrêt. |

[Lire le journal complet](../../ForeverGMPanel/CHANGELOG.txt)

<a name="doc-command-reference"></a>
## Référence des commandes

Ajoutez le nom d’une page à `/fgm` pour y accéder directement.

| Aménagement du monde | Assistance aux joueurs | Administration |
| --- | --- | --- |
| `/fgm teleport` | `/fgm gm` | `/fgm server` |
| `/fgm objects` | `/fgm player` | `/fgm bots` |
| `/fgm creatures` | `/fgm items` | `/fgm console` |
| `/fgm events` | `/fgm spells` | |

| Raccourci | Action |
| --- | --- |
| `/fgm` ou `/forevergm` | Afficher ou masquer le panneau |
| `/fgm settings` | Ouvrir les réglages, également disponibles par clic droit sur le bouton de la minicarte |
| `/fgm reset` | Réinitialiser la position de la fenêtre et afficher le panneau |
| `/fgm minimap` | Afficher ou masquer le bouton de la minicarte |
| `/fgm lang de` | Passer en allemand. Remplacez le code par celui de votre choix. |
| `/fgm help` | Afficher l’aide des commandes |

**Vous préférez une touche ?** Créez une macro avec `/run ForeverGMPanel_Toggle()`, placez-la sur une barre d’actions et associez sa case à une touche.

<details>
<summary><strong>Langues et paramètres en jeu</strong></summary>

Choisissez **Options → Extensions → ForeverGM Panel** ou utilisez `/fgm lang` avec l’un des codes suivants.

| Langue | Code | Langue | Code |
| --- | --- | --- | --- |
| English (US) | `en` | English (UK) | `gb` |
| Deutsch | `de` | Français | `fr` |
| Español | `es` | Español (México) | `mx` |
| Italiano | `it` | Português (Brasil) | `br` |
| Русский | `ru` | 한국어 | `ko` |
| 简体中文 | `cn` | 繁體中文 | `tw` |

</details>

<details>
<summary><strong>Pourquoi ma commande n’a-t-elle pas fonctionné ?</strong></summary>

- **Recherche vide.** La recherche interroge le serveur. Laissez-lui le temps de répondre.
- **Commande apparue dans le chat en combat.** Vérifiez-la et appuyez sur Entrée pour l’envoyer.
- **Commande refusée.** Survolez le bouton pour identifier la commande et vérifiez les droits de votre compte auprès de l’administrateur.
- **Boutons inactifs après la mort.** Le correctif pour personnages morts et fantômes figure dans Dev 1.3.2.

</details>

<details>
<summary><strong>Branches et versions archivées</strong></summary>

Le panneau est développé dans le module serveur PlayerbotV2. Les nouvelles versions sont copiées dans ce dépôt.

- `ForeverGMPanel-dev` suit la dernière version de développement.
- `ForeverGMPanel-stable` suit la version fournie avec le lanceur.
- `ForeverGMPanel-beta/<version>` conserve les différentes versions depuis la 1.3.0. Les changements antérieurs figurent dans le journal.

</details>

<a name="doc-guides-and-community"></a>
## Guides et communauté

[Guide en anglais](../../ForeverGMPanel/README-EN.txt) · [Guide en allemand](../../ForeverGMPanel/README-DE.txt) · [Rejoindre le Discord](https://discord.gg/QJBM6tR3E4)

Créé par **Tempritscher (OxideGer)** pour la communauté WoW Forever.

<a name="doc-copyright-and-license"></a>
## Droits d’auteur et licence

Copyright (C) 2026 Tempritscher (OxideGer)

Sous [licence publique générale GNU, version 2](../../LICENSE). Vous pouvez utiliser, modifier et partager cette extension. Si vous la diffusez, modifiée ou non, vous devez

- conserver les mentions de droits d’auteur et la licence,
- indiquer clairement vos modifications,
- fournir le code source complet sous la même licence.

Il est interdit de présenter ce code comme le vôtre ou de l’intégrer à un projet à code source fermé.

<!-- translated-from: d234cdb291f0eba0f2bba289b1e1b918e0e3fa2dc1e285db0eac17f74483b2b9 -->
