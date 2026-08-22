
clientes = []   
def cadastrar_cliente():
    Nome = input("qual é o nome do cliente? ")
    print(f"Cliente cadastrado: {Nome}")
    try: 
        idade = int(input("qual é a idade do cliente? "))
    except ValueError: 
        print("Idade inválida. Por favor, insira um número inteiro.")
        return
    print(f"Idade do cliente: {idade} anos")        
    try:
        numero = int(input("qual é o número do cliente? "))
    except ValueError:

        print("Número inválido. Por favor, insira um número inteiro.")
        return
    print(f"Número do cliente: {numero}")
    cliente = {"nome": Nome, "idade": idade, "numero": numero}
    clientes.append(cliente)    
    print("Cliente cadastrado com sucesso!")

def listar_clientes():
    if len(clientes) == 0:
        print("Nenhum cliente cadastrado.")
    else:
        print("Lista de clientes cadastrados:")
        for cliente in clientes:
            print(f"Nome: {cliente['nome']}, Idade: {cliente['idade']}, Número: {cliente['numero']}")

def editar_cliente():
    editar_nome = input("Digite o nome do cliente que deseja editar: ")
    for cliente in clientes:
        if cliente["nome"] == editar_nome:
            novo_nome = input("Digite o novo nome do cliente: ")
            try:
                novo_idade = int(input("Digite a nova idade do cliente: "))
            except ValueError:
        
                print("Idade inválida. Por favor, insira um número inteiro.")
                return
            try:
                novo_numero = int(input("Digite o novo número do cliente: "))
            except ValueError: 
            
                print("Número inválido. Por favor, insira um número inteiro.")
                return
            cliente["nome"] = novo_nome
            cliente["idade"] = novo_idade
            cliente["numero"] = novo_numero
            print("Cliente editado com sucesso!")
            break
    else:
        print("Cliente não encontrado.")

def excluir_cliente():
    excluir_nome = input("Digite o nome do cliente que deseja excluir: ")
    for i, cliente in enumerate(clientes):
        if cliente["nome"] == excluir_nome:
            del clientes[i]
            print("Cliente excluído com sucesso!")
            break
    else:
        print("Cliente não encontrado.")

print("==================================")
print("SISTEMA DE CADASTRO")
print("==================================")
print("1 - Cadastrar cliente")
print("2 - Listar clientes")
print("3 - Editar cliente")
print("4 - Excluir cliente")
print("5 - Sair ")
print ("Escolha uma opção:")
opcao = 0
while opcao != 5:

    try:
        opcao = int(input("Digite o número da opção desejada: "))
    except ValueError: 
    
        print("Opção inválida. Por favor, Digite um número  .")
        continue
    if opcao == 1:
            cadastrar_cliente()
    elif opcao == 2:
            listar_clientes()  
    elif opcao == 3:
            editar_cliente()
    elif opcao == 4:
            excluir_cliente()
    elif opcao == 5:
            print("Saindo do programa.")
    else:
            print("Opção inválida.")

