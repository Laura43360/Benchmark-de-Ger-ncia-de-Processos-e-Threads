import time


class Scheduler:
    """
    Classe base para os algoritmos de escalonamento.

    Esta classe contém os atributos e métodos comuns a todos
    os algoritmos de escalonamento de processos e threads.
    """

    def __init__(self, processes):

        # Lista de processos
        self.processes = processes

        # Tempo atual da simulação
        self.current_time = 0

        # Ordem de execução
        self.execution_order = []

        # Métricas
        self.context_switches = 0
        self.cpu_busy_time = 0
        self.total_simulation_time = 0

        # Benchmark
        self.benchmark_time = 0

    def start_benchmark(self):
        """
        Inicia a medição do tempo do algoritmo.
        """
        self._benchmark_start = time.perf_counter()


    def stop_benchmark(self):
        """
        Finaliza a medição do benchmark.
        """
        self.benchmark_time = (
            time.perf_counter() - self._benchmark_start
        ) * 1000


    def add_execution(self, process, thread):
        """
        Registra a execução de uma thread.
        """

        self.execution_order.append(
            f"{process.pid}({thread.tid})"
        )


    def add_context_switch(self):
        """
        Incrementa o número de trocas de contexto.
        """

        self.context_switches += 1


    def cpu_execution(self, time_used):
        """
        Atualiza o tempo em que a CPU ficou ocupada.
        """

        self.cpu_busy_time += time_used
        self.current_time += time_used
        

    def finish_simulation(self):
        """
        Finaliza a simulação.
        """

        self.total_simulation_time = self.current_time


    def cpu_utilization(self):
        """
        Calcula a utilização da CPU.
        """

        if self.total_simulation_time == 0:
            return 0

        return (
            self.cpu_busy_time
            / self.total_simulation_time
        ) * 100



    def throughput(self):
        """
        Calcula o throughput.
        """

        if self.total_simulation_time == 0:
            return 0

        return (
            len(self.processes)
            / self.total_simulation_time
        )



    def print_execution_order(self):
        """
        Exibe a ordem de execução.
        """

        print("\n===== Ordem de Execução =====\n")

        print(" → ".join(self.execution_order))



    def print_summary(self):
        """
        Exibe as métricas gerais da simulação.
        """

        print("\n===== RESULTADOS =====\n")

        print(f"Tempo da simulação : {self.total_simulation_time} ms")

        print(f"Utilização CPU     : {self.cpu_utilization():.2f}%")

        print(f"Throughput         : {self.throughput():.2f} processos/ms")

        print(f"Trocas de contexto : {self.context_switches}")

        print(f"Benchmark          : {self.benchmark_time:.4f} ms")