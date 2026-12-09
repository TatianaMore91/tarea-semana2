# ==============================================
# PROGRAMA 1: Programación Tradicional
# Estudiante: Tatiana Jacqueline Moreira Zambrano
# ==============================================

def registrar_mascota():
    print("\n--- Registrar datos de la mascota ---")
    nombre = input("Ingrese el nombre: ")
    especie = input("Ingrese la especie: ")
    edad = input("Ingrese la edad: ")
    return nombre, especie, edad

def mostrar_informacion(nombre, especie, edad):
    print("\n" + "=" * 40)
    print("        INFORMACIÓN DE LA MASCOTA")
    print("=" * 40)
    print(f"Nombre:  {nombre}")
    print(f"Especie: {especie}")
    print(f"Edad:    {edad} años")
    print("=" * 40)

def main():
    print("=" * 40)
    print("   SISTEMA DE GESTIÓN DE MASCOTAS")
    print("      Programación Tradicional")
    print("=" * 40)
    nombre, especie, edad = registrar_mascota()
    mostrar_informacion(nombre, especie, edad)

if __name__ == "__main__":
    main()