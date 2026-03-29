def filtrar_livros(livros, criterios):
    # Implementação inicial simples (Green) focada apenas em passar no teste atual
    livros_filtrados = []
    for livro in livros:
        if livro.get("categoria") == criterios.get("categoria"):
            livros_filtrados.append(livro)

    return livros_filtrados