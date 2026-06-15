import pytest
import json
from app import app, distances

@pytest.fixture()
def client():
    app.config["TESTING"] = True
    distances.clear()
    yield app.test_client()

# --- Tests GET / ---
def test_home_get(client):
    response = client.get('/')
    assert response.status_code == 200

# --- Tests POST / ---
def test_home_post_valid(client):
    response = client.post('/', data={'apoint': '2,5', 'bpoint': '1,6'})
    assert response.status_code == 200

# --- Tests GET /api/distances ---
def test_api_distances_empty(client):
    response = client.get('/api/distances')
    result = json.loads(response.data)
    assert result == []

def test_api_distances_after_calculation(client):
    client.post('/api/distance', json={'start_point': '2,5', 'end_point': '1,6'})
    response = client.get('/api/distances')
    result = json.loads(response.data)
    assert len(result) == 1
    assert 'result_distance' in result[0]

# --- Tests POST /api/distance ---
def test_api_distance_valid(client):
    response = client.post('/api/distance', json={'start_point': '2,5', 'end_point': '1,6'})
    result = json.loads(response.data)
    assert response.status_code == 200
    assert 'result_distance' in result
    assert round(result['result_distance'], 4) == round((2**0.5), 4)

def test_api_distance_same_point(client):
    response = client.post('/api/distance', json={'start_point': '3,3', 'end_point': '3,3'})
    result = json.loads(response.data)
    assert result['result_distance'] == 0.0