from aluno import Aluno
import pytest

@pytest.fixture
def aluno():
  return Aluno("Lucas",21,"ADS")

def test_aluno(aluno):
  assert aluno.nome == "Lucas"

