import networkx as nx
from database.dao import DAO
from model.tratta import Tratta


class Model:
    def __init__(self):
        self.G = nx.Graph()
        self._dizionario_stazioni = {}

        self._dizionario_stazioni = DAO.read_all_stazioni() # ho il dizionario con tutte le stazioni appena inizializzo il model

    def build_graph(self, year: int):
        """
        Costruisce il grafo (self.G) delle stazioni considerando solo le tratte
        con campo `anno` <= year passato come argomento.
        Quindi il grafo avrà solo i nodi che appartengono almeno ad una tratta, non tutti quelli disponibili.
        :param year: anno limite fino al quale selezionare le tratte da includere.
        """
        # TODO
        tratte = DAO.read_all_tratte(self._dizionario_stazioni)
        for tratta in tratte:
            if tratta.anno <= year:
                self.G.add_edge(tratta.stazione1, tratta.stazione2) # aggiunge automaticamente le stazioni al grafo se non sono presenti
        return self.G


    def get_nodes(self):
        """
        Restituisce la lista delle stazioni presenti nel grafo.
        :return: lista delle stazioni presenti nel grafo.
        """
        return sorted(self.G.nodes(), key = lambda c : c.id) # restituisce una lista delle stazioni presenti nel grafo

    def get_num_neighbors(self, node):
        """
        Restituisce il grado (numero di vicini diretti) del nodo stazione.
        :param node: una stazione (cioè un nodo del grafo)
        :return: numero di vicini diretti del nodo indicato
        """
        return len(list(self.G.neighbors(node)))

    def get_num_connected_components(self):
        """
        Restituisce il numero di componenti connesse del grafo.
        :return: numero di componenti connesse
        """
        number = nx.number_connected_components(self.G)
        return number

    def get_reachable(self, start):
        """
        Deve eseguire almeno 2 delle 3 tecniche indicate nella traccia:
        * Metodi NetworkX: `dfs_tree()`, `bfs_tree()`
        * Algoritmo ricorsivo DFS
        * Algoritmo iterativo
        per ottenere l'elenco di stazioni raggiungibili da `start` e deve restituire uno degli elenchi calcolati.
        :param start: nodo di partenza, da non considerare nell'elenco da restituire.

        ESEMPIO
        a = self.get_reachable_bfs_tree(start)
        b = self.get_reachable_iterative(start)
        b = self.get_reachable_recursive(start)

        return a
        """
        def get_reachable_dfs_tree(start):
            dfs_tree = nx.dfs_tree(self.G, start) # restituisce un grafo
            return set(dfs_tree) # set dei nodi dell'albero appena creato

        def get_reachable_recursive(nodo, visitati = None):
            if visitati is None:
                visitati = set()
            visitati.add(nodo)
            for vicino in self.G.neighbors(nodo):
                if vicino not in visitati:
                    get_reachable_recursive(vicino, visitati)

            return visitati

        a = get_reachable_dfs_tree(start)
        b = get_reachable_recursive(start)
        a.discard(start)
        b.discard(start)

        if a == b:
            return list(a)
        raise ValueError("I risultati di dfs_tree e della DFS ricorsiva non coincidono")







