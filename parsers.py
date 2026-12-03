import csv
import xml.etree.ElementTree as ET
from sys import intern


class Address:
    def __init__(self, city, street, house, floor):
        self.city = intern(city.strip())
        self.street = intern(street.strip())
        self.house = intern(house.strip())
        self.floor = int(floor)
        if not self.city or not self.street or not self.house or self.floor < 1:
            raise ValueError("Нужны город, улица, номер дома и положительная этажность.")


class AddressParser:
    def read(self, path):
        raise NotImplementedError


class CsvParser(AddressParser):
    def read(self, path):
        with path.open(encoding="utf-8-sig", newline="") as file:
            rows = csv.reader(file, delimiter=";", strict=True)
            if next(rows, None) != ["city", "street", "house", "floor"]:
                raise ValueError("Ожидается заголовок city;street;house;floor.")
            for row in rows:
                if not row:
                    continue
                try:
                    city, street, house, floor = row
                    yield Address(city, street, house, floor)
                except ValueError as error:
                    raise ValueError(f"CSV, строка {rows.line_num}: {error}") from error


class XmlParser(AddressParser):
    def read(self, path):
        with path.open("rb") as file:
            events = ET.iterparse(file, events=("start", "end"))
            _, root = next(events)
            if root.tag != "root":
                raise ValueError("Ожидается внешний тег <root>.")
            for event, item in events:
                if event == "start" and item.tag != "item":
                    raise ValueError("Ожидаются записи <item>.")
                if event == "end" and item.tag == "item":
                    yield Address(
                        item.get("city", ""),
                        item.get("street", ""),
                        item.get("house", ""),
                        item.get("floor", ""),
                    )
                    root.clear()
