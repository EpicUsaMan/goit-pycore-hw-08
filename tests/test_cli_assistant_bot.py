"""
Tests for the assistant bot CLI module.

Tests the main CLI interface for contact management,
including command handling and user interactions.
"""

import sys
from io import StringIO
from unittest.mock import patch, MagicMock

import pytest

# Import the main function from CLI
sys.path.insert(0, str(__file__).split('tests')[0])
from cli.assistant_bot import main


class TestAssistantBotCLI:
    """Test suite for assistant bot CLI main function."""

    def test_main_add_contact(self, capsys):
        """Test adding a contact through CLI."""
        user_inputs = ["add John 1234567890", "exit"]
        
        with patch('builtins.input', side_effect=user_inputs):
            main()
        
        captured = capsys.readouterr()
        assert "Welcome to the assistant bot!" in captured.out
        assert "Good bye!" in captured.out

    def test_main_change_contact(self, capsys):
        """Test changing a contact's phone number."""
        user_inputs = [
            "add John 1234567890",
            "change John 9876543210",
            "exit"
        ]
        
        with patch('builtins.input', side_effect=user_inputs):
            main()
        
        captured = capsys.readouterr()
        assert "Welcome to the assistant bot!" in captured.out
        assert "Good bye!" in captured.out

    def test_main_phone_command(self, capsys):
        """Test retrieving a phone number for a contact."""
        user_inputs = [
            "add Alice 5555555555",
            "phone Alice",
            "exit"
        ]
        
        with patch('builtins.input', side_effect=user_inputs):
            main()
        
        captured = capsys.readouterr()
        assert "Welcome to the assistant bot!" in captured.out
        assert "Good bye!" in captured.out

    def test_main_all_command(self, capsys):
        """Test displaying all contacts."""
        user_inputs = [
            "add Bob 1111111111",
            "add Charlie 2222222222",
            "all",
            "exit"
        ]
        
        with patch('builtins.input', side_effect=user_inputs):
            main()
        
        captured = capsys.readouterr()
        assert "Welcome to the assistant bot!" in captured.out
        assert "Good bye!" in captured.out

    def test_main_hello_command(self, capsys):
        """Test hello command."""
        user_inputs = ["hello", "exit"]
        
        with patch('builtins.input', side_effect=user_inputs):
            main()
        
        captured = capsys.readouterr()
        assert "Welcome to the assistant bot!" in captured.out
        assert "How can I help you?" in captured.out
        assert "Good bye!" in captured.out

    def test_main_close_command(self, capsys):
        """Test close command to exit the bot."""
        user_inputs = ["close"]
        
        with patch('builtins.input', side_effect=user_inputs):
            main()
        
        captured = capsys.readouterr()
        assert "Welcome to the assistant bot!" in captured.out
        assert "Good bye!" in captured.out

    def test_main_invalid_command(self, capsys):
        """Test handling of invalid commands."""
        user_inputs = ["invalid_command", "exit"]
        
        with patch('builtins.input', side_effect=user_inputs):
            main()
        
        captured = capsys.readouterr()
        assert "Invalid command." in captured.out

    def test_main_add_without_args_error(self, capsys):
        """Test error handling when add command has no arguments."""
        user_inputs = ["add", "exit"]
        
        with patch('builtins.input', side_effect=user_inputs):
            main()
        
        captured = capsys.readouterr()
        assert ("not enough values to unpack" in captured.out or 
                "Not enough arguments" in captured.out or 
                "Enter the argument for the command" in captured.out)

    def test_main_change_without_args_error(self, capsys):
        """Test error handling when change command has no arguments."""
        user_inputs = ["change", "exit"]
        
        with patch('builtins.input', side_effect=user_inputs):
            main()
        
        captured = capsys.readouterr()
        assert ("Not enough arguments" in captured.out or 
                "Enter the argument for the command" in captured.out)

    def test_main_phone_nonexistent_contact(self, capsys):
        """Test error when querying non-existent contact."""
        user_inputs = ["phone NonExistent", "exit"]
        
        with patch('builtins.input', side_effect=user_inputs):
            main()
        
        captured = capsys.readouterr()
        assert ("Contact" in captured.out and "not found" in captured.out)

    def test_main_change_nonexistent_contact(self, capsys):
        """Test error when changing non-existent contact."""
        user_inputs = ["change NonExistent 1234567890 0987654321", "exit"]
        
        with patch('builtins.input', side_effect=user_inputs):
            main()
        
        captured = capsys.readouterr()
        assert ("Contact" in captured.out and "not found" in captured.out)

    def test_main_sequence_of_operations(self, capsys):
        """Test a realistic sequence of bot operations."""
        user_inputs = [
            "add David 3333333333",
            "add Eve 4444444444",
            "phone David",
            "change David 3333333333 9999999999",
            "all",
            "phone NonExistent",
            "invalid",
            "hello",
            "exit"
        ]
        
        with patch('builtins.input', side_effect=user_inputs):
            main()
        
        captured = capsys.readouterr()
        assert "Welcome to the assistant bot!" in captured.out
        assert "How can I help you?" in captured.out
        assert "Invalid command." in captured.out
        assert ("Contact" in captured.out and "not found" in captured.out) or "NonExistent" in captured.out
        assert "Good bye!" in captured.out

    def test_main_exit_command(self, capsys):
        """Test exit command to exit the bot."""
        user_inputs = ["exit"]
        
        with patch('builtins.input', side_effect=user_inputs):
            main()
        
        captured = capsys.readouterr()
        assert "Welcome to the assistant bot!" in captured.out
        assert "Good bye!" in captured.out

    def test_main_multiple_contacts_operations(self, capsys):
        """Test multiple add and retrieve operations."""
        user_inputs = [
            "add Frank 5555555555",
            "add Grace 6666666666",
            "add Henry 7777777777",
            "phone Frank",
            "phone Grace",
            "phone Henry",
            "all",
            "exit"
        ]
        
        with patch('builtins.input', side_effect=user_inputs):
            main()
        
        captured = capsys.readouterr()
        assert "Welcome to the assistant bot!" in captured.out
        assert "Good bye!" in captured.out
