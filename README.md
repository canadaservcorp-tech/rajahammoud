# rajahammoud.com – nouveau site

Site statique bilingue (FR/EN) de l'artiste peintre Dr Raja Hammoud.

- `index.html` : mise en page, styles et scripts
- `works.js` : catalogue des 209 œuvres (titre, technique, format, année, statut, thème), repris de l'ancien site
- `img/thumb/` : vignettes WebP (560 px)
- `img/full/` : images WebP pour l'affichage en grand (1400 px)

## Ajouter une œuvre
1. Placer `wXXX.webp` dans `img/thumb/` et `img/full/`.
2. Ajouter une ligne dans `works.js` :
   `{"id":"wXXX","s":"nouveaute","t":"Titre","m":"Acrylique sur toile","z":"24 × 30 po","y":"2026","st":"","w":448,"h":560,"c":"#888888"}`
   - `st` : "" (disponible), "vendu" ou "collection"
   - `s` : thème. `"douleur_et_espoir"` = exposition « Douleur et espoir » (Gaza et Liban) ; l'onglet apparaît, à côté de Nouveautés, dès qu'une œuvre y est ajoutée.

## Déploiement
Netlify ou GitHub Pages, puis pointer le domaine rajahammoud.com (HTTPS automatique).
