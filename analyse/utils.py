# Fichier réservé pour des fonctions supplémentaires plus tard
# (normalisation, filtrage, conversion, etc.)

def normaliser_valeur(valeur, min_val=0, max_val=255):
    return (valeur - min_val) / (max_val - min_val)
