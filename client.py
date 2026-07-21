class Client:

    _compteur_id = 0
    
    def __init__(self, nom: str, email: str):
        Client._compteur_id +=1
        self.id = Client._compteur_id
        self.nom = nom
        self.email = email

    
    def presentation(self) -> str:
        return f"Client #{self.id} : {self.nom} ({self.email})"