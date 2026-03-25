import time

def test_end_to_end(simulator, api_client):
    device_id = "device_001"
    simulator.send_data(device_id, flow=50)
    time.sleep(2)

    response = api_client.get_device_data(device_id)
    assert response.status_code == 200
    assert response.json()["flow"] == 50
