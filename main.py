from blog.menu import mostrar_menu
from blog.modelos import Autor, Post, Blog
from blog.datos import cargar_posts, guardar_posts
from blog.operaciones import pedir_opcion, tag_buscado, titulo_buscado
from blog.validaciones import revisar_posts

if __name__ == "__main__":
#    lista_posts= cargar_posts()

 
 #   blog = Blog(lista_posts)

    lista_posts, error_carga = cargar_posts()
    blog = Blog(lista_posts)


while True:
    mostrar_menu()
    opcion = pedir_opcion()        

    if opcion == 1:
        if error_carga:
            print(f"No se pueden mostrar los posts: {error_carga}")
        else:
            lista = blog.listar_posts()
            if lista:
                for info in lista:
                    print(info)
            else:
                print("No hay posts cargados")
        input("Presione Enter para continuar...")
        
    if opcion == 2:
        titulo = titulo_buscado()
        resultado_busqueda = blog.buscar_por_titulo(titulo)
        if resultado_busqueda:
            for titulo_resultado in resultado_busqueda:
                print(f"Titulo encontrados: {titulo_resultado}")
        else:
            print("No hay resultados")
        input("Presione Enter para continuar...")

    if opcion == 3:

        busqueda = tag_buscado()
        resultado = blog.filtrar_tags(busqueda)
        if resultado:
            for titulo in resultado:
                print(f"Coincide con el tag: {titulo}")
        else:
            print("No hay resultados con este tag")
        input("Presione Enter para continuar...")

    if opcion == 4:
        revisar_posts(lista_posts)
        input("Presione Enter para continuar...")

    if opcion == 5:
        nuevo = blog.crear_nuevo_post()
        guardar_posts(blog.posts)
        print(f"Post '{nuevo.titulo}' creado y guardado")
        input("Presione Enter para continuar...")
                

    if opcion == 6:
            break

     
             
            

