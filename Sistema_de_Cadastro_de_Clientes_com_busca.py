def cadastra_cliente():
    nome = input("Nome do cliente: ")
    
    while True:
        try:
            idade = int(input("Idade do cliente: "))
            break
        except ValueError:
            print("Idade inválida. Digite um número valido: ")
   
    email = input("E-mail do cliente: ")
    return{
        "Nome": nome,
        "Idade": idade,
        "Email": email
    }

def lista_cliente(cliente):
    if len(cliente) == 0:
        print("Nenhum cliente cadastrado.")
    else:
        print("\n-----Lista de Clientes -----")
        
        for i in cliente:
            print(f"Nome: {i['Nome']} - Idade: {i['Idade']} - E-mail: {i['Email']} ")

def buscar_cliente(cliente):
    nome_busca = input("Digite o nome do cliente para ser encontrado: ")

    for i in cliente:
        if i["Nome"].upper() == nome_busca.upper():
            print("Cliente encontrado:")
            print(f"Nome: {i['Nome']} - Idade: {i['Idade']} - E-mail: {i['Email']}")
            return
    print("Cliente não encontrado.")

clientes = []

while True:
    print("\n=====Menu====")
    print("1 - Cadastrar cliente")
    print("2 - Lista de cliente")
    print("3 - Buscar cliente")
    print("4 - Sair")

    opcao = input("Escolhar uma opção: ")

    if opcao == '1':
        novo = cadastra_cliente()
        clientes.append(novo) 
        print("Cliente castrado com sucesso.")

    elif opcao == '2':
        lista_cliente(clientes)

    elif opcao == '3':
        buscar_cliente(clientes)
    
    elif opcao == '4':
        print("Saindo....")
        break
    else:
        print("Opção inválida")
        