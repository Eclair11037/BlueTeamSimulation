
import time


class Session:

    def __init__(self, duree_preparation, duree_attaque):

        self.duree_preparation = duree_preparation
        self.duree_attaque = duree_attaque

        self.etat = "initialisee"

    def preparer(self):

        self.etat = "preparation"

        print("La phase de préparation commence.")

        temps_restant = self.duree_preparation * 60

        while temps_restant > 0:

            minutes = temps_restant // 60
            print("Temps restant : ", minutes, "minutes")

            time.sleep(60)
            temps_restant -= 60

        print("")
        print("Fin de la phase de préparation.")

    def attaquer(self):

        self.etat = "attaque"

        print("")
        print("La phase d'attaque commence.")

        temps_restant = self.duree_attaque * 60

        while temps_restant > 0:

            minutes = temps_restant // 60
            print("Temps restant : ", minutes, "minutes")

            time.sleep(60)
            temps_restant -= 60

        print("")
        print("Fin de la phase d'attaque.")

    def lancer(self):

        print("Initialisation de la session :")

        self.preparer()
        self.attaquer()

        self.etat = "terminee"

        print("Fin de la session")
