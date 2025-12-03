def cadastrar_produtos():
    produto = str(input("Digite o nome do produto: ")).strip()
    
    while True:
        try:
            preco = float(input("Digite o preço do produto: "))
            break
        except ValueError:
                print("Preço invalido. digite um preço valido.")
    estoque = int(input("Digite a quantidade do produto: "))
    
    return{'produto': produto, 'preço': preco, 'estoque': estoque}

def lista_de_produtos(produto):
    if len(produto) == 0:
        print("Nenhum produto cadastrado.")
    else:
        print("Produto cadastrado(s).")
        for i in produto:
            print(f"Produto: {i['produto']} - Preço: {i['preço']} - Quantidade no estoque: {i['estoque']} ")

def nome_busca(produto):
    nome_buscar = input("Digite o nome do produto para ser encontrado: ").strip().lower()
    
    encontrado = False

    for i in produto:
        if i["produto"].lower() == nome_buscar.lower():
            print("Produto encontrado.")
            print(f"Produto: {i['produto']} - Preço: {i['preço']} - Quantidade no estoque: {i['estoque']}")
            encontrado = True
            break
    if not encontrado:
        print("Nenhum produto encontrado.")

def atualizar_estoque(produto):
    if len(produto) == 0:
        print("Nenhum produto cadastrado.")
        return

    nome_buscar = input("Digite o nome do produto que deseja atualizar o estoque: ").strip().lower()
    for i in produto:
        if i["produto"].lower() == nome_buscar:
            print(f"Produto encontrado: {i['produto']} - Estoque atual {i['estoque']}")

            while True:
                try:
                    nova = int(input("Digite a nova quantidade no estoque: "))
                    if nova <0:
                        print("Quantidade não pode ser negativa.")
                        continue
                    i["estoque"] = nova
                    print("Estoque atualizado com sucesso!")
                    return
                except ValueError:
                    print("Entrada inválida. Digite um número inteiro.")
    print("Produto não encontrado.")
                



produtos = []

while True:
    print("=====Menu=====")
    print("1 - cadastrar produto")
    print("2 - Lista de produtos")
    print("3 - buscar produto")
    print("4 - Atualizar estoque")
    print("5 - Sair.")

    opcao = input("Escolha uma opção: ")

    if opcao == "5":
        print("Saindo....")
        break
    if opcao == "1":
       novo = cadastrar_produtos()
       produtos.append(novo)
    elif opcao == "2":
        lista_de_produtos(produtos)
    elif opcao == "3":
      nome_busca(produtos)
    elif opcao == "4":
        atualizar_estoque(produtos)
    else:
        print("Opção inválida.")