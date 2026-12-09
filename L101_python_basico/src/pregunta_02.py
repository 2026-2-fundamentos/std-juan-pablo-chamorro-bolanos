import csv
import gzip
from collections import Counter
from pathlib import Path


def pregunta_02():
    """
    Cuente cuántos registros hay para cada letra de la primera columna
    (`letter`). Retorne una lista de tuplas `(letra, cantidad)` ordenada
    alfabéticamente por la letra.

    Ejemplo del formato de la respuesta:

        [("A", 8), ("B", 7), ("C", 5), ...]
    """
    data_path = Path(__file__).resolve().parents[1] / "data" / "data.csv.gz"
    counts = Counter()
    with gzip.open(data_path, mode="rt", encoding="utf-8", newline="") as file:
        for row in csv.reader(file, delimiter="\t"):
            counts[row[0]] += 1
    return sorted(counts.items())
