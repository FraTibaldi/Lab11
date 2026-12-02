from database.DB_connect import DBConnect
from model.stazione import Stazione
from model.tratta import Tratta

class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
    # TODO
    @staticmethod
    def read_all_stazioni():
        connection = DBConnect.get_connection()
        cursor = connection.cursor(dictionary = True)
        query = """SELECT * FROM stazione"""
        cursor.execute(query)
        result = {}
        for row in cursor:
            s = Stazione(**row)
            result[s.id] = s

        return result

    @staticmethod
    def read_all_tratte(dizionario_stazioni):
        connection = DBConnect.get_connection()
        cursor = connection.cursor(dictionary=True)
        query = """SELECT * FROM tratta"""
        cursor.execute(query)
        result = []
        for row in cursor:
            stazione1 = dizionario_stazioni[row['id_stazione1']]
            stazione2 = dizionario_stazioni[row['id_stazione2']]
            t = Tratta(row['id'], stazione1, stazione2, row['anno'])
            result.append(t)

        return result


