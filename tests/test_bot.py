import pytest
from chatbot.bot import get_response

def test_greeting():
    assert "こんにちは" in get_response("こんにちは")

def test_farewell():
    assert "さようなら" in get_response("さようなら")

def test_unknown():
    assert "わかりません" in get_response("これは何？")
