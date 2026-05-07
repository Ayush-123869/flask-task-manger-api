def test_signup_success(client):
    response = client.post('/api/auth/signup', json={
        'username': 'newuser',
        'email': 'newuser@example.com',
        'password': 'newpassword123'
    })
    assert response.status_code == 201
    assert response.get_json()['success'] == True
    assert 'user' in response.get_json()['data']

def test_signup_missing_fields(client):
    response = client.post('/api/auth/signup', json={
        'username': 'missingemail'
    })
    assert response.status_code == 400
    assert response.get_json()['success'] == False
    assert 'error' in response.get_json()

def test_login_success(client, init_database):
    response = client.post('/api/auth/login', json={
        'email': 'test@example.com',
        'password': 'password123'
    })
    assert response.status_code == 200
    assert response.get_json()['success'] == True
    assert 'access_token' in response.get_json()['data']

def test_login_invalid_credentials(client, init_database):
    response = client.post('/api/auth/login', json={
        'email': 'test@example.com',
        'password': 'wrongpassword'
    })
    assert response.status_code == 401
    assert response.get_json()['success'] == False
