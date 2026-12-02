from functools import reduce

VALOR_MULTA_DIARIA = 2.0


def calcular_multa(dias_atraso, valor_diario):
    return dias_atraso * valor_diario


def calcular_dias_atraso(data_prevista_devolucao, data_referencia):
    return max((data_referencia - data_prevista_devolucao).days, 0)


def esta_ativo(emprestimo):
    return emprestimo.data_efetiva_devolucao is None


def filtrar_livros_por_categoria(livros, categoria):
    return tuple(filter(lambda livro: livro.categoria == categoria, livros))


def filtrar_emprestimos_atrasados(emprestimos, data_referencia):
    return tuple(
        filter(
            lambda emprestimo: emprestimo.verificar_atraso(data_referencia),
            emprestimos,
        )
    )


def calcular_multas(emprestimos_atrasados, data_referencia):
    return tuple(
        map(
            lambda emprestimo: emprestimo.calcular_multa(data_referencia),
            emprestimos_atrasados,
        )
    )


def somar_multas(multas):
    return reduce(lambda acumulador, multa: acumulador + multa, multas, 0.0)


def calcular_total_multas(emprestimos, data_referencia):
    atrasados = filtrar_emprestimos_atrasados(emprestimos, data_referencia)
    return somar_multas(calcular_multas(atrasados, data_referencia))


def contar_livros_por_categoria(livros):
    return reduce(
        lambda contagem, livro: {
            **contagem,
            livro.categoria: contagem.get(livro.categoria, 0) + 1,
        },
        livros,
        {},
    )


def contar_emprestimos_por_usuario(emprestimos):
    return reduce(
        lambda contagem, emprestimo: {
            **contagem,
            emprestimo.usuario.nome: contagem.get(emprestimo.usuario.nome, 0) + 1,
        },
        emprestimos,
        {},
    )


def contar_emprestimos_ativos(emprestimos):
    return reduce(
        lambda total, emprestimo: total + (1 if esta_ativo(emprestimo) else 0),
        emprestimos,
        0,
    )


def contar_emprestimos_atrasados(emprestimos, data_referencia):
    return len(filtrar_emprestimos_atrasados(emprestimos, data_referencia))
