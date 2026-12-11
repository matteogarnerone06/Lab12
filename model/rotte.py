from dataclasses import dataclass

@dataclass
class Rotta:
    id : int
    id_magazzino1 : int
    id_magazzino2 : int
    distanza : float
    tipo_strada : str
    durata : str
    anno : int

    # def __hash__(self):
    #     return hash(self.id)
    def __repr__(self):
        return f"Partenza :{self.id_magazzino1}, Arrivo : {self.id_magazzino2}, Anno : {self.anno},distanza-tipo di strada : {self.distanza,"-",self.tipo_strada}"