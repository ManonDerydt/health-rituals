# Rituel visage

Application autonome (un seul fichier, `index.html`), indépendante du site Raisup : rituels guidés matin et soir, massage du visage, stomach vacuum, programme express pour les sillons nasogéniens, muscu de 10, 30 ou 60 minutes, calendrier mensuel.

- Les gestes sont décrits dans `EX`, les rituels (ordre et composition) dans `RI`.
- Les séances de muscu sont décrites dans `SE` (celles avec haltères finissent par `1`), leur ordre dans `SEQ` (haltères, à la suite de la dernière faite) et `ROT` (sans matériel, par jour). `plan()` compose la séance ; les séries avec charge sont notées dans `days[date].sets`.
- Le suivi est gardé dans le navigateur (`localStorage`) et, lorsque la page est ouverte sur claude.ai, dans le compte de la personne.
- L'onglet Suivi (`suivi()`) range les photos datées avec `assets`, garde photos, mesures et analyses dans la base privée (`ph-`, `me-`, `ia-`) et demande les notes à Claude avec `sample`. Les poses sont décrites dans `PO`.
- `kiwi/` : Kiwi, application de menus et de calories, installable (fichiers autonomes). Les aliments sont dans `RAW` (recettes) et `PLUS` (journal) ; ceux créés dans l’application sont dans `mesAliments`.

## Photo du repas (Kiwi)

`kiwi/api/photo.js` est une fonction Vercel qui demande à Claude d'estimer les aliments d'une photo. Elle reste désactivée tant que ces deux variables ne sont pas définies dans Vercel (Settings → Environment Variables), puis le projet redéployé :

- `ANTHROPIC_API_KEY` : clé du compte Claude Console ;
- `KIWI_CODE` : code personnel, demandé une fois par l'application, pour que personne d'autre n'utilise le crédit.

## Kiwi dans Claude

La même page fonctionne aussi comme artefact Claude : les photos y sont analysées avec l'abonnement de la personne et le journal est gardé dans son compte. `python3 outils/kiwi-claude.py sortie.html` prépare la page à publier.
