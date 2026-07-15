import os

def limpiar_pantalla():
    os.system("cls" if os.name == "nt" else "clear")

def sumar():
    a = float(input("Primer número: "))
    b = float(input("Segundo número: "))
    print(f"Resultado: {a + b}")

def saludo():
    nombre = input("¿Cómo te llamas? ")
    print(f"¡Hola, {nombre}! Bienvenido al menú.")

def mostrar_lista():
    frutas = ["Manzana", "Plátano", "Naranja", "Uva"]
    print("Lista de frutas:")
    for i, fruta in enumerate(frutas, start=1):
        print(f"  {i}. {fruta}")

def menu():
    while True:
        print("\n===== MENÚ PRINCIPAL =====")
        print("1. Sumar dos números")
        print("2. Saludo personalizado")
        print("3. Mostrar lista de frutas")
        print("4. Limpiar pantalla")
        print("5. Salir")
        print("===========================")

        opcion = input("Elige una opción (1-5): ").strip()

        if opcion == "1":
            sumar()
        elif opcion == "2":
            saludo()
        elif opcion == "3":
            mostrar_lista()
        elif opcion == "4":
            limpiar_pantalla()
        elif opcion == "5":
            print("¡Hasta luego!")
            break
        else:
            print("⚠️ Opción no válida, intenta de nuevo.")

        input("\nPresiona ENTER para continuar...")

if __name__ == "__main__":
    menu()