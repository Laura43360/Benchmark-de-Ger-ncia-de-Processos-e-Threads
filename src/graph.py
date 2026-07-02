import os
import matplotlib.pyplot as plt


class Graph:

    def __init__(self, results):
        self.results = results
        self.output_folder = "resultados"

        os.makedirs(self.output_folder, exist_ok=True)

    def waiting_time_graph(self):

        algorithms = []
        waiting_times = []

        for result in self.results:
            algorithms.append(result["Algoritmo"])
            waiting_times.append(result["Espera"])

        plt.figure(figsize=(8, 5))

        plt.plot(
            algorithms,
            waiting_times,
            marker="o",
            linewidth=2
        )

        plt.title("Tempo Médio de Espera por Algoritmo")
        plt.xlabel("Algoritmos")
        plt.ylabel("Tempo Médio de Espera")
        plt.grid(True)

        file_name = os.path.join(
            self.output_folder,
            "grafico.png"
        )

        plt.savefig(file_name)

        plt.tight_layout()

        plt.close()

        print("\nGráfico salvo em resultados/grafico.png")