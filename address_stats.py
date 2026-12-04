class AddressStats:
    def __init__(self, addresses):
        self.counts = {}
        self.floors_by_city = {}
        self.total = 0

        for address in addresses:
            record = (address.city, address.street, address.house, address.floor)
            self.counts[record] = self.counts.get(record, 0) + 1
            self.total += 1

            if address.city not in self.floors_by_city:
                self.floors_by_city[address.city] = [0, 0, 0, 0, 0]
            if 1 <= address.floor <= 5:
                floors = self.floors_by_city[address.city]
                floors[address.floor - 1] += 1
