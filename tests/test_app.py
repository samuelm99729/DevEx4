from app import add
def test_add():
    assert add(2, 3) == 5
    assert add(-1, 1) == 0

def test_addzero():
    assert add(2, 0) == 2
    assert add(-1, 0) == -1
