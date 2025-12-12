
import pytest
from database import Database, SingletonMeta
from datatype import Integer, String, Date
from table import Column

@pytest.fixture
def clean_database():
    """Фікстура для очищення Singleton перед кожним тестом."""
    SingletonMeta._instances.clear()
    return Database("test_db_unit")

def test_integer_validation_success():
    assert Integer().validate(123) is True

def test_integer_validation_failure():
    with pytest.raises(ValueError, match="Expected int"):
        Integer().validate("123")

def test_string_validation_success():
    s5 = String(5)
    assert s5.validate("hello") is True

def test_string_validation_length_failure():
    s5 = String(5)
    with pytest.raises(ValueError, match="exceeds max length"):
        s5.validate("longer string")

def test_date_validation_format_success():
    assert Date().validate("31-12-2023") is True

def test_date_validation_format_failure():
    d = Date()
    with pytest.raises(ValueError, match="must be DD-MM-YYYY"):
        d.validate("2023-12-31")
    with pytest.raises(ValueError, match="must be DD-MM-YYYY"):
        d.validate("1/1/2023")


def test_column_nullable_ok():
    column = Column("test_col", Integer(), nullable_=True, primary_key_=False)
    assert column.validate(None) is True

def test_column_non_nullable_violation():
    column = Column("test_col", Integer(), nullable_=False, primary_key_=False)
    with pytest.raises(ValueError, match="не можуть бути порожніми"):
        column.validate(None)

def test_column_type_delegation():
    column = Column("age", Integer(), nullable_=False, primary_key_=False)
    with pytest.raises(ValueError, match="Expected int"):
        column.validate("twenty")


def test_database_is_singleton(clean_database):
    db1 = clean_database
    db2 = Database("test2")
    
    assert db1 is db2
    
    assert db1.name == "test_db_unit"
    assert db2.name == "test_db_unit"