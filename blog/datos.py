import json
from blog.modelos import Post, Autor



#def cargar_posts():
#        try:   
#            with open("p1sts.json", "r", encoding="utf-8") as archivo:
#                lista = json.load(archivo)
#
#            posts = []
#            for item in lista["posts"]:
#                posts.append(Post(item["id"], item["titulo"], item["contenido"], item["autor"],item["tags"]))

#            return posts
#        except FileNotFoundError:
#            return "El archivo no existe"
#        except json.JSONDecodeError:
#            return "el achivo esta vacio o mal escrito"
#        except KeyError:
#            return "Al archivo le falta una key"

def cargar_posts():
    try:
        with open("posts.json", "r", encoding="utf-8") as archivo:
            lista = json.load(archivo)

        posts = []
        for item in lista["posts"]:
            autor = Autor(item["autor"]["nombre"], item["autor"]["bio"])
            posts.append(Post(
                item["id"],
                item["titulo"],
                item["contenido"],
                autor,
                item["tags"],
                item["estado"],
            ))
        return posts, None
    except FileNotFoundError:
        return [], "El archivo no existe"
    except json.JSONDecodeError:
        return [], "El archivo está vacío o mal escrito"
    except KeyError as e:
        return [], f"Al archivo le falta la clave {e}"


def guardar_posts(posts):
    lista = []
    for post in posts:
        lista.append(post.to_dict())
    with open("posts.json", "w", encoding="utf-8") as archivo:
        json.dump({"posts": lista}, archivo, ensure_ascii=False, indent=4)











