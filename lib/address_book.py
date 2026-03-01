from collections import UserDict
from datetime import datetime, timedelta
from lib.record import Record

class AddressBook(UserDict):
    @staticmethod
    def _birthday_for_year(birthday, year):
        try:
            return birthday.replace(year=year)
        except ValueError:
            return birthday.replace(year=year, day=28)

    def add_record(self, record):
        self.data[record.name.value] = record

    def delete(self, name):
        if name in self.data:
            del self.data[name]
        else:
            raise ValueError("Contact not found")

    def find(self, name):
        return self.data.get(name, None)

    def __str__(self):
        return '\n'.join(str(record) for record in self.data.values())

    def get_upcoming_birthdays(self):
        today = datetime.today().date()
        upcoming_birthdays = []

        for record in self.data.values():
            if record.birthday is None:
                continue

            birthday = record.birthday.value.date()
            next_birthday = self._birthday_for_year(birthday, today.year)

            if next_birthday < today:
                next_birthday = self._birthday_for_year(birthday, today.year + 1)

            days_until_birthday = (next_birthday - today).days

            if 0 <= days_until_birthday <= 7:
                congratulation_date = next_birthday
                if congratulation_date.weekday() >= 5:
                    congratulation_date += timedelta(days=7 - congratulation_date.weekday())

                upcoming_birthdays.append(
                    {
                        "name": record.name.value,
                        "congratulation_date": congratulation_date.strftime("%d.%m.%Y"),
                    }
                )

        return upcoming_birthdays
    
    def to_dict(self):
        return {"records": [record.to_dict() for record in self.data.values()]}

    @classmethod
    def from_dict(cls, data):
        address_book = cls()
        for record_data in data.get("records", []):
            record = Record.from_dict(record_data)
            address_book.add_record(record)
        return address_book
