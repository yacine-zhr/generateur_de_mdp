import random
import string

def generer_mot_de_passe(longueur=12):
    """
    Genere un mot de passe aleatoire contenant des lettres, 
    des chiffres et des caracteres speciaux.
    """
    # On definit les caracteres disponibles
    lettres = string.ascii_letters  # a-z et A-Z
    chiffres = string.digits        # 0-9
    symboles = string.punctuation   # !@#$%^&*() etc.

    # On combine tout
    caracteres_possibles = lettres + chiffres + symboles

    # On choisit 'longueur' caracteres au hasard
    mot_de_passe = "".join(random.choice(caracteres_possibles) for i in range(longueur))
    
    return mot_de_passe

# Le bloc ci-dessous s'execute seulement si on lance le script directement
if __name__ == "__main__":
    print("--- Generateur de Mot de Passe ---")
    try:
        user_longueur = int(input("Combien de caracteres voulez-vous ? (ex: 12 pour du solide) : "))
        if user_longueur < 4:
            print("Attention : c'est un peut court c'est risque.")
        
        pwd = generer_mot_de_passe(user_longueur)
        print(f"\nVotre mot de passe genere : {pwd}")
        print("-" * 30)
    except ValueError:
        print("Erreur : Veuillez entrer un nombre valide.")