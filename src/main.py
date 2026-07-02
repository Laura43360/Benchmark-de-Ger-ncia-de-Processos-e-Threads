from loader import Loader
from benchmark import Benchmark
from results import Results
from graph import Graph


"""
Arquivo principal do projeto.

Responsável por:
- Carregar os processos;
- Executar o benchmark;
- Exibir os resultados;
- Gerar o arquivo CSV;
- Gerar o gráfico comparativo.
"""

def main():

    loader = Loader("dados/input.json")

    processes = loader.load_processes()

    benchmark = Benchmark(processes)
    benchmark.run()

    benchmark.print_results()

    results = Results(benchmark.results)
    results.save_csv()

    graph = Graph(benchmark.results)
    graph.waiting_time_graph()


if __name__ == "__main__":
    main()