# P0 — Resumidor de Notícias (Fluxo Funcional Modularizado com LLM)

**Problema:** Transformar matérias e notícias longas em resumos executivos estruturados de leitura rápida, aplicando boas práticas de modularização, validação de entradas e resiliência a falhas na integração com o **Devel LLM Portal**.

## Arquitetura Modular do Projeto

No Nível Intermediário, a aplicação foi reestruturada para separar responsabilidades de configuração, sanitização de dados, comunicação com o modelo e interface web:

```text
p0-primeiro-fluxo-llm/
├── src/
│   ├── config.py            # Carregamento e validação centralizada das variáveis de ambiente
│   ├── input_handler.py     # Leitura de arquivos .txt (UTF-8/Latin-1) e validação de tamanho/formato
│   ├── llm_client.py        # Cliente OpenAI encapsulado com tratamento de timeout, rede e status HTTP
│   └── main.py              # Orquestrador da interface web Gradio (porta 8080)
├── exemplos/
│   └── noticia_exemplo.txt  # Texto de exemplo para validação funcional
├── .env.example             # Modelo de variáveis de ambiente (sem credenciais reais)
├── Dockerfile               # Receita de empacotamento Linux/AMD64 para o Devel LLM Portal
├── requirements.txt         # Dependências isoladas do módulo (openai, gradio, python-dotenv)
└── README.md                # Documentação técnica do módulo
```

## Validação de Entradas e Tratamento de Erros

Para evitar que falhas de rede ou dados inconsistentes interrompam a execução do container, o fluxo implementa camadas explícitas de proteção:

* **Validação de Entrada (`input_handler.py`):**
  * Bloqueia submissões vazias ou textos com menos de `30` caracteres.
  * Verifica a extensão `.txt` no upload de arquivos e realiza fallback automático de codificação (`UTF-8` $\rightarrow$ `Latin-1`).
  * Aplica truncamento preventivo em textos acima de `15.000` caracteres, exibindo aviso ao usuário para evitar estouro da janela de contexto.
* **Resiliência na Chamada ao LLM (`llm_client.py`):**
  * `APITimeoutError`: informa de forma amigável quando o modelo ultrapassa o tempo limite configurado (`LLM_TIMEOUT`), situação comum no carregamento inicial na GPU do portal.
  * `APIConnectionError`: alerta sobre falha de comunicação com a rede interna (`llm-network`) ou janela de agendamento encerrada.
  * `APIStatusError`: reporta o código HTTP retornado pelo endpoint institucional (ex.: modelo inválido ou serviço indisponível).

## Configuração de Ambiente

1. Dentro da pasta `p0-primeiro-fluxo-llm/`, crie o arquivo `.env` a partir do modelo `.env.example`:
   ```bash
   cp .env.example .env
   ```

2. Configure os parâmetros do **Devel LLM Portal**:
   ```env
   LLM_API_URL=https://llm-internal.softex:9001/v1
   LLM_MODEL=qwen3.5:9b-q4_K_M
   LLM_API_KEY=anything
   VERIFY_SSL=false
   LLM_TIMEOUT=300
   ```

> **Nota de segurança:** O arquivo `.env` e os pacotes empacotados (`*.tar`) estão listados no `.gitignore` e não são versionados no repositório.

## Como Executar e Validar

### 1. Empacotamento e Deploy no Devel LLM Portal (Docker)

1. **Construa a imagem Docker** (substituindo pelo seu e-mail cadastrado sem caracteres especiais):
   ```bash
   cd p0-primeiro-fluxo-llm
   docker build --platform linux/amd64 -t seuemailsemcaracteres .
   ```

2. **Exporte a imagem para `.tar`:**
   ```bash
   docker save --platform linux/amd64 -o seuemailsemcaracteres.tar seuemailsemcaracteres
   ```

3. **Envie e teste no Portal:**
   * Reserve um horário na aba **Agenda** do **Devel LLM Portal**.
   * Em **Enviar container**, informe a porta **`8080`** e faça o upload do arquivo `.tar`.
   * Clique em **Iniciar**, aguarde o LLM ficar disponível e acesse **Abrir 8080/tcp**.
   * Valide tanto o **cenário de falha controlada** (envio vazio ou texto curto) quanto o **cenário de sucesso** (upload de `exemplos/noticia_exemplo.txt`).

### 2. Execução Local (Interface Web)

Com o ambiente virtual ativado e um endpoint compatível configurado no `.env` local:
```bash
cd p0-primeiro-fluxo-llm
python src/main.py
```
Acesse `http://localhost:8080` no navegador.