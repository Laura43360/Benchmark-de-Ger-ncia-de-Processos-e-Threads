import json

from models.process import Process
from models.thread import Thread


class Loader:
    """
    Classe responsável por carregar os dados do arquivo JSON
    e criar os objetos Process e Thread.
    """

    def __init__(self, file_path):
        self.file_path = file_path

    def load_processes(self):
        """
        Lê o arquivo JSON e retorna uma lista de processos.
        """

        processes = []

        with open(self.file_path, "r", encoding="utf-8") as file:
            data = json.load(file)

        # Percorre todos os processos presentes no arquivo JSON
        for process_data in data["processes"]:

            process = Process(
                pid=process_data["pid"],
                arrival_time=process_data["arrival_time"],
                cpu_time=process_data["cpu_time"],
                priority=process_data["priority"]
            )

            # Cria as threads pertencentes ao processo
            for thread_data in process_data["threads"]:

                thread = Thread(
                    tid=thread_data["tid"],
                    pid=process.pid,
                    arrival_time=thread_data["arrival_time"],
                    cpu_time=thread_data["cpu_time"],
                    priority=thread_data["priority"]
                )

                process.add_thread(thread)

            processes.append(process)

        return processes

    def print_processes(self, processes):
        """
        Exibe os processos carregados (apenas para testes).
        """

        for process in processes:

            print("-" * 50)
            print(process)

            for thread in process.threads:
                print("   ", thread)