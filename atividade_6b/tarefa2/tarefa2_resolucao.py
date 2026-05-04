import json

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

class VendaDAO:
    objetos = []

class VendaItemDAO:
    objetos = []