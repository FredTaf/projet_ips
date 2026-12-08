# Projet IPS
Le script main.py charge les données d'Indice de Position Sociale (IPS) des collèges et des lycées du Rhône depuis le dossier data/. Pour chaque niveau scolaire, il calcule le nombre d'établissements ainsi que l'IPS moyen, minimum et maximum. Enfin, il génère un tableau récapitulatif exporté dans le fichier synthese.csv et l'affiche dans la console.

## Les données
Les données se trouvent dans le dossier `data/`, où **une ligne correspond à un établissement scolaire** :
* `data/ips-colleges-rhone.csv` : données IPS des collèges (colonne `ips`).
* `data/ips-lycees-rhone.csv` : données IPS des lycées (colonne `ips_etab`).

## Installer
Ouvrez un terminal dans le dossier du projet (`projet_ips`), créez l'environnement virtuel et installez `pandas` avec `uv` :

```bash
uv venv
uv pip install pandas
```
## Lancer
Exécutez le script depuis la racine du projet :
```bash
uv run main.py
```
Vous devez obtenir la création du fichier `synthese.csv` et la sortie ci-dessous
```text
Niveaux : 2
     niveau  etablissements  ips_moyen  ips_median  ips_min  ips_max
0  collèges             173      110.8       110.5     69.1    154.1
1    lycées             115      112.1       114.7     69.6    153.3
```

## Résultats
```text
niveau,etablissements,ips_moyen,ips_median,ips_min,ips_max
collèges,173,110.8,110.5,69.1,154.1
lycées,115,112.1,114.7,69.6,153.3
```
Vous devez obtenir une sortie similaire à celle-ci dans le fichier `synthese.csv`
