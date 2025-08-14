from experta import *

class Symptomes(Fact):
    pass

class MediExpert(KnowledgeEngine):
    def __init__(self):
        super().__init__()
        self.result = None
        self.treatment = None

    @Rule(Symptomes(fievre=True, toux=True, fatigue=True))
    def grippe(self):
        self.result = "Grippe"
        self.treatment = "Repos, hydratation, paracétamol."

    @Rule(Symptomes(fievre=True, toux=True, perte_odorat=True))
    def covid(self):
        self.result = "COVID-19"
        self.treatment = "Isolement, consulter un médecin."

    @Rule(Symptomes(fievre=True, frissons=True, transpiration=True))
    def paludisme(self):
        self.result = "Paludisme"
        self.treatment = "Consultez un médecin rapidement."

    @Rule(Symptomes(nez_bouche=True, eternuements=True, toux_seche=True))
    def rhume(self):
        self.result = "Rhume"
        self.treatment = "Repos, boissons chaudes, paracétamol."