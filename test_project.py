import os
import pytest
from cryptography.fernet import Fernet
from project import win_amount, check_username, get_key

def test_win_amount():
    assert win_amount("✨", "✨", "✨") == 200
    assert win_amount("🍀", "🍀", "🍀") == 200
    
    assert win_amount("🎉", "🎉", "🎉") == 500
    assert win_amount("💰", "💰", "💰") == 500
    
    assert win_amount("🎰", "🎰", "🎰") == 1000
    assert win_amount("🚀", "🚀", "🚀") == 1000
    
    assert win_amount("🎰", "✨", "🎉") == 0
    assert win_amount("💰", "💰", "🎰") == 0


def test_check_username():
    mock_users = {
        "player1": {"username": "player1", "password": "encrypted_pass_1", "balance": "500"},
        "player2": {"username": "player2", "password": "encrypted_pass_2", "balance": "100"}
    }
    
    assert check_username("player1", mock_users) == {"username": "player1", "password": "encrypted_pass_1", "balance": "500"}
    assert check_username("player2", mock_users) == {"username": "player2", "password": "encrypted_pass_2", "balance": "100"}
    
    assert check_username("ghost_player", mock_users) == None
    assert check_username("admin", mock_users) == None


def test_get_key():
    # Test if get_key returns a valid Fernet instance
    key_instance = get_key()
    assert isinstance(key_instance, Fernet)
    
    # Test if the key.txt file was actually created in the system
    assert os.path.exists("key.txt") == True

    