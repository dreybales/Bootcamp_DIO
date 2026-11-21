# ======================================================================
# 🛡️ ORQUESTRADOR DE SKILLS DE SEGURANÇA - MARCA: DREYBALES
# ======================================================================
# Desenvolvido por: André (dreybales)
# Objetivo: Simular um Agente Principal acionando ferramentas (Skills).

print("=" * 65)
print("          🤖 AGENTE SENTINELA: ORQUESTRADOR DE SKILLS 🤖         ")
print("=" * 65)
print("Alerta detectado na rede! Qual evento você deseja investigar?")
print("1. E-mail suspeito com link estranho (Phishing)")
print("2. Senha antiga cadastrada no sistema")
print("3. Tentativa de invasão vinda de um IP desconhecido")
print("=" * 65)

ameaca = int(input("Digite o número do alerta (1, 2 ou 3): "))
print("-" * 65)

# O Agente Principal analisa o pedido e aciona a Skill (ferramenta) certa
if ameaca == 1:
    print("🔎 [Skill Ativada: Detector de Phishing]")
    link = input("Cole ou digite o endereço do site suspeito: ")
    if "https://" in link:
        print("✅ Análise preliminar: O site possui certificado de criptografia (HTTPS), mas verifique o domínio com cuidado.")
    else:
        print("🚨 PERIGO: Site sem criptografia (HTTP)! Bloqueio imediato recomendado.")

elif ameaca == 2:
    print("🔐 [Skill Ativada: Auditor de Senhas]")
    senha = input("Digite uma senha de teste (não use sua senha real!): ")
    if len(senha) < 8:
        print("❌ SENHA FRACA: Possui menos de 8 caracteres. Fácil de ser quebrada!")
    else:
        print("✅ SENHA FORTE: Tamanho adequado para dificultar ataques de força bruta.")

elif ameaca == 3:
    print("🧱 [Skill Ativada: Firewall & Bloqueio de IP]")
    ip = input("Digite o IP suspeito (ex: 192.168.0.50): ")
    print(f"🛡️ AÇÃO EXECUTADA: O endereço {ip} foi adicionado à lista de bloqueio da rede!")

else:
    print("⚠️ ALERTA: Comando não reconhecido pelo Agente Sentinela.")

print("=" * 65)
print("             OPERAÇÃO CONCLUÍDA - MARCA: DREYBALES             ")
print("=" * 65)
