import json

def validar_post(post):
    errores = []

    if post.titulo.strip() == "":
        errores.append("El titulo no puede estar vacio")

    if post.contenido.strip() == "":
        errores.append("El contenido no puede estar vacio")

    if post.autor.nombre.strip() == "":
        errores.append("El autor debe tener un nombre")

    if not isinstance(post.tags, list):
        errores.append("El campo tags debe ser una lista")

    return errores

def revisar_posts(lista):
    print("Posts disponibles para validar")
    for post in lista:
        print(f"ID: {post.id} - {post.titulo}")

    try:
        id_buscado = int(input("Ingrese el ID del post que desea validar: "))
    except ValueError:
        print("Error: Debes ingresar un numero entero valido para el ID")
        return

    post_encontrado = None
    for post in lista:
        if post.id == id_buscado:
            post_encontrado = post
            break

    if post_encontrado is None:
        print(f"No se encontro ningun post con el ID {id_buscado}")
        return

    print("Validando el post.....")
    resultado_validacion = validar_post(post_encontrado)

    if resultado_validacion:
        print("Se encontraron los siguientes errores:")
        for error in resultado_validacion:
            print(f"- {error}")
    else:
        print("El post cumple todas las validaciones")

    return resultado_validacion