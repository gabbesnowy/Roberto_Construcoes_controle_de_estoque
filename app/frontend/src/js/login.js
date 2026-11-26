function logar() {
    const username = document.getElementById('username').value;
    const password = document.getElementById('password').value;
    // Adicione a lógica de autenticação aqui
    // Exemplo de validação simples
    if (username === 'admin' && password === 'senha123') {
        alert('Login bem-sucedido!');
        // Redirecionar para a página principal ou dashboard
        window.location.href = 'dashboard.html';
    } else {
        alert('Nome de usuário ou senha incorretos.');
    }
}