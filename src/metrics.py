class Metrics:
    """
    Classe responsável por calcular as métricas da simulação.

    Calcula o tempo médio de espera, tempo médio de resposta,
    turnaround médio e outras métricas utilizadas no benchmark.
    """
    def __init__(self, processes):

        self.processes = processes


    def all_threads(self):
        """
        Retorna uma lista com todas as threads.
        """

        threads = []

        for process in self.processes:
            threads.extend(process.threads)

        return threads


    def average_waiting_time(self):
        """
        Tempo médio de espera.
        """

        threads = self.all_threads()

        if not threads:
            return 0

        total = sum(thread.waiting_time for thread in threads)

        return total / len(threads)


    def average_response_time(self):
        """
        Tempo médio de resposta.
        """

        threads = self.all_threads()

        if not threads:
            return 0

        total = sum(thread.response_time for thread in threads)

        return total / len(threads)


    def average_turnaround(self):
        """
        Tempo médio de retorno (Turnaround).
        """

        threads = self.all_threads()

        if not threads:
            return 0

        total = sum(thread.turnaround_time for thread in threads)

        return total / len(threads)


    def total_threads(self):

        return len(self.all_threads())


    def print_metrics(self):

        print("\n===== MÉTRICAS =====\n")

        print(
            f"Tempo médio de espera : "
            f"{self.average_waiting_time():.2f} ms"
        )

        print(
            f"Tempo médio de resposta : "
            f"{self.average_response_time():.2f} ms"
        )

        print(
            f"Turnaround médio : "
            f"{self.average_turnaround():.2f} ms"
        )