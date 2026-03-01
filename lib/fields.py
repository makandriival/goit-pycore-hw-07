from datetime import datetime

class Field:
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)

class Name(Field):
    def __init__(self, value):
        if not value:
            raise ValueError("Name cannot be empty")
        super().__init__(value)

class Phone(Field):
    def __init__(self, value):
        if not str(value).isdigit() or len(str(value)) < 10:
            raise ValueError("Phone number must be at least 10 digits and contain only numbers")
        super().__init__(value)

class Birthday(Field):
    def __init__(self, value):
        try:
            validated_value = self.validate_date(value)
            transformed_value = datetime.strptime(validated_value, "%d.%m.%Y")
            super().__init__(transformed_value)
        except ValueError:
            raise ValueError("Invalid date format. Use DD.MM.YYYY")
    
    def validate_date(self, date_str):
        try:
            day, month, year = map(int, date_str.split('.'))
            if not (1 <= day <= 31 and 1 <= month <= 12 and 1900 <= year <= 2100):
                raise ValueError
            return f"{day:02d}.{month:02d}.{year}"
        except ValueError:
            raise ValueError("Invalid date format. Use DD.MM.YYYY")
