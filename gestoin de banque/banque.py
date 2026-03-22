class CompteBancaire:
    def __init__(self, titulaire, numero_compte, solde, date_ouverture, code_compte):
        self.titulaire = titulaire
        self.numero_compte = numero_compte
        self.solde = solde
        self.date_ouverture = date_ouverture
        self.code_compte = code_compte
    
    def deposer(self, montant):
        if montant > 0:
            self.solde += montant
            return True
        return False
    
    def retirer(self, montant):
        if 0 < montant <= self.solde:
            self.solde -= montant
            return True
        return False
    
    def __str__(self, code_secret):
        if code_secret == self.code_compte:
            return (f"Compte Bancaire de {self.titulaire}\n"
                    f"Numéro de Compte: {self.numero_compte}\n"
                    f"Solde: {self.solde:.2f} EUR\n"
                    f"Date d'Ouverture: {self.date_ouverture}")
        else:
            return "Code incorrect. Accès refusé."

class CompteCourant(CompteBancaire):
    def __init__(self, titulaire, numero_compte, solde, date_ouverture, code_compte, decouvert_autorise= 1000, frais_maintenance=5.0):
        super().__init__(titulaire, numero_compte, solde, date_ouverture, code_compte)
        self.decouvert_autorise = decouvert_autorise
        self.frais_maintenance = frais_maintenance

    def appliquer_interets(self):
        self.solde -= self.frais_maintenance
        return True
    
    def retirer(self, montant):
        if 0 < montant <= self.solde + self.decouvert_autorise:
            self.solde -= montant
            return True
        return False
    
class CompteEpargne(CompteBancaire):
    def __init__(self, titulaire, numero_compte, solde, date_ouverture, code_compte, taux_interet=2.0, limite_retraits=5000):
        super().__init__(titulaire, numero_compte, solde, date_ouverture, code_compte)
        self.taux_interet = taux_interet
        self.limite_retraits = limite_retraits

    def appliquer_interets(self):
        interet= self.solde * (self.taux_interet / 100)
        self.solde += interet
        return True
    
class CompteJeune(CompteBancaire):
    def __init__(self, titulaire, numero_compte, solde, date_ouverture, code_compte, taux_interet=3.0, limite_retraits=1000):
        super().__init__(titulaire, numero_compte, solde, date_ouverture, code_compte)
        self.taux_interet = taux_interet
        self.limite_retraits = limite_retraits
    
    def appliquer_interets(self):
        interet= self.solde * (self.taux_interet / 100)
        self.solde += interet
        return True

class Banque:
    def __init__(self):
        self.comptes = []
        self.liste_transactions = []

    def creer_compte(self, type_compte, titulaire, depot_initial, code_compte):
        import random
        import datetime
        numero= random.randint(10000000, 99999999)
        # Vérifier si le numéro existe déjà
        while any(c.numero_compte == numero for c in self.comptes):
            numero = random.randint(10000000, 99999999)
        
        date = datetime.date.today().strftime("%Y-%m-%d")
        compte = type_compte(titulaire, numero, depot_initial, date, code_compte)
        self.comptes.append(compte)  # Stocke l'objet complet
        return compte
    
    def trouver_compte(self, numero_compte):
        for compte in self.comptes:
            if compte.numero_compte == numero_compte:
                return compte
        return None
    
    def fermer_compte(self, numero_compte):
        compte = self.trouver_compte(numero_compte)
        if compte:
            self.comptes.remove(compte)
            return True
        return False
    
    def virement(self, compte_source, compte_destination, montant):
        import datetime
        if compte_source.retirer(montant):
            compte_destination.deposer(montant)
            self.liste_transactions.append((compte_source.numero_compte, compte_destination.numero_compte, montant, datetime.date.today().strftime("%Y-%m-%d")))
            return True
        return False

    def appliquer_interets_tous_comptes(self):
        for compte in self.comptes:
            if hasattr(compte, 'appliquer_interets'):
                compte.appliquer_interets()

banque = Banque()
try:
    print("Bienvenue à la banque Python!\n")
    while True:
        action =['Créer un compte', 
                 'Trouver un compte', 
                 'Fermer un compte', 
                 'Faire un virement', 
                 'Afficher les détails du compte', 
                 'Afficher toutes les transactions', 
                 'Appliquer les intérêts à tous les comptes', 
                 'Quitter']
        print("\nActions disponibles:")
        for i, act in enumerate(action, 1):
            print(f"{i}. {act}")
        choix_action = int(input("Choisissez une action en entrant le numéro correspondant: \n"))
        if choix_action == 1:
            liste_types= ["CompteCourant", "CompteEpargne", "CompteJeune"]
            print("\nCréation de compte - Choisissez le type de compte:")
            for i, type in enumerate(liste_types, 1):
                print(f"{i}. {type}")
            choix = int(input("Entrez le numéro correspondant au type de compte: \n"))
            try:
                if choix in [1, 2, 3]:
                    nom = input("Entrez le nom du titulaire: \n")
                    depot_initial = float(input("Entrez le montant du dépôt initial: \n"))
                    code = input("Entrez un code secret pour le compte: \n")
                    if choix == 1:
                        compte = banque.creer_compte(CompteCourant, nom, depot_initial, code)
                    elif choix == 2:
                        compte = banque.creer_compte(CompteEpargne, nom, depot_initial, code)
                    else:
                        compte = banque.creer_compte(CompteJeune, nom, depot_initial, code)
                    print("Compte créé avec succès!")
                    print(compte.__str__(code))
                else:
                    print("Choix invalide. Veuillez réessayer.")
            except ValueError:
                print("Entrée invalide. Veuillez entrer un numéro valide.")
                pass
        
        elif choix_action == 2:
            numero= int(input("Entrez le numéro du compte à chercher: \n"))
            compte = banque.trouver_compte(numero)
            if compte:
                print("Compte trouvé.")
                print(compte.__str__(input("Entrez le code secret pour voir les informations: \n")))
            else:
                print("Numéro de compte invalide.")
        elif choix_action == 3:
            numero_compte = int(input("Entrez le numéro du compte à fermer: \n"))
            code_secret = input("Entrez le code secret: \n")
            compte = banque.trouver_compte(numero_compte)
            if compte and code_secret == compte.code_compte:
                if banque.fermer_compte(numero_compte):
                    print("Compte fermé avec succès.")
            else:
                print("Numéro de compte invalide ou code secret incorrect.")
        elif choix_action == 4:
            numero_source = int(input("Entrez le numéro du compte source: \n"))
            numero_destination = int(input("Entrez le numéro du compte de destination: \n"))
            montant = float(input("Entrez le montant du virement: \n"))
            code= input("Entrez le code secret du compte source: \n")
            compte_source = banque.trouver_compte(numero_source)
            compte_destination = banque.trouver_compte(numero_destination)
            if compte_source and compte_destination and code == compte_source.code_compte:
                if banque.virement(compte_source, compte_destination, montant):
                    print("Virement réussi.")
                else:
                    print("Echec du virement. fondds insuffisants ou montant invalide.")
            else:
                print("Numéro de compte invalide ou code secret incorrect.")
        elif choix_action == 5:
            numero_compte = int(input("Entrez le numéro du compte: \n"))
            code_secret = input("Entrez le code secret: \n")
            compte =banque.trouver_compte(numero_compte)
            if compte and code_secret== compte.code_compte:
                print(f"\nDétails du compte:\nNom:{compte.titulaire}\nNuméro de compte:{compte.numero_compte}\nSolde:{compte.solde:.2f} EUR\nDate d'ouverture:{compte.date_ouverture}")
            else:
                print("Numéro de compte ou code secret invalide.")
        elif choix_action == 6:
            for i, transaction in enumerate(banque.liste_transactions, 1):
                src, dest, montant, date = transaction
                print(f"{i}. Virement de {montant:.2f} EUR de {src} à {dest} le {date}")
        elif choix_action == 7:
            banque.appliquer_interets_tous_comptes()
            print("Intérêts appliqués à tous les comptes.")
        elif choix_action == 8:
            print("Merci d'avoir utilisé la banque Python. Au revoir!")
            break
        else:
            print("Choix invalide. Veuillez réessayer.")
except ValueError:
    print("Entrée invalide. Veuillez entrer un numéro valide.")

if __name__ == "__main__":
    banque