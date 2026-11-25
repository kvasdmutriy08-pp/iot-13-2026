from datetime import date, datetime


def parse_date(value) -> date:
    if isinstance(value, datetime):
        return value.date()
    if isinstance(value, date):
        return value
    if isinstance(value, str):
        cleaned = value.strip()
        for fmt in ("%Y-%m-%d", "%Y-%m-%d", "%d.%m.%Y", "%Y/%m/%d"):
            try:
                return datetime.strptime(cleaned, fmt).date()
            except ValueError:
                continue
        parts = cleaned.split("-")
        if len(parts) == 3 and all(p.isdigit() for p in parts):
            year, month, day = map(int, parts)
            return date(year, month, day)
    raise ValueError(f"Некоректний формат дати: {value!r}")


class Medicine:
    def __init__(
        self,
        name: str,
        expiration_date,
        price: float = 0.0,
        quantity: int = 0,
        is_prescription_needed: bool = False,
    ):
        if not name or not str(name).strip():
            raise ValueError("Назва препарату (name) не може бути порожньою.")
        if price < 0:
            raise ValueError("Ціна (price) не може бути від'ємною.")
        if quantity < 0:
            raise ValueError("Кількість (quantity) не може бути від'ємною.")

        self.name = name
        self.expiration_date = parse_date(expiration_date)
        self.price = float(price)
        self.base_price = float(price)
        self.quantity = int(quantity)
        self.is_prescription_needed = bool(is_prescription_needed)

    def __del__(self):
        print(f"Medicine {self.name} deleted")

    def get_price(self):
        return self.price

    def set_price(self, price):
        if price < 0:
            raise ValueError("Ціна (price) не може бути від'ємною.")
        self.price = float(price)
        self.base_price = float(price)

    def get_name(self):
        return self.name

    def set_name(self, name):
        if not name or not str(name).strip():
            raise ValueError("Назва препарату (name) не може бути порожньою.")
        self.name = name


class Pharmacy:
    def __init__(self):
        self.medicines = []

    def add_medicine(self, medicine: Medicine):
        self.medicines.append(medicine)

    def __del__(self):
        print("Pharmacy closed")

    def remove_medicine(self, name: str):
        for i, medicine in enumerate(self.medicines):
            if medicine.name == name:
                removed = self.medicines.pop(i)
                print(f"Видалено одну партію препарату '{removed.name}' (термін: {removed.expiration_date}).")
                return True
        print(f"Ліки з назвою '{name}' в аптеці не знайдено.")
        return False

    def remove_expired(self, current_date):
        ref_date = parse_date(current_date)
        self.medicines = [
            medicine for medicine in self.medicines
            if medicine.expiration_date >= ref_date
        ]

    def apply_discount(self, discount: float = 0.1):
        for medicine in self.medicines:
            medicine.price = round(medicine.base_price * (1 - discount), 2)

    def get_cheapest_medicine(self):
        if not self.medicines:
            print("В аптеці немає ліків")
            return []
        min_price = min(medicine.price for medicine in self.medicines)
        cheapest = [medicine for medicine in self.medicines if medicine.price == min_price]
        return cheapest


if __name__ == "__main__":
    pharmacy = Pharmacy()

    med1 = Medicine(price=150.0, quantity=10, name="Aspirin", is_prescription_needed=False, expiration_date="2027-05-01")
    med2 = Medicine(price=50.0, quantity=25, name="Paracetamol", is_prescription_needed=False, expiration_date="2025-01-01")
    med3 = Medicine(price=50.0, quantity=5, name="Analgin", is_prescription_needed=False, expiration_date="2028-10-10")

    pharmacy.add_medicine(med1)
    pharmacy.add_medicine(med2)
    pharmacy.add_medicine(med3)

    print("--- АСОРТИМЕНТ ПІСЛЯ ДОДАВАННЯ ---")
    for m in pharmacy.medicines:
        print(f"Залишились: {m.name}, Термін: {m.expiration_date}")

    pharmacy.apply_discount()
    print("\n--- ПІСЛЯ ЗНИЖКИ 10% ---")
    for m in pharmacy.medicines:
        print(f"Ліки: {m.name}, Нова ціна: {m.price}")

    cheapest_list = pharmacy.get_cheapest_medicine()
    print("\n--- НАЙДЕШЕВШІ ЛІКИ ---")
    for m in cheapest_list:
        print(f"Назва: {m.name}, Ціна: {m.price}")

    pharmacy.remove_medicine("Aspirin")
    print("\n--- ПІСЛЯ ВИДАЛЕННЯ Aspirin ЗА НАЗВОЮ ---")
    for m in pharmacy.medicines:
        print(f"Залишились на складі: {m.name}")

