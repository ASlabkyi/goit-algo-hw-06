from collections import UserDict

class AddressBookError(Exception):
    pass

class InvalidName(AddressBookError):
    pass

class InvalidPhoneNumber(AddressBookError):
    pass

class PhoneNotFound(AddressBookError):
    pass

class ContactAlreadyExists(AddressBookError):
    pass

class ContactNotFound(AddressBookError):
    pass

class Field:
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)

class Name(Field):
    def __init__(self, name):
        if name.strip():
            super().__init__(name)
        else:
            raise InvalidName('Name must not be empty')

class Phone(Field):
    def __init__(self, value):
        value_str = str(value)
        if len(value_str) == 10 and value_str.isdigit():
            super().__init__(value)
        else:
            raise InvalidPhoneNumber('Phone number must be 10 digits')


class Record:
    def __init__(self, name):
        self.name = Name(name)
        self.phones = []

    def add_phone(self, phone):
        self.phones.append(Phone(phone))

    def find_phone(self, number):
        return next((p for p in self.phones if p.value == number), None)

    def remove_phone(self, number):
        phone = self.find_phone(number)
        if not phone:
            raise PhoneNotFound('Phone not found')
        self.phones.remove(phone)

    def edit_phone(self, old_number, new_number):
        old_phone = self.find_phone(old_number)
        new_phone = Phone(new_number)
        if not old_phone:
            raise PhoneNotFound('Phone not found')
        i = self.phones.index(old_phone)
        self.phones[i] = new_phone

    def __str__(self):
        return f"Contact name: {self.name.value}, phones: {'; '.join(p.value for p in self.phones)}"

class AddressBook(UserDict):
    def add_record(self, record):
        key = record.name.value
        if key in self.data:
            raise ContactAlreadyExists(f'Contact {key} already exists')
        self.data[key] = record

    def find(self, name):
            return self.data.get(name, None)

    def delete(self, name):
        if name in self.data:
            del self.data[name]
        else:
            raise ContactNotFound(f'Contact {name} not found')

    def __str__(self):
        return '\n'.join((str(record) for record in self.data.values()))