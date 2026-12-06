import subprocess


def start():

    collecteur_ssh = subprocess.Popen(["python3","Infrastructure/BlueIndustries/Système/Services/SSH/collecteur.py"])

    collecteur_web = subprocess.Popen(["python3","Infrastructure/BlueIndustries/Système/Services/Web/collecteur.py"])

    return [collecteur_ssh, collecteur_web]


def stop(processus):

    for collecteur in processus:
        collecteur.terminate()

    for collecteur in processus:
        collecteur.wait()
