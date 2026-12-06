# P0 — Resumidor de Notícias (Primeiro Fluxo Funcional com LLM)

**Problema:** Transformar matérias e notícias longas em resumos executivos estruturados de leitura rápida, integrando uma interface web simples à infraestrutura institucional de Modelos de Linguagem (LLMs).

---

## Arquitetura e Estrutura do Módulo

O módulo utiliza a biblioteca **Gradio** para disponibilizar uma interface web na porta `8080` (permitindo colar textos ou enviar arquivos `.txt` diretamente pelo navegador) e o SDK **OpenAI** configurado para comunicar-se com o servidor interno do **Devel LLM Portal**.

```text
p0-primeiro-fluxo-llm/
├── src/
│   └── main.py              # Aplicação Gradio e cliente de integração com o LLM
├── exemplos/
│   └── noticia_exemplo.txt  # Texto de exemplo para validação rápida
├── .env.example             # Modelo de variáveis de ambiente (sem credenciais reais)
├── Dockerfile               # Receita de empacotamento para o Devel LLM Portal
├── requirements.txt         # Dependências isoladas do módulo
└── README.md                # Documentação do desafio P0
```

---

## Configuração de Ambiente

1. Dentro da pasta `p0-primeiro-fluxo-llm/`, crie uma cópia do arquivo de modelo `.env.example` chamada `.env`:
   ```bash
   cp .env.example .env
   ```

2. Preencha o `.env` com os parâmetros do **Devel LLM Portal**:
   ```env
   LLM_API_URL=https://llm-internal.softex:9001/v1
   LLM_MODEL=qwen3.5:9b-q4_K_M
   LLM_API_KEY=anything
   VERIFY_SSL=false
   ```

> **Nota de segurança:** O arquivo `.env` está listado no `.gitignore` e nunca deve ser versionado no repositório.

---

## Como Executar

### 1. Empacotamento e Deploy no Devel LLM Portal (Docker)

O endpoint `llm-internal.softex:9001` opera exclusivamente dentro da rede interna do portal. Para executar o fluxo:

1. **Construa a imagem Docker** (substituindo pelo seu e-mail cadastrado sem caracteres especiais):
   ```bash
   cd p0-primeiro-fluxo-llm
   docker build --platform linux/amd64 -t seuemailsemcaracteres .
   ```

2. **Exporte a imagem para o formato `.tar`:**
   ```bash
   docker save --platform linux/amd64 -o seuemailsemcaracteres.tar seuemailsemcaracteres
   ```

3. **Envie e inicie no Portal:**
   * No **Devel LLM Portal**, reserve um horário na aba **Agenda**.
   * Acesse **Enviar container**, informe a porta **`8080`** e faça o upload do arquivo `.tar`.
   * Clique em **Iniciar**, aguarde o status do LLM ficar disponível e clique em **Abrir 8080/tcp**.

### 2. Execução Local (Interface Web)

Caso utilize um endpoint externo compatível com a API da OpenAI configurado no seu `.env` local:

```bash
cd p0-primeiro-fluxo-llm
python src/main.py
```
Acesse `http://localhost:8080` no navegador para testar o envio de notícias via texto ou arquivo `.txt`.