# 🏢 Adapt CRM — Real Estate Management

Sistema de gestão comercial desenvolvido sob medida para
o mercado imobiliário, com foco na centralização de processos,
organização de equipes e acompanhamento de resultados.

![HTML5](https://img.shields.io/badge/HTML5-E34F26?logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-1572B6?logo=css3&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?logo=javascript&logoColor=black)
![Firebase](https://img.shields.io/badge/Firebase-FFCA28?logo=firebase&logoColor=black)
![Chart.js](https://img.shields.io/badge/Chart.js-FF6384?logo=chartdotjs&logoColor=white)

![Portfolio CI](https://github.com/gabrielsiebra0203/adapt-crm/actions/workflows/ci.yml/badge.svg?branch=main)
![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![GitHub Pages](https://img.shields.io/badge/GitHub%20Pages-222222?logo=github&logoColor=white)

## 🌐 Demonstração online

**[Acessar o Adapt CRM — Live Demo](https://gabrielsiebra0203.github.io/adapt-crm/)**

Explore o sistema diretamente pelo navegador, sem instalação
ou configuração de banco de dados.

A demonstração utiliza dados fictícios e é destinada
exclusivamente à apresentação das funcionalidades.

## 📌 Sobre o projeto

O Adapt CRM foi desenvolvido para atender às necessidades
operacionais e comerciais de imobiliárias, reunindo em uma
única plataforma a gestão de clientes, imóveis, corretores,
equipes, negociações e indicadores financeiros.

Esta versão foi adaptada para fins demonstrativos e de
portfólio profissional, utilizando dados de exemplo e sem
a configuração original do Firebase de produção.

## 🚀 Funcionalidades

- Dashboard com indicadores comerciais.
- Gestão de leads e clientes.
- Funil de vendas.
- Cadastro e gerenciamento de imóveis.
- Gestão de corretores e equipes.
- Agenda de tarefas e visitas.
- Gestão financeira.
- Acompanhamento de comissões.
- Relatórios gerenciais.
- Ranking de desempenho.
- Perfis de acesso.
- Modo demonstrativo.

## 📸 Demonstração do sistema

### Dashboard comercial
![Dashboard](docs/screenshots/01-dashboard.png)

### Funil de vendas
![Funil de vendas](docs/screenshots/02-funil.png)

### Gestão de leads
![Gestão de leads](docs/screenshots/03-leads.png)

### Gestão de imóveis
![Gestão de imóveis](docs/screenshots/04-imoveis.png)

### Gestão financeira
![Gestão financeira](docs/screenshots/05-financeiro.png)

### Relatórios gerenciais
![Relatórios](docs/screenshots/06-relatorios.png)

## 🛠️ Tecnologias utilizadas

| Tecnologia | Finalidade |
|---|---|
| HTML5 | Estrutura da aplicação |
| CSS3 | Interface e estilização |
| JavaScript | Interatividade e regras de negócio |
| Firebase Authentication | Integração de autenticação |
| Cloud Firestore | Integração de persistência de dados |
| Chart.js | Visualização de indicadores |
| Git | Controle de versão |
| Python / unittest | Testes automatizados |
| GitHub Actions | Integração contínua e deployment |
| GitHub Pages | Hospedagem da demonstração |

## 🏗️ Arquitetura

A aplicação utiliza HTML, CSS e JavaScript, com integração
original aos serviços Firebase.

A versão de portfólio utiliza o mecanismo de demonstração
existente, permitindo explorar a interface e as principais
funcionalidades sem configurar um banco de produção.

[Documentação da arquitetura](docs/ARCHITECTURE.md)

## 📂 Estrutura do projeto

    adapt-crm/
    ├── docs/
    │   ├── ARCHITECTURE.md
    │   └── screenshots/
    ├── site/
    │   ├── img/
    │   ├── index.html
    │   └── manifest.webmanifest
    ├── tests/
    ├── regras-firestore.txt
    ├── .gitignore
    └── README.md

## 💻 Como executar localmente

### Pré-requisitos

- Python 3
- Navegador atualizado

Na raiz do projeto, execute:

    python3 -m http.server 8080 --bind 127.0.0.1 --directory site

Acesse:

http://localhost:8080

Não é necessário configurar uma conta Firebase para
explorar o modo demonstrativo.

## 🔐 Segurança e privacidade

- Configuração original do Firebase removida.
- E-mail administrativo removido da configuração principal.
- Avatares pessoais substituídos.
- Instruções privadas de publicação excluídas.
- Regras Firestore preservadas como referência técnica.

O modo demonstrativo não deve ser utilizado para armazenar
informações reais ou confidenciais.

## 🧪 Validação funcional

Foram realizadas verificações manuais nos seguintes módulos:

- [x] Dashboard
- [x] Gestão de leads
- [x] Funil de vendas
- [x] Cadastro de imóveis
- [x] Gestão de corretores
- [x] Gestão de equipes
- [x] Módulo financeiro
- [x] Comissões
- [x] Relatórios gerenciais
- [x] Avatar demonstrativo

A revisão completa de segurança permanece pendente.

## 🧪 Testes automatizados

O projeto possui uma suíte de 10 testes automatizados
utilizando unittest, sem dependências adicionais.

Para executar os testes:

    python3 -m unittest discover -s tests -v

A integração contínua foi configurada com GitHub Actions
para executar os testes a cada push ou pull request na main.

Os testes verificam a integridade da versão demonstrativa,
mas não substituem testes funcionais no navegador nem
uma auditoria completa de segurança.

## 🚀 Publicação e integração contínua

O projeto utiliza dois workflows independentes:

- `ci.yml`: execução automatizada dos testes.
- `pages.yml`: preparação e publicação da demonstração.

O deployment é dividido em dois jobs (`build` e `deploy`),
garantindo que a publicação seja iniciada somente após
a conclusão bem-sucedida da preparação do artefato.

## 📈 Melhorias futuras

- Modularização do JavaScript.
- Ampliação da cobertura de testes automatizados.
- Documentação detalhada das regras de negócio.
- Melhorias de acessibilidade.
- Ampliação dos testes funcionais no navegador.

## 👨‍💻 Desenvolvedor

**Gabriel Braga Siebra**

Desenvolvimento de software, automações, integrações
e soluções empresariais.

GitHub: https://github.com/gabrielsiebra0203

---

Projeto de portfólio profissional.
