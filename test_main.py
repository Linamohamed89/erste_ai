from fastapi.testclient import TestClient
from main import app


client=TestClient(app)

def test_read_item_success():
	response=client.get("/items/5")

	assert response.status_code==200
	assert response.json()=={"item_id":5,"message":"you want the nummber 5"}
