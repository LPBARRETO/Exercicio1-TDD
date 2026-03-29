def filtrar_livros(livros, criterios):
    if not livros or not criterios:
        return []

    return [
        livro for livro in livros
        if all(livro.get(chave) == valor for chave, valor in criterios.items())
    ]