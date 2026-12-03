# NES : l'audio d'expansion (le son supplémentaire de la Famicom)

Au Japon, une cartouche Famicom pouvait contenir **sa propre puce sonore**. La console envoyait son son normal à la cartouche, la puce y ajoutait ses canaux supplémentaires, et le mélange revenait vers la télé. Quand Nintendo a redessiné la fente à cartouche pour la NES, ces deux broches audio ont disparu. Le chemin existe encore, mais il aboutit au **port d'expansion** sous la console, qui n'a jamais servi.

Résultat : des jeux japonais comme *Akumajou Densetsu* (le Castlevania III japonais), *Gimmick!* ou *Lagrange Point* sonnent nettement plus riches sur une Famicom que sur une NES d'origine. Sur une NES à chargement frontal, **une seule résistance** entre deux broches du port d'expansion ramène ce son, en 30 minutes environ.

!!! info "Sources"
    Ce guide s'appuie sur les pages du NESdev Wiki sur le [port d'expansion](https://www.nesdev.org/wiki/Expansion_port){ target=_blank }, les [broches EXP](https://www.nesdev.org/wiki/EXP_pins){ target=_blank }, le [connecteur de cartouche](https://www.nesdev.org/wiki/Cartridge_connector){ target=_blank } et les [jeux avec audio d'expansion](https://www.nesdev.org/wiki/List_of_games_with_expansion_audio){ target=_blank }, ainsi que sur [l'article du ConsoleMods Wiki sur l'audio d'expansion](https://consolemods.org/wiki/NES:Expansion_(EXP)_Audio_Mod){ target=_blank }. Les conseils de volume viennent du [mod avec potentiomètre 100k de Curriculum Crasher](https://curriculumcrasher.com/2017/01/24/nes-expanded-audio-100k-pot-mod/){ target=_blank }. Tout est en anglais. Les schémas et les photos de cette page sont des originaux de PixelNet.

## Ce que ça fait

- **Fait jouer les canaux sonores supplémentaires** des jeux Famicom qui ont une puce sonore, par la sortie audio normale de la NES.
- **Fonctionne avec les cartouches flash** compatibles avec l'audio d'expansion (EverDrive N8 / N8 Pro et autres), et avec les **cartouches Famicom** sur un adaptateur câblé pour l'audio (voir plus bas).
- **Ne change rien aux jeux NES ordinaires :** ils n'envoient rien sur cette broche.
- **Réversible :** une seule résistance à dessouder.

!!! warning "Il vous faut une source d'audio d'expansion"
    Le mod seul n'ajoute aucun son. Il vous faut aussi une cartouche flash avec audio d'expansion, ou une cartouche Famicom sur un adaptateur qui transporte l'audio. Un adaptateur Famicom ordinaire **ne le fait généralement pas**.

## Comment ça fonctionne

Sur le connecteur 60 broches de la Famicom, la **broche 45** envoie le son de la console à la cartouche et la **broche 46** ramène le son mélangé. La plupart des cartouches relient simplement les deux. Les cartouches avec une puce sonore placent leur propre mélangeur entre les deux.

Le connecteur 72 broches de la NES n'a aucune broche audio. Il a plutôt dix lignes **EXP** (EXP0 à EXP9) qui vont directement au port d'expansion. La norme moderne, utilisée par les cartouches flash, les jeux homebrew et les adaptateurs récents, est d'envoyer l'audio d'expansion sur **EXP6** (broche 54 de la cartouche, broche 9 du port d'expansion). La NES a aussi une **entrée de mélange audio** sur la broche 3 du port d'expansion. Relier les deux par une résistance complète le chemin.

![Le son supplémentaire va de la cartouche à la broche 9 du port d'expansion, passe par la résistance de 47 kΩ jusqu'à la broche 3, puis vers la sortie audio de la NES](../assets/guides/nes-expansion-audio/expaudio-path-fr.png){ .pn-diagram }

## Les puces sonores

| Puce | Fabricant | Quelques jeux (versions japonaises) |
|---|---|---|
| **VRC6** | Konami | *Akumajou Densetsu* (Castlevania III), *Madara*, *Esper Dream 2* |
| **VRC7** | Konami | *Lagrange Point* (synthèse FM) |
| **Namco 163** | Namco | *King of Kings*, *Megami Tensei II*, *Rolling Thunder* |
| **Sunsoft 5B** | Sunsoft | *Gimmick!* |
| **MMC5** | Nintendo | *Just Breed*, *Metal Slader Glory* |
| **FDS** | Nintendo | Jeux du Famicom Disk System : *The Legend of Zelda*, *Metroid*, *Doki Doki Panic*... (il faut une cartouche flash qui émule le FDS) |

Quelques autres cartouches japonaises ont des puces de voix ou d'échantillons. La liste NESdev en lien plus haut les donne toutes.

## Compatibilité

| Console | Ce guide |
|---|---|
| **NES-001** (chargement frontal) | ✅ |
| NES-101 (chargement par le haut) | ❌ Pas de port d'expansion ni d'EXP6. Un autre mod existe (sur EXP9, broche 51 de la cartouche), pas couvert ici |
| Famicom / AV Famicom | Rien à faire : l'audio d'expansion fonctionne d'origine |
| NES avec un **Hi-Def NES** | Habituellement inutile : la trousse HDMI gère elle-même l'audio d'expansion. Vérifiez son manuel |

## Ce qu'il vous faut

- **Résistance de 47 kΩ**, 1/4 W
- **Fer à souder**, soudure fine et flux
- **Gaine thermorétractable** ou ruban Kapton, pour isoler les pattes
- **Multimètre**, pour confirmer les broches
- **Tournevis Phillips**
- *Optionnel, pour un bouton de volume :* une **résistance de 20 kΩ** et un **potentiomètre de 50 kΩ ou 100 kΩ** (voir « Équilibrer le volume »)

Voici la résistance utilisée sur les photos plus bas : une résistance à couche métallique à 5 bandes, 1 %. Lisez-la à partir de la bande jaune (elle paraît verdâtre sur le corps bleu) : **jaune, violet, noir, rouge, brun** = 47 kΩ. Si vous doutez des couleurs, vérifiez-la au multimètre avant de souder.

![Une résistance de 47 kΩ 1 % seule, bandes jaune, violet, noir, rouge, brun](../assets/guides/nes-expansion-audio/photo-resistor-fr.jpg){ .pn-diagram }

## Étapes

### 1. Ouvrir la console

Débranchez tout. Retirez les 6 vis sous la console et soulevez le boîtier du dessus. Retirez les vis qui tiennent le blindage métallique et le chariot de cartouche, puis sortez la carte mère et le connecteur 72 broches.

### 2. Trouver le port d'expansion

Retournez la carte mère pour voir le côté des soudures. Le connecteur du port d'expansion est monté de l'autre côté de la carte, donc ici vous ne voyez que ses broches : **deux longues rangées de 24 soudures**, côte à côte, avec un **picot de plastique noir à chaque bout**. Sur la NES-001, il se trouve dans la moitié basse de la carte, parallèle au bord cartouche (les contacts dorés qui entrent dans le connecteur 72 broches). On soude la résistance directement sur ces soudures : aucun fil à passer et pas besoin d'ouvrir le volet sous la console.

![Dessous de la carte mère de la NES : la flèche montre le connecteur du port d'expansion, deux rangées de 24 broches entre deux picots noirs, avec la résistance déjà en place](../assets/guides/nes-expansion-audio/photo-board-fr.jpg){ .pn-diagram }

### 3. Repérer les broches 3 et 9

Les broches 1 à 24 sont sur la rangée **la plus loin du bord cartouche**. La broche 1 est la première de cette rangée, du côté indiqué sur la photo plus haut. La broche 1 est le **+5 V** et la broche 2 est la **masse**. La broche 3 est la suivante, et la broche 9 est six broches plus loin.

![Broches 1 à 9 du port d'expansion : la broche 3 est l'entrée de mélange audio et la broche 9 est EXP6, reliées par une résistance de 47 kΩ](../assets/guides/nes-expansion-audio/expaudio-port-fr.png){ .pn-diagram }

!!! warning "Confirmez avant de souder"
    Mettez le multimètre en mode continuité et vérifiez que **la broche 2 sonne avec la masse** (le blindage métallique ou un trou de vis de masse). Ça vous indique de quel côté est la broche 1. Puis recomptez. La broche **9** est EXP6 ; la broche **6** est EXP9 : on les confond facilement.

### 4. Souder la résistance

Soudez la **résistance de 47 kΩ** entre la **broche 9** et la **broche 3**, directement sur leurs soudures. Pliez les pattes pour que le corps soit couché à plat entre les deux rangées, ajoutez un peu de soudure fraîche sur chaque joint et ne faites pas de pont avec les broches voisines. Coupez le surplus des pattes, et isolez-les avec de la gaine ou du Kapton si elles passent près d'autres soudures.

![Gros plan des broches du port d'expansion numérotées de 1 à 9, avec la résistance de 47 kΩ soudée sur les broches 3 et 9](../assets/guides/nes-expansion-audio/photo-pins-fr.jpg){ .pn-diagram }

### 5. Préparer votre cartouche

- **Cartouche flash :** plusieurs ont besoin d'un réglage ou d'un cavalier pour envoyer l'audio sur EXP6. Vérifiez le manuel de votre cartouche. Par exemple, ConsoleMods indique que certaines EverDrive N8 Pro demandent de changer un cavalier.
- **Cartouche Famicom sur un adaptateur :** l'adaptateur doit relier la **broche 46** Famicom à la **broche 54** NES (EXP6). Un simple fil peut donner un son beaucoup trop fort avec la 47 kΩ déjà dans la console ; ConsoleMods suggère environ **53 kΩ** dans ce fil (une 51 kΩ est la valeur courante la plus proche).

### 6. Tester avant de refermer

Remettez le connecteur 72 broches, branchez l'alimentation, la vidéo et une manette. Jouez à un jeu avec audio d'expansion : vous devriez entendre les canaux supplémentaires. Puis jouez à un jeu NES ordinaire : il devrait sonner exactement comme avant.

### 7. Refermer la console

Remettez la carte mère, le blindage, le chariot et le boîtier en place, dans l'ordre inverse.

## Équilibrer le volume

Chaque puce, et chaque cartouche, mélange son son différemment, donc une résistance fixe donne un seul équilibre. Ce sont les jeux VRC6 et FDS qui varient le plus. Si les canaux supplémentaires sont trop forts ou trop faibles, vous pouvez :

- **Changer la résistance :** valeur plus haute = audio d'expansion plus faible, valeur plus basse = plus fort. N'allez pas trop bas : ConsoleMods rapporte que 22 kΩ est déjà trop fort avec une cartouche flash.
- **Ajouter un bouton de volume :** remplacez la 47 kΩ par une **résistance de 20 kΩ en série avec un potentiomètre de 50 kΩ ou 100 kΩ**. Gardez la résistance fixe : à 0 Ω, l'audio d'expansion serait beaucoup trop fort.

## Dépannage

| Problème | Solution |
|---|---|
| Aucun son supplémentaire | Vérifiez la cartouche : réglage ou cavalier de la cartouche flash, ou adaptateur qui ne transporte pas l'audio. Puis vérifiez que la résistance est bien sur les broches 9 et 3 |
| Les canaux supplémentaires sont beaucoup trop forts | L'adaptateur a un fil direct en plus de la résistance de la console. Ajoutez environ 51 kΩ dans l'adaptateur, ou augmentez la valeur de la résistance |
| Les canaux supplémentaires sont trop faibles | Baissez un peu la valeur de la résistance (22 kΩ est déjà trop fort), ou ajoutez le bouton de volume |
| Souffle ou bourdonnement dans tous les jeux | Cherchez un pont de soudure ou une patte de résistance mal fixée. ConsoleMods suggère qu'une résistance de 1 kΩ entre EXP6 et la masse peut réduire le bruit dans certains montages |
| La console ne démarre plus | Cherchez un pont de soudure sur le port d'expansion, surtout vers la broche 1 ou 2. Retirez-le avant de rallumer |

!!! tip "Vous voulez qu'on s'en occupe ?"
    PixelNet peut ajouter l'audio d'expansion pendant une remise à neuf du connecteur 72 broches, un changement de condensateurs ou une autre installation sur NES. Écrivez à [support@pixelnet.ca](mailto:support@pixelnet.ca) ou visitez [pixelnet.ca](https://pixelnet.ca/fr).

Des questions : [support@pixelnet.ca](mailto:support@pixelnet.ca)
