import copy

from algorithms.fcfs import FCFS
from algorithms.sjf import SJF
from algorithms.priority import PriorityScheduler
from algorithms.round_robin import RoundRobin
from algorithms.multilevel import MultilevelQueue

from metrics import Metrics


class Benchmark:
    """
    Classe responsável por executar todos os algoritmos
    e comparar seus resultados.
    """

    def __init__(self, processes):

        self.original_processes = processes
        self.results = []

    def execute_algorithm(self, algorithm_name, scheduler):
        """
        Executa um algoritmo de escalonamento e armazena
        seus resultados para comparação.
        """

        scheduler.run()

        # Exibe a ordem de execução do algoritmo
        print("\n")
        print("=" * 70)
        print(f"ORDEM DE EXECUÇÃO - {algorithm_name}")
        print("=" * 70)

        scheduler.print_execution_order()

        metrics = Metrics(scheduler.processes)

        result = {
            "Algoritmo": algorithm_name,
            "Espera": round(metrics.average_waiting_time(), 2),
            "Resposta": round(metrics.average_response_time(), 2),
            "Turnaround": round(metrics.average_turnaround(), 2),
            "Throughput": round(scheduler.throughput(), 2),
            "CPU (%)": round(scheduler.cpu_utilization(), 2),
            "Contextos": scheduler.context_switches,
            "Benchmark (ms)": round(scheduler.benchmark_time, 4)
        }

        self.results.append(result)

    def run(self):

        processes = copy.deepcopy(self.original_processes)
        self.execute_algorithm(
            "FCFS",
            FCFS(processes)
        )

        processes = copy.deepcopy(self.original_processes)
        self.execute_algorithm(
            "SJF",
            SJF(processes)
        )

        processes = copy.deepcopy(self.original_processes)
        self.execute_algorithm(
            "Prioridade",
            PriorityScheduler(processes)
        )

        processes = copy.deepcopy(self.original_processes)
        self.execute_algorithm(
            "Round Robin",
            RoundRobin(processes, quantum=2)
        )

        processes = copy.deepcopy(self.original_processes)
        self.execute_algorithm(
            "Multilevel",
            MultilevelQueue(processes)
        )

    def print_results(self):

        print("\n")

        print("=" * 110)
        print("BENCHMARK DOS ALGORITMOS")
        print("=" * 110)

        print(
            f"{'Algoritmo':15}"
            f"{'Espera':>10}"
            f"{'Resposta':>12}"
            f"{'Turnaround':>15}"
            f"{'CPU':>10}"
            f"{'Throughput':>15}"
            f"{'Contextos':>12}"
            f"{'Benchmark':>15}"
        )

        print("-" * 110)

        for r in self.results:

            print(
                f"{r['Algoritmo']:15}"
                f"{r['Espera']:>10}"
                f"{r['Resposta']:>12}"
                f"{r['Turnaround']:>15}"
                f"{r['CPU (%)']:>10}"
                f"{r['Throughput']:>15}"
                f"{r['Contextos']:>12}"
                f"{r['Benchmark (ms)']:>15}"
            )