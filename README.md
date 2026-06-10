# 💸 financIA

Assistente Financeiro com Inteligência Artificial capaz de registrar receitas e despesas utilizando linguagem natural, armazenar os dados em SQLite e exibir um dashboard interativo em tempo real.

---

## 🚀 Funcionalidades

- Registro de receitas e despesas por conversa.
- Classificação automática de transações.
- Consulta de saldo e balanço financeiro.
- Dashboard com filtros dinâmicos.
- Histórico de transações.
- Memória de contexto para cada usuário.
- Banco de dados SQLite local.
- Integração com Google Gemini.

---

## 🛠️ Tecnologias Utilizadas

- Python 3.11+
- Streamlit
- Google Gemini 2.5 Flash
- Agno Framework
- SQLite
- Pandas

---

## 📂 Estrutura do Projeto

```text
financIA/
│
├── app.py                # Interface principal Streamlit
├── agent.py              # Configuração do agente IA
├── database.py           # Funções do banco SQLite
├── requirements.txt      # Dependências do projeto
├── gastos.db             # Banco de dados financeiro (gerado automaticamente)
└── memoria_chat.db       # Banco de memória do chatbot (gerado automaticamente)
```

---

## 📋 Pré-requisitos

Antes de iniciar, certifique-se de possuir:

- Python 3.12 (recomendado). **Não use o Python 3.14** — algumas dependências ainda não são compatíveis.
- Chave de API do Google Gemini
- Git (opcional)

---

## ⚙️ Instalação

### 1. Clone o repositório

```bash
git clone https://github.com/Brenno-Miranda/financIA.git
cd financIA
```

Ou extraia o arquivo ZIP baixado e abra a pasta no VS Code.

---

### 2. Crie um ambiente virtual

> ⚠️ **Importante:** este projeto não funciona com Python 3.14 (algumas dependências ainda não têm suporte). Use o **Python 3.12** (ou 3.11/3.13).
>
> Se você tem várias versões do Python instaladas no Windows, use o `py launcher` para escolher a 3.12 explicitamente: `py -3.12 -m venv venv`.

#### Windows

```bash
py -3.12 -m venv venv
venv\Scripts\activate
```

#### Linux / Mac

```bash
python3.12 -m venv venv
source venv/bin/activate
```

---

### 3. Instale as dependências

```bash
pip install -r requirements.txt
```

---

## 🔑 Configuração da API Gemini

Crie um arquivo chamado `.env` na raiz do projeto.

Exemplo:

```env
GOOGLE_API_KEY=SUA_CHAVE_DO_GEMINI
```

Você pode obter uma chave gratuitamente em:

https://aistudio.google.com/app/apikey

---

## ▶️ Executando o Projeto

Após instalar as dependências e configurar a API:

```bash
streamlit run app.py
```

Ao iniciar corretamente, o terminal exibirá algo semelhante:

```text
Local URL: http://localhost:8501
```

Abra o navegador e acesse:

```text
http://localhost:8501
```

---

## 🤖 Executando o Bot do Telegram

Além do dashboard Streamlit, o projeto possui um bot do Telegram (`main.py`) que usa o mesmo agente.

### 1. Crie o bot no Telegram

1. No Telegram, fale com o **@BotFather**.
2. Envie `/newbot` e siga as instruções para criar seu bot.
3. Copie o **token** gerado.

### 2. Configure o token no `.env`

Adicione a seguinte linha ao arquivo `.env` (junto com a `GOOGLE_API_KEY`):

```env
TOKEN_TELEGRAM=SEU_TOKEN_DO_BOTFATHER
```

### 3. Execute o bot

Com o ambiente virtual ativado:

```bash
python main.py
```

Se aparecer "Bot iniciado com sucesso!", é só abrir uma conversa com seu bot no Telegram e mandar mensagens normalmente. Comandos disponíveis:

- `/start` — mensagem de boas-vindas
- `/saldo` — mostra o balanço atual (total de entradas, saídas e saldo)
- `/extrato` — lista as últimas 20 transações registradas

Para tudo o mais (registrar gastos/ganhos e consultas mais específicas), basta conversar em linguagem natural. Exemplos:

- `Gastei R$ 45 com Uber hoje`
- `Recebi R$ 1500 de um freela`
- `Lista meus gastos por categoria de 01/06/2026 até hoje`
- `Quanto gastei com comida este mês?`
- `Quanto recebi de receita esse mês?`

> ⚠️ Mantenha o terminal aberto enquanto o bot estiver rodando — assim que ele for fechado, o bot para de responder.

---

## ⚠️ Erro "503 UNAVAILABLE" / "model is currently experiencing high demand"

Esse erro vem da **API do Google Gemini**, não do código — significa que os servidores do Gemini estão sobrecarregados no momento. Não é algo que dá para corrigir no projeto.

O que fazer:

- Aguarde alguns segundos/minutos e tente enviar a mensagem novamente.
- Se persistir por muito tempo, verifique o status da API em https://status.cloud.google.com/.
- Você pode trocar o modelo em [agent.py](agent.py) (parâmetro `Gemini(id="gemini-2.5-flash")`) por outro modelo disponível na sua conta, como `gemini-2.0-flash`, caso o `2.5-flash` esteja indisponível com frequência.

---

## ⚠️ Erro "ModuleNotFoundError: No module named 'agno'" (mesmo com o venv ativado)

Esse erro acontece quando o arquivo é executado com o **Python global (3.14)** em vez do Python do **venv (3.12)**, mesmo que o prompt mostre `(venv)`. Isso costuma acontecer ao usar o botão "Run" do VS Code com o interpretador errado selecionado.

Soluções:

1. **Rode pelo terminal usando `python` (sem caminho completo)**, com o venv ativado:
   ```bash
   venv\Scripts\activate
   python main.py
   ```
2. **Ou chame o Python do venv diretamente**:
   ```bash
   venv\Scripts\python.exe main.py
   ```
3. **No VS Code**, pressione `Ctrl+Shift+P` → "Python: Select Interpreter" → escolha o interpretador dentro de `venv\Scripts\python.exe`.

---

## 💬 Exemplos de Uso

### Registrar despesa

```text
Gastei R$ 45 com Uber hoje.
```

### Registrar receita

```text
Recebi R$ 1.500 de um trabalho freelancer.
```

### Consultar saldo

```text
Qual é meu saldo atual?
```

### Consultar despesas

```text
Quanto gastei este mês?
```

### Consultar balanço

```text
Mostre meu balanço financeiro.
```

---

## 🗄️ Banco de Dados

O sistema cria automaticamente dois bancos SQLite.

### gastos.db

Responsável por armazenar:

- Receitas
- Despesas
- Categorias
- Datas
- Usuários

### memoria_chat.db

Responsável por armazenar:

- Histórico das conversas
- Contexto do agente
- Memória das sessões

---

## ❗ Solução de Problemas

### Erro: GOOGLE_API_KEY não encontrada

Verifique se existe um arquivo `.env` na raiz do projeto contendo:

```env
GOOGLE_API_KEY=sua_chave_aqui
```

---

### Erro: ModuleNotFoundError

Reinstale as dependências:

```bash
pip install -r requirements.txt
```

---

### Erro: streamlit não encontrado

Instale o Streamlit:

```bash
pip install streamlit
```

---

### Erro ao conectar com o Gemini

Verifique:

- Se a chave está correta.
- Se a API Gemini está habilitada.
- Se o arquivo `.env` está na pasta principal do projeto.

---

## 🎯 Objetivo do Projeto

O financIA foi desenvolvido para demonstrar a aplicação de Inteligência Artificial em gestão financeira pessoal, utilizando:

- Agentes autônomos
- Function Calling
- Processamento de Linguagem Natural (NLP)
- Banco de dados SQLite
- Dashboards interativos

---

## 👨‍💻 Como Executar Rapidamente no Windows

Abra o terminal dentro da pasta do projeto:

```bash
py -3.12 -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

Crie o arquivo `.env`:

```env
GOOGLE_API_KEY=SUA_CHAVE_DO_GEMINI
```

Execute:

```bash
streamlit run app.py
```

Acesse:

```text
http://localhost:8501
```

---

## 📄 Licença

Projeto desenvolvido para fins acadêmicos e educacionais.