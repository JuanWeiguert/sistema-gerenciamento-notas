# Sistema de Gerenciamento de Notas

Sistema desenvolvido em Python para gerenciamento acadêmico de alunos, notas e desempenho escolar, com foco em organização do código, validação de dados, persistência e qualidade de software.

O projeto implementa operações de gerenciamento de alunos e utiliza testes automatizados com **Pytest** para verificar regras de negócio, validar comportamentos e reduzir possíveis falhas.

## Objetivos do projeto

- Desenvolver uma aplicação funcional utilizando Python.
- Aplicar princípios de organização e separação de responsabilidades.
- Implementar validações e tratamento de exceções.
- Trabalhar com persistência de dados em arquivos JSON.
- Aplicar testes automatizados para verificar a qualidade e confiabilidade do software.

## Funcionalidades

### Gerenciamento de alunos

- Cadastro de alunos com três notas.
- Consulta de alunos pelo nome.
- Remoção de alunos cadastrados.
- Atualização de notas.
- Prevenção de cadastros duplicados.

### Consultas e relatórios

- Cálculo da média geral da turma.
- Identificação dos melhores alunos.
- Contagem de alunos por situação acadêmica.
- Ordenação de alunos por média.
- Busca de alunos pela média.

### Validações e integridade dos dados

- Validação de nomes e notas.
- Restrição de notas entre 0 e 10.
- Aceitação de notas com até uma casa decimal.
- Tratamento de entradas inválidas.
- Busca de nomes sem diferenciação entre letras maiúsculas, minúsculas e acentos.

### Persistência de dados

- Armazenamento dos registros em arquivos JSON.
- Carregamento dos dados ao iniciar a aplicação.
- Salvamento dos dados ao encerrar o programa.

## Tecnologias utilizadas

| Tecnologia | Aplicação |
|---|---|
| Python | Desenvolvimento da aplicação e regras de negócio |
| Pytest | Testes automatizados |
| JSON | Persistência de dados |
| Git | Controle de versão |
| GitHub | Hospedagem e gerenciamento do repositório |

## Estrutura do projeto

```text
sistema-gerenciamento-notas/
│
├── aluno.py
├── arquivo.py
├── main.py
├── test_aluno.py
├── test_arquivo.py
├── .gitignore
└── README.md
```

### Responsabilidades dos módulos

- **aluno.py:** contém as regras de negócio, validações, cálculos e operações relacionadas aos alunos.
- **arquivo.py:** responsável pela leitura e gravação dos dados em JSON.
- **main.py:** implementa a interface de interação pelo terminal e o menu principal.
- **test_aluno.py:** reúne os testes automatizados das regras de negócio.
- **test_arquivo.py:** reúne os testes automatizados das operações de persistência.

## Como executar o projeto

### 1. Pré-requisitos

- Python instalado.
- Git instalado.
- Terminal ou editor de código, como Visual Studio Code.

### 2. Clonar o repositório

```bash
git clone https://github.com/JuanWeiguert/sistema-gerenciamento-notas.git
```

### 3. Acessar a pasta

```bash
cd sistema-gerenciamento-notas
```

### 4. Criar um ambiente virtual

```bash
python -m venv .venv
```

Ativação no Windows:

```powershell
.venv\Scripts\activate
```

### 5. Instalar a dependência de testes

```bash
python -m pip install pytest
```

### 6. Executar a aplicação

```bash
python main.py
```

## Testes automatizados

O projeto utiliza Pytest para verificar o comportamento das funcionalidades implementadas.

Os testes contemplam:

- Validação de nomes e notas.
- Cadastro e busca de alunos.
- Prevenção de duplicidade.
- Atualização e remoção de registros.
- Cálculo de médias e classificação acadêmica.
- Ordenação e consultas.
- Tratamento de listas vazias.
- Persistência e recuperação de dados JSON.
- Casos de entradas inválidas e situações excepcionais.

### Executar os testes

Para executar toda a suíte:

```bash
python -m pytest -v
```

Para executar somente os testes das regras de negócio:

```bash
python -m pytest -v test_aluno.py
```

Para executar somente os testes de persistência:

```bash
python -m pytest -v test_arquivo.py
```

### Resultados dos testes

**Último resultado informado: 91 testes aprovados.**

Os testes são utilizados para verificar as regras implementadas e identificar possíveis regressões durante a evolução do projeto.

## Qualidade de software

A qualidade do sistema é trabalhada por meio de:

- Testes automatizados.
- Validação de entradas.
- Tratamento de exceções.
- Verificação de regras de negócio.
- Testes de casos positivos, negativos e limites.
- Separação entre lógica de negócio, persistência e interface.

## Autor

**Juan Weiguert de Lima**

Estudante de Engenharia de Software, com interesse em Qualidade de Software (QA), testes automatizados e desenvolvimento de aplicações.

- [GitHub](https://github.com/JuanWeiguert)
- [Repositório do projeto](https://github.com/JuanWeiguert/sistema-gerenciamento-notas)

---

Projeto desenvolvido com finalidade acadêmica e prática, como parte do aprendizado em Engenharia de Software e qualidade de software.