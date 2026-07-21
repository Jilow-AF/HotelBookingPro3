import csv, os

from client import Client
from chambre import Chambre
from reservation import Reservation
from exceptions import ChambreNonDisponibleException


class Hotel:

    def __init__(self):
        self.chambres: list[Chambre] = []
        self.clients: list[Client] = []
        self.reservations: list[Reservation] = []

    def ajouter_client(self, client: Client) -> None:
        self.clients.append(client)

    def ajouter_chambre(self, chambre: Chambre) -> None:
        self.chambres.append(chambre)

    def reserver(self, client: Client, chambre: Chambre, nb_nuits: int, saison: str) -> Reservation:
        reservation = Reservation(client, chambre, nb_nuits, saison)
        reservation.confirmer()
        reservation.sauvegarder()
        self.reservations.append(reservation)
        return reservation
    
    def charger_reservations(self, fichier: str = "reservations.csv") -> None:
        if not os.path.exists(fichier):
            print(f"Aucun fichier '{fichier}' trouve, rien a charger.")
            return
        
        with open(fichier, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            lignes = list(reader)

        if not lignes:
            print("Le fichier existe mais il ne contient aucune reservation.")
            return
        
        print(f"--- {len(lignes)} reservation(s) archivee(s) ---")
        for ligne in lignes:
            print(
                f"Client #{ligne['client_id']} ({ligne['client_nom']}) - "
                f"Chambre n°{ligne['chambre_numero']} - "
                f"{ligne['nb_nuits']} nuit(s) - "
                f"{ligne['montant']}€ - "
                f"le{ligne['date_reservation']}"
            )