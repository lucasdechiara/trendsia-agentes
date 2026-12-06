# Relatório de Execução — P0 (Resumidor de Notícias com LLM)

## 1. Evolução por Nível

* **Nível Básico (`p0-basico`):** Construção do fluxo funcional inicial conectando uma interface web Gradio (porta `8080`) ao endpoint institucional do Devel LLM Portal (`qwen3.5:9b-q4_K_M`) via cliente compatível com OpenAI, empacotado em container Docker (`linux/amd64`).
* **Nível Intermediário (`p0-intermediario`):** Refatoração do script inicial em módulos com responsabilidades separadas (`config.py`, `input_handler.py`, `llm_client.py` e `main.py`), adição de suporte a upload de arquivos `.txt` com validação de tamanho/extensão e tratamento de erros de rede e *timeout*.
* **Nível Avançado (`p0-avancado`):** Implementação de validação estrita de URL e credencial (`LLM_API_KEY`), distinção entre falha de autenticação (`401/403`) e modelo indisponível (`404`), startup resiliente, logs estruturados com medição de latência e suíte de 16 testes unitários automatizados com `pytest`.

---

## 2. Decisões Principais

### Decisão 1: Separação em módulos especializados (`config`, `input_handler`, `llm_client`, `main`)
* **Alternativa considerada:** Manter toda a lógica de interface, leitura de arquivo, configuração e chamada HTTP em um único arquivo `main.py`.
* **Justificativa:** Isolar as regras de negócio da interface Gradio facilita a manutenção, permite testar cada componente de forma independente com `pytest` e evita acoplamento entre camada visual e comunicação de rede.

### Decisão 2: Remoção de *fallback* silencioso para `LLM_API_KEY` no código
* **Alternativa considerada:** Assumir `"anything"` como valor padrão diretamente no `os.getenv("LLM_API_KEY", "anything")` dentro de `config.py`.
* **Justificativa:** Um *fallback* interno mascarava o cenário de credencial ausente. Exigir explicitamente a variável no ambiente (mantendo o valor padrão apenas no `.env.example` e na configuração do portal) garante que a aplicação bloqueie execuções sem credencial configurada.

### Decisão 3: Testes unitários com *mocks* (`unittest.mock` e `monkeypatch`)
* **Alternativa considerada:** Realizar apenas testes manuais diretamente contra o servidor LLM institucional.
* **Justificativa:** O acesso ao Devel LLM Portal depende de janela de agendamento e consome recursos de GPU. O uso de *mocks* permite validar determinística e instantaneamente cenários difíceis de reproduzir manualmente (erros `401`, `404`, *timeout* e queda de rede).

### Decisão 4: Aumento do *timeout* padrão para 300 segundos (`LLM_TIMEOUT=300`)
* **Alternativa considerada:** Utilizar o *timeout* padrão curto da biblioteca HTTP.
* **Justificativa:** Na primeira requisição dentro da janela agendada, o servidor institucional precisa carregar o modelo `qwen3.5:9b-q4_K_M` na GPU (*cold start*), o que pode levar mais de um minuto.

---

## 3. Testes e Resultados

| Teste | Entrada ou Situação | Resultado Esperado | Resultado Obtido |
| :--- | :--- | :--- | :--- |
| **Entrada vazia (Portal)** | Submissão com campo de texto vazio e sem arquivo `.txt` | Bloqueio antes da chamada à LLM com aviso orientativo | `Entrada vazia: cole o texto da noticia ou envie um arquivo .txt antes de enviar.` (Aprovado) |
| **Texto muito curto (Portal)** | Submissão com texto de apenas 3 caracteres | Bloqueio por não atingir o mínimo de 30 caracteres | `Texto muito curto (3 caracteres). Forneca uma noticia com pelo menos 30 caracteres.` (Aprovado) |
| **Resumo válido (Portal)** | Envio de notícia completa (`noticia_exemplo.txt`) com `LLM_API_KEY=anything` | Geração de resumo estruturado (manchete, 3 pontos-chave e impacto) e log de latência | Resumo estruturado gerado com sucesso e tempo registrado nos logs (Aprovado) |
| **Credencial ausente (Portal)** | Container iniciado sem definir `LLM_API_KEY` nas variáveis de ambiente | Interface abre sem *crash* e exibe erro de configuração ao submeter | `Erro de Configuracao: Credencial ausente: defina a variavel LLM_API_KEY...` (Aprovado) |
| **Credencial inválida (`pytest`)** | Simulação de resposta HTTP `401` (`openai.AuthenticationError`) | Mensagem específica orientando verificar `LLM_API_KEY` | Retornou `Credencial invalida ou nao autorizada...` (Aprovado) |
| **Modelo indisponível (`pytest`)** | Simulação de resposta HTTP `404` (`openai.NotFoundError`) | Mensagem específica indicando que `LLM_MODEL` não foi encontrado | Retornou `Indisponibilidade do modelo (HTTP 404)...` (Aprovado) |
| **Falha de rede e Timeout (`pytest`)** | Simulação de `APIConnectionError` e `APITimeoutError` | Mensagens amigáveis sem exposição de *stack trace* | Retornou alertas claros de falha de comunicação e *timeout* (Aprovado) |
| **Truncamento de texto (`pytest`)** | Entrada textual acima de 15.000 caracteres | Corte automático no limite com aviso ao usuário | Texto truncado em 15.000 caracteres com aviso exibido (Aprovado) |

---

## 4. Falhas e Limitações

* **O que aconteceu:** Ao subir a imagem Docker do Nível Avançado no Devel LLM Portal deixando o campo *Variáveis de ambiente* em branco (como funcionava nos níveis anteriores), a aplicação passou a exibir erro de credencial ausente ao tentar processar uma notícia.
* **Como foi identificado:** Durante a validação funcional no portal após o *build* da versão avançada.
* **Como foi tratado:** Como o `.env` local não é empacotado no container por segurança (`.gitignore`) e o código passou a exigir `LLM_API_KEY` sem *fallback* silencioso, a variável `LLM_API_KEY=anything` foi configurada explicitamente no painel de variáveis de ambiente do container no portal, restabelecendo o funcionamento normal.
* **Limitação remanescente:** O *cold start* da primeira requisição no portal ainda exige aguardar o carregamento do modelo em GPU, e a interface atual processa uma notícia por vez de forma síncrona (sem *streaming* de tokens na tela).

---

## 5. Uso de IA no Desenvolvimento

| Ferramenta Utilizada | Tarefa Delegada | Resultado Aproveitado | Correções ou Alterações Realizadas | Forma de Verificação |
| :--- | :--- | :--- | :--- | :--- |
| **Gemini (Assistente de Engenharia)** | Planejamento arquitetural por níveis, revisão de cobertura de requisitos, elaboração de prompts de implementação, geração de documentação (`README.md`) e estruturação do fluxo Git (PRs e tags). | Estrutura modular de 4 arquivos, matriz de tratamento de exceções (`AuthenticationError`, `NotFoundError`, `APITimeoutError`), descrições de Pull Requests e roteiro de testes. | Ajuste na validação estrita de `LLM_API_KEY` e `LLM_API_URL` ao revisar lacunas do escopo intermediário antes de fechar o nível avançado. | Revisão manual do código gerado, inspeção de *diffs* nos Pull Requests e auditoria de tags (`git ls-remote`). |
| **Google Antigravity (Agente de Código)** | Geração e refatoração dos módulos Python (`config.py`, `input_handler.py`, `llm_client.py`, `main.py`) e criação da suíte de testes unitários em `tests/`. | Implementação limpa dos módulos e dos 16 casos de teste utilizando `pytest`, `monkeypatch` e `unittest.mock`. | Configuração explícita de `LLM_TIMEOUT=300` no `.env` local e ajuste nas variáveis de ambiente do container no portal. | Execução local com `pytest p0-primeiro-fluxo-llm/tests -v` (16/16 aprovados) e testes reais em container Docker no Devel LLM Portal. |

---

## 6. Reflexão Final

* **Principal aprendizado:** Compreender na prática que integrar uma LLM em produção envolve muito mais do que fazer uma chamada à API — exige prever falhas de infraestrutura (certificados SSL internos, *cold start*, *timeout*), proteger credenciais e validar entradas antes de consumir recursos computacionais.
* **Competência mais desenvolvida:** Engenharia de software aplicada a sistemas com IA, especificamente modularização de código, escrita de testes unitários isolados com *mocks* e controle de versão profissional com *branches*, *Pull Requests* e *tags* semânticas.
* **Aspecto que ainda precisa ser aprimorado:** Adicionar suporte a respostas em *streaming* na interface web para melhorar a percepção de latência durante gerações longas e automatizar a execução do `pytest` via pipeline de CI (GitHub Actions) a cada novo *Pull Request*.