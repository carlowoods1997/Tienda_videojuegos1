#Creacion de la clase
class Videojuego:
    #definir atributos
    def __init__(self,titulo,genero,precio):
        self.titulo = titulo
        self.genero = genero
        self.precio = precio
        #metodos
    def mostrar_info(self):
        print(f"Juego: {self.titulo} | Género {self.genero} | Precio: $ {self.precio}")
    def aplicar_descuento(self, porcentaje):
        descuento = self.precio * (porcentaje/ 100)
        self.precio-= descuento
        print(f"se aplico un descuento: {porcentaje} % a {self.titulo}")

    #Instanciación
juego1=Videojuego("Elden Ring","Rpg", 60)
juego2=Videojuego("Silent Hill F","SH", 40)

    #metodos
print("Catalogo de juegos")
juego1.mostrar_info()
juego2.mostrar_info()

print("Ofertas por el buen fin")
juego1.aplicar_descuento(10)  #se aplica el 10% de descuento
juego1.mostrar_info()         #Verificamos el nuevo precio





