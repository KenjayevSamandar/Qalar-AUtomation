from utils.api_client import api_client
import pytest

@pytest.mark.regression
def test_mavjud_bolmagan_post_404_qaytaradi():
    javob = api_client.get("/posts/99999")
    assert javob.status_code == 404

@pytest.mark.regression
def test_yangi_post_yaratish(yangi_post_data):
    javob = api_client.post("/posts", json=yangi_post_data)
    assert javob.status_code == 201
    assert javob.json()["title"] == "Test post"

@pytest.mark.regression
@pytest.mark.parametrize("post_id", [1, 2, 3, 4, 5])
def test_post_id_boyicha_mavjud(post_id):
    javob = api_client.get(f"/posts/{post_id}")
    assert javob.status_code == 200
    assert javob.json()["id"] == post_id

# Bu test HAM regression, HAM slow
@pytest.mark.regression
@pytest.mark.slow
def test_barcha_postlar_soni():
    """100 ta post borligini tekshirish - sekinroq"""
    javob = api_client.get("/posts")
    assert len(javob.json()) == 100
