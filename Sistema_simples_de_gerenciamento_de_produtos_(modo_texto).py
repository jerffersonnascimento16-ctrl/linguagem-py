produtos = []

while True:
    print("\n=======Menu======\n")
    print("1 - cadastrar produto:")
    print("2 - Listar produto:")
    print("3 - Sair:")
    
    opcao = input("Escolhar um opção: ")

    if opcao == "1":
        nome = str(input("Nome do produto: "))
        
        while True:
            try:
               preco = float(input("Preço do produto: "))
               break
            except ValueError:
                print("Preço inválido. Digite novamente:")
        produtos.append({"nome": nome, "preco": preco})
        print("Produto cadastrado com sucesso.")
    elif opcao == "2":
        print("\n----lista de produto cadastrado----")
        if len(produtos) == 0:
            print("Nenhum produto cadastrado.")
        else:
            for p in produtos:
                print(f"Produto: {p['nome']} - Preço R$: {p['preco']:.2f}")            
    elif opcao == "3":
        print("Saindo...")
        break
    else:
        print("Opção inválida")
        