from abc import ABC, abstractmethod
from services import ServiceSpa


class Chambre(ABC):

    def __init__(self, numero: int, type: str, prix_base: float):
        self._numero = numero
        self._type = type
        self._prix_base = prix_base
        self_est_disponible = True

    def est_disponible(self) -> str:
        return self.est_disponible

    def marquer_indisponible(self) -> None:
        self.est_disponible = False
    
    def marquer_disponible(self) -> None:
        self.est_disponible = True

    @abstractmethod
    def calculer_prix(self, nb_nuits: int, saison: str) -> float:
        ...



class ChambreStandard(Chambre):

    SUPPLEMENT_SAISON_HAUTE = 0.20

    def calculer_prix(self, nb_nuits: int, saison: str) -> float:
        prix = self._prix_base * nb_nuits
        if saison == "haute":
            prix *= (1 + self.SUPPLEMENT_SAISON_HAUTE)
        return prix
    

class ChambreLuxueuse(Chambre, ServiceSpa):

    SUPPLEMENT_FIXE_PAR_NUIT = 50.0

    def __init__(self, numero: int, type: str, prix_base: float):
        Chambre.__init__(self, numero, type, prix_base)
        ServiceSpa.__init__(self, spa_inclus = True, petit_dejeuner = True)

    def calculer_prix(self, nb_nuits: int, saison: str) ->float:
        prix_base_total = self._prix_base * nb_nuits
        supplement = self.SUPPLEMENT_FIXE_PAR_NUIT * nb_nuits
        return prix_base_total + supplement