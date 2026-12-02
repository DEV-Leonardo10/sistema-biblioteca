def formatar_moeda(valor):
    return f"R$ {valor:.2f}".replace(".", ",")


def formatar_data(data):
    return data.strftime("%d/%m/%Y")


def exibir_relatorio(data_referencia, emprestimos_atrasados, multas, total):
    print(f"Relatorio de multas - data de referencia: {formatar_data(data_referencia)}")
    print("-" * 64)
    if not emprestimos_atrasados:
        print("Nenhum emprestimo ativo em atraso.")
    for emprestimo, multa in zip(emprestimos_atrasados, multas):
        print(
            f"{emprestimo.identificador:<8}"
            f"{emprestimo.usuario.nome:<18}"
            f"{emprestimo.livro.titulo:<26}"
            f"{formatar_moeda(multa):>12}"
        )
    print("-" * 64)
    print(f"{'Total':<52}{formatar_moeda(total):>12}")


def exibir_estatisticas(estatisticas):
    print("Estatisticas da biblioteca")
    print("-" * 64)
    print("Livros por categoria:")
    for categoria, quantidade in estatisticas["livros_por_categoria"].items():
        print(f"  {categoria}: {quantidade}")
    print("Emprestimos por usuario:")
    for nome, quantidade in estatisticas["emprestimos_por_usuario"].items():
        print(f"  {nome}: {quantidade}")
    print(f"Emprestimos ativos: {estatisticas['emprestimos_ativos']}")
    print(f"Emprestimos ativos em atraso: {estatisticas['emprestimos_atrasados']}")
    print(f"Valor total das multas: {formatar_moeda(estatisticas['total_multas'])}")
