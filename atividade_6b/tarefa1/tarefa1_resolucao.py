from datetime import datetime

class Cliente:
    def __init__(self, id: int, nome: str, email: str, fone: str):
        self.__id = id
        self.__nome = nome
        self.__email = email
        self.__fone = fone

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