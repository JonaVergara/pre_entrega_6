def pedir_opcion():
    while True:
        try:
            opcion = int(input("Ingrese la opcion deseada: "))

            if opcion <= 0 or opcion > 6:
                print("La opcion solicitada no existe. Intente de nuevo")
            else:
                return opcion
        except ValueError:
            print("Error: solo puedes ingresar numeros validos. Intenta de nuevo.")

def tag_buscado():
        tag_buscado = input("Ingrese el tag que busca: ").lower()
        return tag_buscado

def titulo_buscado():
        titulo_buscado = input("Ingrese el titulo que buscar: ").lower()
        return titulo_buscado