class Thread:
    """
    Classe que representa uma Thread (TCB - Thread Control Block).

    Atributos:
        tid: Identificador da thread.
        pid: Processo ao qual a thread pertence.
        arrival_time: Tempo de chegada.
        cpu_time: Tempo total necessário de CPU.
        remaining_time: Tempo restante de CPU.
        priority: Prioridade da thread.
        state: Estado atual da thread.
    """

    def __init__(
        self,
        tid: str,
        pid: str,
        arrival_time: int,
        cpu_time: int,
        priority: int
    ):

        self.tid = tid
        self.pid = pid

        self.arrival_time = arrival_time

        self.cpu_time = cpu_time
        self.remaining_time = cpu_time

        self.priority = priority

        self.state = "READY"

       # Métricas calculadas durante a execução
        self.start_time = None
        self.finish_time = None
        self.waiting_time = 0
        self.response_time = None
        self.turnaround_time = 0


    def execute(self, quantum: int):
        """
        Executa a thread durante um quantum.

        Retorna o tempo realmente executado.
        """

        if self.state == "READY":
            self.state = "RUNNING"

        executed = min(self.remaining_time, quantum)

        self.remaining_time -= executed

        if self.remaining_time == 0:
            self.state = "FINISHED"

        return executed

    def is_finished(self):
        """
        Verifica se a thread terminou.
        """
        return self.remaining_time <= 0

    def reset(self):
        """
        Reinicia a thread para uma nova simulação.
        """

        self.remaining_time = self.cpu_time

        self.state = "READY"

        self.start_time = None
        self.finish_time = None
        self.waiting_time = 0
        self.response_time = None
        self.turnaround_time = 0

    def set_start_time(self, current_time):
        """
        Define o instante em que a thread começou a executar.
        """

        if self.start_time is None:
            self.start_time = current_time
            self.response_time = current_time - self.arrival_time

    def set_finish_time(self, current_time):
        """
        Define o instante em que a thread terminou.
        """

        self.finish_time = current_time

        self.turnaround_time = (
            self.finish_time - self.arrival_time
        )

        self.waiting_time = (
            self.turnaround_time - self.cpu_time
        )

    def __repr__(self):
        return (
            f"Thread("
            f"TID={self.tid}, "
            f"PID={self.pid}, "
            f"Arrival={self.arrival_time}, "
            f"CPU={self.cpu_time}, "
            f"Priority={self.priority}, "
            f"State={self.state})"
        )