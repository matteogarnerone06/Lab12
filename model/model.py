import networkx as nx
from database.dao import DAO
class Model:
    def __init__(self):
        """Definire le strutture dati utili"""
        # TODO
        self.G = None
        self.dao = DAO()
        self._lista_magazzini = self.dao.get_magazzini()
        self._lista_rotte = self.dao.get_rotte()
        self._dizionario_rotte = self.get_dizionario_rotte()
        self._soluzione_migliore = None
    def get_dizionario_rotte(self):
        dizionario = {}
        for chiave in self._lista_rotte:
            id1 = self._lista_rotte[chiave].id_magazzino1
            id2 = self._lista_rotte[chiave].id_magazzino2
            dizionario[(id1,id2)] = self._lista_rotte[chiave]

        return dizionario
    def _valore_strada(self,tipo_strada):
        '''tipo_strada	fattore_strada
        autostrada	1
        statale	1.5
        sterrata	2'''
        if tipo_strada.lower() == "autostrada":
            return 1
        elif tipo_strada.lower() == "statale":
            return 1.5
        elif tipo_strada.lower() == "sterrata":
            return 2
    def build_weighted_graph(self, year: int):
        """
        Costruisce il grafo pesato dei magazzini considerando solo le rotte con campo `anno` <= year passato
        come argomento.
        Il peso del grafo è dato dal prodotto "distanza * fattore_strada"
        """
        # TODO
        if self.G is not None:
            return
        else:
            self.G = nx.Graph()

        for rotta in self._dizionario_rotte:
            if (self._dizionario_rotte[rotta].anno <= year
                and rotta[0]
                and rotta[1] in self._lista_magazzini):
                nodo1 = self._lista_magazzini[rotta[0]]
                nodo2 = self._lista_magazzini[rotta[1]]
                self.G.add_node(nodo1.id)
                self.G.add_node(nodo2.id)
                peso = float(self._dizionario_rotte[rotta].distanza) * self._valore_strada(self._dizionario_rotte[rotta].tipo_strada)

                if self.G.has_edge(nodo1.id, nodo2.id):

                    peso = (self.G[nodo1.id][nodo2.id]["weight"]+peso)/self._calcolo_num(nodo1.id,nodo2.id,year)
                    self.G[nodo1.id][nodo2.id]["weight"] = peso
                    continue
                self.G.add_edge(nodo1.id, nodo2.id, weight = peso)

    def _calcolo_num(self,nodo1,nodo2,year):
        conto = 1
        for chiave in self._dizionario_rotte:
            if (self._dizionario_rotte[chiave].anno <= year
                and (chiave == (nodo1,nodo2) or chiave == (nodo2,nodo1))):
                conto += 1

        return conto

    def get_edges_weight_min_max(self):
        """
        Restituisce min e max peso degli archi nel grafo
        :return: il peso minimo degli archi nel grafo
        :return: il peso massimo degli archi nel grafo
        """
        # TODO
        massimo = 0
        minimo = float("inf")
        for nodo in self.G:

            for arco in self.G[nodo]:
                if self.G[nodo][arco]["weight"] > massimo:
                    massimo = self.G[nodo][arco]["weight"]
                if self.G[nodo][arco]["weight"] < minimo:
                    minimo = self.G[nodo][arco]["weight"]
        return round(minimo*100)/100, round(massimo*100)/100



    def count_edges_by_threshold(self, soglia):
        """
        Conta il numero di archi con peso < soglia e > soglia
        :param soglia: soglia da considerare nel conteggio degli archi
        :return minori: archi con peso < soglia
        :return maggiori: archi con peso > soglia
        """
        # TODO
        superiori = 0
        inferiori = 0
        insieme = set()
        for nodo in self.G:

            for arco in self.G[nodo]:

                if (nodo,arco) not in insieme and (arco,nodo) not in insieme:
                    insieme.add((nodo, arco))

                    if self.G[nodo][arco]["weight"] > soglia:
                        superiori += 1
                    if self.G[nodo][arco]["weight"] < soglia:
                        inferiori += 1

        return inferiori, superiori
    """Implementare la parte di ricerca del cammino minimo"""
    # TODO
    def ricerca_minimo_cammino(self, soglia):
        self._soluzione_migliore = []
        self._peso_minimo = float("inf")

        # for nodo_iniziale in self.G.nodes():
        #     self._ricorsione(nodo_iniziale, soglia, [nodo_iniziale])
        self.ricerca_minimo_cammino_nx(soglia)
        return self._soluzione_migliore


    def ricerca_minimo_cammino_nx(self, soglia):
        G_filtrato = nx.Graph()
        for u, v, data in self.G.edges(data=True):
            if data["weight"] > soglia:
                G_filtrato.add_edge(u, v, weight=data["weight"])


        for sorgente, percorsi in nx.shortest_path(G_filtrato, weight="weight"):
            for destinazione, cammino in percorsi.items():
                if len(cammino) >= 3:
                    peso_totale = nx.path_weight(G_filtrato, cammino, weight="weight")
                    if peso_totale < self._peso_minimo:
                        self._peso_minimo = peso_totale
                        self._soluzione_migliore = cammino


    def _ricorsione(self, partenza, soglia, soluzione_parziale):
        if len(soluzione_parziale) >= 3:
            peso_totale = self._somma_pesi(soluzione_parziale)
            if peso_totale < self._peso_minimo:
                self._peso_minimo = peso_totale
                self._soluzione_migliore = soluzione_parziale.copy()

        for vicino in self.G.neighbors(partenza):
            if vicino in soluzione_parziale:
                continue

            peso = self.G[partenza][vicino]["weight"]
            if peso <= soglia:
                continue

            soluzione_parziale.append(vicino)
            if self._somma_pesi(soluzione_parziale) < self._peso_minimo:
                self._ricorsione(vicino, soglia, soluzione_parziale)
            soluzione_parziale.pop()
    def _somma_pesi(self,soluzione_parziale):
        somma = 0
        arco = []
        for i in soluzione_parziale:
            arco.append(i)
            if len(arco) == 2:
                somma += self.G[arco[0]][arco[1]]["weight"]
                arco = [i]
        return somma


