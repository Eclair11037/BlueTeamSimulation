import os
import subprocess
import json
import datetime

log_file = "Infrastructure/BlueIndustries/Système/Logs/SSH/evenements.jsonl"
cursor_file = "Infrastructure/BlueIndustries/Système/Logs/SSH/cursor.txt"
os.makedirs(os.path.dirname(log_file), exist_ok=True)

def identify_event(message):

    if "Failed password" in message:
        return "echec_connexion"

    elif "Accepted password" in message:
        return "connexion_reussie"

    elif "Accepted publickey" in message:
        return "connexion_reussie"

    elif "session opened" in message:
        return "ouverture_session"

    elif "session closed" in message:
        return "fermeture_session"

    else:
        return "autre"


def collect():

    command = ["journalctl", "-u", "ssh.service", "-f", "-o", "json"]

    try:
        fichier = open(cursor_file, "r")
        cursor = fichier.read()
        fichier.close()

        if cursor != "":
            command.append("--after-cursor=" + cursor)

    except FileNotFoundError:
        pass

    processus = subprocess.Popen(
        command,
        stdout=subprocess.PIPE,
        text=True
    )

    for ligne in processus.stdout:

        event_data = json.loads(ligne)

        message = event_data["MESSAGE", ""]
        cursor = event_data["__CURSOR"]

        result = {
            "service": "SSH",
            "event": identify_event(message),
            "message": message,
            "date": datetime.fromtimestamp(int(event_data["__REALTIME_TIMESTAMP"]) / 1000000).isoformat()
        }

        fichier = open(log_file, "a")
        fichier.write(json.dumps(result, ensure_ascii=False) + "\n")
        fichier.close()

        fichier = open(cursor_file, "w")
        fichier.write(cursor)
        fichier.close()

        print(result)


collect()
