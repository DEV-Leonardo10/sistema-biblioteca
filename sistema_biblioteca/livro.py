class Livro:
    def __init__(self, identificador, titulo, autor, categoria):
        campos = (identificador, titulo, autor, categoria)
        if not all(isinstance(campo, str) and campo.strip() for campo in campos):
            raise ValueError("Todos os dados do livro devem ser textos preenchidos.")
        self._identificador = identificador
        self._titulo = titulo
        self._autor = autor
        self._categoria = categoria

    @property
    def identificador(self):
        return self._identificador

    @property
    def titulo(self):
        return self._titulo

    @property
    def autor(self):
        return self._autor

    @property
    def categoria(self):
        return self._categoria

    def consultar_dados(self):
        return {
            "identificador": self._identificador,
            "titulo": self._titulo,
            "autor": self._autor,
            "categoria": self._categoria,
        }

    def __repr__(self):
        return f"Livro({self._identificador!r}, {self._titulo!r})"
