const openButtons = document.querySelectorAll('.open-modal');

openButtons.forEach(button => {
    button.addEventListener('click', () => {
       
        const modalId = button.getAttribute('data-modal');
        const modal = document.getElementById(modalId);

        modal.showModal(); 
    });
});

const closseButtons = document.querySelectorAll('.close-modal');

closeButtins.forEach(button =>{
    button.addEventListener('click' , () =>{
         const modalId = button.getAttribute("data-modal");
         const modal = document.getElementById(modalId);


         modal.close();
    });
});