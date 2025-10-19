"""
Contact management utility functions.

This module provides functions for managing contacts using AddressBook,
including parsing input, adding, updating, and retrieving contacts.
Uses decorators for error handling.
"""

import pickle
import sys
from pathlib import Path

# Add parent directory to sys.path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.models.address_book import AddressBook


def input_error(func):
    """
    Decorator for handling input errors in bot command functions.
    
    This decorator catches common exceptions and returns user-friendly 
    error messages instead of raising exceptions.
    
    Args:
        func: The function to decorate
        
    Returns:
        function: Wrapped function with error handling
        
    Example:
        @input_error
        def add_contact(args, book):
            name, phone = args
            # implementation
            return "Contact added."
    """
    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except ValueError as e:
            return str(e) if str(e) else "Invalid value provided."
        except KeyError as e:
            return str(e) if str(e) else "Contact not found."
        except IndexError:
            return "Not enough arguments provided."
    
    return inner


def parse_input(user_input):
    """
    Parse user input into command and arguments.
    
    Args:
        user_input (str): The raw input string from the user
        
    Returns:
        tuple: A tuple containing the command (str) and arguments (list)
        
    Example:
        >>> parse_input("add John 1234567890")
        ('add', ['John', '1234567890'])
    """
    parts = user_input.split()
    if not parts:
        return "", []
    
    cmd = parts[0].strip().lower()
    args = parts[1:] if len(parts) > 1 else []
    
    return cmd, args


@input_error
def add_contact(args, book: AddressBook):
    """
    Add a new contact or update existing contact with phone number.
    
    Args:
        args (list): List containing [name, phone]
        book (AddressBook): Address book instance
        
    Returns:
        str: Success message or error message from decorator
        
    Raises:
        ValueError: If phone format is invalid (handled by decorator)
        IndexError: If args list is too short (handled by decorator)
        
    Example:
        >>> book = AddressBook()
        >>> add_contact(['John', '1234567890'], book)
        'Contact added.'
    """
    name, phone, *_ = args
    record = book.find(name)
    message = "Contact updated."
    if record is None:
        from src.models.record import Record
        record = Record(name)
        book.add_record(record)
        message = "Contact added."
    if phone:
        record.add_phone(phone)
    return message


@input_error
def change_contact(args, book: AddressBook):
    """
    Change an existing contact's phone number.
    
    Args:
        args (list): List containing [name, old_phone, new_phone]
        book (AddressBook): Address book instance
        
    Returns:
        str: Success message or error message from decorator
        
    Raises:
        ValueError: If phone format is invalid (handled by decorator)
        KeyError: If contact or phone is not found (handled by decorator)
        IndexError: If args list is too short (handled by decorator)
        
    Example:
        >>> book = AddressBook()
        >>> change_contact(['John', '1234567890', '0987654321'], book)
        'Contact updated.'
    """
    name, old_phone, new_phone = args[0], args[1], args[2]
    record = book.find(name)
    if record is None:
        raise KeyError(f"Contact '{name}' not found.")
    
    record.edit_phone(old_phone, new_phone)
    return "Contact updated."


@input_error
def show_phone(args, book: AddressBook):
    """
    Display phone numbers for a specific contact.
    
    Args:
        args (list): List containing [name]
        book (AddressBook): Address book instance
        
    Returns:
        str: Phone numbers or error message from decorator
        
    Raises:
        KeyError: If contact is not found (handled by decorator)
        IndexError: If args list is empty (handled by decorator)
        
    Example:
        >>> book = AddressBook()
        >>> show_phone(['John'], book)
        '1234567890; 0987654321'
    """
    name = args[0]
    record = book.find(name)
    if record is None:
        raise KeyError(f"Contact '{name}' not found.")
    
    if not record.phones:
        return f"No phones for contact '{name}'."
    
    return '; '.join(p.value for p in record.phones)


def show_all(book: AddressBook):
    """
    Display all stored contacts with their information.
    
    Args:
        book (AddressBook): Address book instance
        
    Returns:
        str: Formatted string with all contacts or message if no contacts exist
        
    Example:
        >>> book = AddressBook()
        >>> print(show_all(book))
        Contact name: John, phones: 1234567890
        Contact name: Jane, phones: 0987654321
    """
    return str(book)


@input_error
def add_birthday(args, book: AddressBook):
    """
    Add birthday to a contact.
    
    Args:
        args (list): List containing [name, birthday]
        book (AddressBook): Address book instance
        
    Returns:
        str: Success message or error message from decorator
        
    Raises:
        ValueError: If birthday format is invalid (handled by decorator)
        KeyError: If contact is not found (handled by decorator)
        IndexError: If args list is too short (handled by decorator)
        
    Example:
        >>> book = AddressBook()
        >>> add_birthday(['John', '01.01.1990'], book)
        'Birthday added.'
    """
    name, birthday = args[0], args[1]
    record = book.find(name)
    if record is None:
        raise KeyError(f"Contact '{name}' not found.")
    
    record.add_birthday(birthday)
    return "Birthday added."


@input_error
def show_birthday(args, book: AddressBook):
    """
    Show birthday for a specific contact.
    
    Args:
        args (list): List containing [name]
        book (AddressBook): Address book instance
        
    Returns:
        str: Birthday date or error message from decorator
        
    Raises:
        KeyError: If contact is not found (handled by decorator)
        IndexError: If args list is empty (handled by decorator)
        
    Example:
        >>> book = AddressBook()
        >>> show_birthday(['John'], book)
        '01.01.1990'
    """
    name = args[0]
    record = book.find(name)
    if record is None:
        raise KeyError(f"Contact '{name}' not found.")
    
    if record.birthday is None:
        return f"No birthday set for contact '{name}'."
    
    return str(record.birthday)


@input_error
def birthdays(args, book: AddressBook):
    """
    Show upcoming birthdays for the next week.
    
    Args:
        args (list): Not used, kept for consistency
        book (AddressBook): Address book instance
        
    Returns:
        str: Formatted list of upcoming birthdays or message if none
        
    Example:
        >>> book = AddressBook()
        >>> birthdays([], book)
        'John: 01.01.2024'
    """
    upcoming = book.get_upcoming_birthdays()
    
    if not upcoming:
        return "No upcoming birthdays in the next week."
    
    result = []
    for entry in upcoming:
        result.append(f"{entry['name']}: {entry['congratulation_date']}")
    
    return "\n".join(result)


def save_data(book: AddressBook, filename: str = "addressbook.pkl") -> None:
    """
    Save address book to file using pickle serialization.
    
    Args:
        book: AddressBook instance to save
        filename: Path to the file where data will be saved (default: "addressbook.pkl")
        
    Example:
        >>> book = AddressBook()
        >>> save_data(book)
    """
    with open(filename, "wb") as f:
        pickle.dump(book, f)


def load_data(filename: str = "addressbook.pkl") -> AddressBook:
    """
    Load address book from file using pickle deserialization.
    
    Args:
        filename: Path to the file to load data from (default: "addressbook.pkl")
        
    Returns:
        AddressBook instance loaded from file, or new empty AddressBook if file not found
        
    Example:
        >>> book = load_data()
    """
    try:
        with open(filename, "rb") as f:
            return pickle.load(f)
    except FileNotFoundError:
        return AddressBook()


