import os
import django
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "osint_catalog.settings")
django.setup()

import pytest
from django.urls import reverse
from rest_framework import status
from targets.models import Target

@pytest.mark.django_db
class TestTargetsAPI:
    def test_create_target_empty_name(self, api_client, user):
        """Створення target з порожнім іменем"""
        login_response = api_client.post(reverse('token_obtain_pair'), {'username': 'adminuser', 'password': '1234'}, format='json')
        token = login_response.data['access']
        api_client.credentials(HTTP_AUTHORIZATION=f'Bearer {token}')
        data = {'name': '', 'description': 'desc'}
        response = api_client.post('/api/targets/', data, format='json')
        assert response.status_code == status.HTTP_400_BAD_REQUEST
        assert 'name' in response.data

    def test_create_target_long_name(self, api_client, user):
        """Створення target із занадто довгим іменем"""
        login_response = api_client.post(reverse('token_obtain_pair'), {'username': 'adminuser', 'password': '1234'}, format='json')
        token = login_response.data['access']
        api_client.credentials(HTTP_AUTHORIZATION=f'Bearer {token}')
        data = {'name': 'A'*300, 'description': 'desc'}
        response = api_client.post('/api/targets/', data, format='json')
        assert response.status_code == status.HTTP_400_BAD_REQUEST
        assert 'name' in response.data

    def test_create_target_invalid_source(self, api_client, user):
        """Створення target із неіснуючим джерелом"""
        login_response = api_client.post(reverse('token_obtain_pair'), {'username': 'adminuser', 'password': '1234'}, format='json')
        token = login_response.data['access']
        api_client.credentials(HTTP_AUTHORIZATION=f'Bearer {token}')
        data = {'name': 'Test', 'description': 'desc', 'sources': [9999]}
        response = api_client.post('/api/targets/', data, format='json')
        assert response.status_code == status.HTTP_400_BAD_REQUEST
        assert 'sources' in response.data

    def test_update_target_invalid_data(self, api_client, user, target):
        """Оновлення target з некоректними даними"""
        login_response = api_client.post(reverse('token_obtain_pair'), {'username': 'adminuser', 'password': '1234'}, format='json')
        token = login_response.data['access']
        api_client.credentials(HTTP_AUTHORIZATION=f'Bearer {token}')
        data = {'name': '', 'description': 'desc'}
        response = api_client.put(f'/api/targets/{target.id}/', data, format='json')
        assert response.status_code == status.HTTP_400_BAD_REQUEST
        assert 'name' in response.data
    
    # CREATE (POST /api/targets/)
    def test_create_target_authenticated(self, api_client, user):
        """Створення target з аутентифікацією"""
        # Логін
        login_response = api_client.post(reverse('token_obtain_pair'), 
                                       {'username': 'adminuser', 'password': '1234'}, 
                                       format='json')
        token = login_response.data['access']
        api_client.credentials(HTTP_AUTHORIZATION=f'Bearer {token}')
        
        # Створення
        data = {
            'name': 'New Target',
            'description': 'New description'
        }
        response = api_client.post('/api/targets/', data, format='json')
        assert response.status_code == status.HTTP_201_CREATED
        assert Target.objects.filter(name='New Target').exists()
    
    def test_create_target_unauthenticated(self, api_client):
        """Створення без аутентифікації"""
        data = {'name': 'Test', 'description': 'Test'}
        response = api_client.post('/api/targets/', data, format='json')
        assert response.status_code == status.HTTP_401_UNAUTHORIZED
    
    def test_create_target_invalid_data(self, api_client, user):
        """Створення з невалідними даними"""
        login_response = api_client.post(reverse('token_obtain_pair'), 
                                       {'username': 'adminuser', 'password': '1234'}, 
                                       format='json')
        token = login_response.data['access']
        api_client.credentials(HTTP_AUTHORIZATION=f'Bearer {token}')
        
        # Без name
        data = {'description': 'Test'}
        response = api_client.post('/api/targets/', data, format='json')
        assert response.status_code == status.HTTP_400_BAD_REQUEST
        assert 'name' in response.data
    
    # READ (GET /api/targets/)
    def test_list_targets_authenticated(self, api_client, user, target):
        """Список targets з аутентифікацією"""
        login_response = api_client.post(reverse('token_obtain_pair'), 
                                       {'username': 'adminuser', 'password': '1234'}, 
                                       format='json')
        token = login_response.data['access']
        api_client.credentials(HTTP_AUTHORIZATION=f'Bearer {token}')
        
        response = api_client.get('/api/targets/')
        assert response.status_code == status.HTTP_200_OK
        assert len(response.data) == 1
        assert response.data[0]['name'] == 'Test Target'
    
    def test_list_targets_unauthenticated(self, api_client):
        """Список без аутентифікації"""
        response = api_client.get('/api/targets/')
        assert response.status_code == status.HTTP_401_UNAUTHORIZED
    
    # READ ONE (GET /api/targets/{id}/)
    def test_retrieve_target_authenticated(self, api_client, user, target):
        """Отримання одного target"""
        login_response = api_client.post(reverse('token_obtain_pair'), 
                                       {'username': 'adminuser', 'password': '1234'}, 
                                       format='json')
        token = login_response.data['access']
        api_client.credentials(HTTP_AUTHORIZATION=f'Bearer {token}')
        
        response = api_client.get(f'/api/targets/{target.id}/')
        assert response.status_code == status.HTTP_200_OK
        assert response.data['id'] == target.id
    
    def test_retrieve_nonexistent_target(self, api_client, user):
        """Отримання неіснуючого target"""
        login_response = api_client.post(reverse('token_obtain_pair'), 
                                       {'username': 'adminuser', 'password': '1234'}, 
                                       format='json')
        token = login_response.data['access']
        api_client.credentials(HTTP_AUTHORIZATION=f'Bearer {token}')
        
        response = api_client.get('/api/targets/999/')
        assert response.status_code == status.HTTP_404_NOT_FOUND
    
    # UPDATE (PUT /api/targets/{id}/)
    def test_update_target_authenticated(self, api_client, user, target):
        """Оновлення target"""
        login_response = api_client.post(reverse('token_obtain_pair'), 
                                       {'username': 'adminuser', 'password': '1234'}, 
                                       format='json')
        token = login_response.data['access']
        api_client.credentials(HTTP_AUTHORIZATION=f'Bearer {token}')
        
        data = {
            'name': 'Updated Target',
            'description': 'Updated description'
        }
        response = api_client.put(f'/api/targets/{target.id}/', data, format='json')
        assert response.status_code == status.HTTP_200_OK
        target.refresh_from_db()
        assert target.name == 'Updated Target'
    
    def test_update_target_unauthenticated(self, api_client, target):
        """Оновлення без аутентифікації"""
        data = {'name': 'Updated', 'description': 'Updated'}
        response = api_client.put(f'/api/targets/{target.id}/', data, format='json')
        assert response.status_code == status.HTTP_401_UNAUTHORIZED
    
    # DELETE (DELETE /api/targets/{id}/)
    def test_delete_target_authenticated(self, api_client, user, target):
        """Видалення target"""
        login_response = api_client.post(reverse('token_obtain_pair'), 
                                       {'username': 'adminuser', 'password': '1234'}, 
                                       format='json')
        token = login_response.data['access']
        api_client.credentials(HTTP_AUTHORIZATION=f'Bearer {token}')
        
        response = api_client.delete(f'/api/targets/{target.id}/')
        assert response.status_code == status.HTTP_204_NO_CONTENT
        assert not Target.objects.filter(id=target.id).exists()
    
    def test_delete_nonexistent_target(self, api_client, user):
        """Видалення неіснуючого target"""
        login_response = api_client.post(reverse('token_obtain_pair'), 
                                       {'username': 'adminuser', 'password': '1234'}, 
                                       format='json')
        token = login_response.data['access']
        api_client.credentials(HTTP_AUTHORIZATION=f'Bearer {token}')
        
        response = api_client.delete('/api/targets/999/')
        assert response.status_code == status.HTTP_404_NOT_FOUND