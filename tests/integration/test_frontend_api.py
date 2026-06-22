from fastapi.testclient import TestClient


def test_frontend_returns_index_html(client: TestClient) -> None:
    response = client.get("/")

    assert response.status_code == 200
    assert "text/html" in response.headers.get("content-type", "")
    assert "Подбор займов" in response.text
    assert "fetch" in response.text


def test_frontend_returns_index_html_by_slug(client: TestClient) -> None:
    response = client.get("/demo")

    assert response.status_code == 200
    assert "text/html" in response.headers.get("content-type", "")
    assert "Подбор займов" in response.text
