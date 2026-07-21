import csv, os
from datetime import datetime

from interfaces import Facturable
from exceptions import ChambreNonDisponibleException
from client import Client
from chambre import Chambre

class Reservation(Facturable):


    def __init__(self, client: Client, chambre: Chambre, nb_nuits: int, saison: str):
        self.client = client
        self.chambre = chambre
        self.nb_nuits = nb_nuits
        self.saison = saison
        self._confirmee = False
    
    def confirmer(self) -> None:
        if not self.chambre.est_disponible:
            raise ChambreNonDisponibleException(
                f"La chambre n°{self.chambre._numero} n'est pas disponible."
            )
        self.chambre.marquer_indisponible()
        self._confirmee = True

    def generer_facture(self) -> str:
        montant = self.chambre.calculer_prix(self.nb_nuits, self.saison)
        return (
            f"--- FACTURE ---\n"
            f"{self.client.presentation()}\n"
            f"Chambre n°{self.chambre._numero} ({self.chambre._type})\n"
            f"{self.nb_nuits} nuit(s) saison {self.saison}\n"
            f"Montant total : {montant:.2f}€"
        )
    
    def sauvegarder(self, fichier: str = "reservations.csv"):
        fichier_existe = os.path.exists(fichier)
        montant = self.chambre.calculer_prix(self.nb_nuits, self.saison)

        with open(fichier, mode="a", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)

            if not fichier_existe:
                writer.writerow([
                    "client_id", "client_nom", "chambre_numero",
                    "nb_nuits", "saison","montant","date_reservation"
                ])
            
            writer.writerow([
                self.client.id,
                self.client.nom,
                self.chambre._numero,
                self.nb_nuits,
                self.saison,
                f"{montant:.2f}",
                datetime.now().isoformat()
            ])