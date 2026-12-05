class Estudiante:
    def __init__(self, nombre, carrera, semestre):
        self.nombre = nombre
        self.carrera = carrera
        self.semestre = semestre

    def presentarse(self):
        print(f"\nHola, mi nombre es {self.nombre}!")
        print(f"Estoy estudiando la carrera de {self.carrera}")
        print(f"Me encuentro cursando el semestre número {self.semestre}")

    def avanzar_semestre(self):
        self.semestre = self.semestre + 1
        print(f"\n¡Felicidades {self.nombre}! Has avanzado al semestre {self.semestre}")

estudiante1 = Estudiante("Tatiana", "Tecnologías de la Información", 2)
estudiante2 = Estudiante("Carlos", "Ingeniería Mecánica", 3)

estudiante1.presentarse()
estudiante1.avanzar_semestre()

estudiante2.presentarse()
estudiante2.avanzar_semestre()
