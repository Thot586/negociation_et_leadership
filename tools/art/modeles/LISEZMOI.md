# Modèles 3D utilisés pour les illustrations

| Dossier | Contenu | Licence | Source |
| --- | --- | --- | --- |
| `main-droite.glb` | Main droite articulée (25 articulations, norme WebXR Hand Input) | MIT, voir `LICENCE-main-droite.md` | paquet npm `@webxr-input-profiles/assets` 1.0.20, `dist/profiles/generic-hand/right.glb` |
| `makehuman/` | Corps de base, squelette, pondérations, cibles de forme | CC0, voir `makehuman/LICENCE-CC0.md` | dépôt GitHub `makehumancommunity/makehuman`, dossier `makehuman/data` |
| `quaternius/` | Personnages stylisés « Universal Base Characters » (version gratuite), coiffures | CC0, voir `quaternius/LICENCE-CC0.txt` | https://quaternius.itch.io/universal-base-characters (non versionné : 47 Mo) |

Pour reconstruire `quaternius/` : télécharger la version gratuite (« Standard ») et copier
`Base Characters/Godot - UE` vers `quaternius/corps` et `Hairstyles/Origin at 0/glTF (Godot)` vers `quaternius/cheveux`,
avec `License_Standard.txt` renommé `LICENCE-CC0.txt`.
