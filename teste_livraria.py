import unittest

# Importei função que AINDA NÃO EXISTE (o teste vai falhar)
from livraria import filtrar_livros


class TestFiltroLivros(unittest.TestCase):

    def setUp(self):
        # Preparando o nosso mock de dados antes de cada teste
        self.estoque_mock = [
            {"id": 1, "titulo": "Clean Code", "categoria": "Tecnologia", "disponivel": True},
            {"id": 2, "titulo": "1984", "categoria": "Ficção", "disponivel": False},
            {"id": 3, "titulo": "O Senhor dos Anéis", "categoria": "Ficção", "disponivel": True},
            {"id": 4, "titulo": "Refactoring", "categoria": "Tecnologia", "disponivel": True}
        ]

    def test_deve_retornar_apenas_livros_de_ficcao(self):
        criterios = {"categoria": "Ficção"}
        resultado = filtrar_livros(self.estoque_mock, criterios)

        # Espero que retorne 2 livros
        self.assertEqual(len(resultado), 2)
        # Espero que o primeiro livro da lista filtrada seja 1984
        self.assertEqual(resultado[0]["titulo"], "1984")


if __name__ == '__main__':
    unittest.main()


    def test_deve_retornar_livros_tecnologia_disponiveis(self):
        criterios = {"categoria": "Tecnologia", "disponivel": True}
        resultado = filtrar_livros(self.estoque_mock, criterios)

        # Deve retornar 2 livros (Clean Code e Refactoring)
        self.assertEqual(len(resultado), 2)

        # Garante que todos os livros retornados estão realmente disponíveis
        todos_disponiveis = all(livro["disponivel"] for livro in resultado)
        self.assertTrue(todos_disponiveis)