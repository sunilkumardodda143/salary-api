from app.salary import calculate_net_salary

def test_india_salary():
    assert calculate_net_salary(1000, "India") == 800