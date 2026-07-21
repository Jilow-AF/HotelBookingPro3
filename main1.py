from client import Client
from chambre import ChambreStandard, ChambreLuxueuse
from hotel import Hotel
from exceptions import ChambreNonDisponibleException 

def separateur(titre: str) -> None:
    print(f"\n{'=' * 50}")
    print(f"\n{titre}")
    print(f"\n{'=' * 50}")


def main():
    hotel = Hotel()

    #--- 1. Creation des chambres ---
    separateur("1. Creation des chambres")
    chambre_standard = ChambreStandard(101, "Standard", 100.0)
    chambre_luxueuse = ChambreLuxueuse(201, "Luxueuse", 150.0)
    hotel.ajouter_chambre(chambre_standard)
    hotel.ajouter_chambre(chambre_luxueuse)
    print(f"Chambre {chambre_standard._numero} ({chambre_standard._type}) ajoutee.")
    print(f"Chambre {chambre_luxueuse._numero} ({chambre_luxueuse._type}) ajoutee.")
    print(chambre_luxueuse.descriptionService())

    #--- 2. Creation des clients ---
    separateur("2. Creation des clients")
    client_1 = Client("Ali", "ali2026@gmail.com")
    client_2 = Client("Abdou", "abdou2026@gmail.com")
    hotel.ajouter_client(client_1)
    hotel.ajouter_client(client_2)
    print(client_1.presentation())
    print(client_2.presentation())

     #--- 3. Reservation reussi (chambre standard, saison haute) ---
    separateur("3. Reservation reussie - chambre standard - saison haute")
    resrvation_1 = hotel.reserver(client_1, chambre_standard, nb_nuits=3, saison="haute")
    print("Reservation confirmer avec succes")
    print(resrvation_1.generer_facture())

     #--- 4. Reservation reussi (chambre luxueuse) ---
    separateur("4. Reservation reussie - chambre luxueuse")
    resrvation_2 = hotel.reserver(client_2, chambre_luxueuse, nb_nuits=2, saison="basse")
    print("Reservation confirmer avec succes")
    print(resrvation_2.generer_facture())

    #--- 5. Tentative de double reservation ---
    separateur("5. Tentative de double reservation")
    try:
        hotel.reserver(client_2, chambre_standard, nb_nuits=1, saison="basse")
        print("Erreur: la reservation aurait du echouer")
    except ChambreNonDisponibleException as e:
        print(f"Erreur correctement geree : {e.message}")

    #--- 6. verification de disponibilite ---
    separateur("6. verification de disponibilite")
    print(f"chambre 101 disponible? {chambre_standard.est_disponible()}")
    print(f"chambre 201 disponible? {chambre_luxueuse.est_disponible()}")

    #--- 7. Lecture du fichier reservations ---
    separateur("7. Lecture des reservations")
    hotel.charger_reservations()


    if __name__ == "__main":
        main()