def l_privees(resultats):
    """
    Filtre les résultats pour ne conserver que les établissements privés.
    """
    lycees_privees = resultats[resultats["secteur"] == "privé sous contrat"]
    print(
        f"Taux de mentions moyen des lycées privés sous contrat :{lycees_privees['taux_men_total'].mean():.1f}%"
    )


def l_publics(resultats):
    """
    Filtre les résultats pour ne conserver que les établissements privés.
    """
    lycees_publics = resultats[resultats["secteur"] == "public"]
    print(
        f"Taux de mentions moyen des lycées publics :{lycees_publics['taux_men_total'].mean():.1f}%"
    )


def ecart(resultats):
    """
    Calcule l'écart entre le taux de mentions moyen des lycées privés et publics.
    """
    lycees_privees = resultats[resultats["secteur"] == "privé sous contrat"]
    lycees_publics = resultats[resultats["secteur"] == "public"]

    taux_privees = lycees_privees["taux_men_total"].mean()
    taux_publics = lycees_publics["taux_men_total"].mean()

    ecart = taux_privees - taux_publics
    print(
        f"Écart entre le taux de mentions moyen des lycées privés et publics : {ecart:.1f} %"
    )
