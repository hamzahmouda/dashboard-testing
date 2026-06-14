import requests

# ✅ BASE CONFIG
BASE_URL = "http://127.0.0.1:8000"

# ✅ AUTH FUNCTION (TC-01)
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


# ✅ TC-08: Add Video
def test_TC08_add_video():

    list_id = create_list("VideoTest")

    res = requests.post(
        f"{BASE_URL}/video/add",
        params={
            "url": "https://www.youtube.com/watch?v=6wIutfUOyrs",
            "list_id": list_id
        },
        headers=get_headers()
    )

    assert res.status_code == 200


# ✅ TC-10: Get Videos
def test_TC10_get_videos():

    list_id = create_list("VideoList")

    res = requests.get(
        f"{BASE_URL}/video/my",
        params={"list_id": list_id},
        headers=get_headers()
    )

    assert res.status_code == 200

    data = res.json()
    assert isinstance(data, list)

    for video in data:
        assert "title" in video
        assert "views" in video
        assert "duration" in video
        assert "url" in video


# 🔴 TC-09: Invalid Video URL
def test_TC09_invalid_video_url():

    list_id = create_list("InvalidVideo")

    res = requests.post(
        f"{BASE_URL}/video/add",
        params={
            "url": "invalid_url",
            "list_id": list_id
        },
        headers=get_headers()
    )

    assert res.status_code != 200


# 🔴 TC-11: Invalid List ID
def test_TC11_invalid_list_id():

    res = requests.get(
        f"{BASE_URL}/video/my",
        params={"list_id": 999999},
        headers=get_headers()
    )

    assert res.status_code in [200, 404, 422]


# 🔴 TC-16: No Token
def test_TC16_get_videos_no_auth():

    res = requests.get(
        f"{BASE_URL}/video/my",
        params={"list_id": 1}
    )

    assert res.status_code == 401


# 🔴 TC-15: Invalid Token
def test_TC15_get_videos_invalid_token():

    res = requests.get(
        f"{BASE_URL}/video/my",
        params={"list_id": 1},
        headers={
            "Authorization": "Bearer WRONG_TOKEN"
        }
    )

    assert res.status_code == 401

