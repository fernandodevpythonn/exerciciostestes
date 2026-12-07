import pytest
from models.aluno import Aluno
from models.curso import Curso

@pytest.fixture
def aluno():
  return Aluno("Roberto",8.5)

@pytest.fixture
def curso():
  return Curso("Python",40)