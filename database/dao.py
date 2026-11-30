from database.DB_connect import DBConnect
from model.filiale import Filiale


class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
    @staticmethod
    def get_all_filiali():
        conn = DBConnect.get_connection()
        cursor = conn.cursor(dictionary=True)

        query = """
                    SELECT *
                    FROM filiale
                """

        cursor.execute(query)

        result = []

        for row in cursor:
            result.append(Filiale(**row))

        cursor.close()
        conn.close()

        return result

    @staticmethod
    def get_all_collegamenti(threshold):
        conn = DBConnect.get_connection()
        cursor = conn.cursor(dictionary=True)

        query = """
                       SELECT
                        LEAST(id_filiale_origine, id_filiale_destinazione) AS id1,
                        GREATEST(id_filiale_origine, id_filiale_destinazione) AS id2,
                        AVG(importo) AS peso
                        FROM bonifico
                        WHERE id_filiale_origine != id_filiale_destinazione
                        GROUP BY id1, id2
                        HAVING AVG(importo) >= %s
                """

        cursor.execute(query, (threshold,))

        result = []

        for row in cursor:
            result.append(row)

        cursor.close()
        conn.close()

        return result
