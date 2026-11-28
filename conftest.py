import pytest
import os

@pytest.fixture
def base_url():
    # Diqqat: bu yerga haqiqiy ishlaydigan API manzilini yozdik
    return os.getenv("BASE_URL", "https://jsonplaceholder.typicode.com")

@pytest.fixture
def yangi_post_data():
    return {
        "title": "Test post",
        "body": "Test matni",
        "userId": 1
    }
