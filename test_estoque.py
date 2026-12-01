import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import estoque

class TestEstoque(unittest.TestCase):
    def test_localizar(self):
        self.assertEqual(estoque.localizar([{'codigo': 1}], 1), {'codigo': 1})
        self.assertIsNone(estoque.localizar([], 2))

    def test_persistencia(self):
        with tempfile.TemporaryDirectory() as pasta:
            with patch.object(estoque, 'ARQUIVO', Path(pasta) / 'dados.json'):
                itens = [{'codigo': 10, 'nome': 'Caderno', 'quantidade': 4}]
                estoque.salvar(itens)
                self.assertEqual(estoque.carregar(), itens)

    def test_cadastro_duplicado(self):
        itens = [{'codigo': 1, 'nome': 'Lápis', 'quantidade': 2}]
        with patch('builtins.input', return_value='1'):
            estoque.cadastrar(itens)
        self.assertEqual(len(itens), 1)

    def test_estoque_baixo(self):
        itens = [{'codigo': 1, 'nome': 'Lápis', 'quantidade': 2}, {'codigo': 2, 'nome': 'Papel', 'quantidade': 8}]
        with patch('builtins.input', return_value='3'), patch.object(estoque, 'listar') as listar:
            estoque.baixo_estoque(itens)
        self.assertEqual(listar.call_args.args[0], [itens[0]])

if __name__ == '__main__':
    unittest.main()
