# Eng yuqorida faqat bizning xabarchini chaqiramiz
from utils.api_client import api_client

def test_get_post():
    # base_url ni qavsdan olib tashladik, chunki api_client o'zi biladi
    javob = api_client.get("/posts/1")
    
    # 1. Status code 200 bo'lishini tekshiramiz
    assert javob.status_code == 200, f"Kutilgan status 200, lekin {javob.status_code} keldi"
    
    # 2. Ma'lumotlarni tekshiramiz
    malumot = javob.json()
    assert malumot["id"] == 1


def test_create_post(yangi_post_data):
    # base_url ni olib tashladik, lekin yangi_post_data fixture'i conftest.py dan olinadi
    javob = api_client.post("/posts", json=yangi_post_data)
    
    # POST so'rovida 201 (Created) status kodi qaytishi kerak
    assert javob.status_code == 201
    
    # Yuborilgan ma'lumot to'g'ri qabul qilinganini tekshiramiz
    javob_json = javob.json()
    assert javob_json["title"] == "Test post"
    assert javob_json["userId"] == 1
