import app as app_module
from unittest.mock import MagicMock, patch


def create_mock_database():
    connection = MagicMock()
    cursor = MagicMock()

    connection.__enter__.return_value = connection
    connection.cursor.return_value.__enter__.return_value = cursor

    return connection, cursor


def test_homepage():
    app_module.app.config["TESTING"] = True
    client = app_module.app.test_client()

    response = client.get("/")

    assert response.status_code == 200


def test_invalid_url():
    client = app_module.app.test_client()

    with patch("app.get_connection") as mock_db:
        response = client.post(
            "/shorten",
            data={"url": "google.com"}
        )

    assert response.status_code == 400
    mock_db.assert_not_called()


def test_shorten_valid_url():
    client = app_module.app.test_client()
    connection, cursor = create_mock_database()

    cursor.fetchone.return_value = None

    with patch("app.get_connection", return_value=connection):
        response = client.post(
            "/shorten",
            data={"url": "https://example.com"}
        )

    assert response.status_code == 200
    assert b"https://example.com" in response.data
    assert "INSERT INTO urls" in cursor.execute.call_args_list[-1].args[0]


def test_redirect():
    client = app_module.app.test_client()
    connection, cursor = create_mock_database()

    cursor.fetchone.return_value = ("https://example.com",)

    with patch("app.get_connection", return_value=connection):
        response = client.get("/abc123")

    assert response.status_code == 302
    assert response.location == "https://example.com"


def test_unknown_short_code():
    client = app_module.app.test_client()
    connection, cursor = create_mock_database()

    cursor.fetchone.return_value = None

    with patch("app.get_connection", return_value=connection):
        response = client.get("/unknown")

    assert response.status_code == 404
