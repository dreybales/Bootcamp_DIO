# ======================================================================
# 🛡️ ANALISADOR SILENCIOSO DE LOGS DE SERVIDOR - MARCA: DREYBALES
# ======================================================================
# Desenvolvido por: André (dreybales)
# Objetivo: Varrer registros do sistema em busca de erros e invasões.

print("=" * 65)
print("       🔍 SISTEMA DE AUDITORIA DE LOGS - BACKEND SEGURANÇA       ")
print("=" * 65)

# Simulando registros (logs) capturados silenciosamente de um servidor
logs_do_servidor = [
    "INFO: Usuario 'admin' iniciou o sistema as 08:00.",
    "INFO: Backup diario concluido com sucesso.",
    "ALERTA: Tentativa de login falhou para o IP 192.168.1.45.",
    "INFO: Atualizacao de seguranca aplicada.",
    "CRITICO: Acesso negado na pasta /dados_confidenciais (IP 45.33.22.11).",
    "ALERTA: Multiplas tentativas de senha detectadas no IP 192.168.1.45.",
    "INFO: Conexao encerrada normalmente."
]

print(f"Total de registros analisados: {len(logs_do_servidor)} linhas.")
print("-" * 65)
print("🚨 RELATÓRIO DE ANOMALIAS ENCONTRADAS:")
print("-" * 65)

ameacas_encontradas = 0

# O Python varre linha por linha automaticamente nos bastidores
for linha in logs_do_servidor:
    if "ALERTA" in linha or "CRITICO" in linha:
        print(f"⚠️  {linha}")
        ameacas_encontradas += 1

print("-" * 65)
print(f"Resumo da varredura: {ameacas_encontradas} eventos suspeitos isolados.")
print("=" * 65)
print("             AUDITORIA FINALIZADA - MARCA: DREYBALES            ")
print("=" * 65)
