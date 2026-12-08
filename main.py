import collecteurs
from Session.session import Session


def main():

    print("Bienvenue dans BlueTeamSimulation")

    duree_preparation = int(input("Durée de préparation (minutes) : "))
    duree_attaque = int(input("Durée d'attaque (minutes) : "))

    session = Session(duree_preparation, duree_attaque)

    processus = collecteurs.start()

    try:
        session.lancer()
    finally:
        collecteurs.stop(processus)

if __name__ == "__main__":
    main()
