from sistema_biblioteca import funcoes
from sistema_biblioteca.emprestimo import Emprestimo
from sistema_biblioteca.livro import Livro
from sistema_biblioteca.usuario import Usuario


class Biblioteca:
    def __init__(self):
        self._livros = []
        self._usuarios = []
        self._emprestimos = []

    def cadastrar_livro(self, livro):
        if not isinstance(livro, Livro):
            raise TypeError("Somente objetos Livro podem ser cadastrados.")
        if any(item.identificador == livro.identificador for item in self._livros):
            raise ValueError(f"Ja existe livro com o identificador {livro.identificador}.")
        self._livros.append(livro)

    def cadastrar_usuario(self, usuario):
        if not isinstance(usuario, Usuario):
            raise TypeError("Somente objetos Usuario podem ser cadastrados.")
        if any(item.identificador == usuario.identificador for item in self._usuarios):
            raise ValueError(
                f"Ja existe usuario com o identificador {usuario.identificador}."
            )
        if any(item.matricula == usuario.matricula for item in self._usuarios):
            raise ValueError(f"Ja existe usuario com a matricula {usuario.matricula}.")
        self._usuarios.append(usuario)

    def consultar_livros(self):
        return tuple(self._livros)

    def consultar_usuarios(self):
        return tuple(self._usuarios)

    def consultar_emprestimos(self):
        return tuple(self._emprestimos)

    def verificar_disponibilidade(self, livro):
        return not any(
            emprestimo.livro is livro and funcoes.esta_ativo(emprestimo)
            for emprestimo in self._emprestimos
        )

    def registrar_emprestimo(self, emprestimo):
        if not isinstance(emprestimo, Emprestimo):
            raise TypeError("Somente objetos Emprestimo podem ser registrados.")
        if any(
            item.identificador == emprestimo.identificador for item in self._emprestimos
        ):
            raise ValueError(
                f"Ja existe emprestimo com o identificador {emprestimo.identificador}."
            )
        if emprestimo.usuario not in self._usuarios:
            raise ValueError("O usuario do emprestimo nao esta cadastrado.")
        if emprestimo.livro not in self._livros:
            raise ValueError("O livro do emprestimo nao esta cadastrado.")
        if not funcoes.esta_ativo(emprestimo):
            raise ValueError("Nao e possivel registrar um emprestimo ja devolvido.")
        if not self.verificar_disponibilidade(emprestimo.livro):
            raise ValueError(
                f"O livro {emprestimo.livro.titulo} ja esta emprestado."
            )
        self._emprestimos.append(emprestimo)

    def registrar_devolucao(self, emprestimo, data):
        if emprestimo not in self._emprestimos:
            raise ValueError("O emprestimo informado nao esta registrado.")
        emprestimo.registrar_devolucao(data)

    def gerar_relatorio_multas(self, data_referencia):
        emprestimos = self.consultar_emprestimos()
        atrasados = funcoes.filtrar_emprestimos_atrasados(emprestimos, data_referencia)
        multas = funcoes.calcular_multas(atrasados, data_referencia)
        total = funcoes.somar_multas(multas)
        return {
            "data_referencia": data_referencia,
            "emprestimos_atrasados": atrasados,
            "multas": multas,
            "total": total,
        }

    def gerar_estatisticas(self, data_referencia):
        livros = self.consultar_livros()
        emprestimos = self.consultar_emprestimos()
        return {
            "livros_por_categoria": funcoes.contar_livros_por_categoria(livros),
            "emprestimos_por_usuario": funcoes.contar_emprestimos_por_usuario(
                emprestimos
            ),
            "emprestimos_ativos": funcoes.contar_emprestimos_ativos(emprestimos),
            "emprestimos_atrasados": funcoes.contar_emprestimos_atrasados(
                emprestimos, data_referencia
            ),
            "total_multas": funcoes.calcular_total_multas(emprestimos, data_referencia),
        }
