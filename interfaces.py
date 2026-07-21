from abc import ABC, abstractmethod

class Facturable(ABC):
    
    @abstractmethod
    def generer_facture(self)->str:
        ...