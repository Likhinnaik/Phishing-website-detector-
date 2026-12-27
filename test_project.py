"""Run with: pytest"""
import pytest

from app import create_app
from fuzzy_logic import fuzzy_score, ramp, risk_label
from url_features import extract_features, predict, train


@pytest.fixture
def client():
    return create_app().test_client()


def test_features():
    f = extract_features("http://192.168.0.1/login")
    assert f["has_ip_host"] == 1
    assert f["uses_https"] == 0
    assert f["suspicious_words"] == 1


def test_malformed_url_does_not_crash():
    assert extract_features("http://[bad")["host_length"] == 0


def test_ramp():
    assert [ramp(x, 0, 10) for x in (-5, 5, 20)] == [0, 0.5, 1]


def test_fuzzy_ranks_risky_above_safe():
    safe = fuzzy_score("https://example.com")
    risky = fuzzy_score("http://192.168.0.1/secure-login/verify")
    assert 0 <= safe < risky <= 1


@pytest.mark.parametrize("score,label", [(0.1, "low"), (0.4, "medium"), (0.7, "high")])
def test_labels(score, label):
    assert risk_label(score) == label


def test_train_and_predict(tmp_path):
    data, model = tmp_path / "d.csv", tmp_path / "m.joblib"
    rows = ["url,label"]
    for i in range(20):
        rows += [f"https://site{i}.com,0", f"http://10.0.0.{i}/verify-login,1"]
    data.write_text("\n".join(rows))
    train(data, model)
    assert predict(model, "http://10.0.0.99/verify-login") > 0.5
    response = create_app(model).test_client().post(
        "/api/check", json={"url": "https://site99.com"})
    assert response.get_json()["ml_score"] < 0.5


def test_page_and_form(client):
    assert client.get("/").status_code == 200
    response = client.post("/", data={"url": "<script>x</script>"})
    assert response.status_code == 200
    assert b"<script>" not in response.data


@pytest.mark.parametrize("body", [{}, {"url": ""}, {"url": 5}, [1], {"url": "a" * 3000}])
def test_api_rejects_bad_input(client, body):
    assert client.post("/api/check", json=body).status_code == 400
