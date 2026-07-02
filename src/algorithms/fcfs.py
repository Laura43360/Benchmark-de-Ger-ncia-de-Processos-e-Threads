from scheduler import Scheduler


class FCFS(Scheduler):
    """
    Algoritmo First-Come, First-Served (FCFS).

    Os processos são executados na ordem de chegada.
    As threads de cada processo também são executadas
    na ordem de chegada.
    """

    def __init__(self, processes):
        super().__init__(processes)

    def run(self):
        """
        Executa a simulação utilizando FCFS.
        """

        self.start_benchmark()

        # Ordena processos por tempo de chegada
        processes = sorted(
            self.processes,
            key=lambda p: p.arrival_time
        )

        for process in processes:

            process.state = "RUNNING"

            # Ordena as threads do processo
            threads = sorted(
                process.threads,
                key=lambda t: t.arrival_time
            )

            for thread in threads:

                if self.current_time < thread.arrival_time:
                    self.current_time = thread.arrival_time

                # Primeira execução
                thread.set_start_time(self.current_time)

                # Registra execução
                self.add_execution(process, thread)

                # Executa a thread inteira (FCFS é não-preemptivo)
                executed = thread.execute(thread.remaining_time)

                self.cpu_execution(executed)

                thread.set_finish_time(self.current_time)

                self.add_context_switch()

            process.state = "FINISHED"

        self.finish_simulation()

        self.stop_benchmark()

        return self