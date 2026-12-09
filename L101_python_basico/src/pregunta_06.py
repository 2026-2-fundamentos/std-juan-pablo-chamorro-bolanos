import csv
import gzip
from collections import defaultdict
from pathlib import Path


def pregunta_06():
    """
    La quinta columna (`metrics`) contiene pares `clave:valor` separados por
    comas. Para cada clave, encuentre el valor mínimo y el valor máximo que
    aparecen en todo el archivo. Retorne una lista de tuplas
    `(clave, mínimo, máximo)` ordenada alfabéticamente por la clave.

    Observe que el orden es mínimo y luego máximo, al contrario de la
    pregunta 5.

    Ejemplo del formato de la respuesta:

        [("aaa", 1, 9), ("bbb", 1, 9), ...]
    """
    data_path = Path(__file__).resolve().parents[1] / "data" / "data.csv.gz"
    values_by_key = defaultdict(list)
    with gzip.open(data_path, mode="rt", encoding="utf-8", newline="") as file:
        for row in csv.reader(file, delimiter="\t"):
            for pair in row[4].split(","):
                key, value = pair.split(":")
                values_by_key[key].append(int(value))
    return [
        (key, min(values), max(values))
        for key, values in sorted(values_by_key.items())
    ]
