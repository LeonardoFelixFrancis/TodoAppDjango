import pytest
from users.services.create_user import create_user

@pytest.mark.django_db
def test_create_user():
    user = create_user(email="test@test.com", password="12345678")
    assert user.email == "test@test.com"
    