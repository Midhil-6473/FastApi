import pytest


def test_start():
    assert 1 == 1
    assert 2 < 4

def test_instance():
    assert isinstance("Hello", str)
    assert isinstance(123, int)

def test_boolean():
    validate = True
    assert validate is True
    assert validate is not False

def test_type():
    assert type("Hello") == str
    assert type(123) == int

def test_greater_less():
    assert 5 > 3
    assert 2 < 4

def test_list():
    my_list = [1, 2, 3]
    my_list2 = ["Hello", "World", 123]
    assert len(my_list) == 3
    assert my_list[0] == 1
    assert my_list2[1] == "World"
    assert my_list2[-1] == 123

class student:
    def __init__(self,name,age):
        self.name = name
        self.age = age
def test_class():
    student1 = student("John", 20)
    assert student1.name == "John"
    assert student1.age == 20            

@pytest.fixture
def setup_data():
    return student("Alice", 25)

def test_fixture(setup_data):
    assert setup_data.name == "Alice"
    assert setup_data.age == 25 
