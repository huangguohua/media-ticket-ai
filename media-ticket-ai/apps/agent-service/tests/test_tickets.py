import os
import sys
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

import main
from unittest.mock import patch

class DummyResponse:
    def __init__(self, json_data, status_code=200):
        self._json = json_data
        self.status_code = status_code
    def json(self):
        return self._json


def test_create_ticket(monkeypatch):
    app = main.app
    with app.test_client() as client:
        with patch('main.requests.post', return_value=DummyResponse({'id':1})) as mock_post:
            resp = client.post('/tickets', json={'title':'t','description':'d'})
            assert resp.status_code == 200
            assert resp.get_json()['id'] == 1
            assert mock_post.called
