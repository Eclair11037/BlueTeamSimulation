import time
from collecteurs import start, stop


def main():

    print("Démarrage en cours :")

    processus = start()

    print("Les collecteurs SSH et Web sont démarrés")
    print("Appuyez sur Ctrl + C pour arrêter la simulation")

    try:
        while True:
            time.sleep(1)

    except KeyboardInterrupt:
        print("")
        print("Arrêt en cours :")

    finally:
        stop(processus)
        print("Terminé")


if __name__ == "__main__":
    main()

