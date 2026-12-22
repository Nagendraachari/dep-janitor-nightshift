import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from app import get_user_data, check_config

def test_get_user_data():
    result = get_user_data("naagzzy")
    assert result["user"] == "naagzzy"
    assert result["status"] == "active"

def test_check_config():
    result = check_config("1.0")
    assert "Config loaded" in result