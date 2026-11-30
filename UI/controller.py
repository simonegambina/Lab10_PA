import math

import flet as ft
from UI.view import View
from model.model import Model


class Controller:
    def __init__(self, view: View, model: Model):
        self._view = view
        self._model = model

    def mostra_collegamenti(self, e):
        """
        Funzione che controlla prima se il valore dell'importo inserito sia valido (es. non deve essere una stringa) e
        poi popola "self._view.lista_visualizzazione" con le seguenti info
        * Numero di Filiali presenti
        * Numero di Collegamenti
        * Lista di Collegamenti che superano l'importo indicato come soglia
        """

        try:
            threshold = float(self._view.importo_medio_minimo.value)

        except (ValueError, TypeError):
            self._view.show_alert("Inserire un importo numerico valido.")
            return

        if not math.isfinite(threshold) or threshold < 0:
            self._view.show_alert("Inserire un importo numerico non negativo.")
            return

        self._model.costruisci_grafo(threshold)

        self._view.lista_visualizzazione.controls.clear()

        self._view.lista_visualizzazione.controls.append(
            ft.Text(f"Numero di filiali: {self._model.get_num_nodes()}"))

        self._view.lista_visualizzazione.controls.append(
            ft.Text(f"Numero di collegamenti: {self._model.get_num_edges()}"))

        for i, (u, v, data) in enumerate(self._model.get_all_edges(), start=1):
            self._view.lista_visualizzazione.controls.append(
                ft.Text(
                    f"{i}) [{u} -> {v}] -- "
                    f"Importo medio per bonifico: € {data["weight"]:.2f}"
                )
            )

        self._view.update()