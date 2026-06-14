# 🧪 Test Cases - Social Media Dashboard

---

## ✅ Feature: Authentication

### TC-01: Login with valid credentials
- Step: Enter valid email and password
- Step: Call /auth/login
✅ Expected: Token is returned
🔗 Linked Test: get_token()

---

### TC-02: Login with invalid credentials
- Step: Enter wrong email/password
✅ Expected: Error returned (401 or message)
🔗 Linked Test: test_login_invalid_credentials (to be added)

---

## ✅ Feature: Lists Management

### TC-03: Create List
- Step: Enter list name
- Step: Call API /list/create
✅ Expected: New list created
🔗 Linked Test: test_create_list()

---

### TC-04: Create List with empty name
- Step: Send empty name
✅ Expected: Error or rejection
🔗 Linked Test: test_create_list_empty_name()

---

### TC-05: Get Lists
- Step: Call API /list/
✅ Expected: List of user lists returned
🔗 Linked Test: test_get_lists()

---

### TC-06: Delete List
- Step: Call API /list/delete/{id}
✅ Expected: List removed with videos
🔗 Linked Test: test_delete_list()

---

### TC-07: Access Lists without token
- Step: Call API without auth
✅ Expected: 401 Unauthorized
🔗 Linked Test: test_get_lists_no_token()

---

## ✅ Feature: Video Management

### TC-08: Add Video
- Step: Send valid YouTube URL
✅ Expected: Video added successfully
🔗 Linked Test: test_TC08_add_video()

---

### TC-09: Add Video with invalid URL
- Step: Send invalid URL
✅ Expected: API returns error
🔗 Linked Test: test_TC09_invalid_video_url()

---

### TC-10: Get Videos
- Step: Call /video/my
✅ Expected: Videos list returned
🔗 Linked Test: test_TC10_get_videos()

---

### TC-11: Get Videos with invalid list ID
- Step: Use wrong list_id
✅ Expected: Error or empty result
🔗 Linked Test: test_TC11_invalid_list_id()

---

### TC-12: Delete Video
- Step: Call delete video API
✅ Expected: Video removed
🔗 Linked Test: (not implemented yet)

---

## ✅ Feature: Statistics

### TC-13: View Statistics
- Step: Load statistics section
✅ Expected:
- Total videos calculated
- Total views calculated
🔗 Linked Test: (manual / UI)

---

### TC-14: Charts Rendering
- Step: Load dashboard
✅ Expected:
- Bar chart displayed
- Pie chart displayed
🔗 Linked Test: (UI testing → Selenium later)

---

## ✅ Feature: Security

### TC-15: Invalid Token Access
- Step: Use wrong token
✅ Expected: 401 Unauthorized
🔗 Linked Test: test_TC15_invalid_token()

---

### TC-16: No Token Access
- Step: No Authorization header
✅ Expected: 401 Unauthorized
🔗 Linked Test: test_TC16_no_token()

---

## ✅ Feature: UI Behavior

### TC-17: Sidebar Selection
- Step: Click list
✅ Expected:
- List highlighted
- Data updated
🔗 Linked Test: (UI test → Selenium)

---

### TC-18: Empty List State
- Step: Open empty list
✅ Expected:
- No crash
- Empty table
🔗 Linked Test: (UI test → Selenium)