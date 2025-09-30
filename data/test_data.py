from dataclasses import dataclass

@dataclass
class User:
    name: str
    email: str
    password: str

TEST_USER = User(
    name="Test User",
    email="test_user_12345@example.com",
    password="Password123"
)

VALID_EMAIL = "test_user_12345@example.com"
INVALID_EMAIL = "invalid@example.com"
VALID_PASSWORD = "Password123"
INVALID_PASSWORD = "wrongpassword"


TEST_INGREDIENTS = [
    "61c0c5a71d1f82001bdaaa6d",  
    "61c0c5a71d1f82001bdaaa6f",  
    "61c0c5a71d1f82001bdaaa72"   
]