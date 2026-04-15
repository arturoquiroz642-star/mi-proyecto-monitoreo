import pytest
from unittest.mock import Mock, patch
from app.monitor import WebMonitor

@pytest.fixture
def monitor():
    return WebMonitor("https://example.com", check_interval=1)

def test_check_website_success(monitor):
    with patch('requests.get') as mock_get:
        mock_response = Mock()
        mock_response.status_code = 200
        mock_get.return_value = mock_response
        
        result = monitor.check_website()
        assert result == True

def test_check_website_failure(monitor):
    with patch('requests.get') as mock_get:
        mock_get.side_effect = Exception("Connection error")
        
        result = monitor.check_website()
        assert result == False

def test_handle_error_first_time(monitor):
    monitor.is_down = False
    with patch.object(monitor, 'send_notification') as mock_send:
        monitor.handle_error("Test error")
        assert monitor.is_down == True
        mock_send.assert_called_once()

def test_handle_error_already_down(monitor):
    monitor.is_down = True
    with patch.object(monitor, 'send_notification') as mock_send:
        monitor.handle_error("Test error")
        mock_send.assert_not_called()