def registrar_frutas():
    frutas = []
 
    print("Registro de frutas disponibles\n")
 
    for i in range(5):
        fruta = input(f"Ingrese la fruta #{i + 1}: ")
        frutas.append(fruta)
 
    return frutas
 
def mostrar_resultados(frutas):
    print("\nLista completa de frutas:")
    for fruta in frutas:
        print("-", fruta)
 
    print("\nPrimera fruta de la lista:", frutas[0])
    print("Última fruta de la lista:", frutas[-1])
 
def main():
    frutas = registrar_frutas()
    mostrar_resultados(frutas)
 
if __name__ == "__main__":
    main()