import csv
from pathlib import Path
from typing import Iterator

def read_csv_stream(file_path: Path) -> Iterator[tuple[int, dict[str, str]]]:
    """
    Le um CSV linha a linha  e retorna (numero_da_linha, registro_bruto)
    """

    with file_path.open('r', encoding='utf-8-sig', newline='') as f:
        reader = csv.DictReader(f)
        if not reader.fieldnames:
            raise ValueError(f'Arquivo vazio ou sem cabeçalho: {file_path}')

        for line_num, raw_row in enumerate(reader, start=2):
            cleaned: dict[str, str] = {}
            for key, value in raw_row.items():
                if key is None:
                    cleaned['_extra_columns'] = str(value)
                else:
                    cleaned[key.strip()] = (value or '').strip()
            yield line_num, cleaned