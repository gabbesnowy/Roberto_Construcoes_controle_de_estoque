// carrega config de adms, recusando conexão sem token
async function carregarAdministrador() {
  try {
    const admin = await apiFetch('/auth/me');
    document.getElementById('admin-nome').textContent = admin.administrador_nome;
  } catch (erro) {
    removerToken();
    window.location.href = 'login.html';
  }
}
// Volta para o dashboard
document.getElementById('btn-home').addEventListener('click', function () {
  window.location.href = 'dashboard.html';
});
// mata o token em cache
document.getElementById('btn-deslogar').addEventListener('click', function () {
  removerToken();
  window.location.href = 'login.html';
});

document.getElementById('btn-tema').addEventListener('click', function () {
  document.body.classList.toggle('tema-escuro');
});
// carrega adm atual
carregarAdministrador();
