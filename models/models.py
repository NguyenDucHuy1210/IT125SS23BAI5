USERS = {
    "admin01": {
        "username": "admin01",
        "password": "123456",
        "full_name": "Admin",
        "role": "admin",
        "is_active": True,
    },
    "student01": {
        "username": "student01",
        "password": "123456",
        "full_name": "Student One",
        "role": "user",
        "is_active": True,
    },
    "student02": {
        "username": "student02",
        "password": "123456",
        "full_name": "Student Two",
        "role": "user",
        "is_active": True,
    },
    "locked01": {
        "username": "locked01",
        "password": "123456",
        "full_name": "Locked User",
        "role": "user",
        "is_active": False,
    },
}


RESOURCES = [
    {
        "id": 1,
        "title": "FastAPI Basic",
        "description": "Tài liệu FastAPI cơ bản",
        "url": "https://example.com/fastapi.pdf",
        "owner": "admin01",
        "is_published": True,
    },
    {
        "id": 2,
        "title": "JWT Security",
        "description": "Tài liệu bảo mật JWT",
        "url": "https://example.com/jwt.pdf",
        "owner": "student01",
        "is_published": True,
    },
    {
        "id": 3,
        "title": "Private Resource",
        "description": "Tài liệu chưa công khai",
        "url": "https://example.com/private.pdf",
        "owner": "student01",
        "is_published": False,
    },
]