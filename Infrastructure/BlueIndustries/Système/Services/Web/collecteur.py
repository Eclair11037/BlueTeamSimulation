
import subprocess
import json
import os
from datetime import datetime

log_file = "Infrastructure/BlueIndustries/Système/Logs/Web/evenements.jsonl"

os.makedirs(os.path.dirname(log_file), exist_ok=True)


def identify_event(status):

    if status == 403:
        return "acces_interdit"

    elif status == 404:
        return "ressource_introuvable"

    elif status >= 500:
        return "erreur_serveur"

    elif status == 200:
        return "requete_reussie"

    else:
        return "autre"


def collect():

    command = ["docker", "logs", "-f","--tail","0","blueindustries-web"]

    print("Collecte des événements Web en cours...")

    processus = subprocess.Popen(
        command,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True
    )

    for ligne in processus.stdout:

        if '" ' not in ligne:
            continue

        informations_log = ligne.split('"')

        if len(informations_log) < 3:
            continue

        requete = informations_log[1].split()
        resultat = informations_log[2].split()

        if len(requete) < 3 or len(resultat) < 2:
            continue

        ip = informations_log[0].split()[0]

        date_log = informations_log[0].split("[")[1]
        date_log = date_log.split("]")[0]

        method = requete[0]
        resource = requete[1]
        status = int(resultat[0])

        date = datetime.strptime(
            date_log,
            "%d/%b/%Y:%H:%M:%S %z"
        ).isoformat()

        event = {
            "service": "Web",
            "event": identify_event(status),
            "ip": ip,
            "method": method,
            "resource": resource,
            "status": status,
            "date": date
        }

        fichier = open(log_file, "a")
        fichier.write(json.dumps(event, ensure_ascii=False) + "\n")
        fichier.close()

        print(event)


collect()
