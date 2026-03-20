def test_list_agents_authenticated(client, auth_headers):
    resp = client.get('/api/agents', headers=auth_headers)
    assert resp.status_code == 200
    assert 'agents' in resp.get_json()['data']


def test_list_agents_unauthenticated(client):
    resp = client.get('/api/agents')
    assert resp.status_code == 401


def test_create_agent(client, auth_headers):
    resp = client.post('/api/agents', headers=auth_headers, json={
        'name': 'Test Agent',
        'type': 'llm',
        'config': {'model': 'gpt-4'},
    })
    assert resp.status_code == 201
    agent = resp.get_json()['data']['agent']
    assert agent['name'] == 'Test Agent'
    assert agent['type'] == 'llm'
    assert agent['status'] == 'idle'


def test_create_agent_missing_type(client, auth_headers):
    resp = client.post('/api/agents', headers=auth_headers, json={'name': 'No Type'})
    assert resp.status_code == 400


def test_get_agent(client, auth_headers):
    create_resp = client.post('/api/agents', headers=auth_headers, json={
        'name': 'Get Test', 'type': 'embedding',
    })
    agent_id = create_resp.get_json()['data']['agent']['id']
    resp = client.get(f'/api/agents/{agent_id}', headers=auth_headers)
    assert resp.status_code == 200
    assert resp.get_json()['data']['agent']['id'] == agent_id


def test_get_agent_not_found(client, auth_headers):
    resp = client.get('/api/agents/nonexistent-id', headers=auth_headers)
    assert resp.status_code == 404


def test_update_agent_status(client, auth_headers):
    create_resp = client.post('/api/agents', headers=auth_headers, json={
        'name': 'Update Test', 'type': 'llm',
    })
    agent_id = create_resp.get_json()['data']['agent']['id']
    resp = client.patch(f'/api/agents/{agent_id}', headers=auth_headers, json={'status': 'active'})
    assert resp.status_code == 200
    assert resp.get_json()['data']['agent']['status'] == 'active'


def test_delete_agent(client, auth_headers):
    create_resp = client.post('/api/agents', headers=auth_headers, json={
        'name': 'Delete Test', 'type': 'llm',
    })
    agent_id = create_resp.get_json()['data']['agent']['id']
    resp = client.delete(f'/api/agents/{agent_id}', headers=auth_headers)
    assert resp.status_code == 200
    assert client.get(f'/api/agents/{agent_id}', headers=auth_headers).status_code == 404
