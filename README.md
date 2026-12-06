# 🤖 Portfólio — Capacitação em Agentes de IA (TrendsIA)

![Status](https://img.shields.io/badge/Status-Em_Andamento-blue)
![Programa](https://img.shields.io/badge/Programa-TrendsIA_%7C_Softex_Campinas-orange)
![Linguagem](https://img.shields.io/badge/Python-3.10+-yellow?logo=python&logoColor=white)

Repositório dedicado aos projetos, estudos de viabilidade e sistemas de agentes inteligentes desenvolvidos durante a formação **TrendsIA**, uma iniciativa do **Ministério da Ciência, Tecnologia e Inovação (MCTI)**, coordenada pela **Softex** e realizada pelo **Núcleo Softex Campinas**.

---

## 🎯 Sobre o Programa

O **TrendsIA** é uma formação prática baseada em **Aprendizagem Baseada em Problemas (PBL)**, focada na engenharia e aplicação de **Agentes de Inteligência Artificial** para resolver desafios reais de mercado. 

### Pilares de Engenharia Aplicados:
* **Problema antes de ferramenta:** A tecnologia só é aplicada quando justifica seu valor.
* **Evidência antes de opinião:** Decisões baseadas em testes, métricas, latência e registro estruturado.
* **Simplicidade antes de complexidade:** Priorização de soluções enxutas e eficientes.
* **Pilares Transversais:** Controle de **Custo** (tokens/modelos), **Observabilidade**, **Segurança** e **Governança** (Human-in-the-loop).

---

## 🗺️ Trilha de Desafios e Entregas

A jornada é estruturada em **8 desafios progressivos** que compõem este portfólio:

| Módulo | Desafio | Foco Técnico & Entrega | Status |
| :--- | :--- | :--- | :---: |
| **P0** | [**Primeiro fluxo com LLM🔗**](https://github.com/lucasdechiara/trendsia-agentes/tree/main/p0-primeiro-fluxo-llm) | Integração via API em Python, gestão segura de segredos, tratamento de falhas, logs estruturados e estimativa de custo por chamada. | 🟡 Em andamento |
| **P1** | **Análise de viabilidade** | Estudo comparativo (IA vs. Regra Simples vs. Processo Humano). Entrega: *Memorando técnico com matriz de valor, risco e custo*. | ⚪ Pendente |
| **P2** | **Recuperação de contexto (RAG)** | Pipeline de busca em base de conhecimento própria com testes cegos, métricas de latência, consumo de tokens e prevenção de alucinações. | ⚪ Pendente |
| **P3a-1** | **Autoavaliação e reflexão** | Ciclo de crítica e refinamento autônomo do agente com limites de iteração e comprovação financeira (custo vs. ganho). | ⚪ Pendente |
| **P3a-2** | **Uso autônomo de ferramentas** | *Tool Calling* com princípio do menor privilégio, separação de leitura/escrita e trava de aprovação humana (*Human-in-the-loop*). | ⚪ Pendente |
| **P3a-3** | **Planejamento e retomada** | Agente resiliente com capacidade de replanejamento dinâmico, persistência de estado (*checkpoints*) e *circuit breaker*. | ⚪ Pendente |
| **P3b** | **Sistema multiagente** | Orquestração de agentes especializados com supervisor, estado compartilhado e degradação elegante (*graceful degradation*). | ⚪ Pendente |
| **P4** | **Produto em produção** | Deploy de solução completa acessível a usuários reais, com manual de operação, monitoramento e defesa de arquitetura. | ⚪ Pendente |

---

## 📂 Estrutura do Repositório

```text
├── p0-primeiro-fluxo-llm/              # Integração base, logs e cálculo de custo
├── p1-analise-viabilidade/             # Memorando técnico e benchmarks
├── p2-rag-recuperacao-contexto/        # Recuperação aumentada por geração e avaliações
├── p3a-1-autoavaliacao-reflexao/       # Padrão Reflection com métricas de custo/benefício
├── p3a-2-uso-ferramentas/              # Function calling e governança humana
├── p3a-3-planejamento-retomada/        # Checkpoints e circuit breaker
├── p3b-sistema-multiagente/            # Arquitetura multiagente colaborativa
├── p4-produto-producao/                # Aplicação em produção e documentação
├── .env.example                        # Modelo de variáveis de ambiente
├── .gitattributes                      # Padronização de quebras de linha (LF)
├── .gitignore                          # Proteção de chaves (.env) e ambientes virtuais
├── requirements.txt                    # Dependências base do projeto
└── README.md                           # Documentação principal do portfólio
```

---

## 🛠️ Tecnologias e Ferramentas

* **Linguagem Principal:** Python
* **Engenharia de IA & Agentes:** LLMs via API, RAG (Retrieval-Augmented Generation), Padrões Agênticos (Reflection, Tool Use, Planning, Multi-Agent Systems)
* **Boas Práticas:** Variáveis de ambiente (`dotenv`), Logs estruturados, Controle de versão (Git/GitHub), Testes e Avaliação de métricas.

---

## ⚙️ Como Executar os Projetos Localmente

Cada pasta de desafio contém seu próprio `README.md` com instruções específicas e arquivo `requirements.txt`. De modo geral, para reproduzir qualquer ambiente:

1. **Clone o repositório:**
   ```bash
   git clone https://github.com/SEU-USUARIO/SEU-REPOSITORIO.git
   cd SEU-REPOSITORIO
   ```

2. **Acesse a pasta do desafio desejado e crie um ambiente virtual:**
   ```bash
   cd p0-primeiro-fluxo-llm
   python -m venv venv
   
   # No Windows:
   venv\Scripts\activate
   # No Linux/Mac:
   source venv/bin/activate
   ```

3. **Instale as dependências e configure as variáveis de ambiente:**
   ```bash
   pip install -r requirements.txt
   cp .env.example .env
   # Edite o arquivo .env inserindo suas chaves de API
   ```

---

## 👤 Autor

**[Lucas Melo De Chiara]**
* Participante da Capacitação em Agentes de IA — **TrendsIA (Softex Campinas)**
* 🔗 [LinkedIn](https://www.linkedin.com/in/lucasdechiara/)
* 💻 [GitHub](https://github.com/lucasdechiara/trendsia-agentes)

---
*Nota: Em conformidade com as diretrizes de governança do programa, o uso de assistentes de código baseados em IA durante o desenvolvimento é devidamente documentado, revisado e validado.*