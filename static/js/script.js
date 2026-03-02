document.addEventListener('DOMContentLoaded', () => {
    
    // --- ELEMENTOS DAS PÁGINAS ---
    const ufSelect = document.getElementById('uf');
    const cidadeSelect = document.getElementById('cidade');
    const formSolicitacao = document.getElementById('formSolicitacao');
    const formContato = document.getElementById('formContato');

    // --- 1. LÓGICA DE CIDADES (API IBGE) ---
    if (ufSelect) {
        ufSelect.addEventListener('change', function() {
            const uf = this.value;
            cidadeSelect.innerHTML = '<option value="">Carregando...</option>';
            cidadeSelect.disabled = true;

            if (uf) {
                fetch(`https://servicodados.ibge.gov.br/api/v1/localidades/estados/${uf}/municipios`)
                    .then(res => res.json())
                    .then(data => {
                        cidadeSelect.innerHTML = '<option value="">Selecione a Cidade</option>';
                        data.sort((a, b) => a.nome.localeCompare(b.nome));
                        data.forEach(c => {
                            const opt = document.createElement('option');
                            opt.value = c.nome;
                            opt.textContent = c.nome;
                            cidadeSelect.appendChild(opt);
                        });
                        cidadeSelect.disabled = false;
                    });
            }
        });
    }

    // --- 2. CADASTRO DE SERVIÇOS (UNIVERSIDADES) ---
    if (formSolicitacao) {
        formSolicitacao.addEventListener('submit', function(e) {
            e.preventDefault();
            const feedback = document.getElementById('feedback');
            const btn = this.querySelector('button');
            btn.disabled = true;

            const dados = {
                nome: document.getElementById('nome').value,
                cargo: document.getElementById('cargo').value,
                uf: document.getElementById('uf').value,
                cidade: document.getElementById('cidade').value,
                faculdade: document.getElementById('faculdade').value,
                whatsapp: document.getElementById('whatsapp').value,
                qtd_bolsas: document.getElementById('qtd_bolsas').value
            };

            fetch('/api/cadastrar-servico', {
                method: 'POST',
                headers: {'Content-Type': 'application/json'},
                body: JSON.stringify(dados)
            })
            .then(res => res.json())
            .then(data => {
                feedback.innerHTML = `<div style="color: green; padding: 10px;">${data.mensagem}</div>`;
                if(data.status === 'sucesso') {
                    formSolicitacao.reset();
                    carregarTabelaPublica(); // Atualiza a tabela ao lado após cadastrar
                }
            })
            .finally(() => btn.disabled = false);
        });
        
        // Carrega a tabela assim que entra na página de serviços
        carregarTabelaPublica();
    }

    // --- 3. FORMULÁRIO DE CONTATO (MENSAGEM DIRETA) ---
    if (formContato) {
        formContato.addEventListener('submit', function(e) {
            e.preventDefault();
            const feedback = document.getElementById('feedback-contato') || document.getElementById('mensagens');
            const btn = this.querySelector('button');
            btn.disabled = true;

            const dadosContato = {
                nome: document.getElementById('c_nome').value, // ID ajustado conforme contato.html
                email: document.getElementById('c_email').value,
                mensagem: document.getElementById('c_mensagem').value
            };

            fetch('/api/enviar-mensagem', {
                method: 'POST',
                headers: {'Content-Type': 'application/json'},
                body: JSON.stringify(dadosContato)
            })
            .then(res => res.json())
            .then(data => {
                feedback.innerHTML = `<div style="color: green; padding: 10px;">${data.mensagem}</div>`;
                if(data.status === 'sucesso') formContato.reset();
            })
            .finally(() => btn.disabled = false);
        });
    }

    // --- 4. FUNÇÃO PARA CARREGAR TABELA PÚBLICA (PÁGINA SERVIÇOS) ---
    function carregarTabelaPublica() {
        const tabelaBody = document.querySelector('#tabelaFaculdades tbody');
        if (!tabelaBody) return;

        fetch('/api/listar-servicos')
            .then(res => res.json())
            .then(data => {
                if (data.length === 0) {
                    tabelaBody.innerHTML = '<tr><td colspan="4" style="text-align:center;">Nenhuma solicitação.</td></tr>';
                    return;
                }
                tabelaBody.innerHTML = data.map(item => `
                    <tr>
                        <td>${item.faculdade_nome}</td>
                        <td>${item.cidade}/${item.uf}</td>
                        <td>${item.nome_solicitante}</td>
                        <td style="text-align:center;">${item.estimativa_bolsas}</td>
                    </tr>
                `).join('');
            });
    }
});