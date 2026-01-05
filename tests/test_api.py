from fastapi.testclient import TestClient
from src.api.main import app
import pytest

client = TestClient(app)

def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert "status" in response.json()

# We skip the prediction test in CI if model isn't trained, but for local dev it's fine.
# In a real setup, we'd mock the model.
def test_predict_endpoint_structure():
    # This test just checks if the endpoint accepts the correct schema
    # The actual prediction might fail if model isn't loaded (503)
    # But validation errors (422) means schema mismatch.
    
    payload = {
        "credit_score": 600,
        "geography": "France",
        "gender": "Male",
        "age": 40,
        "tenure": 3,
        "balance": 60000.0,
        "num_of_products": 2,
        "has_cr_card": 1,
        "is_active_member": 1,
        "estimated_salary": 50000.0
    }
    
    response = client.post("/predict", json=payload)
    
    # If model is loaded, it's 200. If not, it's 503.
    # Either way, it shouldn't be 422 (validation error) or 500 (crash)
    assert response.status_code in [200, 503]
    
    if response.status_code == 200:
        data = response.json()
        assert "churn_probability" in data
        assert "will_churn" in data
