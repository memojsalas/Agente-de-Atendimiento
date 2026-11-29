# Assistente de Agendamento com IA — Oficina Mecânica "Auto Fácil"

Protótipo de agente de Inteligência Artificial executado via terminal, desenvolvido em Python com execução 100% local e gratuita utilizando **Ollama** (`qwen2.5:1.5b`). O sistema interpreta pedidos de agendamento de revisão em linguagem natural, verifica a disponibilidade em uma ferramenta simulada, valida os dados do cliente e exige confirmação humana antes de persistir o registro em arquivo.

---

## Tecnologias Utilizadas
* **Python 3.10+**
* **Ollama** (execução local de LLM gratuito e livre)
* **Modelo LLM:** `qwen2.5:1.5b`
* **Armazenamento:** Arquivo texto local (`agendamentos.txt`)

---

## Como Instalar e Executar pelo Terminal (Windows / PowerShell)

1. **Instale o Ollama pelo terminal:**
   ```powershell
   winget install Ollama.Ollama
   ```
   *(Após a primeira instalação, feche e abra um novo terminal para que o comando `ollama` seja reconhecido).*

2. **Ative o servidor local do Ollama em segundo plano:**
   ```powershell
   Start-Process ollama -ArgumentList "serve" -WindowStyle Hidden
   ```

3. **Baixe o modelo de IA e configure o ambiente virtual Python:**
   ```powershell
   # Baixar o modelo leve e gratuito
   ollama pull qwen2.5:1.5b

   # Criar e ativar o ambiente virtual
   python -m venv .venv
   .venv\Scripts\activate

   # Instalar a biblioteca oficial do Ollama
   pip install ollama
   ```

4. **Execute o assistente de atendimento:**
   ```powershell
   python agente_auto_facil.py
   ```

---

## Etapa 7 – Desenho do Fluxo e os 3 Limites do Sistema

### 1. Fluxograma Visual Interativo (Renderizado no GitHub)

```mermaid
flowchart TD
    A([Início no Terminal]) --> B[/Recebe mensagem do cliente/]
    B --> C[Sanitização e validação de segurança]
    C --> D{Mensagem válida?}
    
    D -- Não --> E[Incrementa contador de tentativas]
    D -- Sim --> F["LLM Local (qwen2.5:1.5b)<br/>Extrai apenas o horário (ex: 14h)"]
    
    F --> G["Ferramenta: ver_horarios_livres()<br/>['08h', '10h', '14h', '16h']"]
    G --> H{Horário está livre?}
    
    H -- Não --> E
    E --> I{Tentativas < 3?}
    I -- Sim --> B
    I -- Não --> J([Encerra com mensagem educada])
    
    H -- Sim --> K[Coleta e valida dados:<br/>Placa, Marca, Modelo e Telefone]
    K --> L{Confirmação Humana:<br/>Confirmar agendamento? S/N}
    
    L -- N --> M([Cancela sem gravar])
    L -- S --> N[(Salva em agendamentos.txt)]
    N --> O([Encerra com confirmação])

    style A fill:#1e293b,stroke:#38bdf8,stroke-width:2px,color:#fff
    style F fill:#0f172a,stroke:#a855f7,stroke-width:2px,color:#fff
    style G fill:#0f172a,stroke:#3b82f6,stroke-width:2px,color:#fff
    style L fill:#451a03,stroke:#f59e0b,stroke-width:2px,color:#fff
    style N fill:#064e3b,stroke:#10b981,stroke-width:2px,color:#fff
    style J fill:#450a0a,stroke:#ef4444,stroke-width:2px,color:#fff
```

### 2. Diagrama Estrutural em Texto (Para leitura direta no Terminal / VS Code)

```text
╔════════════════════════════════════════════════════════════════════════════╗
║               FLUXO DE EXECUÇÃO — AGENTE OFICINA AUTO FÁCIL                ║
╚════════════════════════════════════════════════════════════════════════════╝
                                      │
                                      ▼
                     ┌─────────────────────────────────┐
                     │     1. ENTRADA DO CLIENTE       │◄───────────────┐
                     │   Recebe pedido no terminal     │                │
                     └────────────────┬────────────────┘                │
                                      │                                 │
                                      ▼                                 │
                     ┌─────────────────────────────────┐                │
                     │   2. CAMADA DE SEGURANÇA (RQ07) │                │
                     │ Sanitiza texto e bloqueia abuso │                │
                     └────────────────┬────────────────┘                │
                                      │                                 │
                                      ▼                                 │
                     ┌─────────────────────────────────┐                │
                     │   3. INTELIGÊNCIA ARTIFICIAL    │                │
                     │  Ollama (qwen2.5:1.5b) extrai   │                │
                     │     apenas o horário (XXh)      │                │
                     └────────────────┬────────────────┘                │
                                      │                                 │
                                      ▼                                 │
                     ┌─────────────────────────────────┐                │
                     │  4. FERRAMENTA DE AGENDA (RQ02) │                │
                     │     ver_horarios_livres()       │                │
                     │   ["08h", "10h", "14h", "16h"]  │                │
                     └────────────────┬────────────────┘                │
                                      │                                 │
                        ┌─────────────┴─────────────┐                   │
                        │                           │                   │
                 [INDISPONÍVEL]               [DISPONÍVEL]              │
                        │                           │                   │
                        ▼                           ▼                   │
        ┌───────────────────────────────┐  ┌─────────────────────────┐  │
        │   5A. CONTROLE DE TENTATIVAS  │  │  5B. CADASTRO E VALIDA  │  │
        │     Tentativas < 3? (RQ05)    │  │ Placa, Marca, Modelo,   │  │
        └───────┬───────────────┬───────┘  │      e Telefone         │  │
                │               │          └────────────┬────────────┘  │
              [SIM]           [NÃO]                     │               │
                │               │                       ▼               │
                │               ▼          ┌─────────────────────────┐  │
                │  ┌─────────────────────┐ │  6. CONFIRMAÇÃO HUMANA  │  │
                │  │ Encerra atendimento │ │ Confirmar? (S/N) (RQ04) │  │
                │  │ com msg educada     │ └───────┬─────────┬───────┘  │
                │  └─────────────────────┘         │         │          │
                │                                [NÃO]     [SIM]        │
                │                                  │         │          │
                │                                  ▼         ▼          │
                │                       ┌──────────────┐ ┌────────────┐ │
                │                       │ Descarta     │ │ Grava em   │ │
                │                       │ sem salvar   │ │ .txt       │ │
                │                       └──────────────┘ └────────────┘ │
                └───────────────────────────────────────────────────────┘
```

### Os 3 Limites Principais do Protótipo

1. **Limite de Tentativas de Interação (Máximo de 3 tentativas):** Para evitar loops infinitos de erro ou consumo desnecessário de processamento local, o cliente tem no máximo 3 chances para informar um horário válido e disponível antes de o programa encerrar com uma mensagem educada.
2. **Limite de Agenda Estática (Sem baixa automática de horários):** A função `ver_horarios_livres()` devolve sempre uma lista fixa em memória (`08h`, `10h`, `14h`, `16h`). O sistema não consulta o arquivo `agendamentos.txt` para remover um horário já reservado.
3. **Limite de Interpretação Temporal e Contextual:** O modelo atua apenas como extrator pontual de horas cheias no mesmo dia. Ele não interpreta datas futuras (ex.: *"quinta-feira que vem"*), períodos vagos (ex.: *"no fim da tarde"*) nem mantém histórico entre execuções diferentes.

---

## Etapa 8 – O que o Agente NÃO Faz e Melhorias Futuras

### O que o agente NÃO faz atualmente:
* **Não gerencia datas ou calendário real:** Trabalha apenas com uma lista fixa de 4 horários sem distinção de dia, mês ou dia da semana.
* **Não impede agendamentos duplicados:** Se dois clientes solicitarem o horário das `10h` em execuções seguidas, ambos conseguirão registrar o agendamento, pois a ferramenta simulada não lê os registros anteriores.
* **Não realiza cancelamentos ou reagendamentos:** O fluxo contempla exclusivamente a criação de novos agendamentos.
* **Não possui integração com canais externos:** Opera exclusivamente via terminal local, sem conexão com WhatsApp, Telegram ou interface web.

### O que eu melhoraria em uma próxima versão:
1. **Persistência em Banco de Dados (SQLite):** Substituir o arquivo `agendamentos.txt` por um banco de dados relacional para registrar data, hora e status do serviço, bloqueando conflitos de horário automaticamente.
2. **Tool Calling Nativo com Agenda Dinâmica:** Conectar a função `ver_horarios_livres(data)` diretamente ao banco de dados para retornar apenas os horários realmente vagos na data solicitada.
3. **Integração com Mensageria (WhatsApp / Telegram):** Conectar o núcleo do agente a um webhook de atendimento para que o cliente envie mensagens pelo celular, mantendo um painel simples de aprovação humana para o atendente da oficina.
4. **Suporte a Datas Relativas:** Injetar a data e o dia da semana atuais no prompt do sistema para que o LLM converta expressões naturais como *"amanhã às 14h"* em datas exatas.