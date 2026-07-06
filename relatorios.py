import smtplib
import os
import pandas as pd
from email.message import EmailMessage
# Boa prática de mercado: usar python-dotenv para carregar credenciais sem expô-las no código
# Instale via terminal: pip install python-dotenv
from dotenv import load_dotenv

# Carrega as variáveis de ambiente do arquivo .env
load_dotenv()

# --- CONFIGURAÇÕES DE ACESSO (PROTEGIDAS VIA VARIÁVEIS DE AMBIENTE) ---
SMTP_SERVER = os.getenv("SMTP_SERVER", "smtp.seudominio.com.br")
SMTP_PORT = int(os.getenv("SMTP_PORT", 587))
EMAIL_USER = os.getenv("EMAIL_USER", "seu.usuario@empresa.com.br")
EMAIL_PASS = os.getenv("EMAIL_PASS")  # Nunca hardcoded!

# --- MAPEAMENTO DE UNIDADES (DADOS MASCARADOS PARA O GITHUB) ---
unidades = [
    {"n": "Unidade Industrial Alfa", "e": ["gerente.alfa@empresa.com.br", "coordenador.alfa@empresa.com.br"], "a": "Relatorio_Unidade_Alfa.xlsx"},
    {"n": "Filial Comercial Beta", "e": ["supervisor.beta@empresa.com.br"], "a": "Relatorio_Filial_Beta.xlsx"},
    {"n": "Logistica Central Gama", "e": ["operacoes.gama@empresa.com.br", "diretoria@empresa.com.br"], "a": "Relatorio_Logistica_Gama.xlsx"}
]

def extrair_dados_e_gerar_xlsx(nome_unidade, nome_arquivo):
    """
    Camada de Extração e Tratamento de Dados (ETL).
    Simula a agregação de métricas operacionais/tickets e exportação para Excel.
    """
    try:
        # Estrutura base simulando a extração do banco de dados/ERPs da empresa
        dados = {
            'Unidade Organizacional': [nome_unidade],
            'Data de Emissão': [pd.Timestamp.now().strftime('%d/%m/%Y')],
            'Status Operacional': ['Filtro de Chamados Críticos Concluído'],
            'Métrica de SLA': ['94.5%']
        }
        df = pd.DataFrame(dados)
        df.to_excel(nome_arquivo, index=False)
        return True
    except Exception as e:
        print(f"❌ Erro ao gerar planilha para {nome_unidade}: {e}")
        return False

def disparar_producao():
    """
    Motor de automação responsável por gerenciar a conexão SMTP, processar
    arquivos binários e orquestrar múltiplos envios e backups simultâneos.
    """
    if not EMAIL_PASS:
        print("❌ Erro: A variável de ambiente EMAIL_PASS não foi configurada.")
        return

    corpo_email_cliente = (
        "Bom dia,\n\n"
        "Encaminhamos, em anexo, o relatório analítico dos tickets operacionais em aberto.\n"
        "Solicitamos a gentileza de realizarem a devida avaliação dos chamados, "
        "visando a otimização dos fluxos de atendimento e melhoria contínua de TI."
    )

    try:
        print(f"🔗 Conectando ao servidor seguro {SMTP_SERVER}:{SMTP_PORT}...")
        server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
        server.starttls()  # Ativação da camada de criptografia de transporte
        server.login(EMAIL_USER, EMAIL_PASS)
        print("✅ Autenticação realizada com sucesso. Processando filas de disparo...")

        for unidade in unidades:
            arquivo = unidade['a']
            
            # 1. GERAÇÃO DO ARQUIVO (ETL com Pandas)
            if extrair_dados_e_gerar_xlsx(unidade['n'], arquivo):
                
                # Leitura binária segura do arquivo gerado
                with open(arquivo, 'rb') as f:
                    anexo_data = f.read()

                # 2. DISPARO PARA O DESTINATÁRIO FINAL (Regra de Negócio)
                msg_cliente = EmailMessage()
                assunto = f"Relatório Analítico de Incidentes/Tickets - {unidade['n']}"
                msg_cliente['Subject'] = assunto
                msg_cliente['From'] = EMAIL_USER
                msg_cliente['To'] = ", ".join(unidade['e'])
                msg_cliente.set_content(corpo_email_cliente)
                msg_cliente.add_attachment(anexo_data, maintype='application', 
                                         subtype='octet-stream', filename=arquivo)

                server.send_message(msg_cliente)

                # 3. ROTINA DE BACKUP / AUDITORIA AUTOMATIZADA
                msg_copia = EmailMessage()
                msg_copia['Subject'] = f"SISTEMA_AUDIT: {assunto}"
                msg_copia['From'] = EMAIL_USER
                msg_copia['To'] = EMAIL_USER
                msg_copia.set_content(f"Log de auditoria automatizada enviado para: {', '.join(unidade['e'])}")
                msg_copia.add_attachment(anexo_data, maintype='application', 
                                       subtype='octet-stream', filename=arquivo)
                
                server.send_message(msg_copia)
                print(f"📧 Fluxo de comunicação concluído com sucesso: {unidade['n']}")
            
        server.quit()
        print("\n🏁 Processo de automação finalizado com sucesso!")

    except Exception as e:
        print(f"❌ Erro fatal na orquestração dos disparos: {e}")

if __name__ == "__main__":
    disparar_producao()