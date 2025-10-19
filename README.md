# Assistant Bot - Contact Manager

![Coverage](./coverage.svg)

A console-based bot assistant for managing contacts with names, phone numbers, and birthdays.

## Python Version

Python 3.10 or higher required

## CLI Functionality

The bot supports the following commands:

- `add [name] [phone]` - Add a new contact with a phone number or add a phone to an existing contact
- `change [name] [old_phone] [new_phone]` - Change an existing phone number for a contact
- `phone [name]` - Show all phone numbers for a contact
- `all` - Show all contacts in the address book
- `add-birthday [name] [DD.MM.YYYY]` - Add a birthday date to a contact
- `show-birthday [name]` - Show the birthday date for a contact
- `birthdays` - Show all upcoming birthdays for the next week
- `hello` - Get a greeting from the bot
- `close` or `exit` - Exit the program

### Data Persistence

The assistant bot automatically saves all contacts to disk when you exit the program and loads them when you start it again. This ensures that your address book is preserved between sessions.

- Data is saved to `addressbook.pkl` file using Python's pickle serialization
- The address book is automatically loaded on startup
- Data is automatically saved when you exit using `close` or `exit` commands

### Usage Example

```bash
python cli/assistant_bot.py
```

Then interact with the bot:

```
Welcome to the assistant bot!
Enter a command: add John 1234567890
Contact added.
Enter a command: add-birthday John 15.05.1990
Birthday added.
Enter a command: phone John
1234567890
Enter a command: show-birthday John
15.05.1990
Enter a command: birthdays
John: 15.05.2024
Enter a command: all
Contact name: John, phones: 1234567890, birthday: 15.05.1990
Enter a command: exit
Good bye!
```

## Data Models

### Field

Base class for all contact record fields.

**Attributes:**
- `value: str` - The field value

**Methods:**
- `__str__() -> str` - Return string representation of the field
- `__repr__() -> str` - Return developer-friendly representation
- `__eq__(other) -> bool` - Check equality based on value

### Name

Class for storing contact names (inherits from Field).

**Attributes:**
- `value: str` - The contact's name

**Validation:**
- Name cannot be empty or contain only whitespace

### Phone

Class for storing phone numbers with validation (inherits from Field).

**Attributes:**
- `value: str` - The validated phone number

**Validation:**
- Phone number must be exactly 10 digits
- Phone number must contain only digits

### Birthday

Class for storing birthday dates with validation (inherits from Field).

**Attributes:**
- `value: str` - The birthday date in DD.MM.YYYY format
- `date: datetime` - The birthday as a datetime object (property)

**Validation:**
- Birthday must be in DD.MM.YYYY format
- Date must be valid (e.g., not 32.01.2024)

**Methods:**
- `date -> datetime` - Get birthday as datetime object (property)

### Record

Class for storing complete contact information.

**Attributes:**
- `name: Name` - Contact's name (Name object)
- `phones: list[Phone]` - List of phone numbers (Phone objects)
- `birthday: Optional[Birthday]` - Contact's birthday (Birthday object, optional)

**Methods:**
- `add_phone(phone: str) -> None` - Add a phone number to the contact
- `remove_phone(phone: str) -> None` - Remove a phone number from the contact
- `edit_phone(old_phone: str, new_phone: str) -> None` - Edit an existing phone number
- `find_phone(phone: str) -> Optional[Phone]` - Find a phone number in the contact
- `add_birthday(birthday: str) -> None` - Add a birthday to the contact

### AddressBook

Class for storing and managing contact records (inherits from UserDict).

**Attributes:**
- `data: dict` - Dictionary storing contact records with name as key (inherited from UserDict)

**Methods:**
- `add_record(record: Record) -> None` - Add a contact record to the address book
- `find(name: str) -> Optional[Record]` - Find a contact record by name
- `delete(name: str) -> None` - Delete a contact record by name
- `get_upcoming_birthdays(days: int = 7) -> list[dict]` - Get list of contacts with upcoming birthdays in the next N days

## Utilities

### assistant_bot

This utility provides functions for managing contacts using the AddressBook class.

**Functions:**

- `parse_input(user_input: str) -> tuple[str, list]` - Parse user input into command and arguments
- `add_contact(args: list, book: AddressBook) -> str` - Add a new contact or update existing contact with phone number
- `change_contact(args: list, book: AddressBook) -> str` - Change an existing contact's phone number
- `show_phone(args: list, book: AddressBook) -> str` - Display phone numbers for a specific contact
- `show_all(book: AddressBook) -> str` - Display all stored contacts with their information
- `add_birthday(args: list, book: AddressBook) -> str` - Add birthday to a contact
- `show_birthday(args: list, book: AddressBook) -> str` - Show birthday for a specific contact
- `birthdays(args: list, book: AddressBook) -> str` - Show upcoming birthdays for the next week
- `save_data(book: AddressBook, filename: str = "addressbook.pkl") -> None` - Save address book to file using pickle serialization
- `load_data(filename: str = "addressbook.pkl") -> AddressBook` - Load address book from file, returns new AddressBook if file not found
- `input_error(func)` - Decorator for handling input errors in bot command functions

## Data Validation

The assistant bot performs the following validations:

1. **Phone numbers**: Must be exactly 10 digits, containing only numeric characters
2. **Birthday dates**: Must be in DD.MM.YYYY format and represent a valid date
3. **Contact names**: Cannot be empty or contain only whitespace

All validation errors are caught and displayed as user-friendly messages.

## Running Tests

To run all tests:

```bash
pytest
```

To run tests for specific modules:

```bash
pytest tests/test_field.py
pytest tests/test_name.py
pytest tests/test_phone.py
pytest tests/test_birthday.py
pytest tests/test_record.py
pytest tests/test_address_book.py
pytest tests/test_assistant_bot.py
```

To run tests with verbose output:

```bash
pytest -v
```

To run tests with coverage report:

```bash
pytest --cov=src --cov=utils
```

## Project Structure

```
.
├── README.md
├── requirements.txt
├── cli/
│   └── assistant_bot.py          # CLI application entry point
├── src/
│   └── models/
│       ├── field.py               # Base Field class
│       ├── name.py                # Name field class
│       ├── phone.py               # Phone field class with validation
│       ├── birthday.py            # Birthday field class with validation
│       ├── record.py              # Record class for contacts
│       └── address_book.py        # AddressBook class for managing contacts
├── utils/
│   └── assistant_bot.py           # Utility functions for bot commands
└── tests/
    ├── test_field.py
    ├── test_name.py
    ├── test_phone.py
    ├── test_birthday.py
    ├── test_record.py
    ├── test_address_book.py
    └── test_assistant_bot.py
```

## Dependencies

See `requirements.txt` for the full list of dependencies. Main dependencies include:

- pytest (for testing)
- pytest-cov (for test coverage)