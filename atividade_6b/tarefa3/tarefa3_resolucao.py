class UI:
    @staticmethod
    def Menu() -> int:
        print("\n=== SISTEMA DE COMÉRCIO ELETRÔNICO ===")
        print("1 - Inserir Cliente    | 5 - Inserir Categoria | 9 - Inserir Produto")
        print("2 - Listar Clientes    | 6 - Listar Categorias | 10 - Listar Produtos")
        print("3 - Atualizar Cliente  | 7 - Atualizar Cat.    | 11 - Atualizar Produto")
        print("4 - Excluir Cliente    | 8 - Excluir Categoria | 12 - Excluir Produto")
        print("0 - Sair")
        try:
            return int(input("Escolha uma opção: "))
        except ValueError:
            return -1

    @staticmethod
    def Main():
        ClienteDAO.Abrir()
        CategoriaDAO.Abrir()
        ProdutoDAO.Abrir()

        op = -1
        while op != 0:
            op = UI.Menu()
            
            if op == 1: UI.Cliente_Inserir()
            elif op == 2: UI.Cliente_Listar()
            elif op == 3: UI.Cliente_Atualizar()
            elif op == 4: UI.Cliente_Excluir()
            
            elif op == 5: UI.Categoria_Inserir()
            elif op == 6: UI.Categoria_Listar()
            elif op == 7: UI.Categoria_Atualizar()
            elif op == 8: UI.Categoria_Excluir()
            
            elif op == 9: UI.Produto_Inserir()
            elif op == 10: UI.Produto_Listar()
            elif op == 11: UI.Produto_Atualizar()
            elif op == 12: UI.Produto_Excluir()
            
            elif op == 0: 
                print("Salvando dados e encerrando...")
            else:
                print("Opção inválida!")

        ClienteDAO.Salvar()
        CategoriaDAO.Salvar()
        ProdutoDAO.Salvar()

    @staticmethod
    def Cliente_Inserir():
        id = int(input("ID: "))
        nome = input("Nome: ")
        email = input("Email: ")
        fone = input("Fone: ")
        ClienteDAO.Inserir(Cliente(id, nome, email, fone))
        print("Cliente inserido com sucesso!")

    @staticmethod
    def Cliente_Listar():
        for c in ClienteDAO.Listar(): print(c)

    @staticmethod
    def Cliente_Atualizar():
        UI.Cliente_Listar()
        id = int(input("Digite o ID do cliente a ser atualizado: "))
        nome = input("Novo Nome: ")
        email = input("Novo Email: ")
        fone = input("Novo Fone: ")
        ClienteDAO.Atualizar(Cliente(id, nome, email, fone))

    @staticmethod
    def Cliente_Excluir():
        UI.Cliente_Listar()
        id = int(input("Digite o ID do cliente a ser excluído: "))
        ClienteDAO.Excluir(Cliente(id, "", "", "")) 

    @staticmethod
    def Categoria_Inserir():
        id = int(input("ID: "))
        descricao = input("Descrição: ")
        CategoriaDAO.Inserir(Categoria(id, descricao))

    @staticmethod
    def Categoria_Listar():
        for c in CategoriaDAO.Listar(): print(c)

    @staticmethod
    def Categoria_Atualizar():
        UI.Categoria_Listar()
        id = int(input("Digite o ID da categoria a ser atualizada: "))
        descricao = input("Nova Descrição: ")
        CategoriaDAO.Atualizar(Categoria(id, descricao))

    @staticmethod
    def Categoria_Excluir():
        UI.Categoria_Listar()
        id = int(input("Digite o ID da categoria a ser excluída: "))
        CategoriaDAO.Excluir(Categoria(id, ""))

    @staticmethod
    def Produto_Inserir():
        id = int(input("ID: "))
        descricao = input("Descrição: ")
        preco = float(input("Preço: "))
        estoque = int(input("Estoque: "))
        idCat = int(input("ID da Categoria: "))
        ProdutoDAO.Inserir(Produto(id, descricao, preco, estoque, idCat))

    @staticmethod
    def Produto_Listar():
        for p in ProdutoDAO.Listar(): print(p)

    @staticmethod
    def Produto_Atualizar():
        UI.Produto_Listar()
        id = int(input("Digite o ID do produto a ser atualizado: "))
        descricao = input("Nova Descrição: ")
        preco = float(input("Novo Preço: "))
        estoque = int(input("Novo Estoque: "))
        idCat = int(input("Novo ID da Categoria: "))
        ProdutoDAO.Atualizar(Produto(id, descricao, preco, estoque, idCat))

    @staticmethod
    def Produto_Excluir():
        UI.Produto_Listar()
        id = int(input("Digite o ID do produto a ser excluído: "))
        ProdutoDAO.Excluir(Produto(id, "", 0.0, 0, 0))

if __name__ == "__main__":
    UI.Main()