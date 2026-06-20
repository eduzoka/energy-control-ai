# ============================================================
# ENERGY CONTROL AI — Artemis Central
# Soluções em Energias Renováveis e Sustentáveis - FIAP 2026.1
# Aluno: Eduardo dos Reis Santos | RM: 572514 | Turma: 1CCPG
# ============================================================
# Sistema inteligente de monitoramento energético para missão
# espacial, com foco em energias renováveis, eficiência e
# sustentabilidade dos módulos operacionais.
# ============================================================

NOME_MISSAO  = "Artemis Central"
NOME_EQUIPE  = "Central Command"

# ------------------------------------------------------------
# ESTRUTURA DOS DADOS
# Cada ciclo: [geracao_solar_W, carga_bateria_%, consumo_total_W,
#              eficiencia_painel_%, temperatura_painel_C,
#              status_propulsao, status_suporte_vida, status_comunicacao]
# status dos módulos: 1 = ONLINE | 0 = OFFLINE
# ------------------------------------------------------------

dados_energia = [
    [420, 95, 310, 92, 28, 1, 1, 1],   # Ciclo 1 — Sistema estável
    [390, 88, 340, 87, 33, 1, 1, 1],   # Ciclo 2 — Leve aumento de consumo
    [310, 74, 390, 76, 41, 1, 1, 1],   # Ciclo 3 — Queda na geração solar
    [200, 55, 430, 58, 52, 1, 1, 0],   # Ciclo 4 — Módulo de comunicação offline
    [110, 31, 460, 39, 61, 1, 1, 0],   # Ciclo 5 — Geração crítica
    [160, 42, 410, 51, 47, 1, 1, 1],   # Ciclo 6 — Início de recuperação
    [250, 58, 370, 67, 38, 1, 1, 1],   # Ciclo 7 — Recuperação parcial
    [350, 76, 330, 81, 31, 1, 1, 1],   # Ciclo 8 — Sistemas normalizando
]

modulos = ["Propulsão", "Suporte à Vida", "Comunicação"]

# ============================================================
# FUNÇÕES DE ANÁLISE ENERGÉTICA
# ============================================================

def analisar_geracao_solar(watts):
    """Classifica a geração solar dos painéis fotovoltaicos."""
    if watts >= 350:
        return ("NORMAL", 0, f"{watts}W — Geração solar adequada")
    elif watts >= 200:
        return ("ATENÇÃO", 1, f"{watts}W — Geração solar reduzida")
    else:
        return ("CRÍTICO", 2, f"{watts}W — Geração solar insuficiente")


def analisar_bateria(carga):
    """Classifica o nível de carga da bateria principal."""
    if carga >= 70:
        return ("NORMAL", 0, f"{carga}% — Bateria em nível seguro")
    elif carga >= 40:
        return ("ATENÇÃO", 1, f"{carga}% — Bateria abaixo do recomendado")
    else:
        return ("CRÍTICO", 2, f"{carga}% — Bateria em nível crítico")


def analisar_consumo(watts):
    """Classifica o consumo total dos módulos da missão."""
    if watts <= 350:
        return ("NORMAL", 0, f"{watts}W — Consumo dentro do esperado")
    elif watts <= 420:
        return ("ATENÇÃO", 1, f"{watts}W — Consumo elevado")
    else:
        return ("CRÍTICO", 2, f"{watts}W — Consumo crítico, risco de blackout")


def analisar_eficiencia(pct):
    """Classifica a eficiência dos painéis solares."""
    if pct >= 75:
        return ("NORMAL", 0, f"{pct}% — Eficiência dos painéis adequada")
    elif pct >= 50:
        return ("ATENÇÃO", 1, f"{pct}% — Eficiência dos painéis reduzida")
    else:
        return ("CRÍTICO", 2, f"{pct}% — Painéis operando em modo degradado")


def analisar_temperatura_painel(temp):
    """Classifica a temperatura operacional dos painéis solares."""
    if temp <= 35:
        return ("NORMAL", 0, f"{temp}°C — Temperatura operacional normal")
    elif temp <= 50:
        return ("ATENÇÃO", 1, f"{temp}°C — Temperatura elevada nos painéis")
    else:
        return ("CRÍTICO", 2, f"{temp}°C — Superaquecimento dos painéis solares")


def analisar_modulos(status_list):
    """Verifica quais módulos estão offline."""
    offline = []
    for nome, status in zip(modulos, status_list):
        if status == 0:
            offline.append(nome)
    return offline


def calcular_balanco_energetico(geracao, consumo):
    """Calcula o balanço entre geração e consumo em watts."""
    balanco = geracao - consumo
    if balanco >= 0:
        return ("SUPERÁVIT", balanco)
    else:
        return ("DÉFICIT", abs(balanco))


def classificar_ciclo(pontuacao):
    """Classifica o ciclo energético com base na pontuação de risco."""
    if pontuacao <= 2:
        return "SISTEMA ESTAVEL"
    elif pontuacao <= 5:
        return "SISTEMA EM ATENCAO"
    else:
        return "SISTEMA CRITICO"


def gerar_recomendacao(analises, offline, balanco_tipo):
    """Gera recomendações automáticas baseadas no estado energético."""
    criticos = [label for label, (status, _, _) in analises if status == "CRÍTICO"]

    if not criticos and not offline and balanco_tipo == "SUPERÁVIT":
        return "Manter operação normal. Excedente energético sendo armazenado na bateria."

    recomendacoes = []

    if "Geração Solar" in criticos:
        recomendacoes.append("Reposicionar painéis solares para maximizar captação")
    if "Bateria" in criticos:
        recomendacoes.append("Ativar modo de economia — desligar sistemas não essenciais")
    if "Consumo Total" in criticos:
        recomendacoes.append("Reduzir carga operacional imediatamente")
    if "Eficiência" in criticos:
        recomendacoes.append("Acionar limpeza automática dos painéis fotovoltaicos")
    if "Temperatura Painel" in criticos:
        recomendacoes.append("Ativar sistema de resfriamento dos painéis solares")
    if offline:
        recomendacoes.append(f"Tentar reinicializar módulos offline: {', '.join(offline)}")
    if balanco_tipo == "DÉFICIT":
        recomendacoes.append("ALERTA: consumo maior que geração — drenar reserva de bateria")

    return " | ".join(recomendacoes) if recomendacoes else "Monitorar e preparar plano de contingência."


def analisar_tendencia(riscos):
    """Compara o risco energético do primeiro e último ciclo."""
    if riscos[-1] > riscos[0]:
        return "Tendência de PIORA energética ao longo da missão."
    elif riscos[-1] < riscos[0]:
        return "Tendência de MELHORA energética ao longo da missão."
    else:
        return "Sistema energético ESTÁVEL em relação ao início da missão."


def gerar_relatorio_final(riscos, geracoes, consumos, eficiencias, tendencia):
    """Exibe o relatório energético consolidado da missão."""
    n = len(dados_energia)
    ciclo_critico = riscos.index(max(riscos)) + 1
    risco_medio = sum(riscos) / n
    criticos = sum(1 for r in riscos if r >= 6)
    media_geracao = sum(geracoes) / n
    media_consumo = sum(consumos) / n
    media_eficiencia = sum(eficiencias) / n
    energia_total_gerada = sum(geracoes)
    energia_total_consumida = sum(consumos)
    sustentabilidade = (energia_total_gerada / energia_total_consumida) * 100

    print()
    print("=" * 62)
    print("  RELATÓRIO FINAL — ENERGY CONTROL AI")
    print("=" * 62)
    print(f"  Missão : {NOME_MISSAO}")
    print(f"  Equipe : {NOME_EQUIPE}")
    print(f"  Ciclos analisados: {n}")
    print()
    print("  MEDIAS OPERACIONAIS")
    print(f"  Geração solar média  : {media_geracao:.1f} W")
    print(f"  Consumo médio        : {media_consumo:.1f} W")
    print(f"  Eficiência média     : {media_eficiencia:.1f}%")
    print()
    print("  SUSTENTABILIDADE ENERGÉTICA")
    print(f"  Energia total gerada   : {energia_total_gerada} W")
    print(f"  Energia total consumida: {energia_total_consumida} W")
    print(f"  Índice de sustentabilidade: {sustentabilidade:.1f}%")
    if sustentabilidade >= 100:
        print("  [ OK ] A missão gerou energia suficiente para se sustentar.")
    else:
        print("  [!]   A missão consumiu mais energia do que gerou.")
    print()
    print("  ANALISE DE RISCO")
    print(f"  Ciclo mais crítico     : Ciclo {ciclo_critico}")
    print(f"  Maior pontuação de risco: {max(riscos)}")
    print(f"  Risco médio            : {risco_medio:.2f}")
    print(f"  Ciclos em estado crítico: {criticos}")
    print()
    print("  TENDENCIA DA MISSÃO")
    print(f"  {tendencia}")
    print()
    print(f"  Classificação final: {classificar_ciclo(round(risco_medio))}")
    print()
    print("  CONCLUSAO")
    if sustentabilidade >= 90:
        print("  O sistema energético da missão Artemis Central demonstrou")
        print("  boa capacidade de geração renovável via painéis solares.")
        print("  Apesar de ciclos críticos, a recuperação foi alcançada.")
    else:
        print("  A missão apresentou déficit energético relevante.")
        print("  Recomenda-se revisão da capacidade dos painéis solares")
        print("  e implementação de protocolos de economia de energia.")
    print("=" * 62)


# ============================================================
# EXECUÇÃO PRINCIPAL
# ============================================================

def main():
    print("=" * 62)
    print("  ENERGY CONTROL AI — MONITORAMENTO ENERGÉTICO ESPACIAL")
    print("=" * 62)
    print(f"  Missão : {NOME_MISSAO}")
    print(f"  Equipe : {NOME_EQUIPE}")
    print(f"  Ciclos : {len(dados_energia)}")
    print("=" * 62)

    riscos, geracoes, consumos, eficiencias = [], [], [], []

    for i, ciclo in enumerate(dados_energia):
        ger, bat, con, efi, tmp = ciclo[0], ciclo[1], ciclo[2], ciclo[3], ciclo[4]
        status_mod = ciclo[5:8]

        analises = [
            ("Geração Solar",    analisar_geracao_solar(ger)),
            ("Bateria",          analisar_bateria(bat)),
            ("Consumo Total",    analisar_consumo(con)),
            ("Eficiência",       analisar_eficiencia(efi)),
            ("Temperatura Painel", analisar_temperatura_painel(tmp)),
        ]

        offline = analisar_modulos(status_mod)
        balanco_tipo, balanco_val = calcular_balanco_energetico(ger, con)
        pontuacao = sum(pts for _, (_, pts, _) in analises)
        if offline:
            pontuacao += len(offline)

        classificacao = classificar_ciclo(pontuacao)
        recomendacao = gerar_recomendacao(analises, offline, balanco_tipo)

        riscos.append(pontuacao)
        geracoes.append(ger)
        consumos.append(con)
        eficiencias.append(efi)

        print(f"\n  CICLO {i+1}")
        print("  " + "-" * 58)
        for label, (status, _, desc) in analises:
            icone = "[ OK ]" if status == "NORMAL" else "[!]  " if status == "ATENÇÃO" else "[!!] "
            print(f"  {icone} {label:<22} | {status:<8} | {desc}")

        # Módulos
        for nome, st in zip(modulos, status_mod):
            icone = "[ OK ]" if st == 1 else "[FAIL]"
            estado = "ONLINE" if st == 1 else "OFFLINE"
            print(f"  {icone} Módulo {nome:<18} | {estado}")

        # Balanço energético
        simbolo = "+" if balanco_tipo == "SUPERÁVIT" else "-"
        print(f"\n  Balanco energético: {balanco_tipo} de {simbolo}{balanco_val}W")
        print(f"  Pontuacao de risco: {pontuacao}")
        print(f"  Classificacao     : {classificacao}")
        print(f"  Recomendacao      : {recomendacao}")

    tendencia = analisar_tendencia(riscos)
    gerar_relatorio_final(riscos, geracoes, consumos, eficiencias, tendencia)


if __name__ == "__main__":
    main()
