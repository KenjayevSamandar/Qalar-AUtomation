import requests

# Diqqat: Pytest faqat nomi "test_" bilan boshlangan funksiyalarni qidiradi!
# Qavs ichidagi "base_url" - bu bizning conftest.py dagi fixture'imiz.

def test_get_post(base_url):
    # URL ni o'zimiz yozmaymiz, fixture orqali chaqiramiz
    javob = requests.get(f"{base_url}/posts/1")
    
    # 1. Status code 200 bo'lishini tekshiramiz
    assert javob.status_code == 200, f"Kutilgan status 200, lekin {javob.status_code} keldi"
    
    # 2. Ma'lumotlarni tekshiramiz
    malumot = javob.json()
    assert malumot["id"] == 1
    print(f"Sarlavha: {malumot['title']}") # Xohlasak print ham qoldirsak bo'ladi


def test_create_post(base_url, yangi_post_data):
    # "yangi_post_data" fixture'ini ham qavs ichiga oldik
    javob = requests.post(f"{base_url}/posts", json=yangi_post_data)
    
    # POST so'rovida 201 (Created) status kodi qaytishi kerak
    assert javob.status_code == 201
    
    # Yuborilgan ma'lumot to'g'ri qabul qilinganini tekshiramiz
    javob_json = javob.json()
    assert javob_json["title"] == "Test post"
    assert javob_json["userId"] == 1
