class Usuario:
    def __init__(self, identificador, nome, matricula):
        campos = (identificador, nome, matricula)
        if not all(isinstance(campo, str) and campo.strip() for campo in campos):
            raise ValueError("Todos os dados do usuario devem ser textos preenchidos.")
        self._identificador = identificador
        self._nome = nome
        self._matricula = matricula

    @property
    def identificador(self):
        return self._identificador

    @property
    def nome(self):
        return self._nome

    @property
    def matricula(self):
        return self._matricula

    def consultar_dados(self):
        return {
            "identificador": self._identificador,
            "nome": self._nome,
            "matricula": self._matricula,
        }

    def __repr__(self):
        return f"Usuario({self._identificador!r}, {self._nome!r})"
