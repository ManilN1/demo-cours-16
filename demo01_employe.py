import random

class Employe:
    liste_employe:list['Employe'] = []
    next_ID:int = 1000
    
    def __init__(self,nom,prenom) -> None:
        self.nom:str = nom
        self.prenom:str = prenom
        self.ID:int = Employe.next_ID
        
        Employe.next_ID += 1
        Employe.liste_employe.append(self)
print("\n")


employe1 = Employe("Anna","Tremblay")
employe2 = Employe("Bartholemy","Duchamp")


for emp in Employe.liste_employe: 
    print(f'{emp.prenom} {emp.nom} {emp.ID}')



print("\n")



class Programmeur(Employe):
    def __init__(self, nom, prenom,language_favori) -> None:
        super().__init__(nom, prenom)
        self.language_favori:str = language_favori


prog1 = Programmeur("Desjardins","Carole","Python")
employe3 = Employe("David","Tremblay")
employe4 = Employe("Étienne","Duchamp")


for emp in Employe.liste_employe: 
    print(f'{emp.prenom} {emp.nom} {emp.ID}')


print(f"Est-ce Carole est une programmeuse ? {isinstance(prog1,Programmeur)}")
print(f"Est-ce Carole est une employe ? {isinstance(prog1,Employe)}")