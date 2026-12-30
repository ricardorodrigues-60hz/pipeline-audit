import csv
from pathlib import Path
from typing import Iterator

def read_csv_stram(file_path: Path) -> Iterator[tuple[int, dict[str, str]]]:
    ...