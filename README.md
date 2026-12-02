# Sistema de Gerenciamento de Biblioteca Universitária

Atividade prática da disciplina **Paradigmas de Linguagens de Programação** — integração entre Programação Orientada a Objetos (POO) e Programação Funcional (PF).

## Disciplina

- Professor: **Thiago Rodrigues Medeiros**
- Paradigmas de Linguagens de Programação - A (Not) UNIPÊ

## Integrantes

- Leonardo Felipe Silva Costa
- Caio Lima da Cunha Fragoso
- Allan Henrique Rodrigo de Meireles

## Linguagem

- Python 3.8 ou superior
- Somente biblioteca padrão (`datetime`, `functools`, `unittest`); nenhuma instalação adicional é necessária
- Dados mantidos em memória, sem banco de dados

## Como executar

Na pasta raiz do projeto:

```bash
python main.py
```

O `main.py` cria uma biblioteca de demonstração (6 livros, 3 usuários, 5 empréstimos, 1 devolução) e exibe: consultas, filtragem por categoria, recusa de empréstimo duplicado, relatório de multas, estatísticas e a comparação entre as versões imperativa e funcional. A data de referência usada na demonstração é 25/11/2026.

Para executar os testes automatizados:

```bash
python -m unittest discover -s tests -v
```

No Windows, se `python` não for reconhecido, use `py` no lugar.

## Estrutura do projeto

```
sistema-biblioteca/
├── main.py                        Demonstração do sistema
├── sistema_biblioteca/
│   ├── livro.py                   Classe Livro
│   ├── usuario.py                 Classe Usuario
│   ├── emprestimo.py              Classe Emprestimo
│   ├── biblioteca.py              Classe Biblioteca (operações com estado)
│   ├── funcoes.py                 Funções puras (filter, map, reduce)
│   ├── paradigmas.py              Versões imperativa e funcional
│   └── apresentacao.py            Exibição em tela (operações impuras)
└── tests/
    ├── test_modelos.py
    ├── test_funcoes.py
    └── test_biblioteca.py
```

## Funcionalidades

- Cadastro e consulta de livros e usuários, com recusa de identificadores duplicados
- Registro de empréstimos, com verificação de usuário cadastrado, livro cadastrado, disponibilidade e validade das datas
- Registro de devoluções, preservando o histórico do empréstimo
- Verificação de disponibilidade a partir dos empréstimos ativos
- Identificação de empréstimos atrasados em relação a uma data de referência
- Cálculo de multa de R$ 2,00 por dia de atraso
- Relatório de multas com `filter`, `map` e `reduce`
- Estatísticas: livros por categoria, empréstimos por usuário, empréstimos ativos, empréstimos ativos em atraso e valor total das multas
- Comparação entre implementação imperativa e funcional do total de multas

## Modelagem orientada a objetos

| Classe | Atributos | Métodos | Responsabilidade |
|---|---|---|---|
| `Livro` | identificador, titulo, autor, categoria | `consultar_dados()` | Representar um exemplar físico do acervo |
| `Usuario` | identificador, nome, matricula | `consultar_dados()` | Representar uma pessoa cadastrada |
| `Emprestimo` | identificador, livro, usuario, data_emprestimo, data_prevista_devolucao, data_efetiva_devolucao | `verificar_atraso(data_referencia)`, `calcular_multa(data_referencia)`, `registrar_devolucao(data)` | Registrar a retirada e acompanhar suas datas e situação |
| `Biblioteca` | livros, usuarios, emprestimos | `cadastrar_livro`, `cadastrar_usuario`, `consultar_livros`, `consultar_usuarios`, `consultar_emprestimos`, `verificar_disponibilidade`, `registrar_emprestimo`, `registrar_devolucao`, `gerar_relatorio_multas`, `gerar_estatisticas` | Administrar as coleções e coordenar as operações |

**Encapsulamento.** Os atributos são armazenados com o prefixo `_` (uso interno) e expostos apenas para leitura por meio de `@property`. As coleções da `Biblioteca` só são alteradas pelos métodos de cadastro e registro; os métodos de consulta devolvem uma tupla, que é uma cópia imutável da coleção.

**Relacionamentos.** Um `Usuario` pode ter zero ou muitos empréstimos; um `Livro` pode aparecer em zero ou muitos registros históricos de empréstimo; cada `Emprestimo` está associado a exatamente um livro e um usuário; a `Biblioteca` administra zero ou muitos livros, usuários e empréstimos. A regra de negócio impede que um mesmo livro tenha dois empréstimos ativos ao mesmo tempo.

## Programação funcional

### Funções puras (`sistema_biblioteca/funcoes.py`)

| Função | Operação | Descrição |
|---|---|---|
| `calcular_multa(dias_atraso, valor_diario)` | — | Multiplica os dias de atraso pelo valor diário |
| `calcular_dias_atraso(data_prevista, data_referencia)` | — | Dias corridos de atraso (nunca negativo) |
| `filtrar_livros_por_categoria(livros, categoria)` | `filter` | Nova coleção com os livros da categoria |
| `filtrar_emprestimos_atrasados(emprestimos, data_referencia)` | `filter` | Empréstimos ativos e atrasados |
| `calcular_multas(emprestimos_atrasados, data_referencia)` | `map` | Multa individual de cada empréstimo |
| `somar_multas(multas)` | `reduce` | Valor total das multas |
| `contar_livros_por_categoria(livros)` | `reduce` | Estatística por categoria |
| `contar_emprestimos_por_usuario(emprestimos)` | `reduce` | Estatística por usuário |
| `contar_emprestimos_ativos(emprestimos)` | `reduce` | Quantidade de empréstimos ativos |
| `contar_emprestimos_atrasados(emprestimos, data_referencia)` | `filter` | Quantidade de empréstimos ativos em atraso |

Essas funções recebem explicitamente todos os dados de que precisam, não leem estado global mutável e não alteram o que recebem. Para as mesmas entradas, produzem sempre a mesma saída (transparência referencial): `calcular_multa(5, 2.0)` pode ser substituída por `10.0` sem alterar o programa.

### Operações impuras

- `Biblioteca.cadastrar_livro`, `cadastrar_usuario`, `registrar_emprestimo` e `registrar_devolucao`: alteram o estado da biblioteca.
- `Emprestimo.registrar_devolucao`: altera a data efetiva de devolução do empréstimo.
- `Biblioteca.consultar_emprestimos`: não altera nada, mas depende do estado interno da biblioteca.
- `exibir_relatorio` e `exibir_estatisticas`: produzem saída externa (tela).

### Fluxo do relatório de multas

```
Biblioteca.consultar_emprestimos()      impura (estado interno)    → cópia dos empréstimos
        ↓
filtrar_emprestimos_atrasados()         pura · filter              → empréstimos ativos e atrasados
        ↓
calcular_multas()                       pura · map                 → multas individuais
        ↓
somar_multas()                          pura · reduce              → valor total
        ↓
exibir_relatorio()                      impura (saída em tela)     → relatório exibido
```

A data de referência é recebida como parâmetro por `gerar_relatorio_multas(data_referencia)` e repassada à filtragem e ao cálculo das multas. A multa diária é fixa em R$ 2,00 (`VALOR_MULTA_DIARIA`).

### Imutabilidade

As consultas devolvem tuplas; `filter`, `map` e `reduce` produzem novas estruturas; as estatísticas por categoria e por usuário constroem um novo dicionário a cada passo do `reduce` (`{**contagem, chave: valor}`), sem alterar o acumulador anterior. Os testes verificam que as coleções e os objetos recebidos permanecem iguais após o processamento.

### Comparação entre paradigmas (`sistema_biblioteca/paradigmas.py`)

O total de multas é calculado de duas formas:

- `calcular_total_multas_imperativo`: laço `for`, condicional `if` e acumulador modificado a cada iteração.
- `calcular_total_multas_funcional`: `filter` → `map` → `reduce`, sem variável modificada.

As duas produzem o mesmo resultado para as mesmas entradas, o que é verificado em `tests/test_biblioteca.py` e exibido pelo `main.py`.

## Decisões de modelagem

- Cada livro cadastrado é um exemplar único.
- A disponibilidade não é armazenada no livro; é calculada a partir dos empréstimos ativos, evitando informação duplicada e inconsistente.
- O atraso é contado em dias corridos. Se a data de referência for igual à data prevista, ainda não há atraso.
- O relatório considera apenas empréstimos ativos e atrasados; empréstimos devolvidos não geram multa no relatório.

## Limitação conhecida

O sistema é executado em uma única linha de execução. Em um ambiente com acessos simultâneos, dois pedidos de empréstimo do mesmo livro poderiam passar pela verificação de disponibilidade ao mesmo tempo (condição de corrida). Funções puras e imutabilidade não resolvem esse problema; seria necessário tornar a verificação e o registro uma operação atômica, por exemplo com `threading.Lock` ou com transações em banco de dados.