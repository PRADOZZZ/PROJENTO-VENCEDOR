# ⚡ IsyShell - Quick Start

**MVP Hackathon | Orquestrador Seguro de Automação de Infraestrutura**

---

## 🚀 Iniciar em 3 Passos

### Passo 1: Instalar Dependências
```powershell
cd c:\Users\user\Downloads\IsyShell
pip install -r requirements.txt
```

### Passo 2: Rodar Backend (FastAPI)
```powershell
uvicorn app:app --reload
```
✅ Backend disponível em: http://127.0.0.1:8000
📚 Documentação: http://127.0.0.1:8000/docs

### Passo 3: Abrir Frontend
- **Opção A:** Duplo-clique em `index.html`
- **Opção B:** `python -m http.server 8001` → Acesse http://127.0.0.1:8001/index.html
- **Opção C:** VS Code Live Server → Clique direito em `index.html` → "Open with Live Server"

---

## 🎯 Como Usar o Sistema

1. **Clique em um Card** (Limpar Logs, Reiniciar Serviço ou Verificar Disco)
2. **Veja o Terminal** mostrar o fluxo de execução em tempo real
3. **Auditoria é gravada** automaticamente no banco de dados
4. **IP do operador** é capturado e registrado
5. **Se erro → Alerta** no Discord e chamado WhatsApp via Typebot

---

## 🔒 Segurança (Arquitetura)

| Feature | Descrição |
|---------|-----------|
| **Token Validation** | Header `X-Isy-Token` obrigatório em todas requisições |
| **Anti-Injection** | Regex + Pydantic bloqueiam `\|`, `&`, `;`, `$`, backtick, etc |
| **Safe Subprocess** | `subprocess.run` com lista (nunca `shell=True`) |
| **Whitelist Scripts** | Apenas 3 scripts hardcoded são permitidos |
| **Auditoria 100%** | SQLite registra: IP, timestamp, script, status, output |
| **Zero Trust** | Cada request é validado antes de executar qualquer coisa |

---

## 📊 Testar com cURL

### Health Check (sem autenticação)
```bash
curl http://127.0.0.1:8000/api/v1/health
```
**Resposta:**
```json
{
  "status": "healthy",
  "timestamp": "2026-06-01T10:30:00"
}
```

### Executar Script (COM TOKEN OBRIGATÓRIO)
```bash
curl -X POST http://127.0.0.1:8000/api/v1/scripts/execute \
  -H "Content-Type: application/json" \
  -H "X-Isy-Token: 544c5787a1f8e9c4d2b6f3a5e7c9d1b8" \
  -d '{
    "script_name": "clean_logs",
    "parameters": {}
  }'
```

**Resposta (Sucesso):**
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

### Listar Logs de Auditoria (COM TOKEN OBRIGATÓRIO)
```bash
curl http://127.0.0.1:8000/api/v1/audit/logs?limit=10 \
  -H "X-Isy-Token: 544c5787a1f8e9c4d2b6f3a5e7c9d1b8"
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

## 🎓 Pitch para Banca (30 segundos)

*"IsyShell elimina o erro humano ao tirar o técnico da tela preta e dar botões seguros. Cada automação passa por validação de token (Zero Trust), Pydantic bloqueia command injection, e 100% dos eventos são auditados no banco. Se algo falha, o Typebot abre chamado automático no WhatsApp."*

---

## 📂 Estrutura do Projeto

```
IsyShell/
├── app.py              # Backend FastAPI (segurança + auditoria)
├── index.html          # Frontend HTML5 + Tailwind (3 cards + terminal)
├── audit.db            # Banco SQLite (criado automaticamente)
├── requirements.txt    # Dependências Python
├── README.md           # Documentação completa
└── QUICKSTART.md       # Este arquivo
```

---

## 🆘 Troubleshooting

**"Conexão recusada em 127.0.0.1:8000"**
- Backend não está rodando
- Execute: `uvicorn app:app --reload`

**"CORS Policy blocked"**
- CORS já está configurado (localhost)
- Verifique se frontend e backend estão na mesma máquina

**"Token inválido"**
- Use o token correto: `544c5787a1f8e9c4d2b6f3a5e7c9d1b8`
- Certifique-se de passar no header: `X-Isy-Token`

**Terminal Web não mostra logs**
- Abra console do navegador (F12)
- Verifique se há erros na aba "Console"
- Limpe cache (Ctrl+Shift+R)

---

## ✨ Pontos Principais para Apresentação

✅ **Foco em Business:** Elimina erro humano, não técnico
✅ **Segurança:** Token + Anti-injection + Auditoria
✅ **Didático:** Código comentado, fácil entender arquitetura
✅ **Escalável:** FastAPI + SQLAlchemy = pronto para produção
✅ **Live Demo:** Terminal web mostra tudo em tempo real

---

*Pronto para impressionar os jurados! 🚀🏆*
