import csv
from pathlib import Path
from xml.etree.ElementTree import ParseError
from zipfile import BadZipFile, ZipFile, Path as ZipPath

from address_stats import AddressStats
from parsers import CsvParser, XmlParser


def read_stats(filename):
    if filename == "address.csv":
        parser = CsvParser()
    else:
        parser = XmlParser()

    archive_path = Path(__file__).with_name("address-data.zip")
    with ZipFile(archive_path) as archive:
        return AddressStats(parser.read(ZipPath(archive, filename)))


def main():
    while True:
        try:
            choice = input("\n1 — address.csv, 2 — address.xml, 0 — выход: ").strip().lower()
            if choice in ("0", ":выход"):
                break
            if choice in ("1", "address.csv"):
                filename = "address.csv"
            elif choice in ("2", "address.xml"):
                filename = "address.xml"
            else:
                print("Выберите 1, 2 или 0.")
                continue
            print(f"Читаю {filename}...")
            stats = read_stats(filename)
            print(f"Всего записей: {stats.total}")
            print(f"Городов: {len(stats.floors_by_city)}")
            del stats
        except (EOFError, KeyboardInterrupt):
            print()
            break
        except (OSError, ValueError, csv.Error, ParseError, BadZipFile) as error:
            print(f"Не удалось обработать файл: {error}")

    print("Работа завершена.")


if __name__ == "__main__":
    main()
