import pytest
from clients.api_client import APIClient
from simulators.device_simulator import DeviceSimulator
from db.db_client import DBClient

@pytest.fixture(scope="session")
def api_client():
    return APIClient()

@pytest.fixture
def simulator():
    return DeviceSimulator()

@pytest.fixture(scope="session")
def db_client():
    return DBClient()
