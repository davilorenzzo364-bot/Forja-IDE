# 🔨 Forja IDE 7.5 – Dracula Edition

**Uma IDE leve, simples e personalizável para Windows.**

A Forja IDE é um ambiente de desenvolvimento criado em Python com Tkinter, desenvolvido com o objetivo de oferecer uma experiência de programação simples, leve e acessível, reunindo ferramentas úteis em uma única interface.

O projeto busca oferecer funcionalidades inspiradas em editores como o Visual Studio Code, mantendo uma estrutura mais simples e com menor consumo de recursos.

## ✨ Funcionalidades

- **Editor de código:** edição de arquivos com destaque de sintaxe.
- **Autocompletar:** sugestões locais de palavras-chave, tipos, funções e bibliotecas.
- **Suporte a várias linguagens:** C, C++, C#, C, Go, Python, Java, JavaScript, TypeScript, Rust, Ruby, Kotlin, Lua, Luau, PHP, SQL, FreeBASIC, Nim e outras.
- **Terminal integrado:** execute comandos e acompanhe a saída dos programas sem sair da IDE.
- **Explorador de arquivos:** abra pastas e organize os arquivos dos seus projetos.
- **Sistema de Mods:** possibilidade de personalizar e ampliar a IDE.
- **Tema Dracula:** interface escura com cores inspiradas no tema Dracula.
- **Salvamento automático:** preserva o conteúdo dos arquivos durante a edição.
- **Restauração de sessão:** lembra o último arquivo, a linguagem e a pasta do projeto.
- **Depurador Python:** ferramenta básica de depuração utilizando `pdb`.
- **Integração com SQLite:** criação, abertura e execução de comandos em bancos de dados SQLite.
- **Suporte a Nim:** execução de arquivos Nim pela IDE.

## 🧠 Autocompletar

A Forja possui catálogos locais de sugestões para diversas linguagens.

Na versão 7.5, os catálogos de C, C++, C# e Rust foram ampliados, incluindo palavras-chave, tipos, funções, macros e elementos comuns das bibliotecas padrão.

O autocompletar básico não depende de servidores LSP externos nessas linguagens.

A integração com LSP continua disponível para recursos mais avançados, dependendo da configuração e dos servidores instalados.

## 🛠️ Tecnologias utilizadas

- Python 3
- Tkinter
- SQLite
- LSP (Language Server Protocol)
- Compiladores e interpretadores externos

## 💻 Requisitos

- Windows 10 ou superior.
- Python 3 instalado.
- Tkinter disponível na instalação do Python.
- Compiladores ou interpretadores necessários para as linguagens que você deseja utilizar.

**Importante:** a Forja não inclui todos os compiladores e interpretadores. Eles devem ser instalados separadamente.

## 🚀 Como executar

1. Baixe ou clone este repositório.
2. Extraia os arquivos, caso tenha baixado o ZIP.
3. Instale o Python 3, caso ainda não esteja instalado.
4. Execute o arquivo `Iniciar_Forja.bat`.
5. A IDE será iniciada.

## 📦 Gerar executável

A Forja é desenvolvida em Python e não é distribuída originalmente como um executável independente.

O projeto inclui um script para gerar uma versão executável utilizando o PyInstaller.

Para isso, é necessário ter o PyInstaller instalado e executar o script de geração disponibilizado no projeto.

Mesmo na versão empacotada, compiladores e interpretadores externos continuam sendo necessários para executar determinadas linguagens.

## 📚 Filosofia do projeto

A Forja IDE foi criada com três objetivos principais:

- **Leveza:** evitar recursos desnecessários e manter uma interface simples.
- **Simplicidade:** facilitar o acesso às ferramentas de programação.
- **Personalização:** permitir que o usuário adapte a IDE às suas necessidades.

A ideia não é substituir todas as grandes IDEs do mercado, mas oferecer uma alternativa mais simples e personalizável.

## 🗺️ Desenvolvimento

A Forja continua em desenvolvimento e novas funcionalidades podem ser adicionadas nas próximas versões.

Sugestões, relatos de bugs e contribuições são bem-vindos!

**Forja IDE 7.5 – Mais autonomia para programar.** 🔨
