import csv
from pathlib import Path
from time import perf_counter
from xml.etree.ElementTree import ParseError
from zipfile import BadZipFile, ZipFile, Path as ZipPath

from address_stats import AddressStats
from parsers import CsvParser, XmlParser


def read_stats(filename):
    if filename == "address.csv":
        parser = CsvParser()
    else:
        parser = XmlParser()

    start = perf_counter()
    archive_path = Path(__file__).with_name("address-data.zip")
    try:
        archive = ZipFile(archive_path)
    except FileNotFoundError as error:
        raise ValueError("Положите address-data.zip рядом с main.py.") from error

    with archive:
        address_path = ZipPath(archive, filename)
        if not address_path.is_file():
            raise ValueError(f"В архиве address-data.zip нет файла {filename}.")
        stats = AddressStats(parser.read(address_path))
    return stats, perf_counter() - start


def show_stats(stats, seconds):
    print(f"Всего записей: {stats.total}")
    print("Одинаковые записи:")
    if stats.total == len(stats.counts):
        print("Дубликатов нет.")
    else:
        for record, count in stats.counts.items():
            if count > 1:
                city, street, house, floor = record
                print(f"{city}, {street}, дом {house}, этажей: {floor} — {count} записей")

    print("\nЗдания по этажности:")
    for city in sorted(stats.floors_by_city):
        print(city)
        for floor, count in enumerate(stats.floors_by_city[city], 1):
            print(f"  {floor} эт.: {count}")
    print(f"Время чтения и подсчёта: {seconds:.3f} с")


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
            stats, seconds = read_stats(filename)
            show_stats(stats, seconds)
            del stats
        except (EOFError, KeyboardInterrupt):
            print()
            break
        except (OSError, ValueError, csv.Error, ParseError, BadZipFile) as error:
            print(f"Не удалось обработать файл: {error}")

    print("Работа завершена.")


if __name__ == "__main__":
    main()
