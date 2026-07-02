from scheduler import Scheduler


class SJF(Scheduler):
    """
    Algoritmo Shortest Job First (SJF).

    Executa primeiro os processos com menor tempo de CPU.
    As threads também são executadas pelo menor tempo de CPU.
    """

    def __init__(self, processes):
        super().__init__(processes)

    def run(self):

        self.start_benchmark()

        processes = sorted(
            self.processes,
            key=lambda p: p.cpu_time
        )

        for process in processes:

            process.state = "RUNNING"

            threads = sorted(
                process.threads,
                key=lambda t: t.cpu_time
            )

            for thread in threads:

                if self.current_time < thread.arrival_time:
                    self.current_time = thread.arrival_time

                thread.set_start_time(self.current_time)

                self.add_execution(process, thread)

                executed = thread.execute(thread.remaining_time)

                self.cpu_execution(executed)

                thread.set_finish_time(self.current_time)

                self.add_context_switch()

            process.state = "FINISHED"

        self.finish_simulation()

        self.stop_benchmark()

        return self