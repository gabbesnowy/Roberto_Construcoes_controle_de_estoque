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
- Status: Aceito em 19/11/2026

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

# DEC 003: Mudar relacionamento no banco de dados
- Data: 17/11/2026
- Assunto: Banco de dados
- Status: Aceito em 17/11/2026
## Contexto
Após melhor pesquisa foi descoberda uma melhor maneira de modelar o banco de dados, utilizando
supertipos e subtipos. Realizar essa mudança agora seria de maior vantagem considerando o retrabalho vs estrutura escalavel

## Solução proposta
Manter a migrations atuais e começar a desenvolver o banco com o novo modelo, realizar essa muda

# DEC 003: Testes e qualidade
- Data: 22/11/2026
- Assunto: Desenvolvimento, testes e controle de qualdiade
- Status: Aceito em 22/11/2026

## Contexto
O front ainda está em desenvolvimento, precisamos uma maneira de testar a api de forma mais prática

## Solução proposta
Usar bliblioetca jinja2 para templates, permitindo a facil visualização dos endpoint e  apresentação (caso necessário)
O usa da bliblioteca é simples e facil de aprender.

# DEC 004: Modificação de datatype em banco de dados
- Data: 22/11/2026
- Assunto: banco de dados
- Status: Aceito em 22/11/2026

## Contexo
Modificar o datatype nas tabelas `categorias` e `produtos` de smallint -> int. Fazer isso já prevendo em um caso de ponta, onde, devido
a um ataque de ocultistas, o cliente decide, via pyschose induzida por feitiçaria, criar mais de 32,767 categorias e ter mais de 32,767 produtos.
Embora smallint é um valor econômico no banco de dados, acredito INT ser a opção mais blindada contra o futuro, sabendo que o limite de um valor integer
é de 2,147,483,647.

## Solução Proposta
Trocar os datatypes nas tabelas `categorias` e `produtos` para integer.