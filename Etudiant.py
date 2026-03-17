from datetime import datetime
import os

# ================================
# Structure Etudiant:
# - Matricule
# - Nom
# - Prénom
# - Age
# - Moyenne
# --------------------
# 1. Chargement
# 2. Affichage global
# 3. Recherche par Matricule
# 4. Affichage par tranche d'âge
# 5. Menu principal
# ================================
def clear_screen():
    os.system('cls')

Etudiant = []
def recherch(x):
    for i in range(len(Etudiant)):
        if x == Etudiant[i]['matricule']:
            return i
    return -1
            

def chargement():
    clear_screen()
    global Etudiant
    Etudiant = []
    while True:
        try:
            N = int(input("Entrez Le Nombre total etudiants : ").strip())
            if N == 0 :
                print("Svp Entrez a valide nomber Not 0")
                continue
            break
        except ValueError:
            print("Svp entrez a Number As Intiger or entier !")
    for i in range(N):
        print(f"== Etudian N{i+1} ==")
        matricule = input("entrez Matricule : ").strip().upper()
        nom = input("Vote Nome : ").strip()
        prenom = input("Votre Prenom : ").strip()
        while True:
            try:
                age = int(input("Votre Age : ").strip())
                if age == 0 :
                    print("0 is Note a age! try again")
                    continue
                break
            except ValueError:
                print("Svp entrez a number entier(intiger)")
        while True: 
            try:
                moyenne = float(input("Entrez Votre Moyenne General : ").strip())
                break
            except ValueError:
                print("entrez a number reel(float)!")
        Etudiant.append({
            "matricule": matricule,
            "nom": nom,
            "prenom": prenom,
            "age": age,
            "moyenne": moyenne,
        })
        clear_screen()


def affichage_global():
    clear_screen()
    print(f"{'Structure Etudiant':^87}")
    print(f"Date : {datetime.now()}")
    print(f"{'='*87}")
    print(f"{'Matricule':^18}={'Nom':^18}={'Prénom':^18}={'Age':^10}={'Moyenne':^18}=")
    print(f"{'='*87}")
    for v in Etudiant:
        print(f"{v['matricule']:^18}={v['nom']:^18}={v['prenom']:^18}={v['age']:^10}={v['moyenne']:^18}")
    print(f"{'='*87}")
    input("Click on Entre Pour Conttinue....")



def recherche_par_matricule():
    clear_screen()
    choix = input("Entrez Matricul Pour Afficher : ").strip().upper()
    POS = recherch(choix)
    if POS!= -1 :
        clear_screen()
        print(f"{'Resultat De Recherch':^87}")
        print(f"Matricul : {Etudiant[POS]['matricule']}")
        print(f"Date : {datetime.now()}")
        print(f"{'='*87}")
        print(f"{'Matricule':^18}={'Nom':^18}={'Prénom':^18}={'Age':^10}={'Moyenne':^18}=")
        print(f"{'='*87}")
        print(f"{Etudiant[POS]['matricule']:^18}={Etudiant[POS]['nom']:^18}={Etudiant[POS]['prenom']:^18}={Etudiant[POS]['age']:^10}={Etudiant[POS]['moyenne']:^18}")
    else :
        print("No Etudian dans cest Matricul")
    input("Click on Entre Pour Conttinue....")



def affichage_par_age():
    clear_screen()
    print(f"1/ . Pour Affciher Tout les resultat avec age (moins) de 20")
    print(f"2/ . Pour Affciher Tout les resultat avec age (plus) de 20")
    while True:
        try:
            choix = int(input("Votre Choix : ").strip())
            if choix != 1 and choix != 2 :
                print("Entrez 1 or 2 ")
                continue
            break
        except ValueError:
            print("Entrez 1 or 2 intiger (entier) Number!")
    if choix == 1:
        clear_screen()
        print(f"{'Resultat De moins -20 in age':^87}")
        print(f"Age : -20")
        print(f"Date : {datetime.now()}")
        print(f"{'='*87}")
        print(f"{'Matricule':^18}={'Nom':^18}={'Prénom':^18}={'Age':^10}={'Moyenne':^18}=")
        print(f"{'='*87}")
        for v in Etudiant:
            if v['age'] < 20 :
                print(f"{v['matricule']:^18}={v['nom']:^18}={v['prenom']:^18}={v['age']:^10}={v['moyenne']:^18}")
    elif choix == 2 :
        clear_screen()
        print(f"{'Resultat De Plus +20 in age':^87}")
        print(f"Age : +20")
        print(f"Date : {datetime.now()}")
        print(f"{'='*87}")
        print(f"{'Matricule':^18}={'Nom':^18}={'Prénom':^18}={'Age':^10}={'Moyenne':^18}=")
        print(f"{'='*87}")
        for v in Etudiant:
            if v['age'] >= 20 :
                print(f"{v['matricule']:^18}={v['nom']:^18}={v['prenom']:^18}={v['age']:^10}={v['moyenne']:^18}")
    input("Click on Entre Pour Conttinue....")

def menu():
    while True:
        clear_screen()
        print(f"{'= MENU PRINCEPAL =':^25}")
        print("1.  Chargement")
        print("2.  Affichage global")
        print("3.  Recherche par Matricule")
        print("4. Affichage par age")
        print("5. exit")
        while True:
            try:
                choix = int(input("Votre Choix : ").strip())
                break
            except ValueError:
                print("Entrez a Number dans Menu 1-5 entier(intiger)!")
        if choix == 1: chargement()
        elif choix == 2 : affichage_global()
        elif choix == 3 : recherche_par_matricule()
        elif choix == 4 : affichage_par_age()
        elif choix == 5 :
            print("Bye Bye")
            break
        else : 
            print("entrez a valide number dans menu 1-5")
menu()

        
