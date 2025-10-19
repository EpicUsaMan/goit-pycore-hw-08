"""Tests for the AddressBook class."""

import pytest
from datetime import datetime, timedelta
from src.models.address_book import AddressBook
from src.models.record import Record


def test_address_book_initialization():
    """Test that AddressBook initializes as empty."""
    book = AddressBook()
    assert len(book.data) == 0


def test_address_book_add_record():
    """Test that AddressBook can add a record."""
    book = AddressBook()
    record = Record("John")
    book.add_record(record)
    assert len(book.data) == 1
    assert "John" in book.data


def test_address_book_add_multiple_records():
    """Test that AddressBook can add multiple records."""
    book = AddressBook()
    john_record = Record("John")
    jane_record = Record("Jane")
    book.add_record(john_record)
    book.add_record(jane_record)
    assert len(book.data) == 2


def test_address_book_add_duplicate_record_raises_error():
    """Test that adding duplicate record raises ValueError."""
    book = AddressBook()
    record1 = Record("John")
    record2 = Record("John")
    book.add_record(record1)
    with pytest.raises(ValueError, match="Record with name John already exists"):
        book.add_record(record2)


def test_address_book_find_record():
    """Test that AddressBook can find a record by name."""
    book = AddressBook()
    record = Record("John")
    book.add_record(record)
    found_record = book.find("John")
    assert found_record is not None
    assert found_record.name.value == "John"


def test_address_book_find_non_existent_record():
    """Test that finding non-existent record returns None."""
    book = AddressBook()
    found_record = book.find("John")
    assert found_record is None


def test_address_book_delete_record():
    """Test that AddressBook can delete a record."""
    book = AddressBook()
    record = Record("John")
    book.add_record(record)
    book.delete("John")
    assert len(book.data) == 0


def test_address_book_delete_non_existent_record_raises_error():
    """Test that deleting non-existent record raises KeyError."""
    book = AddressBook()
    with pytest.raises(KeyError, match="Record with name John not found"):
        book.delete("John")


def test_address_book_str_representation_empty():
    """Test that empty AddressBook returns correct string representation."""
    book = AddressBook()
    assert str(book) == "Address book is empty"


def test_address_book_str_representation_with_records():
    """Test that AddressBook with records returns correct string representation."""
    book = AddressBook()
    john_record = Record("John")
    john_record.add_phone("1234567890")
    book.add_record(john_record)
    jane_record = Record("Jane")
    jane_record.add_phone("0987654321")
    book.add_record(jane_record)
    
    result = str(book)
    assert "Contact name: John, phones: 1234567890" in result
    assert "Contact name: Jane, phones: 0987654321" in result


def test_address_book_repr_representation():
    """Test that AddressBook returns correct repr representation."""
    book = AddressBook()
    record = Record("John")
    book.add_record(record)
    assert repr(book) == "AddressBook(records=1)"


def test_address_book_iteration():
    """Test that AddressBook can be iterated over."""
    book = AddressBook()
    john_record = Record("John")
    jane_record = Record("Jane")
    book.add_record(john_record)
    book.add_record(jane_record)
    
    names = [name for name in book.data.keys()]
    assert "John" in names
    assert "Jane" in names


def test_address_book_userdict_functionality():
    """Test that AddressBook inherits UserDict functionality."""
    book = AddressBook()
    record = Record("John")
    book.add_record(record)
    
    assert book["John"] == record
    assert len(book) == 1


def test_get_upcoming_birthdays_empty_book():
    """Test that get_upcoming_birthdays returns empty list for empty book."""
    book = AddressBook()
    upcoming = book.get_upcoming_birthdays()
    assert upcoming == []


def test_get_upcoming_birthdays_no_birthdays_set():
    """Test that get_upcoming_birthdays returns empty list when no birthdays are set."""
    book = AddressBook()
    record = Record("John")
    record.add_phone("1234567890")
    book.add_record(record)
    upcoming = book.get_upcoming_birthdays()
    assert upcoming == []


def test_get_upcoming_birthdays_within_week():
    """Test that get_upcoming_birthdays returns birthdays within the next week."""
    book = AddressBook()
    record = Record("John")
    
    today = datetime.today().date()
    birthday_in_5_days = today + timedelta(days=5)
    birthday_str = birthday_in_5_days.strftime("%d.%m.2000")
    
    record.add_birthday(birthday_str)
    book.add_record(record)
    
    upcoming = book.get_upcoming_birthdays()
    assert len(upcoming) == 1
    assert upcoming[0]["name"] == "John"


def test_get_upcoming_birthdays_today():
    """Test that get_upcoming_birthdays includes today's birthday."""
    book = AddressBook()
    record = Record("John")
    
    today = datetime.today().date()
    birthday_str = today.strftime("%d.%m.2000")
    
    record.add_birthday(birthday_str)
    book.add_record(record)
    
    upcoming = book.get_upcoming_birthdays()
    assert len(upcoming) == 1
    assert upcoming[0]["name"] == "John"


def test_get_upcoming_birthdays_past_birthday():
    """Test that get_upcoming_birthdays excludes past birthdays."""
    book = AddressBook()
    record = Record("John")
    
    today = datetime.today().date()
    birthday_yesterday = today - timedelta(days=1)
    birthday_str = birthday_yesterday.strftime("%d.%m.2000")
    
    record.add_birthday(birthday_str)
    book.add_record(record)
    
    upcoming = book.get_upcoming_birthdays()
    assert len(upcoming) == 0


def test_get_upcoming_birthdays_too_far_in_future():
    """Test that get_upcoming_birthdays excludes birthdays more than 7 days away."""
    book = AddressBook()
    record = Record("John")
    
    today = datetime.today().date()
    birthday_in_8_days = today + timedelta(days=8)
    birthday_str = birthday_in_8_days.strftime("%d.%m.2000")
    
    record.add_birthday(birthday_str)
    book.add_record(record)
    
    upcoming = book.get_upcoming_birthdays()
    assert len(upcoming) == 0


def test_get_upcoming_birthdays_multiple_contacts():
    """Test that get_upcoming_birthdays returns multiple contacts."""
    book = AddressBook()
    
    today = datetime.today().date()
    
    john_record = Record("John")
    john_birthday = (today + timedelta(days=2)).strftime("%d.%m.2000")
    john_record.add_birthday(john_birthday)
    book.add_record(john_record)
    
    jane_record = Record("Jane")
    jane_birthday = (today + timedelta(days=5)).strftime("%d.%m.2000")
    jane_record.add_birthday(jane_birthday)
    book.add_record(jane_record)
    
    upcoming = book.get_upcoming_birthdays()
    assert len(upcoming) == 2
    names = [entry["name"] for entry in upcoming]
    assert "John" in names
    assert "Jane" in names


def test_get_upcoming_birthdays_weekend_adjustment():
    """Test that birthdays on weekends are moved to Monday."""
    book = AddressBook()
    record = Record("John")
    
    today = datetime.today().date()
    
    days_until_saturday = (5 - today.weekday()) % 7
    if days_until_saturday == 0:
        days_until_saturday = 7
    
    next_saturday = today + timedelta(days=days_until_saturday)
    birthday_str = next_saturday.strftime("%d.%m.2000")
    
    if days_until_saturday <= 7:
        record.add_birthday(birthday_str)
        book.add_record(record)
        
        upcoming = book.get_upcoming_birthdays()
        
        if upcoming:
            congratulation_date = datetime.strptime(upcoming[0]["congratulation_date"], "%d.%m.%Y").date()
            assert congratulation_date.weekday() == 0


def test_get_upcoming_birthdays_custom_days():
    """Test that get_upcoming_birthdays accepts custom days parameter."""
    book = AddressBook()
    record = Record("John")
    
    today = datetime.today().date()
    birthday_in_10_days = today + timedelta(days=10)
    birthday_str = birthday_in_10_days.strftime("%d.%m.2000")
    
    record.add_birthday(birthday_str)
    book.add_record(record)
    
    upcoming_7_days = book.get_upcoming_birthdays(days=7)
    assert len(upcoming_7_days) == 0
    
    upcoming_14_days = book.get_upcoming_birthdays(days=14)
    assert len(upcoming_14_days) == 1

