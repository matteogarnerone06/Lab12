from dataclasses import dataclass


@dataclass
class Magazzino:
    id  : int
    nome    : str
    citta : str
    superficie : int
    capienza : int
    attivo : int

    def __hash__(self):
        return hash(self.id)

    def __str__(self):
        return f"[{self.id}] {self.nome} ({self.citta})"
    # def __repr__(self):
    #     return f"Id : {self.id}, Nome : {self.nome}, Città : {self.citta}, Attivo : {self.attivo}"