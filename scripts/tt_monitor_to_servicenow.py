#!/usr/bin/env python3
"""
Intégration TransitTrack -> ServiceNow (API REST Table + contrôle sFTP).

Scénario (lié au problème PRB-A) : chaque nuit, TransitTrack dépose les
déclarations douanières en XML sur un serveur sFTP. Si des fichiers restent
dans le dossier d'envoi au-delà d'un délai, le flux est considéré en échec et
le script ouvre automatiquement un incident dans ServiceNow.

Anti-doublon : l'incident porte un correlation_id. Si un incident ouvert avec
le même correlation_id existe déjà, le script ajoute une note de travail au
lieu d'en créer un nouveau.

Usage :
    python tt_monitor_to_servicenow.py --dry-run              # simulation, dossier local
    python tt_monitor_to_servicenow.py --source local --dossier ./outbox
    python tt_monitor_to_servicenow.py --source sftp           # nécessite paramiko

Variables d'environnement (jamais de mot de passe dans le code ni sur GitHub) :
    SN_INSTANCE   ex. dev123456          SN_USER / SN_PASSWORD  (utilisateur d'intégration)
    SFTP_HOST, SFTP_USER, SFTP_PASSWORD, SFTP_DIR   (si --source sftp)
"""
import argparse
import datetime as dt
import os
import sys
from pathlib import Path

SEUIL_MINUTES = 60
CORRELATION_ID = "TT-DOUANE-FLUX-NOCTURNE"


def fichiers_en_retard_local(dossier: Path, seuil: int):
    limite = dt.datetime.now() - dt.timedelta(minutes=seuil)
    retards = []
    for f in sorted(dossier.glob("*.xml")):
        modif = dt.datetime.fromtimestamp(f.stat().st_mtime)
        if modif < limite:
            retards.append((f.name, modif))
    return retards


def fichiers_en_retard_sftp(seuil: int):
    import paramiko  # pip install paramiko
    limite = dt.datetime.now() - dt.timedelta(minutes=seuil)
    transport = paramiko.Transport((os.environ["SFTP_HOST"], 22))
    transport.connect(username=os.environ["SFTP_USER"], password=os.environ["SFTP_PASSWORD"])
    sftp = paramiko.SFTPClient.from_transport(transport)
    try:
        retards = []
        for attr in sftp.listdir_attr(os.environ.get("SFTP_DIR", "/outbox")):
            if attr.filename.endswith(".xml"):
                modif = dt.datetime.fromtimestamp(attr.st_mtime)
                if modif < limite:
                    retards.append((attr.filename, modif))
        return sorted(retards)
    finally:
        sftp.close()
        transport.close()


class ServiceNow:
    def __init__(self, instance, user, password):
        import requests  # pip install requests
        self.base = f"https://{instance}.service-now.com/api/now/table"
        self.s = requests.Session()
        self.s.auth = (user, password)
        self.s.headers.update({"Accept": "application/json", "Content-Type": "application/json"})

    def incident_ouvert(self, correlation_id):
        r = self.s.get(f"{self.base}/incident", params={
            "sysparm_query": f"correlation_id={correlation_id}^active=true",
            "sysparm_fields": "sys_id,number,state",
            "sysparm_limit": 1,
        }, timeout=30)
        r.raise_for_status()
        res = r.json()["result"]
        return res[0] if res else None

    def creer_incident(self, payload):
        r = self.s.post(f"{self.base}/incident", json=payload, timeout=30)
        r.raise_for_status()
        return r.json()["result"]

    def ajouter_note(self, sys_id, note):
        r = self.s.patch(f"{self.base}/incident/{sys_id}", json={"work_notes": note}, timeout=30)
        r.raise_for_status()


def construire_payload(retards, seuil):
    liste = "\n".join(f"- {nom} (déposé le {d:%d/%m/%Y %H:%M})" for nom, d in retards)
    return {
        "short_description": f"[TT][AUTO] Flux douane : {len(retards)} déclaration(s) non transmise(s)",
        "description": (
            "Détection automatique par la supervision TransitTrack.\n"
            f"Fichiers restés dans le dossier d'envoi plus de {seuil} min :\n{liste}\n\n"
            "Voir l'article de connaissance KB02 et le problème PRB-A."
        ),
        "caller_id": "Supervision TransitTrack",  # créer cet utilisateur technique dans l'instance
        "category": "software",
        "impact": "2",
        "urgency": "1",
        "contact_type": "monitoring",  # valeur à vérifier dans la liste de choix de l'instance
        "assignment_group": "Support Applicatif N2 - TransitTrack",
        "cmdb_ci": "TT-Douane-Interface",
        "correlation_id": CORRELATION_ID,
    }


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--source", choices=["local", "sftp"], default="local")
    p.add_argument("--dossier", default="./outbox", help="dossier local surveillé (source=local)")
    p.add_argument("--seuil", type=int, default=SEUIL_MINUTES, help="délai en minutes")
    p.add_argument("--dry-run", action="store_true", help="n'appelle pas ServiceNow")
    a = p.parse_args()

    if a.source == "local":
        dossier = Path(a.dossier)
        if not dossier.is_dir():
            sys.exit(f"Dossier introuvable : {dossier}")
        retards = fichiers_en_retard_local(dossier, a.seuil)
    else:
        retards = fichiers_en_retard_sftp(a.seuil)

    if not retards:
        print("OK : aucun fichier en retard, rien à signaler.")
        return

    payload = construire_payload(retards, a.seuil)
    if a.dry_run:
        print("[DRY RUN] Incident qui serait créé ou mis à jour :")
        for k, v in payload.items():
            print(f"  {k}: {v}")
        return

    sn = ServiceNow(os.environ["SN_INSTANCE"], os.environ["SN_USER"], os.environ["SN_PASSWORD"])
    existant = sn.incident_ouvert(CORRELATION_ID)
    if existant:
        sn.ajouter_note(existant["sys_id"], f"Nouvelle détection : {len(retards)} fichier(s) toujours en attente.")
        print(f"Incident existant {existant['number']} mis à jour (pas de doublon).")
    else:
        inc = sn.creer_incident(payload)
        print(f"Incident créé : {inc['number']}")


if __name__ == "__main__":
    main()
