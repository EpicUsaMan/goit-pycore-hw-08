"""
Console bot assistant for managing contacts.

This module implements a CLI bot that can store names, phone numbers, and birthdays,
search for contacts, update phone numbers, and display upcoming birthdays.
"""

import sys
from pathlib import Path

# Add parent directory to sys.path to allow imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.models.address_book import AddressBook
from utils.assistant_bot import (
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


def main():
    """
    Main function that manages the bot's request-response loop.
    
    This function handles all user interaction, including input and output,
    and coordinates the execution of command handler functions.
    Error handling is done by the @input_error decorator in command functions.
    
    The address book is loaded from disk at startup and saved to disk on exit,
    ensuring data persistence between sessions.
    
    Supported commands:
        - add [name] [phone]: Add or update contact
        - change [name] [old_phone] [new_phone]: Change phone number
        - phone [name]: Show phone numbers
        - all: Show all contacts
        - add-birthday [name] [DD.MM.YYYY]: Add birthday
        - show-birthday [name]: Show birthday
        - birthdays: Show upcoming birthdays
        - hello: Get greeting
        - close/exit: Exit program
    """
    book = load_data()
    print("Welcome to the assistant bot!")
    
    while True:
        user_input = input("Enter a command: ")
        command, args = parse_input(user_input)
        
        if command in ["close", "exit"]:
            save_data(book)
            print("Good bye!")
            break
        
        elif command == "hello":
            print("How can I help you?")
        
        elif command == "add":
            print(add_contact(args, book))
        
        elif command == "change":
            print(change_contact(args, book))
        
        elif command == "phone":
            print(show_phone(args, book))
        
        elif command == "all":
            print(show_all(book))
        
        elif command == "add-birthday":
            print(add_birthday(args, book))
        
        elif command == "show-birthday":
            print(show_birthday(args, book))
        
        elif command == "birthdays":
            print(birthdays(args, book))
        
        else:
            print("Invalid command.")


if __name__ == "__main__":
    main()
