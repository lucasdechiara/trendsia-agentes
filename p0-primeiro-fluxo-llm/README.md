# P0 — Resumidor de Notícias (Primeiro Fluxo Funcional com LLM)

**Problema:** Transformar matérias e notícias longas em resumos executivos estruturados de leitura rápida, aplicando evolução incremental de engenharia de software (modularização, validação estrita de entradas/credenciais, observabilidade e testes unitários) na integração com o **Devel LLM Portal**.

---

## Evolução das Entregas (Tags Git)

| Nível | Tag | Principais Entregas |
| :--- | :--- | :--- |
| **Básico** | `p0-basico` | Fluxo funcional inicial conectado ao modelo institucional (`qwen3.5:9b-q4_K_M`) via interface Gradio na porta `8080`, empacotado em Docker (`linux/amd64`). |
| **Intermediário** | `p0-intermediario` | Separação de responsabilidades em módulos (`config.py`, `input_handler.py`, `llm_client.py`, `main.py`), validação de texto/arquivos `.txt` e tratamento de erros de rede/timeout. |
| **Avançado** | `p0-avancado` | Validação estrita de URL e credencial (`LLM_API_KEY`), distinção de erro de autenticação (`401/403`) vs. modelo indisponível (`404`), logs estruturados de latência, startup resiliente e suíte de testes unitários com `pytest`. |

---
### Demonstração da Solução no YouTube

<a href="https://www.youtube.com/watch?v=s0Ti5n02cKg" target="_blank">
  <img src="https://img.shields.io/badge/YouTube-Assistir%20Demonstra%C3%A7%C3%A3o-red?style=for-the-badge&logo=youtube" alt="Assistir demonstração no YouTube" />
</a>

---

## Arquitetura do Projeto

```text
p0-primeiro-fluxo-llm/
├── src/
│   ├── config.py            # Carregamento e validação estrita de URL (http/https), modelo e credencial
│   ├── input_handler.py     # Leitura de arquivos .txt (UTF-8/Latin-1) e validação de tamanho/extensão
│   ├── llm_client.py        # Cliente OpenAI encapsulado com tratamento de exceções e logs de latência
│   └── main.py              # Startup seguro e orquestração da interface web Gradio (porta 8080)
├── tests/
│   ├── __init__.py
│   ├── test_config.py       # Testes de configuração válida, URL malformada e credencial ausente
│   ├── test_input_handler.py# Testes de entrada vazia, texto curto, truncamento e leitura de .txt
│   └── test_llm_client.py   # Testes com mocks para sucesso, 401/403, 404, timeout e falha de rede
├── exemplos/
│   └── noticia_exemplo.txt  # Texto de exemplo para validação funcional
├── .env.example             # Modelo de variáveis de ambiente (sem credenciais reais)
├── Dockerfile               # Receita de empacotamento Linux/AMD64 para o Devel LLM Portal
├── requirements.txt         # Dependências do módulo (openai, gradio, python-dotenv, pytest)
├── README.md                # Documentação técnica completa do módulo
└── RELATORIO_EXECUCAO.md    # Documentação da solução, sua evolução, decisões, teste e reflexão final
```

---

## Matriz de Validação e Tratamento de Falhas

| Cenário Previsível | Módulo Responsável | Comportamento da Aplicação |
| :--- | :--- | :--- |
| **Entrada vazia ou curta (`< 30` chars)** | `input_handler.py` | Bloqueia o envio antes da chamada à LLM e orienta o usuário na interface. |
| **Arquivo inválido ou muito longo** | `input_handler.py` | Rejeita extensões diferentes de `.txt`, aplica fallback `UTF-8` $\rightarrow$ `Latin-1` e trunca textos acima de `15.000` caracteres com aviso. |
| **Configuração de acesso ausente/inválida** | `config.py` / `main.py` | Valida esquema `http://` ou `https://` em `LLM_API_URL` e exibe diagnóstico seguro sem quebrar a inicialização. |
| **Credencial ausente (`LLM_API_KEY`)** | `config.py` / `main.py` | Bloqueia a execução informando explicitamente a ausência da variável `LLM_API_KEY`. |
| **Credencial inválida (`HTTP 401/403`)** | `llm_client.py` | Captura `AuthenticationError` e orienta a verificação da chave configurada em `LLM_API_KEY`. |
| **Indisponibilidade do LLM (`404` / `5xx` / Timeout)** | `llm_client.py` | Captura `NotFoundError`, `APIStatusError` e `APITimeoutError` (300s), informando erro amigável e registrando latência nos logs. |
| **Falha de comunicação (`APIConnectionError`)** | `llm_client.py` | Alerta sobre indisponibilidade de rede interna (`llm-network`) ou janela de agendamento inativa no portal. |

---

## Configuração de Ambiente

1. Dentro da pasta `p0-primeiro-fluxo-llm/`, crie o arquivo `.env` a partir do modelo `.env.example`:
   ```bash
   cp .env.example .env
   ```

2. Configure os parâmetros padrão do **Devel LLM Portal**:
   ```env
   LLM_API_URL=https://llm-internal.softex:9001/v1
   LLM_MODEL=qwen3.5:9b-q4_K_M
   LLM_API_KEY=anything
   VERIFY_SSL=false
   LLM_TIMEOUT=300
   ```

> **Nota de segurança:** O arquivo `.env` e os pacotes empacotados (`*.tar`) estão listados no `.gitignore` e nunca são versionados no repositório.

---

## Como Executar os Testes Automatizados (`pytest`)

A suíte de testes unitários utiliza `monkeypatch` e `unittest.mock` para validar todos os fluxos e cenários de falha de forma isolada (sem necessidade de acesso à rede interna ou consumo de tokens):

1. Na raiz do repositório, com o ambiente virtual (`.venv`) ativado, instale as dependências:
   ```bash
   pip install -r p0-primeiro-fluxo-llm/requirements.txt
   ```

2. Execute o `pytest` apontando para a pasta de testes do módulo:
   ```bash
   pytest p0-primeiro-fluxo-llm/tests -v
   ```

---

## Como Executar e Validar no Devel LLM Portal

### 1. Empacotamento e Deploy via Docker
1. **Construa a imagem Docker** (substituindo pelo seu e-mail cadastrado sem caracteres especiais):
   ```bash
   cd p0-primeiro-fluxo-llm
   docker build --platform linux/amd64 -t seuemailsemcaracteres .
   ```

2. **Exporte a imagem para `.tar`:**
   ```bash
   docker save --platform linux/amd64 -o seuemailsemcaracteres.tar seuemailsemcaracteres
   ```

3. **Suba no Devel LLM Portal:**
   * Garanta uma reserva ativa na aba **Agenda** do portal.
   * Clique em **Enviar container**, informe a porta **`8080`** e faça o upload do `.tar`.
   * Clique em **Iniciar**, aguarde a disponibilidade do modelo e abra a aplicação pelo botão **Abrir 8080/tcp**.
   * Consulte o botão **Logs** no dashboard do portal para acompanhar os registros de execução e tempo de resposta (`INFO`).

### 2. Execução Local (Interface Web)
Com o arquivo `.env` configurado localmente:
```bash
cd p0-primeiro-fluxo-llm
python src/main.py
```
Acesse `http://localhost:8080` no navegador.