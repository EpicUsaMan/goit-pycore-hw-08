"""Address book class for managing contact records."""

from collections import UserDict
from datetime import datetime, timedelta
from typing import Optional
from src.models.record import Record


class AddressBook(UserDict):
    """
    Class for storing and managing contact records.
    
    Inherits from UserDict to provide dictionary-like interface.
    Records are stored with contact name as key.
    
    Attributes:
        data: Dictionary storing contact records (inherited from UserDict)
    """
    
    def add_record(self, record: Record) -> None:
        """
        Add a contact record to the address book.
        
        Args:
            record: The Record object to add
            
        Raises:
            ValueError: If record with this name already exists
        """
        if record.name.value in self.data:
            raise ValueError(f"Record with name {record.name.value} already exists")
        self.data[record.name.value] = record
    
    def find(self, name: str) -> Optional[Record]:
        """
        Find a contact record by name.
        
        Args:
            name: The contact name to search for
            
        Returns:
            Record object if found, None otherwise
        """
        return self.data.get(name)
    
    def delete(self, name: str) -> None:
        """
        Delete a contact record by name.
        
        Args:
            name: The contact name to delete
            
        Raises:
            KeyError: If record with this name is not found
        """
        if name not in self.data:
            raise KeyError(f"Record with name {name} not found")
        del self.data[name]
    
    def __str__(self) -> str:
        """
        Return user-friendly string representation.
        
        Returns:
            String showing all contacts in the address book
        """
        if not self.data:
            return "Address book is empty"
        
        contacts = [str(record) for record in self.data.values()]
        return "\n".join(contacts)
    
    def get_upcoming_birthdays(self, days: int = 7) -> list[dict]:
        """
        Get list of contacts with upcoming birthdays.
        
        Args:
            days: Number of days ahead to check (default: 7)
            
        Returns:
            List of dictionaries with name and congratulation_date keys
            
        Example:
            [{"name": "John", "congratulation_date": "01.01.2024"}]
        """
        upcoming = []
        today = datetime.today().date()
        
        for record in self.data.values():
            if record.birthday is None:
                continue
            
            birthday_date = record.birthday.date.date()
            birthday_this_year = birthday_date.replace(year=today.year)
            
            if birthday_this_year < today:
                birthday_this_year = birthday_date.replace(year=today.year + 1)
            
            days_until_birthday = (birthday_this_year - today).days
            
            if 0 <= days_until_birthday <= days:
                congratulation_date = birthday_this_year
                
                if congratulation_date.weekday() >= 5:
                    days_until_monday = 7 - congratulation_date.weekday()
                    congratulation_date += timedelta(days=days_until_monday)
                
                upcoming.append({
                    "name": record.name.value,
                    "congratulation_date": congratulation_date.strftime("%d.%m.%Y")
                })
        
        return upcoming
    
    def __repr__(self) -> str:
        """
        Return developer-friendly representation.
        
        Returns:
            String showing class name and number of records
        """
        return f"AddressBook(records={len(self.data)})"

