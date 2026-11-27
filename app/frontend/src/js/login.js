async function logar() {
  const nome = document.getElementById('username').value.trim();
  const senha = document.getElementById('password').value;

  // Adicione a lógica de autenticação aqui
  // Exemplo de validação simples
    //if (username === 'admin' && password === 'senha123') {
       // alert('Login bem-sucedido!');
        // Redirecionar para a página principal ou dashboard
      //  window.location.href = 'dashboard.html';
   // } else {
    //    alert('Nome de usuário ou senha incorretos.');
   // }
//}

// Porque tu deu um exemplo de logica mas não codificou? tu tava quase lá na porta wtf.
// Validação real em js
  if (!nome || !senha) {
    alert('Informe nome de usuário e senha.');
    return;
  }

  try {
    const dados = await apiFetch('/auth/login', {
      method: 'POST',
      body: {
        administrador_nome: nome,
        senha: senha
      }
    });

    salvarToken(dados.access_token);
    window.location.href = 'dashboard.html';
  } catch (erro) {
    alert(erro.message);
  }
}

document.getElementById('form-login').addEventListener('submit', function (evento) {
  evento.preventDefault();
  logar();
});
