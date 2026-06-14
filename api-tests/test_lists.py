import requests

BASE_URL = "http://127.0.0.1:8000"# ✅ BASE CONFIG


# ✅ AUTH (TC-01)
def get_token():
    res = requests.post(
        f"{BASE_URL}/auth/login",
        json={
            "email": "test",
            "password": "12345"
        }
    )

    # ✅ Vérifier login
    assert res.status_code == 200, "Login failed"

    data = res.json()
    assert "token" in data, "Token missing"

    return data["token"]


# ✅ HEADERS
def get_headers():
    return {
        "Authorization": f"Bearer {get_token()}"
    }


# ✅ HELPER: CREATE LIST
def create_list(name="TestList"):
    res = requests.post(
        f"{BASE_URL}/list/create",
        json={"name": name},
        headers=get_headers()
    )

    assert res.status_code == 200
    data = res.json()

    assert "id" in data
    return data["id"]


# ✅ TC-05: Get Lists
def test_TC05_get_lists():
    res = requests.get(f"{BASE_URL}/list/", headers=get_headers())

    assert res.status_code == 200

    data = res.json()
    assert isinstance(data, list)


# ✅ TC-03: Create List
def test_TC03_create_list():
    res = requests.post(
        f"{BASE_URL}/list/create",
        json={"name": "TestList"},
        headers=get_headers()
    )

    data = res.json()

    assert res.status_code == 200
    assert "id" in data
    assert isinstance(data["id"], int)


# ✅ TC-06: Delete List
def test_TC06_delete_list():
    list_id = create_list("DeleteTest")

    res = requests.delete(
        f"{BASE_URL}/list/delete/{list_id}",
        headers=get_headers()
    )

    assert res.status_code == 200


# 🔴 TC-04: Create List with empty name
def test_TC04_create_list_empty():
    res = requests.post(
        f"{BASE_URL}/list/create",
        json={"name": ""},
        headers=get_headers()
    )

    assert res.status_code != 200


# 🔴 TC-07: Access without token
def test_TC07_get_lists_no_token():
    res = requests.get(f"{BASE_URL}/list/")
    assert res.status_code == 401


# 🔴 TC-15: Invalid token
def test_TC15_invalid_token():
    res = requests.get(
        f"{BASE_URL}/list/",
        headers={"Authorization": "Bearer WRONG_TOKEN"}
    )

    assert res.status_code == 401
