+-------------------------------+       +------------------------------+
|       eletricos               |       |      hidraulica              |
+-------------------------------+       +------------------------------+
| id_eletrico            PK INT |       | id_hidraulica         PK INT |
| nome                  VARCHAR |       | nome                 VARCHAR |
| descricao             VARCHAR |       | descricao            VARCHAR |
| quantidaded          SMALLINT |       | quantidade          SMALLINT |
+-------------------------------+       +------------------------------+
        |                                     | 
        |                                     |
        |                                     |
        | (1, 1)                              | (1, 1)
        +---------------+---------------------+
                        |
                        v
            +-------------------------------+           +---------------------------+
            |        todos_produtos         |           |      administracao        |
            +-------------------------------+           +---------------------------+
            | id_todos_produtos      PK INT |           | id_administracao   PK INT |
            | id_eletricos           FK INT |           | nome              VARCHAR |
            | id_hidraulica          FK INT |           | senha_hash        VARCHAR |
            | nome                  VARCHAR |           +---------------------------+
            | descricao             VARCHAR |
            | quantidade           SMALLINT |
            +-------------------------------+
