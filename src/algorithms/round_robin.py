from collections import deque
from scheduler import Scheduler


class RoundRobin(Scheduler):
    """
    Algoritmo Round Robin.

    Cada thread executa por um quantum.
    Se não terminar, volta para o final da fila.
    """

    def __init__(self, processes, quantum=2):
        super().__init__(processes)
        self.quantum = quantum

    def run(self):

        self.start_benchmark()

        fila = deque()

        processos = sorted(
            self.processes,
            key=lambda p: p.arrival_time
        )

        for processo in processos:

            processo.state = "READY"

            threads = sorted(
                processo.threads,
                key=lambda t: t.arrival_time
            )

            for thread in threads:
                fila.append((processo, thread))

        while fila:

            processo, thread = fila.popleft()

            if thread.is_finished():
                continue

            if self.current_time < thread.arrival_time:
                self.current_time = thread.arrival_time

            thread.set_start_time(self.current_time)

            self.add_execution(processo, thread)

            tempo = thread.execute(self.quantum)

            self.cpu_execution(tempo)

            self.add_context_switch()

            if thread.is_finished():

                thread.set_finish_time(self.current_time)

            else:

                fila.append((processo, thread))

        self.finish_simulation()

        self.stop_benchmark()

        return self