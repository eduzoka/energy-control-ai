# ⚡ Energy Control AI — Artemis Central

Sistema inteligente de monitoramento energético para missão espacial, desenvolvido como GS Substitutiva da disciplina **Soluções em Energias Renováveis e Sustentáveis** — FIAP 2026.1.

---

## 👨‍🚀 Identificação

| Campo | Informação |
|-------|-----------|
| **Aluno** | Eduardo dos Reis Santos |
| **RM** | 572514 |
| **Turma** | 1CCPG — Manhã |
| **Missão** | Artemis Central |
| **Equipe** | Central Command |

---

## 🎯 Sobre o projeto

O **Energy Control AI** simula um sistema inteligente de monitoramento energético para missão espacial experimental. O sistema analisa 8 ciclos operacionais, monitorando a geração de energia renovável via painéis solares, o consumo dos módulos, a eficiência energética e o status dos sistemas críticos da nave.

O projeto aplica conceitos de **energias renováveis** (painéis fotovoltaicos), **eficiência energética**, **sustentabilidade operacional** e **tomada de decisão automatizada** para garantir a continuidade da missão.

---

## ☀️ Variáveis monitoradas

Cada ciclo registra 8 informações:

| Posição | Variável | Unidade | Descrição |
|---------|----------|---------|-----------|
| 0 | Geração Solar | W (watts) | Energia gerada pelos painéis fotovoltaicos |
| 1 | Carga da Bateria | % | Nível de carga da bateria principal |
| 2 | Consumo Total | W (watts) | Consumo energético de todos os módulos |
| 3 | Eficiência do Painel | % | Eficiência de conversão dos painéis solares |
| 4 | Temperatura do Painel | °C | Temperatura operacional dos painéis |
| 5 | Status Propulsão | 1/0 | ONLINE / OFFLINE |
| 6 | Status Suporte à Vida | 1/0 | ONLINE / OFFLINE |
| 7 | Status Comunicação | 1/0 | ONLINE / OFFLINE |

---

## ⚠️ Regras de alerta

### Geração Solar
| Condição | Classificação |
|----------|--------------|
| ≥ 350W | NORMAL |
| 200W a 349W | ATENÇÃO |
| < 200W | CRÍTICO |

### Bateria
| Condição | Classificação |
|----------|--------------|
| ≥ 70% | NORMAL |
| 40% a 69% | ATENÇÃO |
| < 40% | CRÍTICO |

### Consumo Total
| Condição | Classificação |
|----------|--------------|
| ≤ 350W | NORMAL |
| 351W a 420W | ATENÇÃO |
| > 420W | CRÍTICO |

### Eficiência do Painel
| Condição | Classificação |
|----------|--------------|
| ≥ 75% | NORMAL |
| 50% a 74% | ATENÇÃO |
| < 50% | CRÍTICO |

### Temperatura do Painel
| Condição | Classificação |
|----------|--------------|
| ≤ 35°C | NORMAL |
| 36°C a 50°C | ATENÇÃO |
| > 50°C | CRÍTICO |

---

## 🎯 Pontuação de risco

| Classificação | Pontos |
|--------------|--------|
| NORMAL | 0 |
| ATENÇÃO | 1 |
| CRÍTICO | 2 |
| Módulo OFFLINE | +1 por módulo |

### Classificação do ciclo
| Pontuação | Status |
|-----------|--------|
| 0 a 2 | ⚡ SISTEMA ESTÁVEL |
| 3 a 5 | ⚠️ SISTEMA EM ATENÇÃO |
| 6+ | 🚨 SISTEMA CRÍTICO |

---

## 🔧 Funções implementadas

| Função | Descrição |
|--------|-----------|
| `analisar_geracao_solar()` | Classifica geração dos painéis fotovoltaicos |
| `analisar_bateria()` | Classifica carga da bateria principal |
| `analisar_consumo()` | Classifica consumo total dos módulos |
| `analisar_eficiencia()` | Classifica eficiência dos painéis solares |
| `analisar_temperatura_painel()` | Classifica temperatura operacional dos painéis |
| `analisar_modulos()` | Verifica quais módulos estão OFFLINE |
| `calcular_balanco_energetico()` | Calcula superávit ou déficit energético |
| `classificar_ciclo()` | Classifica o ciclo com base na pontuação de risco |
| `gerar_recomendacao()` | Gera recomendações automáticas por ciclo |
| `analisar_tendencia()` | Compara risco energético do primeiro e último ciclo |
| `gerar_relatorio_final()` | Exibe relatório consolidado com índice de sustentabilidade |

---

## ▶️ Como executar

```bash
python3 energy_control.py
```

Não requer instalação de bibliotecas externas. Compatível com Python 3.6+.

---

## 📁 Estrutura do repositório

```
energy-control-ai/
├── README.md
└── energy_control.py
```
