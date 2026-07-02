from scheduler import Scheduler


class MultilevelQueue(Scheduler):
    """
    Escalonamento por Múltiplas Filas.

    Filas:
        Prioridade 1 -> Alta
        Prioridade 2 -> Média
        Prioridade >=3 -> Baixa

    Dentro de cada fila é utilizado FCFS.
    """

    def __init__(self, processes):
        super().__init__(processes)

    def run(self):

        self.start_benchmark()

        fila_alta = []
        fila_media = []
        fila_baixa = []

        for process in self.processes:

            if process.priority == 1:
                fila_alta.append(process)

            elif process.priority == 2:
                fila_media.append(process)

            else:
                fila_baixa.append(process)

        fila_alta.sort(key=lambda p: p.arrival_time)
        fila_media.sort(key=lambda p: p.arrival_time)
        fila_baixa.sort(key=lambda p: p.arrival_time)

        filas = [fila_alta, fila_media, fila_baixa]

        for fila in filas:

            for process in fila:

                process.state = "RUNNING"

                threads = sorted(
                    process.threads,
                    key=lambda t: t.arrival_time
                )

                for thread in threads:

                    if self.current_time < thread.arrival_time:
                        self.current_time = thread.arrival_time

                    thread.set_start_time(self.current_time)

                    self.add_execution(process, thread)

                    tempo = thread.execute(thread.remaining_time)

                    self.cpu_execution(tempo)

                    thread.set_finish_time(self.current_time)

                    self.add_context_switch()

                process.state = "FINISHED"

        self.finish_simulation()

        self.stop_benchmark()

        return self