def suma(a: float, b: float):
    return a + b

def resta(a: float, b: float):
    return a - b

def multiplicacion(a: float, b: float):
    return a * b

def division(a: float, b: float):
    if b == 0:
        raise ZeroDivisionError("No se puede dividir por cero")
    return a / b

def get_numbers():
    try:
        a = float(input("Ingrese el primer número: "))
        b = float(input("Ingrese el segundo número: "))
        return a, b
    except ValueError:
        print("Número inválido")
        return None, None

def main():
    operations = {
        "1": ("Suma", suma),
        "2": ("Resta", resta),
        "3": ("Multiplicación", multiplicacion),
        "4": ("División", division),
    }

    exit_option = "5"

    while True:
        print("\nBienvenido a la calculadora de Julio.")
        print("Seleccione una operación:")

        for key, (label, _) in operations.items():
            print(f"{key}. {label}")

        print(f"{exit_option}. Salir")

        eleccion = input("Ingrese una opción: ")

        if eleccion == exit_option:
            print("Gracias por usar la calculadora. ¡Hasta luego!")
            break

        if eleccion not in operations:
            print("Opción inválida")
            continue

        label, operation = operations[eleccion]

        a, b = get_numbers()
        if a is None:
            continue

        try:
            result = operation(a, b)
        except ZeroDivisionError as e:
            print(e)
            continue

        print(f"El resultado de la {label} es: {result}")

if __name__ == "__main__":
    main()