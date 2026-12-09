import csv
import gzip
from collections import Counter
from pathlib import Path


def pregunta_04():
    """
    Cuente cuántos registros hay en cada mes, usando la fecha de la tercera
    columna (`date`). Represente el mes como un texto de dos dígitos y retorne
    una lista de tuplas `(mes, cantidad)` ordenada por el mes.

    Ejemplo del formato de la respuesta:

        [("01", 3), ("02", 4), ("03", 2), ...]
    """
    data_path = Path(__file__).resolve().parents[1] / "data" / "data.csv.gz"
    counts = Counter()
    with gzip.open(data_path, mode="rt", encoding="utf-8", newline="") as file:
        for row in csv.reader(file, delimiter="\t"):
            month = row[2].split("-")[1]
            counts[month] += 1
    return sorted(counts.items())
