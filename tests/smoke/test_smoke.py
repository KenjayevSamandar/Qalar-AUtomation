import pytest
from utils.api_client import api_client

@pytest.mark.smoke
def test_api_ishlayapti():
    """Eng asosiy tekshiruv: API umuman javob beradimi?"""
    # base_url ni olib tashladik va api_client ishlatamiz
    javob = api_client.get("/posts/1")
    assert javob.status_code == 200

@pytest.mark.smoke
def test_post_mavjud():
    """Bitta post mavjudligini tekshirish"""
    javob = api_client.get("/posts/1")
    assert javob.json()["id"] == 1

@pytest.mark.smoke
def test_users_api_ishlayapti():
    """Users endpoint ham ishlayaptimi?"""
    javob = api_client.get("/users")
    assert javob.status_code == 200
