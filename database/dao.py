from database.DB_connect import DBConnect
from model.magazzino import Magazzino
from model.rotte import Rotta


class DAO:
    """
    Implementare tutte le funzioni necessarie a interrogare il database.
    """
    # TODO
    def get_rotte(self):
        conn = DBConnect.get_connection()
        cursore = conn.cursor(dictionary=True)
        cursore.execute("select * from rotta")
        '''id
            id_magazzino1
            id_magazzino2
            distanza
            tipo_strada
            durata
            anno
        '''
        result = {}
        for row in cursore:
            rotta = Rotta(row["id"],row["id_magazzino1"],
                    row["id_magazzino2"],row["distanza"],
                    row["tipo_strada"],row["durata"],row["anno"])

            result[rotta.id] = rotta
        conn.close()
        cursore.close()
        return result

    def get_magazzini(self):
        conn = DBConnect.get_connection()
        cursore = conn.cursor(dictionary=True)
        cursore.execute("select * from magazzino")
        result = {}
        for row in cursore:
            magazzino = Magazzino(row["id"], row["nome"],row["citta"],row["superficie"],row["capienza"],row["attivo"])

            result[magazzino.id] = magazzino
        conn.close()
        cursore.close()
        return result


