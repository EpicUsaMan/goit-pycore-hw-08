"""
Tests for the assistant bot utility module.
"""

import pytest
import os
from src.models.address_book import AddressBook
from src.models.record import Record
from utils.assistant_bot import (
    input_error,
    parse_input,
    add_contact,
    change_contact,
    show_phone,
    show_all,
    add_birthday,
    show_birthday,
    birthdays,
    save_data,
    load_data
)


class TestInputErrorDecorator:
    """Tests for input_error decorator."""
    
    def test_decorator_handles_value_error(self):
        """Test that decorator catches ValueError and returns error message."""
        @input_error
        def test_func():
            raise ValueError("Some error")
        
        result = test_func()
        assert result == "Some error"
    
    def test_decorator_handles_key_error(self):
        """Test that decorator catches KeyError and returns error message."""
        @input_error
        def test_func():
            raise KeyError("Some error")
        
        result = test_func()
        assert "Some error" in result
    
    def test_decorator_handles_index_error(self):
        """Test that decorator catches IndexError and returns appropriate message."""
        @input_error
        def test_func():
            raise IndexError("Some error")
        
        result = test_func()
        assert result == "Not enough arguments provided."
    
    def test_decorator_does_not_interfere_with_normal_operation(self):
        """Test that decorator allows normal function execution."""
        @input_error
        def test_func(value):
            return f"Success: {value}"
        
        result = test_func("test")
        assert result == "Success: test"


class TestParseInput:
    """Tests for parse_input function."""
    
    def test_parse_simple_command(self):
        """Test parsing a simple command without arguments."""
        cmd, args = parse_input("hello")
        assert cmd == "hello"
        assert args == []
    
    def test_parse_command_with_args(self):
        """Test parsing a command with arguments."""
        cmd, args = parse_input("add John 1234567890")
        assert cmd == "add"
        assert args == ["John", "1234567890"]
    
    def test_parse_command_case_insensitive(self):
        """Test that commands are case-insensitive."""
        cmd, args = parse_input("HELLO")
        assert cmd == "hello"
        
        cmd, args = parse_input("Add John 1234567890")
        assert cmd == "add"
    
    def test_parse_command_with_extra_spaces(self):
        """Test parsing a command with extra spaces."""
        cmd, args = parse_input("  hello  ")
        assert cmd == "hello"
    
    def test_parse_empty_input(self):
        """Test parsing empty input."""
        cmd, args = parse_input("")
        assert cmd == ""
        assert args == []


class TestAddContact:
    """Tests for add_contact function."""
    
    def test_add_new_contact(self):
        """Test adding a new contact."""
        book = AddressBook()
        result = add_contact(["John", "1234567890"], book)
        assert result == "Contact added."
        assert book.find("John") is not None
        assert book.find("John").phones[0].value == "1234567890"
    
    def test_add_multiple_contacts(self):
        """Test adding multiple contacts."""
        book = AddressBook()
        add_contact(["John", "1234567890"], book)
        add_contact(["Jane", "0987654321"], book)
        assert len(book.data) == 2
        assert book.find("John").phones[0].value == "1234567890"
        assert book.find("Jane").phones[0].value == "0987654321"
    
    def test_add_phone_to_existing_contact(self):
        """Test that adding phone to existing contact updates it."""
        book = AddressBook()
        add_contact(["John", "1234567890"], book)
        result = add_contact(["John", "5555555555"], book)
        assert result == "Contact updated."
        assert len(book.find("John").phones) == 2
    
    def test_add_contact_missing_arguments(self):
        """Test that decorator returns error message when arguments are missing."""
        book = AddressBook()
        result = add_contact([], book)
        assert "not enough values to unpack" in result or "Not enough arguments provided." in result
    
    def test_add_contact_invalid_phone(self):
        """Test that adding contact with invalid phone returns error."""
        book = AddressBook()
        result = add_contact(["John", "123"], book)
        assert "Phone number must be exactly 10 digits" in result


class TestChangeContact:
    """Tests for change_contact function."""
    
    def test_change_existing_contact(self):
        """Test changing an existing contact's phone number."""
        book = AddressBook()
        add_contact(["John", "1234567890"], book)
        result = change_contact(["John", "1234567890", "0987654321"], book)
        assert result == "Contact updated."
        assert book.find("John").phones[0].value == "0987654321"
    
    def test_change_non_existing_contact(self):
        """Test that decorator returns error message when contact doesn't exist."""
        book = AddressBook()
        result = change_contact(["John", "1234567890", "0987654321"], book)
        assert "Contact 'John' not found." in result
    
    def test_change_contact_missing_arguments(self):
        """Test that decorator returns error message when arguments are missing."""
        book = AddressBook()
        result = change_contact([], book)
        assert "Not enough arguments provided." in result
    
    def test_change_contact_invalid_phone(self):
        """Test that changing to invalid phone returns error."""
        book = AddressBook()
        add_contact(["John", "1234567890"], book)
        result = change_contact(["John", "1234567890", "123"], book)
        assert "Phone number must be exactly 10 digits" in result


class TestShowPhone:
    """Tests for show_phone function."""
    
    def test_show_existing_phone(self):
        """Test showing phone number for an existing contact."""
        book = AddressBook()
        add_contact(["John", "1234567890"], book)
        result = show_phone(["John"], book)
        assert result == "1234567890"
    
    def test_show_non_existing_phone(self):
        """Test that decorator returns error message when contact doesn't exist."""
        book = AddressBook()
        result = show_phone(["John"], book)
        assert "Contact 'John' not found." in result
    
    def test_show_phone_missing_arguments(self):
        """Test that decorator returns error message when name is not provided."""
        book = AddressBook()
        result = show_phone([], book)
        assert "Not enough arguments provided." in result
    
    def test_show_phone_case_sensitive(self):
        """Test that contact names are case-sensitive."""
        book = AddressBook()
        add_contact(["John", "1234567890"], book)
        result = show_phone(["john"], book)
        assert "Contact 'john' not found." in result
    
    def test_show_multiple_phones(self):
        """Test showing multiple phone numbers for a contact."""
        book = AddressBook()
        add_contact(["John", "1234567890"], book)
        add_contact(["John", "0987654321"], book)
        result = show_phone(["John"], book)
        assert "1234567890" in result
        assert "0987654321" in result


class TestShowAll:
    """Tests for show_all function."""
    
    def test_show_all_empty(self):
        """Test showing all contacts when there are none."""
        book = AddressBook()
        result = show_all(book)
        assert result == "Address book is empty"
    
    def test_show_all_single_contact(self):
        """Test showing all contacts with one contact."""
        book = AddressBook()
        add_contact(["John", "1234567890"], book)
        result = show_all(book)
        assert "John" in result
        assert "1234567890" in result
    
    def test_show_all_multiple_contacts(self):
        """Test showing all contacts with multiple contacts."""
        book = AddressBook()
        add_contact(["John", "1234567890"], book)
        add_contact(["Jane", "0987654321"], book)
        result = show_all(book)
        assert "John" in result
        assert "1234567890" in result
        assert "Jane" in result
        assert "0987654321" in result


class TestAddBirthday:
    """Tests for add_birthday function."""
    
    def test_add_birthday_to_existing_contact(self):
        """Test adding birthday to existing contact."""
        book = AddressBook()
        add_contact(["John", "1234567890"], book)
        result = add_birthday(["John", "15.05.1990"], book)
        assert result == "Birthday added."
        assert book.find("John").birthday.value == "15.05.1990"
    
    def test_add_birthday_to_non_existing_contact(self):
        """Test adding birthday to non-existing contact."""
        book = AddressBook()
        result = add_birthday(["John", "15.05.1990"], book)
        assert "Contact 'John' not found." in result
    
    def test_add_invalid_birthday_format(self):
        """Test adding birthday with invalid format."""
        book = AddressBook()
        add_contact(["John", "1234567890"], book)
        result = add_birthday(["John", "1990-05-15"], book)
        assert "Invalid date format. Use DD.MM.YYYY" in result


class TestShowBirthday:
    """Tests for show_birthday function."""
    
    def test_show_existing_birthday(self):
        """Test showing birthday for contact with birthday set."""
        book = AddressBook()
        add_contact(["John", "1234567890"], book)
        add_birthday(["John", "15.05.1990"], book)
        result = show_birthday(["John"], book)
        assert result == "15.05.1990"
    
    def test_show_birthday_not_set(self):
        """Test showing birthday for contact without birthday."""
        book = AddressBook()
        add_contact(["John", "1234567890"], book)
        result = show_birthday(["John"], book)
        assert "No birthday set for contact 'John'." in result
    
    def test_show_birthday_non_existing_contact(self):
        """Test showing birthday for non-existing contact."""
        book = AddressBook()
        result = show_birthday(["John"], book)
        assert "Contact 'John' not found." in result


class TestBirthdays:
    """Tests for birthdays function."""
    
    def test_birthdays_empty_book(self):
        """Test getting birthdays from empty book."""
        book = AddressBook()
        result = birthdays([], book)
        assert "No upcoming birthdays" in result
    
    def test_birthdays_no_birthdays_set(self):
        """Test getting birthdays when no birthdays are set."""
        book = AddressBook()
        add_contact(["John", "1234567890"], book)
        result = birthdays([], book)
        assert "No upcoming birthdays" in result


class TestSaveLoadData:
    """Tests for save_data and load_data functions."""
    
    def test_save_and_load_empty_book(self):
        """Test saving and loading an empty address book."""
        test_file = "test_addressbook.pkl"
        book = AddressBook()
        
        save_data(book, test_file)
        loaded_book = load_data(test_file)
        
        assert len(loaded_book.data) == 0
        
        if os.path.exists(test_file):
            os.remove(test_file)
    
    def test_save_and_load_book_with_contacts(self):
        """Test saving and loading address book with contacts."""
        test_file = "test_addressbook.pkl"
        book = AddressBook()
        add_contact(["John", "1234567890"], book)
        add_contact(["Jane", "0987654321"], book)
        
        save_data(book, test_file)
        loaded_book = load_data(test_file)
        
        assert len(loaded_book.data) == 2
        assert loaded_book.find("John").phones[0].value == "1234567890"
        assert loaded_book.find("Jane").phones[0].value == "0987654321"
        
        if os.path.exists(test_file):
            os.remove(test_file)
    
    def test_save_and_load_book_with_birthdays(self):
        """Test saving and loading address book with contacts that have birthdays."""
        test_file = "test_addressbook.pkl"
        book = AddressBook()
        add_contact(["John", "1234567890"], book)
        add_birthday(["John", "15.05.1990"], book)
        
        save_data(book, test_file)
        loaded_book = load_data(test_file)
        
        assert loaded_book.find("John").birthday.value == "15.05.1990"
        
        if os.path.exists(test_file):
            os.remove(test_file)
    
    def test_load_non_existing_file(self):
        """Test loading from non-existing file returns empty AddressBook."""
        test_file = "non_existing_file.pkl"
        loaded_book = load_data(test_file)
        
        assert isinstance(loaded_book, AddressBook)
        assert len(loaded_book.data) == 0
    
    def test_save_overwrites_existing_file(self):
        """Test that saving to existing file overwrites it."""
        test_file = "test_addressbook.pkl"
        
        book1 = AddressBook()
        add_contact(["John", "1234567890"], book1)
        save_data(book1, test_file)
        
        book2 = AddressBook()
        add_contact(["Jane", "0987654321"], book2)
        save_data(book2, test_file)
        
        loaded_book = load_data(test_file)
        
        assert len(loaded_book.data) == 1
        assert loaded_book.find("Jane") is not None
        assert loaded_book.find("John") is None
        
        if os.path.exists(test_file):
            os.remove(test_file)
    
    def test_save_and_load_preserves_multiple_phones(self):
        """Test that saving and loading preserves contacts with multiple phones."""
        test_file = "test_addressbook.pkl"
        book = AddressBook()
        add_contact(["John", "1234567890"], book)
        add_contact(["John", "0987654321"], book)
        
        save_data(book, test_file)
        loaded_book = load_data(test_file)
        
        john = loaded_book.find("John")
        assert len(john.phones) == 2
        phone_values = [phone.value for phone in john.phones]
        assert "1234567890" in phone_values
        assert "0987654321" in phone_values
        
        if os.path.exists(test_file):
            os.remove(test_file)
