class Autor:
    def __init__(self, nombre, bio):
        self.nombre = nombre
        self.bio = bio

    def mostrar(self):
        print(f"{self.nombre}")

class Post:
    def __init__(self, id, titulo, contenido, autor:Autor, tags=None, estado="archivado"):
        self.id = id
        self.titulo = titulo
        self.contenido = contenido
        self.autor = Autor(autor["nombre"], autor.get("bio", "")) if isinstance(autor, dict) else autor
        self.tags = tags
        self.estado = estado

    def mostrar(self):
        print(f"{self.id} , {self.titulo}, {self.autor.nombre}")
        
    def to_dict(self):
        return {
        "id": self.id,
        "titulo": self.titulo,
        "contenido": self.contenido,
        "autor": {"nombre": self.autor.nombre, "bio": self.autor.bio},
        "tags": self.tags,
        "estado": self.estado,
        }

class Blog:
    def __init__(self, posts:list[Post] | None = None):
        self.posts = posts

    def listar_posts(self):
        self.listado = []
        for post in self.posts:
            self.listado.append(f"{post.id}: {post.titulo} - Autor: {post.autor.nombre}")
        return self.listado
    
    def mostrar_lista(self):
        for post in self.listado:
            print(post)
            print(type(post))

    def buscar_por_titulo(self, titulo_buscado):
        encontrados = []
        for post in self.posts:
            if titulo_buscado.lower() in post.titulo.lower():
                encontrados.append(post.titulo)
        return encontrados


    def filtrar_tags(self, tag_buscado):
        print(repr(tag_buscado))
        filtrados = []
        for post in self.posts:
            if tag_buscado.lower() in [t.lower() for t in post.tags]:
                filtrados.append(post.titulo)
        return filtrados


    def crear_nuevo_post(self):
        while True:
            id_input = input("Ingresa el ID del post: ").strip()
            if not id_input.isdigit():
                print("El ID debe ser un número entero.")
                continue

            nuevo_id = int(id_input)
            if self.id_existe(nuevo_id):
                print(f"El ID {nuevo_id} ya existe. Ingresá otro.")
                continue
            break

        titulo = self.pedir_texto("Ingresa título del post: ")
        contenido = self.pedir_texto("Ingresa el contenido del post: ")
        nombre_autor = self.pedir_texto("Ingresa nombre del autor: ")
        bio_autor = self.pedir_texto("Ingresa bio del autor: ")

        tags = []
        while not tags:
            tags_texto = input("Ingresa los tags separados por coma: ")
            tags = [t.strip() for t in tags_texto.split(",") if t.strip()]
            if not tags:
                print("Tenés que ingresar al menos un tag.")

        estado = "archivado"
        autor = Autor(nombre_autor, bio_autor)
        nuevo_post = Post(nuevo_id, titulo, contenido, autor, tags, estado)
        self.posts.append(nuevo_post)
        return nuevo_post

    def id_existe(self, id_buscado):
        for post in self.posts:
            if post.id == id_buscado:
                return True
        return False
    
    def pedir_texto(self, mensaje):
        while True:
            texto = input(mensaje).strip()
            if texto != "":
                return texto
            print("Este campo no puede estar vacío. Intentá de nuevo.")
        


 


        