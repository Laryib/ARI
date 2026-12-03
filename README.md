![Banner](Banner.png)

<h1 align="center"> ARI </h1>
<a name="top"></a>

### Apoio ao autocuidado e ao monitoramento de comportamentos aditivos por meio de atividades cognitivas. </p>

O ARI é um projeto desenvolvido para fins acadêmicos como requisito do 1º período na disciplina de **Projeto Interdisciplinar para Sistemas de Informação** do curso de Bacharelado em Sistemas de Informação da [Universidade Federal Rural de Pernambuco (UFRPE)](https://ufrpe.br).

## 📎​Sumário
- [Sobre o projeto](#sobre)
- [Requisitos principais](#requisitos)
- [Ferramentas e Bibliotecas](#ferramentas)
- [Execução](#execucao)
- [Outras documentações](#documentacao)
- [Autoria](#autoria)

<a id="sobre"></a>
## 🧶​ Sobre o projeto 

O projeto propõe uma aplicação de apoio ao autocuidado e ao acompanhamento pessoal, voltado a pessoas que lidam com comportamentos aditivos e hábitos compulsivos.

A aplicação reúne recursos para registrar, acompanhar e organizar  comportamentos e seus momentos de gatilho. Além disso, oferece ao usuário atividades alternativas que possam contribuir para o seu autoconhecimento e cognição. 

O sistema tem finalidade educativa e de apoio, não substituindo acompanhamento psicológico, médico ou outros cuidados profissionais.

### Motivação do Projeto
Os comportamentos aditivos e os hábitos compulsivos podem afetar diferentes aspectos da vida, tornando difícil reconhecer padrões e lidar com situações que favorecem sua repetição. Nesse contexto, torna-se importante incentivar o autoconhecimento e o desenvolvimento de estratégias de autocuidado.

### Inspiração e Identidade
A identidade do projeto é inspirada no mito grego de Teseu e o Labirinto de Creta. Na narrativa, Teseu se oferece para enfrentar o Minotauro, criatura que habita o labirinto. Para ajudá-lo nessa jornada, Ariadne, princesa de Creta, entrega-lhe uma espada e um novelo de lã, permanecendo à espera na entrada do labirinto com a outra ponta do fio. Dessa forma, ao desenrolá-lo durante o percurso, Teseu consegue encontrar o caminho de volta após enfrentar a criatura.

A partir dessa narrativa, o ARI utiliza o labirinto como representação dos conflitos e desafios psíquicos enfrentados por pessoas que lidam com comportamentos aditivos, enquanto o fio do novelo de lã simboliza as ferramentas e estratégias que podem oferecer apoio ao longo desse percurso.

<a id="requisitos"></a>
## 🧭​ Requisitos principais
O escopo inicial do ARI está organizado em cinco requisitos funcionais, que definem as funcionalidades do projeto na primeira release.

### Release 1.0 (Não aplicável)
Não houve requisitos associados a primeira avaliação.

### Release 2.0 
| ID | Requisito funcional |
|---|---|
| **RF01** | Cadastro de perfil (CRUD completo) |
| **RF02** | Cadastro de comportamentos (CRUD completo) | 
| **RF03** | Registro diário | 
| **RF04** | Menu Inicial | 
| **RF05** | Interface gráfica | 

### Release 3.0
| ID | Requisito funcional |
|---|---|
| **RF06** | Contador de período desde a última ocorrência |
| **RF07** | Oferecer atividades alternativas | 
| **RF08** | Dashboard de acompanhamento | 
| **RF09** | Inserir API de Biblioteca Digital | 
| **RF10** | Minigame 1 (TERMO) | 

<a id="ferramentas"></a>
## 🛠️​ Ferramentas e Bibliotecas
O desenvolvimento do sistema é feito totalmente na linguagem Python, utilizando os princípios da Programação Orientada a Objetos (POO).
| Tecnologia | Utilização |
|---|---|
| [**Python**](https://www.python.org/) | Linguagem principal do projeto |
| [**CustomTkinter**](https://customtkinter.tomschimansky.com/) | Desenvolvimento da interface gráfica |
| [**SQLite**](https://www.sqlite.org/) | Armazenamento e gerenciamento de dados |
| [**Open Library API**](https://openlibrary.org/developers/api) | API de consulta e leitura de livros digitais |

<a id="execucao"></a>
## ▶️ Instalação e execução
## ▶️ Instalação e execução

**Pré-requisitos:** Python 3.10+, Git e um editor de código (exemplo: VS Code).

**1. Clone o repositório:**

```bash
git clone https://github.com/Laryib/ARI.git
cd ARI
```

**2. Crie e ative o ambiente virtual:**

```bash
python -m venv venv
```

- **Windows:** `venv\Scripts\activate`
- **Linux/macOS:** `source venv/bin/activate`

**3. Instale as dependências e execute:**

```bash
pip install -r requirements.txt
python main.py
```

O ARI será iniciado.

<a id="documentacao"></a>
## 🗂️​ Outras documentações
A documentação complementar do projeto pode ser consultada aqui:

<a id="autoria"></a>
## ​✍️​ Autoria 
### [Laryssa Bonfim](https://github.com/Laryib)
​Estudante de [BSI na UFRPE](https://sites.google.com/view/bsi-ufrpe/home?authuser=0). <br>
📧 Contato: ari.desenvolvimento@gmail.com

## 📃 Licença
Este projeto é distribuído sob os termos da [GNU General Public License v3.0 (GPLv3)](https://www.gnu.org/licenses/gpl-3.0.html).

[Voltar ao início](#top)
