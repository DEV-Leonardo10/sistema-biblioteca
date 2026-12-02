from datetime import date

from sistema_biblioteca import funcoes
from sistema_biblioteca.apresentacao import (
    exibir_estatisticas,
    exibir_relatorio,
    formatar_data,
    formatar_moeda,
)
from sistema_biblioteca.biblioteca import Biblioteca
from sistema_biblioteca.emprestimo import Emprestimo
from sistema_biblioteca.livro import Livro
from sistema_biblioteca.paradigmas import (
    calcular_total_multas_funcional,
    calcular_total_multas_imperativo,
)
from sistema_biblioteca.usuario import Usuario


def montar_biblioteca():
    biblioteca = Biblioteca()

    livros = (
        Livro("L001", "Codigo Limpo", "Robert C. Martin", "Computacao"),
        Livro("L002", "Estruturas de Dados", "Nivio Ziviani", "Computacao"),
        Livro("L003", "Python Fluente", "Luciano Ramalho", "Computacao"),
        Livro("L004", "Arquivistica Basica", "Heloisa Bellotto", "Arquivologia"),
        Livro("L005", "Calculo Volume 1", "James Stewart", "Matematica"),
        Livro("L006", "Algebra Linear", "Jose Luiz Boldrini", "Matematica"),
    )
    for livro in livros:
        biblioteca.cadastrar_livro(livro)

    usuarios = (
        Usuario("U001", "Ana Souza", "20260001"),
        Usuario("U002", "Bruno Lima", "20260002"),
        Usuario("U003", "Carla Mendes", "20260003"),
    )
    for usuario in usuarios:
        biblioteca.cadastrar_usuario(usuario)

    emprestimos = (
        Emprestimo("EMP001", livros[0], usuarios[0], date(2026, 11, 9), date(2026, 11, 23)),
        Emprestimo("EMP002", livros[3], usuarios[1], date(2026, 11, 6), date(2026, 11, 20)),
        Emprestimo("EMP003", livros[4], usuarios[0], date(2026, 11, 8), date(2026, 11, 22)),
        Emprestimo("EMP004", livros[1], usuarios[2], date(2026, 11, 16), date(2026, 11, 30)),
        Emprestimo("EMP005", livros[2], usuarios[1], date(2026, 11, 1), date(2026, 11, 15)),
    )
    for emprestimo in emprestimos:
        biblioteca.registrar_emprestimo(emprestimo)

    biblioteca.registrar_devolucao(emprestimos[4], date(2026, 11, 18))

    return biblioteca


def demonstrar_consultas(biblioteca):
    print("Livros cadastrados")
    print("-" * 64)
    for livro in biblioteca.consultar_livros():
        situacao = "disponivel" if biblioteca.verificar_disponibilidade(livro) else "emprestado"
        dados = livro.consultar_dados()
        print(f"{dados['identificador']:<6}{dados['titulo']:<26}{dados['categoria']:<14}{situacao}")
    print()

    print("Usuarios cadastrados")
    print("-" * 64)
    for usuario in biblioteca.consultar_usuarios():
        dados = usuario.consultar_dados()
        print(f"{dados['identificador']:<6}{dados['nome']:<18}matricula {dados['matricula']}")
    print()


def demonstrar_filtragem_e_imutabilidade(biblioteca):
    acervo = biblioteca.consultar_livros()
    computacao = funcoes.filtrar_livros_por_categoria(acervo, "Computacao")
    print("Filtragem por categoria (Computacao)")
    print("-" * 64)
    for livro in computacao:
        print(f"{livro.identificador:<6}{livro.titulo}")
    print(f"Livros no acervo original apos a filtragem: {len(acervo)}")
    print(f"Livros na nova colecao filtrada: {len(computacao)}")
    print()


def demonstrar_regras_de_negocio(biblioteca):
    print("Regras de negocio")
    print("-" * 64)
    livro_emprestado = biblioteca.consultar_livros()[0]
    outro_usuario = biblioteca.consultar_usuarios()[2]
    tentativa = Emprestimo(
        "EMP006", livro_emprestado, outro_usuario, date(2026, 11, 24), date(2026, 12, 8)
    )
    try:
        biblioteca.registrar_emprestimo(tentativa)
    except ValueError as erro:
        print(f"Emprestimo EMP006 recusado: {erro}")

    devolvido = biblioteca.consultar_emprestimos()[4]
    print(
        f"{devolvido.identificador} devolvido em {formatar_data(devolvido.data_efetiva_devolucao)}; "
        f"livro {devolvido.livro.titulo} disponivel: "
        f"{biblioteca.verificar_disponibilidade(devolvido.livro)}"
    )
    print(
        f"Multa pura calcular_multa(5, 2.0) = {formatar_moeda(funcoes.calcular_multa(5, 2.0))}"
    )
    print()


def demonstrar_paradigmas(biblioteca, data_referencia):
    emprestimos = biblioteca.consultar_emprestimos()
    imperativo = calcular_total_multas_imperativo(emprestimos, data_referencia)
    funcional = calcular_total_multas_funcional(emprestimos, data_referencia)
    print("Comparacao entre paradigmas (total de multas)")
    print("-" * 64)
    print(f"Versao imperativa: {formatar_moeda(imperativo)}")
    print(f"Versao funcional:  {formatar_moeda(funcional)}")
    print(f"Resultados equivalentes: {imperativo == funcional}")
    print()


def main():
    data_referencia = date(2026, 11, 25)
    biblioteca = montar_biblioteca()

    demonstrar_consultas(biblioteca)
    demonstrar_filtragem_e_imutabilidade(biblioteca)
    demonstrar_regras_de_negocio(biblioteca)

    relatorio = biblioteca.gerar_relatorio_multas(data_referencia)
    exibir_relatorio(
        relatorio["data_referencia"],
        relatorio["emprestimos_atrasados"],
        relatorio["multas"],
        relatorio["total"],
    )
    print()

    exibir_estatisticas(biblioteca.gerar_estatisticas(data_referencia))
    print()

    demonstrar_paradigmas(biblioteca, data_referencia)


if __name__ == "__main__":
    main()
