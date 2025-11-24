from fastapi.testclient import TestClient


def test_calculation_crud_flow(client: TestClient):
    create_resp = client.post(
        "/calculations/",
        json={
            "expression": "1 + 2",
            "result": 3.0,
            "user_id": None,
        },
    )
    assert create_resp.status_code == 201
    calc = create_resp.json()
    calc_id = calc["id"]

    list_resp = client.get("/calculations/")
    assert list_resp.status_code == 200
    data = list_resp.json()
    assert any(c["id"] == calc_id for c in data)

    read_resp = client.get(f"/calculations/{calc_id}")
    assert read_resp.status_code == 200
    assert read_resp.json()["id"] == calc_id

    update_resp = client.put(
        f"/calculations/{calc_id}",
        json={
            "expression": "2 * 5",
            "result": 10.0,
            "user_id": None,
        },
    )
    assert update_resp.status_code == 200
    updated = update_resp.json()
    assert updated["expression"] == "2 * 5"
    assert updated["result"] == 10.0

    delete_resp = client.delete(f"/calculations/{calc_id}")
    assert delete_resp.status_code == 200
    assert delete_resp.json()["detail"] == "Calculation deleted"


    read_again = client.get(f"/calculations/{calc_id}")
    assert read_again.status_code == 404


def test_invalid_calculation_data(client: TestClient):
    resp = client.post(
        "/calculations/",
        json={
            "expression": "invalid",
            "result": "not-a-float",
            "user_id": None,
        },
    )
    assert resp.status_code == 422
