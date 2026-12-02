from functools import reduce


def calcular_total_multas_imperativo(emprestimos, data_referencia):
    total = 0.0
    for emprestimo in emprestimos:
        if emprestimo.verificar_atraso(data_referencia):
            total += emprestimo.calcular_multa(data_referencia)
    return total


def calcular_total_multas_funcional(emprestimos, data_referencia):
    atrasados = filter(
        lambda emprestimo: emprestimo.verificar_atraso(data_referencia), emprestimos
    )
    multas = map(lambda emprestimo: emprestimo.calcular_multa(data_referencia), atrasados)
    return reduce(lambda acumulador, multa: acumulador + multa, multas, 0.0)
