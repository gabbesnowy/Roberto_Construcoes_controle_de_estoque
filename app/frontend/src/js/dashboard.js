// Dados carregados da API e mantidos em memória durante o uso do dashboard.
const estado = {
  categorias: [],
  produtos: []
};

// Referências centrais aos elementos do HTML usados pelas funções abaixo.
const el = {
  aviso: document.getElementById('aviso'),
  lista: document.getElementById('lista-produtos'),
  modal: document.getElementById('cadastro'),
  tituloModal: document.getElementById('titulo-modal'),
  produtoId: document.getElementById('produto-id'),
  nome: document.getElementById('nome-produto'),
  descricao: document.getElementById('descricao-produto'),
  categoria: document.getElementById('categoria-produto'),
  quantidade: document.getElementById('quantidade-produto'),
  minimo: document.getElementById('minimo-produto'),
  btnSalvar: document.getElementById('btn-cadastrar')
};

// Mostra mensagens para o usuário; erros aparecem em vermelho.
function mostrarAviso(texto, erro) {
  el.aviso.textContent = texto;
  el.aviso.style.color = erro ? '#e63946' : '#176b2d';
}

// Cria uma célula da tabela usando textContent para não interpretar HTML.
function celula(valor) {
  const td = document.createElement('td');
  td.textContent = valor == null ? '' : String(valor);
  return td;
}

// Cria botões da linha da tabela com o evento de clique já associado.
function botao(rotulo, aoClicar, classe) {
  const b = document.createElement('button');
  b.type = 'button';
  b.textContent = rotulo;
  if (classe) b.className = classe;
  b.addEventListener('click', aoClicar);
  return b;
}

// Traduz o ID da categoria no nome exibido na tabela.
function nomeCategoria(id) {
  const categoria = estado.categorias.find(function (c) {
    return c.categoria_id === id;
  });
  return categoria ? categoria.categoria_nome : '—';
}

// Preenche o <select> de categorias preservando a opção já selecionada.
function renderizarCategorias() {
  const selecionada = el.categoria.value;
  el.categoria.replaceChildren();

  estado.categorias.forEach(function (categoria) {
    const opcao = document.createElement('option');
    opcao.value = String(categoria.categoria_id);
    opcao.textContent = categoria.categoria_nome;
    el.categoria.append(opcao);
  });

  if (selecionada) {
    el.categoria.value = selecionada;
  }
}

// Monta a tabela de produtos e os botões de ação de cada linha.
function renderizarProdutos() {
  el.lista.replaceChildren();

  // Quando não há produtos, mostra uma mensagem em vez de uma tabela vazia.
  if (!estado.produtos.length) {
    const vazio = document.createElement('p');
    vazio.className = 'vazio';
    vazio.textContent = 'Nenhum produto cadastrado.';
    el.lista.append(vazio);
    return;
  }

  const tabela = document.createElement('table');
  tabela.className = 'tabela-estoque';
  const corpo = document.createElement('tbody');

  estado.produtos.forEach(function (produto) {
    const linha = document.createElement('tr');

    linha.append(
      celula(nomeCategoria(produto.categoria_id)),
      celula(produto.produto_nome),
      celula(produto.quantidade),
      celula(produto.quantidade_minima)
    );

    // Ações específicas do produto desta linha.
    const acoes = document.createElement('td');
    acoes.className = 'acoes';
    acoes.append(
      botao('Editar', function () { abrirModal(produto); }),
      botao('Qtd.', function () { alterarQuantidade(produto); }),
      botao('Mín.', function () { alterarMinimo(produto); }),
      botao('Excluir', function () { excluirProduto(produto); }, 'excluir')
    );

    linha.append(acoes);
    corpo.append(linha);
  });

  tabela.append(corpo);
  el.lista.append(tabela);
}

// Busca categorias, produtos e alertas ao mesmo tempo e atualiza a tela.
async function carregarTudo() {
  try {
    const resultados = await Promise.all([
      apiFetch('/categorias'),
      apiFetch('/produtos'),
      apiFetch('/dashboard/alertas')
    ]);

    estado.categorias = resultados[0];
    estado.produtos = resultados[1];

    renderizarCategorias();
    renderizarProdutos();
    mostrarAviso(resultados[2].total_alertas + ' produto(s) em alerta.');
  } catch (erro) {
    mostrarAviso(erro.message, true);
  }
}

// Abre o modal em modo cadastro (sem produto) ou edição (com produto).
function abrirModal(produto) {
  el.produtoId.value = produto ? String(produto.produto_id) : '';
  el.tituloModal.textContent = produto ? 'Editar produto' : 'Cadastro de produto';
  el.btnSalvar.textContent = produto ? 'Salvar' : 'Cadastrar';

  el.nome.value = produto ? produto.produto_nome : '';
  el.descricao.value = produto ? produto.produto_descricao : '';
  el.categoria.value = produto
    ? String(produto.categoria_id)
    : (el.categoria.options[0] ? el.categoria.options[0].value : '');
  el.quantidade.value = produto ? String(produto.quantidade) : '0';
  el.minimo.value = produto ? String(produto.quantidade_minima) : '5';

  el.modal.showModal();
}

// Fecha o modal de produto.
function fecharModal() {
  el.modal.close();
}

// Cadastra um novo produto ou atualiza um existente, conforme o ID oculto.
async function salvarProduto() {
  const id = el.produtoId.value;

  // Corpo enviado à API no formato esperado pelo schema de produto.
  const dados = {
    categoria_id: Number(el.categoria.value),
    produto_nome: el.nome.value.trim(),
    produto_descricao: el.descricao.value.trim(),
    quantidade: Number(el.quantidade.value),
    quantidade_minima: Number(el.minimo.value)
  };

  // Validação local evita uma requisição com campos obrigatórios vazios.
  if (!dados.categoria_id || !dados.produto_nome || !dados.produto_descricao) {
    mostrarAviso('Preencha nome, descrição e categoria.', true);
    return;
  }

  // Quantidades precisam ser inteiras e não negativas.
  if (!Number.isInteger(dados.quantidade) || dados.quantidade < 0 ||
      !Number.isInteger(dados.quantidade_minima) || dados.quantidade_minima < 0) {
    mostrarAviso('Quantidade e mínimo devem ser inteiros não negativos.', true);
    return;
  }

  try {
    // Com ID usa PUT; sem ID usa POST.
    if (id) {
      await apiFetch('/produtos/' + id, { method: 'PUT', body: dados });
    } else {
      await apiFetch('/produtos', { method: 'POST', body: dados });
    }

    fecharModal();
    await carregarTudo();
    mostrarAviso(id ? 'Produto atualizado.' : 'Produto cadastrado.');
  } catch (erro) {
    mostrarAviso(erro.message, true);
  }
}

// Atualiza somente a quantidade do produto pelo endpoint PATCH específico.
async function alterarQuantidade(produto) {
  const resposta = prompt(
    'Nova quantidade de ' + produto.produto_nome + ':',
    produto.quantidade
  );
  if (resposta === null) return;

  const valor = Number(resposta);
  if (!Number.isInteger(valor) || valor < 0) {
    mostrarAviso('Quantidade inválida.', true);
    return;
  }

  try {
    await apiFetch(
      '/produtos/' + produto.produto_id + '/quantidade?quantidade=' + valor,
      { method: 'PATCH' }
    );
    await carregarTudo();
    mostrarAviso('Quantidade atualizada.');
  } catch (erro) {
    mostrarAviso(erro.message, true);
  }
}

// Atualiza somente a quantidade mínima usada nos alertas.
async function alterarMinimo(produto) {
  const resposta = prompt(
    'Novo mínimo de ' + produto.produto_nome + ':',
    produto.quantidade_minima
  );
  if (resposta === null) return;

  const valor = Number(resposta);
  if (!Number.isInteger(valor) || valor < 0) {
    mostrarAviso('Mínimo inválido.', true);
    return;
  }

  try {
    await apiFetch('/produtos/' + produto.produto_id + '/quantidade-minima', {
      method: 'PATCH',
      body: { quantidade_minima: valor }
    });
    await carregarTudo();
    mostrarAviso('Mínimo atualizado.');
  } catch (erro) {
    mostrarAviso(erro.message, true);
  }
}

// Exclui o produto após confirmação do usuário.
async function excluirProduto(produto) {
  if (!confirm('Excluir o produto "' + produto.produto_nome + '"?')) return;

  try {
    await apiFetch('/produtos/' + produto.produto_id, { method: 'DELETE' });
    await carregarTudo();
    mostrarAviso('Produto excluído.');
  } catch (erro) {
    mostrarAviso(erro.message, true);
  }
}

// Cria uma categoria nova e já a deixa selecionada no modal.
async function novaCategoria() {
  const resposta = prompt('Nome da nova categoria:');
  if (resposta === null) return;

  const nome = resposta.trim();
  if (!nome) return;

  try {
    const criada = await apiFetch('/categorias', {
      method: 'POST',
      body: { categoria_nome: nome }
    });
    await carregarTudo();
    el.categoria.value = String(criada.categoria_id);
    mostrarAviso('Categoria criada.');
  } catch (erro) {
    mostrarAviso(erro.message, true);
  }
}

// Exige token válido antes de liberar o dashboard.
async function iniciar() {
  if (!obterToken()) {
    window.location.href = 'login.html';
    return;
  }

  try {
    await apiFetch('/auth/me');
  } catch (erro) {
    removerToken();
    window.location.href = 'login.html';
    return;
  }

  await carregarTudo();
}

// Liga os elementos da interface às ações correspondentes.
document.getElementById('cadastrar').addEventListener('click', function () {
  abrirModal(null);
});
document.getElementById('atualizar').addEventListener('click', carregarTudo);
document.getElementById('configuracoes').addEventListener('click', function () {
  window.location.href = 'config.html';
});
document.getElementById('btn-cancelar').addEventListener('click', fecharModal);
document.getElementById('btn-cadastrar').addEventListener('click', salvarProduto);
document.getElementById('btn-nova-categoria').addEventListener('click', novaCategoria);

// Ponto de entrada: valida a sessão e carrega os dados iniciais.
iniciar();
