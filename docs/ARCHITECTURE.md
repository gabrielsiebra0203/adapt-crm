# Arquitetura — Adapt CRM

## 1. Visão geral

O Adapt CRM é uma aplicação web voltada à gestão comercial,
operacional e financeira de imobiliárias.

A arquitetura atual concentra a interface e a lógica da
aplicação em HTML, CSS e JavaScript, com integração opcional
aos serviços Firebase.

## 2. Princípios técnicos

- Simplicidade operacional.
- Redução de dependências.
- Reutilização de funcionalidades existentes.
- Separação entre demonstração e produção.
- Preservação da privacidade dos dados.
- Evolução incremental da aplicação.

## 3. Componentes

### Interface

Responsável pela apresentação dos módulos, navegação,
formulários, indicadores e interação com o usuário.

### Lógica da aplicação

Implementada em JavaScript, incluindo comportamentos
da interface, regras de negócio e manipulação dos dados.

### Integração Firebase

A aplicação original possui integração com Firebase
Authentication e Cloud Firestore.

Na versão de portfólio, a configuração original do
Firebase foi removida.

### Modo demonstrativo

Utiliza o mecanismo existente de geração de dados de
exemplo para permitir a exploração do sistema sem
configurar um banco de produção.

## 4. Fluxo simplificado

    Usuario
       |
    Navegador
       |
    Interface HTML/CSS
       |
    Logica JavaScript
       |
       +-- Modo demonstrativo
       |      |
       |      +-- Dados de exemplo
       |
       +-- Integracao Firebase (opcional)
              |
              +-- Authentication
              +-- Cloud Firestore

## 5. Módulos funcionais

- Dashboard comercial.
- Gestão de leads.
- Funil de vendas.
- Gestão de imóveis.
- Gestão de corretores.
- Gestão de equipes.
- Gestão financeira.
- Comissões.
- Relatórios gerenciais.

## 6. Segurança e privacidade

A versão de portfólio não deve utilizar credenciais,
configurações ou informações confidenciais de produção.

As regras Firestore são mantidas como referência técnica,
não como garantia de segurança da versão demonstrativa.

O controle de acesso em produção depende da configuração
e da validação das regras de autorização.

## 7. Execução

A versão demonstrativa pode ser servida localmente
por um servidor HTTP estático.

    python3 -m http.server 8080 --bind 127.0.0.1 --directory site

## 8. Limitações atuais

- Concentração de código no arquivo index.html.
- Cobertura automatizada ainda não estabelecida.
- Auditoria completa de segurança pendente.
- Integração Firebase não validada nesta versão.

## 9. Evolução planejada

- Separação incremental de responsabilidades.
- Modularização do JavaScript.
- Testes automatizados de regressão.
- Integração contínua.
- Melhorias de acessibilidade.
- Revisão das regras de autorização.

As evoluções devem preservar as funcionalidades existentes
e evitar alterações arquiteturais sem necessidade comprovada.
