// Cliente HTTP compartilhado pelo frontend
const API_BASE = window.RCCDE_API_BASE || (
  (window.location.protocol === 'file:' ||
   (window.location.hostname === 'localhost' && window.location.port !== '8000'))
    ? 'http://localhost:8000'
    : ''
);
const TOKEN_KEY = 'rccde_access_token'; // >:((((((()))))))

// Salva jwt no cache do navegador
function salvarToken(token) {
  sessionStorage.setItem(TOKEN_KEY, token);
}
// pega o token jwt
function obterToken() {
  return sessionStorage.getItem(TOKEN_KEY);
}
// remove o token
function removerToken() {
  sessionStorage.removeItem(TOKEN_KEY);
}
// função assincrona para não fuder a main thread
async function apiFetch(caminho, opcoes = {}) {
  const headers = new Headers(opcoes.headers || {});
  headers.set('Accept', 'application/json');

  let corpo = opcoes.body;
  if (corpo !== undefined && !(corpo instanceof FormData)) {
    headers.set('Content-Type', 'application/json');
    corpo = JSON.stringify(corpo);
  }
// sintaxe para função normal jwt
  const token = obterToken();
  if (token) {
    headers.set('Authorization', 'Bearer ' + token);
  }

  const resposta = await fetch(API_BASE + caminho, {
    method: opcoes.method || 'GET',
    headers: headers,
    body: corpo
  });

  if (!resposta.ok) {
    let mensagem = 'Erro ' + resposta.status;
    try {
      const dados = await resposta.json();
      if (dados.detail) {
        mensagem = typeof dados.detail === 'string'
          ? dados.detail
          : JSON.stringify(dados.detail);
      }
    } catch (ignorado) {}
    throw new Error(mensagem);
  }

  if (resposta.status === 204) return null;
  return resposta.json();
}
