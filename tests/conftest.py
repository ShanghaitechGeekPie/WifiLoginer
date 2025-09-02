"""
Shared pytest fixtures for ShanghaiTech Auto-login project.
"""
import pytest
import tempfile
import os
import json
from unittest.mock import Mock, MagicMock
from pathlib import Path


@pytest.fixture
def temp_dir():
    """Create a temporary directory for testing."""
    with tempfile.TemporaryDirectory() as tmp_dir:
        yield Path(tmp_dir)


@pytest.fixture
def mock_username():
    """Mock username for testing."""
    return "test_user"


@pytest.fixture
def mock_password():
    """Mock password for testing."""
    return "test_password"


@pytest.fixture
def mock_credentials(mock_username, mock_password):
    """Mock credentials dictionary for testing."""
    return {
        "username": mock_username,
        "password": mock_password
    }


@pytest.fixture
def mock_login_response():
    """Mock successful login response."""
    return {
        "message": "Login successful",
        "data": {
            "ip": "192.168.1.100",
            "sessionId": "test_session_123"
        },
        "token": "bearer_test_token_456"
    }


@pytest.fixture
def mock_sync_response():
    """Mock successful sync response."""
    return {
        "data": {
            "portalAuthStatus": 1,
            "portalErrorCode": None
        }
    }


@pytest.fixture
def mock_failed_sync_response():
    """Mock failed sync response."""
    return {
        "data": {
            "portalAuthStatus": 2,
            "portalErrorCode": 101
        }
    }


@pytest.fixture
def mock_urllib_request(mocker):
    """Mock urllib.request module."""
    mock_request = mocker.patch('urllib.request.Request')
    mock_build_opener = mocker.patch('urllib.request.build_opener')
    mock_cookie_processor = mocker.patch('urllib.request.HTTPCookieProcessor')
    
    mock_response = Mock()
    mock_opener = Mock()
    mock_opener.open.return_value = mock_response
    mock_build_opener.return_value = mock_opener
    
    return {
        'request': mock_request,
        'build_opener': mock_build_opener,
        'cookie_processor': mock_cookie_processor,
        'opener': mock_opener,
        'response': mock_response
    }


@pytest.fixture
def mock_cookiejar(mocker):
    """Mock http.cookiejar module."""
    return mocker.patch('http.cookiejar.CookieJar')


@pytest.fixture
def mock_subprocess(mocker):
    """Mock subprocess module."""
    mock_popen = mocker.patch('subprocess.Popen')
    mock_process = Mock()
    mock_process.wait.return_value = None
    mock_process.returncode = 0
    mock_popen.return_value = mock_process
    return mock_popen


@pytest.fixture
def mock_platform(mocker):
    """Mock platform module."""
    mock_platform = mocker.patch('platform.system')
    mock_platform.return_value = "Linux"
    return mock_platform


@pytest.fixture
def mock_time(mocker):
    """Mock time module functions."""
    mock_time = mocker.patch('time.time')
    mock_sleep = mocker.patch('time.sleep')
    mock_strftime = mocker.patch('time.strftime')
    mock_localtime = mocker.patch('time.localtime')
    
    mock_time.return_value = 1234567890.0
    mock_strftime.return_value = "2023-01-01 12:00:00"
    mock_localtime.return_value = None
    
    return {
        'time': mock_time,
        'sleep': mock_sleep,
        'strftime': mock_strftime,
        'localtime': mock_localtime
    }


@pytest.fixture
def mock_random(mocker):
    """Mock random module."""
    mock_randint = mocker.patch('random.randint')
    mock_randint.return_value = 15  # Consistent random value for testing
    return mock_randint


@pytest.fixture(autouse=True)
def suppress_print(mocker):
    """Automatically suppress print statements in tests unless explicitly needed."""
    return mocker.patch('builtins.print')


@pytest.fixture
def sample_config_file(temp_dir):
    """Create a sample configuration file for testing."""
    config = {
        "username": "test_user",
        "password": "test_password",
        "debug": False
    }
    config_file = temp_dir / "config.json"
    config_file.write_text(json.dumps(config))
    return config_file


@pytest.fixture
def environment_variables(monkeypatch):
    """Set up test environment variables."""
    monkeypatch.setenv("SHANGHAITECH_USER", "env_test_user")
    monkeypatch.setenv("SHANGHAITECH_PASS", "env_test_password")
    return {
        "SHANGHAITECH_USER": "env_test_user",
        "SHANGHAITECH_PASS": "env_test_password"
    }