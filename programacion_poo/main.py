from mascota import Mascota

def main():
    print("=" * 40)
    print("   SISTEMA DE GESTIÓN DE MASCOTAS")
    print("   Programación Orientada a Objetos")
    print("=" * 40)
    
    print("\n--- Mascota 1 ---")
    mascota1 = Mascota("Luna", "Perro", 3)
    mascota1.mostrar_informacion()
    mascota1.hacer_sonido()
    
    print("\n--- Mascota 2 ---")
    mascota2 = Mascota("Mishi", "Gato", 2)
    mascota2.mostrar_informacion()
    mascota2.hacer_sonido()
    
    print("\n" + "=" * 40)
    print("       ¡Programa finalizado!")
    print("=" * 40)

if  __name__== "__main__":
    main()