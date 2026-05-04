import json
from datetime import datetime

# ==========================================
# TAREFA 1: CLASSES DO MODELO
# ==========================================

class Cliente:
    def __init__(self, id: int, nome: str, email: str, fone: str):
        self.__id = id
        self.__nome = nome
        self.__email = email
        self.__fone = fone

    # Métodos de acesso (Getters e Setters)
    def get_id(self): return self.__id
    def set_id(self, id: int): self.__id = id
    
    def get_nome(self): return self.__nome
    def set_nome(self, nome: str): self.__nome = nome
    
    def get_email(self): return self.__email
    def set_email(self, email: str): self.__email = email
    
    def get_fone(self): return self.__fone
    def set_fone(self, fone: str): self.__fone = fone

    def __str__(self):
        return f"ID: {self.__id} | Nome: {self.__nome} | E-mail: {self.__email} | Fone: {self.__fone}"


class Categoria:
    def __init__(self, id: int, descricao: str):
        self.__id = id
        self.__descricao = descricao

    def get_id(self): return self.__id
    def set_id(self, id: int): self.__id = id
    
    def get_descricao(self): return self.__descricao
    def set_descricao(self, descricao: str): self.__descricao = descricao

    def __str__(self):
        return f"ID: {self.__id} | Descrição: {self.__descricao}"


class Produto:
    def __init__(self, id: int, descricao: str, preco: float, estoque: int, idCategoria: int):
        self.__id = id
        self.__descricao = descricao
        self.__preco = preco
        self.__estoque = estoque
        self.__idCategoria = idCategoria

    def get_id(self): return self.__id
    def set_id(self, id: int): self.__id = id
    
    def get_descricao(self): return self.__descricao
    def set_descricao(self, descricao: str): self.__descricao = descricao
    
    def get_preco(self): return self.__preco
    def set_preco(self, preco: float): self.__preco = preco
    
    def get_estoque(self): return self.__estoque
    def set_estoque(self, estoque: int): self.__estoque = estoque
    
    def get_idCategoria(self): return self.__idCategoria
    def set_idCategoria(self, idCategoria: int): self.__idCategoria = idCategoria

    def __str__(self):
        return f"ID: {self.__id} | Descrição: {self.__descricao} | Preço: R${self.__preco:.2f} | Estoque: {self.__estoque} | Cat: {self.__idCategoria}"


class Venda:
    def __init__(self, id: int, data: datetime, carrinho: bool, total: float, idCliente: int):
        self.__id = id
        self.__data = data
        self.__carrinho = carrinho
        self.__total = total
        self.__idCliente = idCliente

    def get_id(self): return self.__id
    def set_id(self, id: int): self.__id = id
    
    def get_data(self): return self.__data
    def set_data(self, data: datetime): self.__data = data
    
    def get_carrinho(self): return self.__carrinho
    def set_carrinho(self, carrinho: bool): self.__carrinho = carrinho
    
    def get_total(self): return self.__total
    def set_total(self, total: float): self.__total = total
    
    def get_idCliente(self): return self.__idCliente
    def set_idCliente(self, idCliente: int): self.__idCliente = idCliente

    def __str__(self):
        data_str = self.__data.strftime("%d/%m/%Y %H:%M") if isinstance(self.__data, datetime) else self.__data
        return f"Venda ID: {self.__id} | Data: {data_str} | Carrinho: {self.__carrinho} | Total: R${self.__total:.2f} | Cliente: {self.__idCliente}"


class VendaItem:
    def __init__(self, id: int, qtd: int, preco: float, idVenda: int, idProduto: int):
        self.__id = id
        self.__qtd = qtd
        self.__preco = preco
        self.__idVenda = idVenda
        self.__idProduto = idProduto

    def get_id(self): return self.__id
    def set_id(self, id: int): self.__id = id
    
    def get_qtd(self): return self.__qtd
    def set_qtd(self, qtd: int): self.__qtd = qtd
    
    def get_preco(self): return self.__preco
    def set_preco(self, preco: float): self.__preco = preco
    
    def get_idVenda(self): return self.__idVenda
    def set_idVenda(self, idVenda: int): self.__idVenda = idVenda
    
    def get_idProduto(self): return self.__idProduto
    def set_idProduto(self, idProduto: int): self.__idProduto = idProduto

    def __str__(self):
        return f"Item ID: {self.__id} | Qtd: {self.__qtd} | Preço: R${self.__preco:.2f} | Venda ID: {self.__idVenda} | Produto ID: {self.__idProduto}"


# ==========================================
# TAREFA 2: CLASSES DE PERSISTÊNCIA (DAO)
# ==========================================
# Utilizamos métodos de classe (@classmethod) para simular o comportamento
# estático (<<static>>) solicitado no diagrama UML.

class ClienteDAO:
    objetos = []

    @classmethod
    def Inserir(cls, obj: Cliente):
        cls.objetos.append(obj)

    @classmethod
    def Listar(cls):
        return cls.objetos

    @classmethod
    def Listar_Id(cls, id: int):
        for obj in cls.objetos:
            if obj.get_id() == id:
                return obj
        return None

    @classmethod
    def Atualizar(cls, obj: Cliente):
        cliente = cls.Listar_Id(obj.get_id())
        if cliente:
            cliente.set_nome(obj.get_nome())
            cliente.set_email(obj.get_email())
            cliente.set_fone(obj.get_fone())

    @classmethod
    def Excluir(cls, obj: Cliente):
        cliente = cls.Listar_Id(obj.get_id())
        if cliente:
            cls.objetos.remove(cliente)

    @classmethod
    def Salvar(cls):
        # Transforma os objetos em dicionários para salvar em JSON
        dados = [{"id": c.get_id(), "nome": c.get_nome(), "email": c.get_email(), "fone": c.get_fone()} for c in cls.objetos]
        with open("clientes.json", "w") as f:
            json.dump(dados, f, indent=4)

    @classmethod
    def Abrir(cls):
        try:
            with open("clientes.json", "r") as f:
                dados = json.load(f)
                cls.objetos = [Cliente(d["id"], d["nome"], d["email"], d["fone"]) for d in dados]
        except FileNotFoundError:
            cls.objetos = []


class CategoriaDAO:
    objetos = []

    @classmethod
    def Inserir(cls, obj: Categoria): cls.objetos.append(obj)

    @classmethod
    def Listar(cls): return cls.objetos

    @classmethod
    def Listar_Id(cls, id: int):
        for obj in cls.objetos:
            if obj.get_id() == id: return obj
        return None

    @classmethod
    def Atualizar(cls, obj: Categoria):
        cat = cls.Listar_Id(obj.get_id())
        if cat: cat.set_descricao(obj.get_descricao())

    @classmethod
    def Excluir(cls, obj: Categoria):
        cat = cls.Listar_Id(obj.get_id())
        if cat: cls.objetos.remove(cat)

    @classmethod
    def Salvar(cls):
        dados = [{"id": c.get_id(), "descricao": c.get_descricao()} for c in cls.objetos]
        with open("categorias.json", "w") as f: json.dump(dados, f, indent=4)

    @classmethod
    def Abrir(cls):
        try:
            with open("categorias.json", "r") as f:
                dados = json.load(f)
                cls.objetos = [Categoria(d["id"], d["descricao"]) for d in dados]
        except FileNotFoundError:
            cls.objetos = []


class ProdutoDAO:
    objetos = []

    @classmethod
    def Inserir(cls, obj: Produto): cls.objetos.append(obj)

    @classmethod
    def Listar(cls): return cls.objetos

    @classmethod
    def Listar_Id(cls, id: int):
        for obj in cls.objetos:
            if obj.get_id() == id: return obj
        return None

    @classmethod
    def Atualizar(cls, obj: Produto):
        prod = cls.Listar_Id(obj.get_id())
        if prod:
            prod.set_descricao(obj.get_descricao())
            prod.set_preco(obj.get_preco())
            prod.set_estoque(obj.get_estoque())
            prod.set_idCategoria(obj.get_idCategoria())

    @classmethod
    def Excluir(cls, obj: Produto):
        prod = cls.Listar_Id(obj.get_id())
        if prod: cls.objetos.remove(prod)

    @classmethod
    def Salvar(cls):
        dados = [{"id": p.get_id(), "descricao": p.get_descricao(), "preco": p.get_preco(), "estoque": p.get_estoque(), "idCategoria": p.get_idCategoria()} for p in cls.objetos]
        with open("produtos.json", "w") as f: json.dump(dados, f, indent=4)

    @classmethod
    def Abrir(cls):
        try:
            with open("produtos.json", "r") as f:
                dados = json.load(f)
                cls.objetos = [Produto(d["id"], d["descricao"], d["preco"], d["estoque"], d["idCategoria"]) for d in dados]
        except FileNotFoundError:
            cls.objetos = []

# As classes VendaDAO e VendaItemDAO seguem a mesma lógica (omitidas na UI, mas necessárias para a Tarefa 2)
class VendaDAO:
    objetos = []
    # ... (Lógica idêntica às anteriores, convertendo a datetime para string no Salvar e vice-versa no Abrir)

class VendaItemDAO:
    objetos = []
    # ... (Lógica idêntica de Inserir, Listar, Listar_Id, Atualizar, Excluir, Salvar, Abrir)


# ==========================================
# TAREFA 3: INTERFACE COM O USUÁRIO (UI)
# ==========================================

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
        # Carrega dados salvos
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

        # Salva dados ao sair
        ClienteDAO.Salvar()
        CategoriaDAO.Salvar()
        ProdutoDAO.Salvar()

    # --- Métodos Cliente ---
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
        # Cria um objeto dummy apenas com ID para passar para o DAO
        ClienteDAO.Excluir(Cliente(id, "", "", "")) 

    # --- Métodos Categoria ---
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

    # --- Métodos Produto ---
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


# ==========================================
# EXECUÇÃO DO SISTEMA
# ==========================================
if __name__ == "__main__":
    UI.Main()