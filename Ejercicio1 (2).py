total_senior = 0
total_junior = 0

print("=== Sistema de Registro de Ingenieros ===")

while True:

    while True:
        nombre = input("Nombre Técnico (minimo 6 caracteres, sin espacios): ")
        contador = 0
        for _ in nombre:
            contador += 1
        if " " in nombre or contador < 6 or nombre == "":
            print("Error: nombre inválido.")
        else:
            break
    while True:
        try:
            edad = int(input("Edad: "))
            if edad > 0:
                break
            print("Error: ingresa un número positivo.")
        except ValueError:
            print("Error: ingresa un número positivo.")
    while True:
        try:
            nivel = int(input("Nivel Técnico: "))
            if nivel > 0:
                break
            print("Error: ingresa un número positivo.")
        except ValueError:
            print("Error: ingresa un número positivo.")

    if nivel > 45:
        categoria = "Senior"
        total_senior += 1
    else:
        categoria = "Junior"
        total_junior += 1

    print(f"Registrado: {nombre} | Edad: {edad} | Nivel: {nivel} | {categoria}")

    try:
        if int(input("Ingresa un número positivo para continuar: ")) <= 0:
            break
    except ValueError:
        break

print(f"\nSenior: {total_senior} | Junior: {total_junior}")
print(f"¡Registro completado con {total_senior} Senior y {total_junior} Junior!")