from src.data_generator import generate_contract_history
def test_data():
    assert len(generate_contract_history(20))==20
