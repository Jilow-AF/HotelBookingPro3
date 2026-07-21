class ServiceSpa:
   
    def __init__(self, spa_inclus: bool = True, petit_dejeuner: bool = True):
        self.spa_inclus = spa_inclus
        self.petit_dejeuner = petit_dejeuner

    def descriptionService(self)->str:
        services = []
        if self.spa_inclus:
            services.append("Spa")
        if self.petit_dejeuner:
            services.append("Petit-dejeuner")
        
        if not services:
            return "Aucun service additionnel inclus."
        
        return "Services inclus : " + ", ".join(services)