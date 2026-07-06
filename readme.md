# Automação de Relatórios Analíticos e Orquestração de E-mails com Python

## 🎯 Objetivo do Projeto
Script desenvolvido para solucionar uma demanda operacional crítica: a eliminação do esforço manual impeditivo no tratamento e envio de relatórios semanais de chamados para os gestores de múltiplas unidades de uma holding.

## 🛠️ Tecnologias e Conceitos Utilizados
- **Python 3**
- **Pandas:** Engenharia básica de dados para formatação e estruturação de planilhas de auditoria (.xlsx).
- **SMTPLIB & EmailMessage:** Protocolos de comunicação na camada de aplicação para conexões criptografadas (STARTTLS) e gerenciamento de payloads binários (anexos).
- **Segurança da Informação:** Implementação de variáveis de ambiente com `python-dotenv` para evitar vazamento de credenciais e Hardening de código.

## 📦 Pré-requisitos e Instalação
Antes de executar o script, é necessário instalar as dependências externas do projeto (Pandas, OpenPyXL para suporte a arquivos do Excel e python-dotenv). 

Execute o comando abaixo no seu terminal para realizar a instalação:

```bash
pip install pandas openpyxl python-dotenv