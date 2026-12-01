#création d'un dictionnaire correspondant aux lettres pour chaque touche
lettres = {
    "2": ["a", "b", "c"],
    "3": ["d", "e", "f"],
    "4": ["g", "h", "i"],
    "5": ["j", "k", "l"],
    "6": ["m", "n", "o"],
    "7": ["p", "q", "r", "s"],
    "8": ["t", "u", "v"],
    "9": ["w", "x", "y", "z"],
    "0": [" "],
}
#fonction qui prend une chaîne de chiffres et regroupe les caractères consécutifs identiques en comptant leur nombre de répétitions ex : 2223
def decoupage(num):
    if num == "":
        return []
    memo = num[0]
    cmpt = 1
    grp = []
    for c in num[1:]:
        if c == memo:
            cmpt += 1
        else:
            grp.append((memo, cmpt))
            memo = c
            cmpt = 1
    grp.append((memo, cmpt))
    return grp
#total = calcul caractère en fonction du nb de fois qu'une touche a été pressée d'affilée 
#nb_max = cmb de fois on fait tour complet des lettres sur un chiffre 
#reste cible la lettre exacte dans la liste 
def groupe_vers_lettres(touche, total):
    taille = len(touche)
    nb_max = total // taille
    reste = total % taille
    res = touche[-1] * nb_max
    if reste > 0:
        res += touche[reste - 1]
    return res

#c'est la fonction principale qui assemble tout
def phone_words(num):
    resultat = ""
    for chiffre, nombre in decoupage(num):
        if chiffre == "1":
            continue
        resultat += groupe_vers_lettres(lettres[chiffre], nombre)
    return resultat
