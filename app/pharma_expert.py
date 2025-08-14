def pharma_expert(maladie, infos):
    age = int(infos.get("age", 0))
    grossesse = infos.get("grossesse", "n") == "o"
    allergie_paracetamol = infos.get("allergie_paracetamol", "n") == "o"
    allergie_ibuprofene = infos.get("allergie_ibuprofene", "n") == "o"
    allergie_penicilline = infos.get("allergie_penicilline", "n") == "o"
    insuffisance_renale = infos.get("insuffisance_renale", "n") == "o"
    ulcere = infos.get("ulcere", "n") == "o"
    maladie_hepatique = infos.get("maladie_hepatique", "n") == "o"
    hypertension = infos.get("hypertension", "n") == "o"
    asthme = infos.get("asthme", "n") == "o"
    toux_grasse = infos.get("toux_grasse", "n") == "o"

    maladie = maladie.strip().lower()
    result = {"medicament": "", "alternatives": "", "contre": "", "effets": "", "reco": ""}

    if maladie == "grippe":
        if allergie_paracetamol or maladie_hepatique:
            result["contre"] = "Évitez le paracétamol."
            if not allergie_ibuprofene and not ulcere and not grossesse:
                result["alternatives"] = "Ibuprofène"
            else:
                result["alternatives"] = "Repos + hydratation"
        else:
            result["medicament"] = "Paracétamol"
            result["alternatives"] = "Ibuprofène (si pas d’allergie), Repos + hydratation"
        result["effets"] = "Troubles digestifs rares"
        result["reco"] = "Adultes, enfants (ajuster dosage)"

    elif maladie == "angine bactérienne":
        if allergie_penicilline:
            result["alternatives"] = "Céfuroxime"
        else:
            result["medicament"] = "Amoxicilline"
        result["effets"] = "Nausées, diarrhées"
        result["reco"] = "Adolescents, adultes"

    elif maladie == "allergies saisonnières":
        if insuffisance_renale:
            result["contre"] = "Cétirizine contre-indiquée"
        else:
            result["medicament"] = "Cétirizine"
            result["alternatives"] = "Loratadine, desloratadine"
        result["effets"] = "Somnolence"
        result["reco"] = "Adultes, enfants de + de 6 ans"

    elif maladie == "sinusite":
        if allergie_ibuprofene or ulcere or grossesse:
            result["alternatives"] = "Paracétamol"
        else:
            result["medicament"] = "Lavage nasal + Ibuprofène"
        result["effets"] = "Irritation gastrique"
        result["reco"] = "Adultes uniquement (sous surveillance chez enfants)"

    elif maladie == "otite moyenne aiguë":
        if allergie_penicilline:
            result["alternatives"] = "Céfixime"
        else:
            result["medicament"] = "Amoxicilline + Acide clavulanique"
        result["effets"] = "Diarrhée, candidose buccale"
        result["reco"] = "Enfants, adultes"

    elif maladie == "rhume":
        result["medicament"] = "Lavage nasal + repos, éventuellement paracétamol"
        if hypertension:
            result["contre"] = "Décongestionnants (éphédrine) contre-indiqués"
        else:
            result["alternatives"] = "Décongestionnants (éphédrine)"
        result["effets"] = "Insomnie, nervosité"
        result["reco"] = "Tous, prudence personnes âgées"

    elif maladie == "toux sèche":
        if asthme or toux_grasse:
            result["contre"] = "Dextrométhorphane contre-indiqué"
        else:
            result["medicament"] = "Dextrométhorphane"
            if age >= 18:
                result["alternatives"] = "Codéine (réservé adultes)"
        result["effets"] = "Somnolence, constipation"
        result["reco"] = "Adultes"

    elif maladie == "toux grasse":
        if ulcere or (grossesse and age >= 18):
            result["contre"] = "Acétylcystéine contre-indiquée"
        else:
            result["medicament"] = "Acétylcystéine (expectorant)"
        result["effets"] = "Nausées, goût désagréable"
        result["reco"] = "Tous sauf femmes enceintes au 1er trimestre"

    elif maladie == "fièvre":
        if maladie_hepatique:
            result["contre"] = "Paracétamol contre-indiqué"
            if not allergie_ibuprofene and not ulcere and not grossesse:
                result["alternatives"] = "Ibuprofène"
        elif ulcere or grossesse:
            result["contre"] = "Ibuprofène contre-indiqué"
            result["medicament"] = "Paracétamol"
        else:
            result["medicament"] = "Paracétamol"
            result["alternatives"] = "Ibuprofène"
        result["effets"] = "Rarement hépatiques ou gastriques"
        result["reco"] = "Tous publics, ajuster dosage enfant/senior"

    else:
        result["medicament"] = "Maladie non reconnue ou non prise en charge."

    return result