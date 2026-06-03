# 🚀 IsyShell - Orquestrador de Automação de Infraestrutura

**MVP Hackathon | Full-Stack | Segurança Enterprise**

---

## 📋 Visão Geral

IsyShell é um **orquestrador seguro de automação de infraestrutura** desenvolvido especificamente para o Hackathon com foco nos 3 pilares estratégicos:

### 🎯 3 Objetivos de Negócio

1. **Eliminar o Erro Humano** - Tirar o técnico da tela preta (terminal) e dar botões à prova de falhas
2. **Segurança Zero Trust** - Validação de token + bloqueio de command injection + whitelist de scripts
3. **Auditoria Total** - Gravar 100% das ações (IP, timestamp, output, status) para compliance

**Stack:**
- **Backend:** Python 3.11 + FastAPI + SQLAlchemy + Pydantic
- **Frontend:** HTML5 + Tailwind CSS + JavaScript Puro
- **Banco:** SQLite com auditoria completa
- **Design:** Corporativo Isy.One (Azul Marinho + Amarelo)

---

## 🔒 Segurança Implementada

### ✅ 1. Validação de Token Global (Zero Trust)

Todos os endpoints protegidos requerem header `X-Isy-Token`:

```bash
curl -H "X-Isy-Token: 544c5787a1f8e9c4d2b6f3a5e7c9d1b8" \
     http://127.0.0.1:8000/api/v1/scripts/execute
```

**Se inválido → HTTP 401 Unauthorized** ✅

---

### ✅ 2. Proteção contra Command Injection

**Validação Pydantic + Regex:**

- Bloqueiam caracteres perigosos: `| & ; $ ` \n \r > < ( )`
- Apenas: A-Z, 0-9, underscore, hyphen permitidos
- Exemplo de bloqueio:
  ```bash
  ❌ BLOQUEADO: "script; rm -rf /"
  ❌ BLOQUEADO: "script | cat /etc/passwd"
  ✅ PERMITIDO: "clean_logs"
  ```

**Subprocess Seguro:**

```python
# ✅ SEGURO - Usa lista de args (não string)
subprocess.run(['powershell', '-Command', 'Get-Process'], capture_output=True)

# ❌ INSEGURO (código NÃO usa isso)
subprocess.run('powershell Get-Process', shell=True)
```

---

### ✅ 3. Auditoria Completa (100% dos eventos)

Tabela `log_auditoria` registra:
- 🆔 **ID único** para rastreabilidade
- 🌐 **IP do operador** para auditoria
- 📜 **Script executado** (nome)
- ✅ **Status** (success, error, timeout)
- 📤 **Output completo** (stdout + stderr)
- 🔢 **Código de retorno**
- ⏰ **Timestamp** (UTC)

---

### ✅ 4. Whitelist de Scripts

Apenas scripts **hardcoded** são executáveis:

```python
SCRIPTS_PERMITIDOS = {
    'clean_logs': {...},        # Limpar logs do servidor
    'restart_service': {...},   # Reiniciar serviço
    'disk_space': {...}         # Verificar espaço em disco
}
```

Tentativa de executar outro script → **HTTP 403 Forbidden** ✅

---

### ✅ 5. CORS Configurado

- Aceita requisições apenas de `localhost` e `127.0.0.1`
- Métodos: GET, POST, OPTIONS
- Headers customizados permitidos

---

## 🎨 Interface Frontend

### Design Corporativo Isy.One

```
┌─────────────────────────────────────────────────┐
│  🚀 IsyShell                                     │
│  Orquestrador Seguro de Automação               │
└─────────────────────────────────────────────────┘

🎯 AUTOMAÇÕES DISPONÍVEIS
┌──────────────────────────────────────────────────┐
│ 🧹 Limpar Logs  │ 🔄 Reiniciar   │ 💾 Espaço    │
│ [▶️ Executar]   │ [▶️ Executar]   │ [▶️ Executar] │
└──────────────────────────────────────────────────┘

📊 TERMINAL DE AUDITORIA
┌──────────────────────────────────────────────────┐
│ > [10:30:45] IP: 201.52.xxx.xxx                 │
│ > [10:30:46] Executando: clean_logs             │
│ > [10:30:47] ✅ Sucesso | ID: 550e8400...      │
│ > [10:30:48] Enviado para Discord               │
└──────────────────────────────────────────────────┘
```

**Cores:**
- Azul Marinho: `#0A0B2E` (fundo)
- Amarelo Vibrante: `#FFB800` (botões e destaque)

**Fontes:**
- Montserrat (títulos)
- Poppins (corpo)

---

## 📡 Arquitetura de APIs

### Fluxo de Orquestração (JavaScript)

```
Frontend (index.html)
    ↓
[1] Capturar IP do operador (ipapi.co/json)
    ↓
[2] POST /api/v1/scripts/execute com Token
    ↓
Backend (app.py)
    ├─ Valida token (401 se inválido)
    ├─ Pydantic sanitiza entrada (Anti-injection)
    ├─ Executa script com subprocess seguro
    └─ Registra tudo na auditoria SQLite
    ↓
[3] Resposta com audit_id
    ├─ Se SUCESSO → Webhook Discord 🎉
    └─ Se ERRO → Webhook Typebot (WhatsApp) 🚨
    ↓
[4] Terminal Web atualiza em tempo real
```

---

## 🚀 Como Executar

### **Pré-requisitos**

```bash
# Verificar Python 3.11+
python --version

# Verificar pip
pip --version
```

### **1️⃣ Instalar Dependências**

```bash
cd c:\Users\user\Downloads\IsyShell
pip install -r requirements.txt
```

Instala:
- `fastapi` - Framework web
- `uvicorn` - Servidor ASGI
- `sqlalchemy` - ORM para banco de dados
- `pydantic` - Validação e serialização

### **2️⃣ Rodar Backend (FastAPI)**

```bash
uvicorn app:app --reload
```

**Saída esperada:**
```
INFO:     Uvicorn running on http://127.0.0.1:8000
INFO:     Application startup complete
```

**URLs úteis:**
- 🔗 **API Base:** http://127.0.0.1:8000
- 📚 **Swagger UI:** http://127.0.0.1:8000/docs
- 🔍 **Redoc:** http://127.0.0.1:8000/redoc

### **3️⃣ Abrir Frontend**

**Opção A - Arquivo Local (mais simples):**
```bash
# Duplo-clique em index.html no Windows Explorer
```

**Opção B - Python HTTP Server:**
```bash
# Em outro terminal, na pasta IsyShell
python -m http.server 8001
```
Acesse: http://127.0.0.1:8001/index.html

**Opção C - VS Code Live Server:**
1. Instale extensão "Live Server" (ritwickdey.LiveServer)
2. Clique direito em `index.html` → "Open with Live Server"
3. Abre automaticamente em http://127.0.0.1:5500

---

## 📡 API Endpoints

### Health Check (sem autenticação)

```bash
GET /api/v1/health
```

**Resposta:**
```json
{
  "status": "healthy",
  "timestamp": "2026-06-01T10:30:00"
}
```

---

### Executar Script (COM TOKEN)

```bash
POST /api/v1/scripts/execute
```

**Headers obrigatórios:**
```
X-Isy-Token: 544c5787a1f8e9c4d2b6f3a5e7c9d1b8
Content-Type: application/json
```

**Body:**
```json
{
  "script_name": "clean_logs",
  "parameters": {}
}
```

**Resposta (Sucesso - 200):**
```json
{
  "status": "success",
  "data": {
    "script": "clean_logs",
    "execution_status": "success",
    "output": "Logs removidos com sucesso",
    "return_code": 0,
    "audit_id": "550e8400-e29b-41d4-a716-446655440000",
    "timestamp": "2026-06-01T10:30:45.123456"
  }
}
```

**Resposta (Erro - 401):**
```json
{
  "status": "error",
  "error": "Token inválido. Acesso negado."
}
```

**Resposta (Script não permitido - 403):**
```json
{
  "status": "error",
  "error": "Script 'hack_system' não está na whitelist"
}
```

---

### Listar Logs de Auditoria (COM TOKEN)

```bash
GET /api/v1/audit/logs?limit=10
```

**Headers obrigatórios:**
```
X-Isy-Token: 544c5787a1f8e9c4d2b6f3a5e7c9d1b8
```

**Resposta:**
```json
{
  "status": "success",
  "count": 3,
  "data": [
    {
      "id": "550e8400-e29b-41d4-a716-446655440000",
      "timestamp": "2026-06-01T10:30:45.123456",
      "ip_operador": "201.52.xxx.xxx",
      "script_name": "clean_logs",
      "status": "success",
      "output": "Logs removidos com sucesso",
      "return_code": 0
    }
  ]
}
```

---

## 🧪 Testar com cURL

### Health Check
```bash
curl http://127.0.0.1:8000/api/v1/health
```

### Executar Script "clean_logs"
```bash
curl -X POST http://127.0.0.1:8000/api/v1/scripts/execute \
  -H "Content-Type: application/json" \
  -H "X-Isy-Token: 544c5787a1f8e9c4d2b6f3a5e7c9d1b8" \
  -d '{
    "script_name": "clean_logs",
    "parameters": {}
  }'
```

### Tentar Executar Script Não Permitido (será bloqueado)
```bash
curl -X POST http://127.0.0.1:8000/api/v1/scripts/execute \
  -H "Content-Type: application/json" \
  -H "X-Isy-Token: 544c5787a1f8e9c4d2b6f3a5e7c9d1b8" \
  -d '{
    "script_name": "rm -rf /",
    "parameters": {}
  }'
```

**Resultado: HTTP 422** (Validação Pydantic bloqueia) ✅

### Listar Últimos 5 Logs de Auditoria
```bash
curl http://127.0.0.1:8000/api/v1/audit/logs?limit=5 \
  -H "X-Isy-Token: 544c5787a1f8e9c4d2b6f3a5e7c9d1b8"
```

---

## 🗄️ Estrutura de Dados

### Tabela: LogAuditoria

```sql
CREATE TABLE log_auditoria (
    id VARCHAR PRIMARY KEY,
    ip_operador VARCHAR,
    script_name VARCHAR,
    status VARCHAR,
    output VARCHAR,
    return_code INTEGER,
    timestamp DATETIME
);
```

**Exemplo de registro:**
```
id: 550e8400-e29b-41d4-a716-446655440000
ip_operador: 201.52.123.456
script_name: clean_logs
status: success
output: "Logs removidos com sucesso\nProcessados 15 arquivos"
return_code: 0
timestamp: 2026-06-01 10:30:45.123456
```

---

## 🎓 Arquitetura Didática (para Banca)

### Fluxo Seguro do Hackathon

```
┌─ SEGURANÇA ─────────────────┐
│  1. Token Validation       │
│  2. Pydantic Anti-Injection│
│  3. Subprocess.run Seguro  │
│  4. Whitelist Scripts      │
├─ AUDITORIA ─────────────────┤
│  5. Log Timestamp          │
│  6. IP do Operador         │
│  7. Output Completo        │
│  8. Status da Execução     │
├─ USABILIDADE ──────────────┤
│  9. Botões à Prova de Erro │
│ 10. Terminal Web em Tempo  │
│    Real                    │
│ 11. Notificações Webhook   │
│ 12. UX Zero-Friction       │
└────────────────────────────┘
```

---

## 🔧 Troubleshooting

### Erro: "Módulo não encontrado: fastapi"
```bash
pip install -r requirements.txt
```

### Erro: "Conexão recusada em 127.0.0.1:8000"
- Verifique se o backend está rodando
- Execute: `uvicorn app:app --reload`
- Espere pela mensagem "Application startup complete"

### Erro: "Token inválido"
- Use o token correto: `544c5787a1f8e9c4d2b6f3a5e7c9d1b8`
- Certifique-se de passar no header: `X-Isy-Token: `

### Erro: "CORS Policy blocked"
- CORS já está configurado para localhost
- Verifique se frontend está em `http://127.0.0.1` ou `http://localhost`

### Terminal Web vazio ou com erros
- Abra o console do navegador (F12)
- Verifique a aba "Console" para erros
- Limpe o cache (Ctrl+Shift+R)

---

## 📁 Estrutura de Arquivos

```
IsyShell/
├── app.py                    # Backend FastAPI com segurança + auditoria
├── index.html                # Frontend HTML5 + Tailwind CSS + JS
├── audit.db                  # Banco SQLite (criado automaticamente)
├── requirements.txt          # Dependências Python
├── README.md                 # Este arquivo
└── QUICKSTART.md             # Guia rápido de inicialização
```

---

## ✨ Features Implementadas

✅ **API RESTful** com FastAPI + Swagger automático
✅ **Segurança Zero Trust** - Token validation em todas as rotas
✅ **Anti-Injection** - Pydantic + Regex bloqueiam command injection
✅ **Subprocess Seguro** - Lista de args, nunca shell=True
✅ **Auditoria 100%** - SQLite registra IP, timestamp, output, status
✅ **Whitelist de Scripts** - Apenas scripts hardcoded são permitidos
✅ **Frontend Corporativo** - Design Isy.One com Tailwind
✅ **Terminal Web** - Logs em tempo real no navegador
✅ **3 Automações** - Limpar Logs, Reiniciar Serviço, Verificar Disco
✅ **Orquestração Multi-API** - IPapi + Discord + Typebot
✅ **Pronto para Produção** - Code didático e comentado

---

## 🎯 Para Apresentar aos Jurados

**Pitch (30 segundos):**
> *"IsyShell resolve 3 dores da Isy.One: (1) Elimina erro humano ao dar botões seguros em vez de terminal preta, (2) Implementa segurança Zero Trust com token + anti-injection, e (3) Grava 100% das ações para auditoria e compliance. Cada clique é validado, sanitizado e registrado."*

**Demo (2 minutos):**
1. Abrir frontend em http://127.0.0.1:8001/index.html
2. Clique em "Executar" no card "Limpar Logs"
3. Mostrar Terminal Web registrando: IP capturado → API chamada → Sucesso auditado
4. Listar logs de auditoria via cURL
5. Mostrar código-fonte do app.py explicando validações

---

## 📞 Suporte

Para dúvidas:
1. Verifique os logs no console do navegador (F12)
2. Verifique erros no terminal do backend
3. Consulte a documentação interativa: http://127.0.0.1:8000/docs
4. Leia comentários no código (didático para banca)

---

## 🏆 Versão

**IsyShell MVP v1.0.0**
Desenvolvido para Hackathon 2026 | Foco: Segurança + Auditoria + UX

*Pronto para impressionar os jurados! 🚀*

---

## 🎯 Funcionalidades Principais

### 1. **Cadastro de Clientes**
- Código único de identificação (obrigatório)
- Nome completo
- Categoria (Restaurante, Academia, Loja, Clínica, etc)
- Email validado
- Telefone
- Endereço

### 2. **Busca Avançada**
- Busca por **nome** do cliente
- Busca por **código** de identificação
- Busca é case-insensitive e em tempo real

### 3. **Filtros Dinâmicos**
- **Por Categoria**: Restaurante, Academia, Loja, Clínica, Consultório, Hotel, Escola, Escritório, Salão, Oficina, Outro
- **Por Status**: Ativos ou Inativos
- **Combina múltiplos filtros** simultaneamente

### 4. **Gerenciamento de Dados**
- Visualizar detalhes do cliente
- Atualizar informações
- Deletar cliente (soft delete - marca como inativo)
- Auto-refresh a cada 10 segundos

---

## 🚀 Como Executar

### **Pré-requisitos**
```bash
# Python 3.11+
python --version

# pip (gerenciador de pacotes)
pip --version
```

### **Passo 1: Instalar Dependências**
```bash
cd c:\Users\user\Downloads\IsyShell
pip install -r requirements.txt
```

### **Passo 2: Iniciar Backend**
```bash
uvicorn app:app --reload
```

**Saída esperada:**
```
INFO:     Uvicorn running on http://127.0.0.1:8000
INFO:     Application startup complete
```

**URLs úteis:**
- 🔗 **API Base:** http://127.0.0.1:8000
- 📚 **Documentação Swagger:** http://127.0.0.1:8000/docs
- 🔍 **Redoc:** http://127.0.0.1:8000/redoc

### **Passo 3: Abrir Frontend**

**Opção A: Arquivo Local**
- Duplo-clique em `index.html`

**Opção B: Servidor Local Python**
```bash
python -m http.server 8001
```
Acesse: http://127.0.0.1:8001/index.html

**Opção C: VS Code Live Server**
1. Instale extensão "Live Server"
2. Clique direito em `index.html` → "Open with Live Server"

---

## 📡 API Endpoints

### Health Check
```bash
GET /api/v1/health
```

### Criar Cliente
```bash
POST /api/v1/clientes
```
**Body:**
```json
{
  "codigo": "CLI-001",
  "nome": "João Silva",
  "categoria": "Restaurante",
  "email": "joao@email.com",
  "telefone": "11999999999",
  "endereco": "Rua A, 123"
}
```

### Listar Clientes
```bash
GET /api/v1/clientes
```

**Query Parameters:**
- `busca`: Busca por nome ou código
- `categoria`: Filtrar por categoria
- `ativo`: true/false para status

**Exemplo:**
```bash
GET /api/v1/clientes?busca=restaurante&categoria=Restaurante&ativo=true
```

### Obter Cliente por ID
```bash
GET /api/v1/clientes/{cliente_id}
```

### Obter Cliente por Código
```bash
GET /api/v1/clientes/codigo/{codigo}
```

**Exemplo:**
```bash
GET /api/v1/clientes/codigo/CLI-001
```

### Atualizar Cliente
```bash
PUT /api/v1/clientes/{cliente_id}
```
**Body (apenas campos a atualizar):**
```json
{
  "nome": "João Silva Atualizado",
  "telefone": "11888888888"
}
```

### Deletar Cliente
```bash
DELETE /api/v1/clientes/{cliente_id}
```

### Listar Categorias
```bash
GET /api/v1/categorias
```

### Estatísticas por Categoria
```bash
GET /api/v1/clientes-por-categoria
```

---

## 🧪 Testar com cURL

```bash
# Criar cliente
curl -X POST http://127.0.0.1:8000/api/v1/clientes \
  -H "Content-Type: application/json" \
  -d '{
    "codigo": "CLI-001",
    "nome": "João Silva",
    "categoria": "Restaurante",
    "email": "joao@email.com",
    "telefone": "11999999999"
  }'

# Listar todos
curl http://127.0.0.1:8000/api/v1/clientes

# Buscar por nome
curl "http://127.0.0.1:8000/api/v1/clientes?busca=joao"

# Filtrar por categoria
curl "http://127.0.0.1:8000/api/v1/clientes?categoria=Restaurante"

# Obter por código
curl http://127.0.0.1:8000/api/v1/clientes/codigo/CLI-001

# Deletar
curl -X DELETE http://127.0.0.1:8000/api/v1/clientes/ID_AQUI
```

---

## 🎨 Interface Frontend

### Componentes
- **Navbar:** Logo com identidade visual corporativa
- **Filtros:** Busca, Categoria, Status
- **Tabela:** Lista de clientes com ações (visualizar, deletar)
- **Modal:** Formulário para cadastro de novo cliente

### Design
- **Cores Corporativas:**
  - Azul Marinho: `#0A0B2E`
  - Amarelo Vibrante: `#FFB800`
- **Responsivo:** Funciona em mobile e desktop
- **Dark Mode:** Interface escura profissional

---

## 📊 Estrutura de Dados

### Cliente
```json
{
  "id": "uuid",
  "codigo": "CLI-001",
  "nome": "João Silva",
  "categoria": "Restaurante",
  "email": "joao@email.com",
  "telefone": "11999999999",
  "endereco": "Rua A, 123",
  "ativo": true,
  "data_cadastro": "2026-06-01T10:30:00"
}
```

---

## 🔧 Troubleshooting

### Erro: "Módulo não encontrado: fastapi"
```bash
pip install fastapi uvicorn sqlalchemy pydantic
```

### Erro: "Conexão recusada em 127.0.0.1:8000"
- Verifique se o backend está rodando
- Execute: `uvicorn app:app --reload`

### Erro: "CORS Policy"
- CORS já está configurado para "*"
- Se persistir, verifique se backend está em http://127.0.0.1:8000

### Frontend não atualiza
- Limpe o cache (Ctrl+Shift+R)
- Verifique console (F12) para erros

---

## 📁 Estrutura de Arquivos

```
IsyShell/
├── app.py                 # Backend FastAPI
├── index.html             # Frontend
├── clientes.db            # Banco SQLite (criado automaticamente)
├── requirements.txt       # Dependências Python
├── README.md              # Este arquivo
└── QUICKSTART.md          # Guia rápido
```

---

## 🎓 Exemplos de Uso

### 1. Cadastrar Cliente
1. Clique em "➕ Novo Cliente"
2. Preencha os campos
3. Clique em "✓ Cadastrar"

### 2. Buscar Cliente
1. Digite o nome ou código no campo de busca
2. Resultados aparecem em tempo real

### 3. Filtrar por Categoria
1. Selecione a categoria no dropdown
2. Tabela atualiza automaticamente

### 4. Ver Detalhes
1. Clique no ícone 👁️ na linha do cliente
2. Popup mostra informações completas

### 5. Deletar Cliente
1. Clique no ícone 🗑️ na linha
2. Confirme a exclusão
3. Cliente é marcado como inativo

---

## ✨ Features Implementadas

✅ CRUD completo (Criar, Ler, Atualizar, Deletar)
✅ Busca por nome e código
✅ Filtros por categoria e status
✅ Validação de dados (email, telefone, etc)
✅ Banco de dados SQLite com soft delete
✅ API RESTful documentada
✅ Frontend responsivo
✅ Design corporativo
✅ Auto-refresh de dados
✅ Tratamento de erros robusto

---

## 📞 Suporte

Para dúvidas:
1. Verifique os logs no console (F12)
2. Acesse a documentação: http://127.0.0.1:8000/docs
3. Verifique erros no terminal do backend

---

*Versão: 1.0.0 | Junho 2026*
