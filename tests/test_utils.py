import pytest
from app.utils import load_config, validate_email_config
from unittest.mock import patch

def test_load_config(monkeypatch):
    monkeypatch.setenv('GMAIL_USER', 'test@gmail.com')
    monkeypatch.setenv('MONITOR_URL', 'https://example.com')
    config = load_config()
    assert config['GMAIL_USER'] == 'test@gmail.com'
    assert config['MONITOR_URL'] == 'https://example.com'

def test_validate_email_config_valid():
    config = {
        'GMAIL_USER': 'a@gmail.com',
        'GMAIL_PASSWORD': 'pass',
        'NOTIFICATION_EMAIL': 'b@gmail.com'
    }
    assert validate_email_config(config) == True

def test_validate_email_config_missing():
    config = {
        'GMAIL_USER': 'a@gmail.com',
        'NOTIFICATION_EMAIL': 'b@gmail.com'
    }
    assert validate_email_config(config) == False