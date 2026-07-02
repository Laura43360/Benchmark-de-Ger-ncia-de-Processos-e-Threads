import csv
import os


class Results:

    """
    Salva os resultados do benchmark em CSV.
    """

    def __init__(self, results):

        self.results = results

        self.output_folder = "resultados"

        os.makedirs(self.output_folder, exist_ok=True)


    def save_csv(self):

        file_name = os.path.join(
            self.output_folder,
            "resultados.csv"
        )

        with open(
            file_name,
            mode="w",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.DictWriter(
                file,
                fieldnames=self.results[0].keys()
            )

            writer.writeheader()

            writer.writerows(self.results)

        print("\nArquivo resultados.csv salvo com sucesso!")