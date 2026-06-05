class animal: 
    """ clase generica """
    def __init__(self):
        print("animal creado")
        self.mamifero=None
        self.ojos=0
        self.patas=0
        self.color_de_pelaje=None
        self.vertebrado=None
        self.nacer()
        
    def nacer(self):
        print('nací')

    def comer(self):
        print('mmmmmmmmmmmmm...que rico !!')

    def desplazamiento(self):
        print('caminando ando...')

animalito = animal()
animalito.desplazamiento()

class tiburon(animal):
    def __init__(self):
        super().__init__()
        print('tiburon')

    def nadar(self):
        print('estoy nadando! sin manos')

class perro(animal):
    def __init__(self):
        super().__init__()
        print ('perro creado')
        self.raza=""
        
    def ladrar(self):
        print('wawww!!')
    
tiburones = []
perros = []

for t in range (3):
    tiburones.append(tiburon())
    perros.append(perro())
for i in range (3):
    tiburones[i].comer()
    perros[i].comer()
