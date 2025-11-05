from http import HTTPStatus

from fastapi.testclient import TestClient

from todo_list_api.app import app


def test_root_ola_mundo():
    client = TestClient(app)

    response = client.get('/')

    assert response.json() == {'message': 'Olá mundo!'}
    assert response.status_code == HTTPStatus.OK
