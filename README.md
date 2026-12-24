# Cadastro de clientes

Aplicação de terminal em Python para cadastrar, listar, editar e excluir clientes. Este projeto reúne meus estudos de funções, listas, dicionários e validação de entradas em um fluxo de cadastro.

## Funcionalidades

- Cadastro com nome, idade e número de contato.
- Listagem dos registros da sessão.
- Edição e exclusão pelo nome do cliente.
- Tratamento de entradas não inteiras nos campos numéricos e no menu.

## Como executar

É necessário ter Python 3 instalado. O projeto usa apenas recursos da linguagem, sem dependências externas.

```bash
git clone https://github.com/Felipejanuario00/sistema-cadastro-clientes.git
cd sistema-cadastro-clientes
python main.py
```

No menu, escolha de 1 a 4 para gerenciar os registros ou 5 para sair. Para experimentar, use dados fictícios.

## Organização

O arquivo `main.py` contém as funções de cadastro, listagem, edição e exclusão, além do menu. Os registros são dicionários armazenados em uma lista.

## Limitações atuais

Os dados ficam somente na memória e são perdidos ao encerrar o programa. A busca por nome exige correspondência exata e altera ou exclui o primeiro registro encontrado. O contato é armazenado como inteiro, portanto não preserva zeros à esquerda nem aceita formatação.

## Próximos passos

- Salvar e carregar os registros em arquivo.
- Armazenar o contato como texto e validar os campos vazios.
- Identificar os clientes por um código único.

Essas melhorias ainda não estão implementadas.
