

## Initialisation du projet
```sh
mkdir geometry
cd geometry
uv init
uv sync
```

NB: 
- utiliser --name pour donner un nom différent au package principal
- projet existant récupéré d'un repot git : ne faire que `uv sync`

## Dépendances
```sh
uv add --dev jupyterlab pytest
``` 

