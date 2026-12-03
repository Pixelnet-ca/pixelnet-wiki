# NES : retirer le verrouillage régional (CIC)

Chaque NES à chargement frontal a une petite puce de verrouillage qui vérifie la cartouche à l'allumage. Si le jeu vient d'une autre région, ou si la puce n'arrive pas à bien lire la cartouche, elle redémarre la console environ une fois par seconde : c'est le fameux **voyant rouge qui clignote**. Pour désactiver la puce, il suffit de **couper une broche**, en 15 minutes environ.

!!! info "Sources"
    Ce guide s'appuie sur [l'article de RetroSix sur l'installation sans région de la NES](https://retrosix.wiki/wiki/region-free-install-nes){ target=_blank } (en anglais) et sur ce qui est bien connu de la puce de verrouillage de la NES. Les schémas de cette page sont des originaux de PixelNet.

## Ce que ça fait

- **Joue les cartouches de toutes les régions :** les cartouches NTSC (Québec, É.-U.), PAL et asiatiques fonctionnent sur la même console.
- **Fini le clignotement causé par la puce de verrouillage.** La console arrête de redémarrer toute seule.
- **Simplifie les adaptateurs Famicom et les cartouches flash :** ils n'ont plus besoin d'avoir leur propre puce de verrouillage fonctionnelle.
- **Réversible :** on peut ressouder la broche n'importe quand.

!!! warning "Ça ne change pas le standard vidéo"
    Retirer le verrouillage ne transforme pas une console NTSC en console PAL. Un jeu PAL sur une NES d'ici tourne à 60 Hz au lieu de 50 Hz : beaucoup jouent **plus vite**, avec une musique plus aiguë, et quelques-uns peuvent avoir des bogues. C'est l'inverse sur une console PAL.

## Comment fonctionne le verrouillage

La puce de verrouillage s'appelle le **CIC**, ou **10NES**. C'est une puce de 16 broches sur la carte mère. La cartouche contient une jumelle de cette puce. À l'allumage, les deux font tourner le même programme côte à côte et comparent leurs réponses. Si elles ne concordent pas, la puce de la console la redémarre, encore et encore.

Chaque région a sa propre version de la puce, donc une cartouche d'une autre région échoue toujours à la vérification :

| Marquage de la puce | Région |
|---|---|
| **3193A** | NTSC (Québec, É.-U.) |
| **3195A** | PAL-B (la majeure partie de l'Europe) et Corée |
| **3196A** | Asie (Hong Kong) |
| **3197A** | PAL-A (R.-U., Italie, Australie) |

La **broche 4** de la puce lui dit quel rôle jouer : *serrure* (dans la console) ou *clé* (dans la cartouche). Seule la serrure peut redémarrer la console. Couper la broche 4 change ce réglage : la puce n'envoie plus jamais le reset.

## Compatibilité

| Console | Puce de verrouillage | Ce guide |
|---|---|---|
| **NES-001** (chargement frontal, toutes les régions) | ✅ Oui | ✅ |
| NES-101 (chargement par le haut) | ❌ Non | Déjà sans région, rien à faire |
| Famicom / AV Famicom | ❌ Non | Rien à faire |

## Ce qu'il vous faut

- **Tournevis Phillips** (toutes les vis du boîtier et de l'intérieur de la NES-001 sont des Phillips)
- **Pince coupante à ras**, petite et bien affûtée
- **Pinces fines** ou un petit tournevis plat, pour plier la patte
- *Optionnel :* **multimètre**, pour vérifier que la broche est bien coupée
- *Optionnel, pour la méthode plus propre :* **fer à souder**, flux et **pompe à dessouder** ou tresse

## Deux méthodes

| Méthode | Comment | Pour / contre |
|---|---|---|
| **Couper** | On coupe la broche 4 près de la carte à la pince coupante, puis on relève la patte | La plus rapide, sans soudure. Pour revenir en arrière, on refait le contact avec de la soudure |
| **Soulever** | On dessoude la broche 4, puis on la plie vers le haut, hors de son trou | Plus propre et plus facile à défaire (on la ressoude simplement), mais il faut un fer à souder |

Les deux donnent le même résultat. Les étapes ci-dessous suivent la méthode **couper**.

## Étapes

### 1. Ouvrir la console

Débranchez tout. Retirez les 6 vis sous la console et soulevez le dessus du boîtier. Retirez les vis du blindage métallique et du tiroir à cartouche, puis sortez la carte mère et le connecteur 72 broches.

### 2. Trouver la puce de verrouillage

Cherchez sur la carte mère une **puce de 16 broches** marquée **3193A** (ou 3195A, 3196A, 3197A sur une console d'une autre région). Tenez la carte pour pouvoir lire le marquage, avec **l'encoche ou le point à gauche**.

### 3. Trouver la broche 4

La broche 1 est **en bas à gauche**, à côté de l'encoche. Comptez quatre broches vers la droite sur la **rangée du bas**.

![Puce de verrouillage vue de dessus : la broche 4 est la quatrième à partir de la gauche, rangée du bas](../assets/guides/nes-region-free/cic-pinout-fr.png){ .pn-diagram }

!!! warning "Comptez deux fois, coupez une fois"
    Une mauvaise broche peut empêcher la console de démarrer. Vérifiez le côté de l'encoche et recomptez avant de couper.

### 4. Couper et relever la broche

Coupez la broche 4 **le plus près possible de la carte**, là où elle entre dans la soudure. Ensuite, relevez la patte vers le corps de la puce avec les pinces, pour qu'elle **ne puisse plus toucher la pastille**.

![Vue de côté de la broche 4 avant et après la coupe](../assets/guides/nes-region-free/cic-cut-fr.png){ .pn-diagram }

Avec un multimètre en mode continuité, vérifiez qu'il n'y a **aucun contact** entre la patte relevée et sa pastille.

### 5. Tester avant de refermer

Remettez le connecteur 72 broches sur la carte mère, puis branchez l'alimentation, la vidéo et une manette. Essayez un jeu de votre région, puis un jeu d'une autre région si vous en avez un. Le voyant doit rester **allumé sans clignoter**.

### 6. Refermer la console

Remettez la carte mère, le blindage, le tiroir et le boîtier en place, dans l'ordre inverse.

## Le mythe de la surtension

Vous lirez peut-être que certains **jeux sans licence** de l'époque, qui contournaient la puce de verrouillage en lui envoyant une pointe de tension, peuvent **faire surchauffer des composants** de la NES si la puce est désactivée. [RetroSix aborde cette affirmation dans son article](https://retrosix.wiki/wiki/region-free-install-nes){ target=_blank } (en anglais) : AngelSix, de RetroSix, la considère comme **un mythe**. Il dit l'avoir testé lui-même et pense qu'il s'agit surtout de désinformation bâtie sur des demi-vérités.

Si vous préférez être prudent quand même, le mod est réversible : on peut ressouder la broche n'importe quand.

## Remettre le verrouillage

- **Broche coupée :** rabaissez la patte et refaites le contact avec la pastille à l'aide d'une goutte de soudure.
- **Broche soulevée :** remettez la patte dans son trou et soudez-la.

## Dépannage

| Problème | Solution |
|---|---|
| Ça clignote encore | La coupe n'a pas complètement séparé la broche, ou ce n'est pas la bonne broche. Vérifiez au multimètre et recomptez les broches |
| Plus de clignotement, mais un écran gris ou une image brouillée | Le verrouillage est parti, mais la cartouche ne fait toujours pas bon contact. Nettoyez la cartouche et remettez à neuf ou remplacez le **connecteur 72 broches** |
| La console ne démarre plus du tout | Vérifiez la broche coupée. Si ce n'était pas la broche 4, ressoudez-la tout de suite |
| Un jeu PAL tourne trop vite ou a des bogues | Normal sur une console NTSC : voyez la note 50/60 Hz plus haut |

!!! tip "Vous voulez qu'on s'en occupe ?"
    PixelNet peut désactiver la puce de verrouillage pendant une remise à neuf du connecteur 72 broches, un changement de condensateurs ou une autre installation sur NES. Écrivez à [support@pixelnet.ca](mailto:support@pixelnet.ca) ou visitez [pixelnet.ca](https://pixelnet.ca/fr).

Des questions : [support@pixelnet.ca](mailto:support@pixelnet.ca)
