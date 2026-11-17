# DEC 001: Hospedagem
- Data: 16/11/2026
- Assunto: Hospedagem
- Status: Aceito, Decidido em 16/11/2026

## Contexto
Precisamos se uma maneira de hospedar a aplicação, existe uma maquina muito fraca no local que possa hospedar a aplicação, configurar essa maquina vai requerir muito tempo e conhecimento sobre o sistema operacional linux, sem garantias que ela irá funcionar bem. Alternativamente podemos utilizar provedores de AWS para hospedagem.

Diante mais informações sabemos que a 'maquina' é apenas um celular. A maquina que hospeda o banco de dados precisa sempre permanecer ligada durante os tempos de operação do estabelecimento, um dispositível a bateria poderá compremeter isso.
## Soluções Propostas
Utilizar vercel e supabase para hospedar a aplicação
`Vercel:` Front + Back
`Supabase:` Banco de Dados

E

Tentar configuração de maquina em paralelo

# DEC 002: Estrutura de aplicação (linguagens)
- Data: 17/11/2026
- Assunto: Estrutura
- Status: Não definido

## Contexo
O cliente so quer um sistema funcional, um simples controle de estoque. As lingaugens já foram definidar asntes cabe agora a elas serem escritas em documentação as linguagens que utilizaremos.

## Linguagens propostas:
- Frontend: (html, css, js)
Motivo: O cliente quer algo simples, sem necessidade de uma aplicação ultra dinâmica

- Backend: (Python)
Motivo: Linguagens simples e facil de ser codar, suas blibliotecas facilitam a comunição proposta
pelo fluxograma, como também experiência existente dos desenvolvedores

- Banco de dados (PostgreSQL)
Motivo: A única linguagen de programação disponivel pelo supabase, nossa BaaS escolhida.
PostgreSQL também é um otimo banco de dado escalavel, nossos desenvolvedores também tem
experiência com o banco.

