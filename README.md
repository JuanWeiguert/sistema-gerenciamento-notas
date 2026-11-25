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
| pytest-cov | Análise da cobertura de código |
| pytest-gremlins | Execução de testes de mutação |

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

### 5. Instalar as dependência de testes

```bash
python -m pip install pytest pytest-cov pytest-gremlins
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

**Último resultado informado: 103 testes aprovados.**

Na execução mais recente, todos os 103 testes da suíte foram aprovados, verificando os comportamentos implementados e contribuindo para a identificação de possíveis regressões.

## Cobertura de código

A cobertura de código foi avaliada utilizando o **pytest-cov**, permitindo identificar quais instruções dos módulos monitorados foram executadas durante os testes.

### Executar a cobertura

```bash
python -m pytest --cov=aluno --cov=arquivo --cov-report=term-missing
```

### Resultados da cobertura

- **aluno.py:** 136 de 136 instruções executadas (100%).
- **arquivo.py:** 11 de 11 instruções executadas (100%).
- **Cobertura total:** 147 de 147 instruções executadas (100%).

O resultado demonstra que todas as instruções contabilizadas nos módulos avaliados foram executadas pela suíte de testes. Entretanto, a cobertura de código, isoladamente, não garante a ausência de defeitos.

## Testes de mutação

Além dos testes automatizados convencionais, o projeto utiliza **testes de mutação**, por meio da ferramenta **pytest-gremlins**, para avaliar a capacidade da suíte de testes de identificar alterações introduzidas intencionalmente no código.

A técnica consiste em gerar pequenas modificações no código-fonte, chamadas de mutantes, e verificar se os testes automatizados conseguem identificá-las.

- **Mutantes detectados (Zapped):** alterações identificadas pelos testes.
- **Mutantes sobreviventes (Survived):** alterações que não provocaram falhas na suíte de testes.

### Executar os testes de mutação

```bash
python -m pytest --gremlins --gremlin-targets=aluno.py,arquivo.py --gremlin-report=html --gremlin-report=json
```

### Resultados dos testes de mutação

Durante o desenvolvimento, foram realizadas avaliações para identificar oportunidades de melhoria na suíte de testes.

**Execução inicial:**
- Testes aprovados: 92.
- Mutantes gerados: 94.
- Mutantes detectados: 79.
- Mutantes sobreviventes: 15.
- Taxa de detecção: **84,04%**.

**Execução mais recente:**
- Testes aprovados: 103.
- Mutantes gerados: 94.
- Mutantes detectados: 94.
- Mutantes sobreviventes: 0.
- Taxa de detecção: **100%**.

A taxa de detecção é calculada pela seguinte fórmula:

```text
Taxa de detecção = (Mutantes detectados / Mutantes gerados) × 100
```

Após analisar os mutantes sobreviventes da execução inicial, foram aprimorados os casos de teste, incluindo verificações de limites, validação de entradas, tratamento de exceções e persistência de dados JSON.

Na execução mais recente, todos os mutantes gerados foram detectados pela suíte de testes.

**Observação:** as duas avaliações foram realizadas utilizando a ferramenta pytest-gremlins, com os mesmos módulos como alvo (aluno.py e arquivo.py) e a partir da raiz do projeto. Ambas geraram 94 mutantes. Entretanto, como os relatórios JSON não foram comparados para confirmar a identidade exata de cada mutante, a análise considera os resultados registrados em cada execução.

O resultado de 100% refere-se exclusivamente aos mutantes gerados e avaliados na execução mais recente e não representa garantia de ausência de defeitos no sistema.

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