import os

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'osint_catalog.settings')
import django
django.setup()

from django.contrib.auth.models import User
from rest_framework.test import APIClient
import pytest

@pytest.fixture(scope="function")
def api_client() -> APIClient:
    """Фікстура для API клієнта"""
    return APIClient()

@pytest.fixture(scope="function")
def user(db) -> User:
    """Фікстура для тестового користувача"""
    yield User.objects.create_user(
        username='adminuser',
        password='1234',
        email='adminuser@gmail.com'
    )

@pytest.fixture(scope="function")
def target(user, db) -> 'Target':
    """Фікстура для тестового target"""
    from targets.models import Target
    yield Target.objects.create(
        name='Test Target',
        description='Test description'
    )
