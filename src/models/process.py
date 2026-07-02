from models.thread import Thread


class Process:
    """
    Classe que representa um Processo (PCB - Process Control Block).

    Atributos:
        pid: Identificador do processo.
        arrival_time: Tempo de chegada.
        cpu_time: Tempo total necessário de CPU.
        remaining_time: Tempo restante de CPU.
        priority: Prioridade do processo.
        state: Estado atual do processo.
        threads: Lista de threads pertencentes ao processo.
    """

    def __init__(self,
                 pid: str,
                 arrival_time: int,
                 cpu_time: int,
                 priority: int):

        self.pid = pid
        self.arrival_time = arrival_time

        self.cpu_time = cpu_time
        self.remaining_time = cpu_time

        self.priority = priority

        self.state = "READY"

        self.threads = []


    def add_thread(self, thread: Thread):
        """
        Adiciona uma thread ao processo.
        """
        self.threads.append(thread)

    def get_thread_count(self):
        """
        Retorna o número de threads do processo.
        """
        return len(self.threads)

    def is_finished(self):
        """
        Verifica se o processo terminou.
        """
        return self.remaining_time <= 0

    def execute(self, quantum: int):
        """
        Executa o processo por um determinado quantum.

        Retorna o tempo realmente executado.
        """

        executed = min(self.remaining_time, quantum)

        self.remaining_time -= executed

        if self.remaining_time == 0:
            self.state = "FINISHED"
        else:
            self.state = "RUNNING"

        return executed

    def reset(self):
        """
        Reinicia o processo para uma nova simulação.
        """

        self.remaining_time = self.cpu_time
        self.state = "READY"

        for thread in self.threads:
            thread.reset()

    def __repr__(self):

        return (
            f"Process("
            f"PID={self.pid}, "
            f"Arrival={self.arrival_time}, "
            f"CPU={self.cpu_time}, "
            f"Priority={self.priority}, "
            f"Threads={self.get_thread_count()}, "
            f"State={self.state})"
        )