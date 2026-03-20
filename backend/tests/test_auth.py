def test_register_success(client):
    resp = client.post('/auth/register', json={
        'email': 'new@example.com',
        'password': 'securepass',
    })
    assert resp.status_code == 201
    data = resp.get_json()['data']
    assert 'access_token' in data
    assert data['user']['email'] == 'new@example.com'


def test_register_duplicate_email(client):
    client.post('/auth/register', json={'email': 'dup@example.com', 'password': 'pass1234'})
    resp = client.post('/auth/register', json={'email': 'dup@example.com', 'password': 'pass1234'})
    assert resp.status_code == 409


def test_register_missing_password(client):
    resp = client.post('/auth/register', json={'email': 'x@x.com'})
    assert resp.status_code == 400


def test_register_short_password(client):
    resp = client.post('/auth/register', json={'email': 'short@x.com', 'password': '123'})
    assert resp.status_code == 400


def test_login_success(client):
    client.post('/auth/register', json={'email': 'login@example.com', 'password': 'mypassword'})
    resp = client.post('/auth/login', json={'email': 'login@example.com', 'password': 'mypassword'})
    assert resp.status_code == 200
    assert 'access_token' in resp.get_json()['data']


def test_login_wrong_password(client):
    client.post('/auth/register', json={'email': 'wp@example.com', 'password': 'correctpass'})
    resp = client.post('/auth/login', json={'email': 'wp@example.com', 'password': 'wrongpass'})
    assert resp.status_code == 401


def test_login_unknown_email(client):
    resp = client.post('/auth/login', json={'email': 'ghost@example.com', 'password': 'pass'})
    assert resp.status_code == 401


def test_me_authenticated(client, auth_headers):
    resp = client.get('/auth/me', headers=auth_headers)
    assert resp.status_code == 200
    assert 'user' in resp.get_json()['data']


def test_me_unauthenticated(client):
    resp = client.get('/auth/me')
    assert resp.status_code == 401
