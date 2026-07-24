from random import randint, choice


class Personaje:
    def __init__(self):
        self.nombre = ""
        self.vida = 10
        self.vida_maxima = 10
        self.fuerza = 5  # poder de ataque

    def ataque(self, otro):
        danio = randint(1, self.fuerza)
        otro.vida -= danio
        print(f"{self.nombre} ataca a {otro.nombre} y le hace {danio} de daño.")


class Enemigo(Personaje):
    def __init__(self, jugador):
        super().__init__()
        self.nombre = choice(["Goblin", "Orc", "Troll"])
        self.vida = randint(1, jugador.vida_maxima)
        self.fuerza = randint(3, 8)


class Jugador(Personaje):
    def __init__(self):
        super().__init__()
        self.vida_maxima = 10
        self.vida = 10
        self.fuerza = 5
        self.nombre = input("Introduce el nombre de tu personaje: ")

    def descanso(self):
        if self.vida < self.vida_maxima:
            self.vida = min(self.vida + 5, self.vida_maxima)
            print(f"{self.nombre} descansa y recupera vida.")
        else:
            print(f"{self.nombre} ya tiene toda su vida.")

    def combate(self, enemigo):
        while True:
            print(f"Vida del jugador: {self.vida}")
            print(f"Vida de {enemigo.nombre}: {enemigo.vida}")
            accion = input("Acción (atacar - correr): ")
            if accion == "atacar":
                self.ataque(enemigo)
                if enemigo.vida <= 0:
                    print(f"{self.nombre} derrota a {enemigo.nombre}")
                    return True
                enemigo.ataque(self)
            elif accion == "correr":
                print(f"{self.nombre} huye")
                enemigo.ataque(self)
                if self.vida > 0:
                    return True
            else:
                print("Acción desconocida")
                continue
            if self.vida <= 0:
                print(f"{self.nombre} ha muerto")
                return False


jugador = Jugador()
juego = True
while juego:
    accion = input("Acción (continuar - salir): ")
    if accion == "continuar":
        enemigo = Enemigo(jugador)
        jugador.combate(enemigo)
    elif accion == "salir":
        juego = False
    else:
        print("Acción desconocida")
