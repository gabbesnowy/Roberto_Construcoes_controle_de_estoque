// Adicionando função para redirecionar a página de dashboard pelo botão "home".
const btnHome = document.querySelector("#btn-home");

btnHome.addEventListener('click', () => {
    window.location.href = 'dashboard.html';
});
