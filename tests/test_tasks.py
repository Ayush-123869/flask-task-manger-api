def test_create_task(client, auth_headers):
    response = client.post('/api/tasks/', headers=auth_headers, json={
        'title': 'Test Task',
        'description': 'This is a test task'
    })
    assert response.status_code == 201
    assert response.get_json()['success'] == True
    assert response.get_json()['data']['title'] == 'Test Task'

def test_create_task_validation_error(client, auth_headers):
    response = client.post('/api/tasks/', headers=auth_headers, json={
        'description': 'Missing title'
    })
    assert response.status_code == 400
    assert response.get_json()['success'] == False

def test_unauthorized_access(client):
    response = client.get('/api/tasks/')
    assert response.status_code == 401
    assert response.get_json()['success'] == False

def test_get_all_tasks(client, auth_headers):
    client.post('/api/tasks/', headers=auth_headers, json={
        'title': 'Test Task 1'
    })
    
    response = client.get('/api/tasks/', headers=auth_headers)
    assert response.status_code == 200
    data = response.get_json()['data']
    assert data['total'] == 1
    assert data['tasks'][0]['title'] == 'Test Task 1'

def test_update_task(client, auth_headers):
    create_response = client.post('/api/tasks/', headers=auth_headers, json={
        'title': 'Original Title'
    })
    task_id = create_response.get_json()['data']['id']
    
    update_response = client.put(f'/api/tasks/{task_id}', headers=auth_headers, json={
        'title': 'Updated Title',
        'completed': True
    })
    assert update_response.status_code == 200
    assert update_response.get_json()['data']['title'] == 'Updated Title'
    assert update_response.get_json()['data']['completed'] == True

def test_delete_task(client, auth_headers):
    create_response = client.post('/api/tasks/', headers=auth_headers, json={
        'title': 'To be deleted'
    })
    task_id = create_response.get_json()['data']['id']
    
    delete_response = client.delete(f'/api/tasks/{task_id}', headers=auth_headers)
    assert delete_response.status_code == 200
    
    get_response = client.get(f'/api/tasks/{task_id}', headers=auth_headers)
    assert get_response.status_code == 404
