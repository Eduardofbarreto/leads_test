# Projeto Leads Social

## 📋 Descrição

Sistema de captura de leads em redes sociais com landing page integrada, formulários de conversão e gerenciamento de contatos.

## 📁 Estrutura do Projeto

```
leads_test/
├── public/                # Arquivos acessíveis pelo navegador
│   ├── assets/            # Recursos estáticos
│   │   ├── css/           # Folhas de estilo (SASS/CSS)
│   │   ├── js/            # Scripts do lado do cliente
│   │   └── img/           # Logos e imagens genéricas
│   ├── index.html         # Página principal (Landing Page)
│   └── obrigado.html      # Página de conversão/agradecimento
├── src/                   # Código-fonte (Lógica do sistema)
│   ├── config/            # Configurações de banco de dados e e-mail
│   ├── controllers/       # Lógica para processar o formulário
│   ├── models/            # Interação com o banco de dados (se houver)
│   └── views/             # Templates reutilizáveis (Header/Footer)
├── scripts/               # Scripts de automação ou SQL
├── .env                   # Variáveis de ambiente (credenciais)
├── .gitignore             # Arquivos ignorados pelo Git
└── README.md              # Documentação do projeto
```

## 🚀 Como Começar

### Pré-requisitos
- Node.js (v14+) ou Python (v3.8+)
- Banco de dados (PostgreSQL, MySQL ou SQLite)

### Instalação

1. Clone o repositório:
```bash
git clone https://github.com/seu-usuario/projeto-leads-social.git
cd projeto-leads-social
```

2. Configure as variáveis de ambiente:
```bash
cp .env.example .env
# Edite o arquivo .env com suas credenciais
```

3. Instale as dependências:
```bash
npm install
# ou
pip install -r requirements.txt
```

4. Inicie o servidor:
```bash
npm start
# ou
python app.py
```

## 🔧 Configuração

### Banco de Dados
Configure as credenciais no arquivo `.env`:
```
DB_HOST=localhost
DB_PORT=5432
DB_NAME=leads_social_db
DB_USER=seu_usuario
DB_PASSWORD=sua_senha
```

### E-mail
Para enviar e-mails de confirmação, configure o SMTP:
```
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_USER=seu_email@gmail.com
SMTP_PASSWORD=sua_senha_de_app
```

## 📊 Funcionalidades

- ✅ Landing Page responsiva
- ✅ Formulário de captura de leads
- ✅ Integração com banco de dados
- ✅ Envio de e-mails automático
- ✅ Página de agradecimento personalizada
- ✅ Sistema de armazenamento de contatos

## 🤝 Contribuindo

Contribuições são bem-vindas! Sinta-se livre para abrir uma issue ou enviar um pull request.

## 📝 Licença

Este projeto está sob a licença MIT.

## 📞 Contato

Para dúvidas ou sugestões, entre em contato através de:
- E-mail: seu_email@leads-social.com
- LinkedIn: [Seu Perfil](https://linkedin.com/)
