class ChambreNonDisponibleException(Exception):
    """
    Exeption levee lorsqu'on tente de reserver une chambre
    qui n'est pas disponible
    """

    def __init__(self, message: str = "Cette chambre n'est pas disponible"):
        self.message = message
        super().__init__(self.message)


