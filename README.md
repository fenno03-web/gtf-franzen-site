# GTF Franzen website

Statische website (HTML/CSS/JS) voor GTF Franzen, Sound - Light - Vision. Gehost via GitHub Pages. In het Nederlands, Duits (`de/`) en Engels (`en/`).

Pagina's worden gebouwd met `python3 build.py`. Pas teksten en gegevens aan in `build.py`, niet in de HTML-bestanden.

- `build.py`: alle inhoud per taal (diensten, projecten, verhuurcatalogus, nieuws, FAQ), de gedeelde header en footer, structured data, hreflang, sitemap en doorverwijzingen van oude adressen
- `assets/css/site.css`: alle opmaak
- `assets/js/site.js`: menu, aanvraaglijst bij verhuur en contactformulier (opent een mail aan het algemene adres)
- `assets/fonts/`: de lettertypen Sofia Sans en Sofia Sans Condensed (open licentie, zie `OFL.txt`). De site laadt niets van andere partijen
- `assets/foto/`: beelden en het logo. Showfoto's staan in kleur, archieffoto's in zwart-wit (`-zw.jpg`)
- `assets/foto/1200/`: dezelfde foto's op 1200 px breed voor telefoons. `build.py` gebruikt ze automatisch als ze bestaan; zet bij een nieuwe grote foto ook een 1200 px-versie (JPEG, kwaliteit ±82) in deze map

## Nieuws toevoegen

Voeg een item toe aan `NIEUWS` in `build.py` (titel, korte tekst en alinea's per taal, plus een foto) en draai `python3 build.py`.

## Nog aan te vullen

- `TEL`, `INSTA` en `FACEBOOK` bovenaan `build.py`. Lege velden worden niet getoond.
- Foto's van ZLF, BVV Kalk aan de Books en CV De Pankes. Zet de foto in `PROJECT_FOTO` in `build.py`, dan krijgt het project een eigen blok op de projectenpagina
- Echte foto's van de ploeg, het magazijn en de opbouw
- Eigen domein: zet `BASE` in `build.py` en voeg een `CNAME`-bestand toe
