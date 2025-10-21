import pytest
from django.urls import reverse
from django.contrib.auth.models import User
from rest_framework import status
from users.serializers import UserRegistrationSerializer

# Тести для РЕЄСТРАЦІЇ (/register/)
@pytest.mark.django_db
class TestUserRegistration:
    def test_register_existing_username(self, api_client, user):
        """Негативний: Ім'я користувача вже існує"""
        data = {
            'username': 'adminuser',
            'email': 'unique@gmail.com',
            'password': 'StrongPass123!',
            'password2': 'StrongPass123!',
            'policy_agreement': True
        }
        response = api_client.post('/api/users/register/', data, format='json')
        assert response.status_code == status.HTTP_400_BAD_REQUEST
        assert 'username' in response.data

    def test_register_existing_email(self, api_client, user):
        """Негативний: Email вже існує"""
        data = {
            'username': 'uniqueuser',
            'email': 'adminuser@gmail.com',
            'password': 'StrongPass123!',
            'password2': 'StrongPass123!',
            'policy_agreement': True
        }
        response = api_client.post('/api/users/register/', data, format='json')
        assert response.status_code == status.HTTP_400_BAD_REQUEST
        assert 'email' in response.data

    def test_register_invalid_email(self, api_client):
        """Негативний: Некоректний email"""
        data = {
            'username': 'bademail',
            'email': 'not-an-email',
            'password': 'StrongPass123!',
            'password2': 'StrongPass123!',
            'policy_agreement': True
        }
        response = api_client.post('/api/users/register/', data, format='json')
        assert response.status_code == status.HTTP_400_BAD_REQUEST
        assert 'email' in response.data

    def test_register_missing_username(self, api_client):
        """Негативний: Відсутній username"""
        data = {
            'email': 'nouser@gmail.com',
            'password': 'StrongPass123!',
            'password2': 'StrongPass123!',
            'policy_agreement': True
        }
        response = api_client.post('/api/users/register/', data, format='json')
        assert response.status_code == status.HTTP_400_BAD_REQUEST
        assert 'username' in response.data
    
    def test_register_success(self, api_client):
        """Позитивний: Успішна реєстрація"""
        data = {
            'username': 'newuser',
            'email': 'newuser@gmail.com',
            'password': 'StrongPass123!',
            'password2': 'StrongPass123!',
            'first_name': 'New',
            'last_name': 'User',
            'policy_agreement': True
        }
        response = api_client.post('/api/users/register/', data, format='json')
        assert response.status_code == status.HTTP_201_CREATED
        assert User.objects.filter(username='newuser').exists()
    
    def test_register_password_mismatch(self, api_client):
        """Негативний: Паролі не збігаються"""
        data = {
            'username': 'testuser',
            'email': 'test@gmail.com',
            'password': 'Pass123!',
            'password2': 'WrongPass',
            'policy_agreement': True
        }
        response = api_client.post('/api/users/register/', data, format='json')
        assert response.status_code == status.HTTP_400_BAD_REQUEST
        assert 'password' in response.data
    
    def test_register_weak_password(self, api_client):
        """Негативний: Слабкий пароль"""
        data = {
            'username': 'weakuser',
            'email': 'weak@gmail.com',
            'password': '123',
            'password2': '123',
            'policy_agreement': True
        }
        response = api_client.post('/api/users/register/', data, format='json')
        assert response.status_code == status.HTTP_400_BAD_REQUEST
        assert 'password' in response.data
    
    def test_register_no_policy_agreement(self, api_client):
        """Негативний: Без згоди з політикою"""
        data = {
            'username': 'nopolicy',
            'email': 'no@gmail.com',
            'password': 'Pass123!',
            'password2': 'Pass123!',
            'policy_agreement': False
        }
        response = api_client.post('/api/users/register/', data, format='json')
        assert response.status_code == status.HTTP_400_BAD_REQUEST
        assert 'non_field_errors' in response.data


# Тести для ЛОГІНУ (/token/)
@pytest.mark.django_db
class TestUserLogin:
    def test_login_nonexistent_user(self, api_client):
        """Негативний: Логін з неіснуючим користувачем"""
        data = {
            'username': 'ghostuser',
            'password': 'anypass'
        }
        response = api_client.post(reverse('token_obtain_pair'), data, format='json')
        assert response.status_code == status.HTTP_401_UNAUTHORIZED
    
    def test_login_success(self, api_client, user):
        """Позитивний: Успішний логін"""
        data = {
            'username': 'adminuser',
            'password': '1234'
        }
        response = api_client.post(reverse('token_obtain_pair'), data, format='json')
        assert response.status_code == status.HTTP_200_OK
        assert 'access' in response.data
        assert 'refresh' in response.data
    
    def test_login_invalid_credentials(self, api_client, user):
        """Негативний: Невірні дані"""
        data = {
            'username': 'adminuser',
            'password': 'wrongpass'
        }
        response = api_client.post(reverse('token_obtain_pair'), data, format='json')
        assert response.status_code == status.HTTP_401_UNAUTHORIZED


# Тести для ПРОФІЛЮ (/me/)
@pytest.mark.django_db
class TestUserProfile:
    
    def test_get_profile_authenticated(self, api_client, user):
        """Позитивний: Перегляд профілю з токеном"""
        # Отримуємо токен
        login_data = {'username': 'adminuser', 'password': '1234'}
        login_response = api_client.post(reverse('token_obtain_pair'), login_data, format='json')
        token = login_response.data['access']
        
        # Запит з токеном
        api_client.credentials(HTTP_AUTHORIZATION=f'Bearer {token}')
        response = api_client.get(reverse('user-profile'))
        assert response.status_code == status.HTTP_200_OK
        assert response.data['username'] == 'adminuser'
    
    def test_get_profile_unauthenticated(self, api_client):
        """Негативний: Без аутентифікації"""
        response = api_client.get(reverse('user-profile'))
        assert response.status_code == status.HTTP_401_UNAUTHORIZED


# Тести для РЕФРЕШ ТОКЕНУ (/token/refresh/)
@pytest.mark.django_db
class TestTokenRefresh:
    
    def test_token_refresh_success(self, api_client, user):
        """Позитивний: Успішний рефреш"""
        # Логін для отримання refresh токену
        login_data = {'username': 'adminuser', 'password': '1234'}
        login_response = api_client.post(reverse('token_obtain_pair'), login_data, format='json')
        refresh_token = login_response.data['refresh']
        
        # Рефреш
        response = api_client.post(reverse('token_refresh'), 
                                 {'refresh': refresh_token}, format='json')
        assert response.status_code == status.HTTP_200_OK
        assert 'access' in response.data
    
    def test_token_refresh_invalid(self, api_client):
        """Негативний: Невірний refresh токен"""
        response = api_client.post(reverse('token_refresh'), 
                                 {'refresh': 'invalid_token'}, format='json')
        assert response.status_code == status.HTTP_401_UNAUTHORIZED