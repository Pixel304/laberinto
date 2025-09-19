from pygame import*
'''Clases requeridas'''

#Clase padre para los objetos del juego jugador(jugador, enemigos, etc.)
class GameSprite(sprite.Sprite):
    #Constructor de la clase
    def __init__(self, player_image, player_x, player_y, player_speed):
        super().__init__()# Llama al constructor de la clase padre (Sprite)
        # carga la imagen del sprite, ajustando su tamano a 55*55
        self.image = transform.scale(image.load(player_image), (55, 55))
        self.speed = player_speed#Velocidad del sprite
        #crea un rectangulo a partir  de la imagen para manejar colisiones y posicion
        self.rect = self.image.get_rect()
        self.rect.x = player_x #Posicion horizontal
        self.rect.y = player_y #Posicion vertical

    #Metodo para dibujar el Sprite en la ventana
    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))


#clase para el jugador, hereda de GameSprite
class Player(GameSprite):
    #Actualiza la posicion segun las teclas presionadas
    def update(self):
        keys = key.get_pressed() # Verifica que teclas estan presionadas
        if keys[K_LEFT] and self.rect.x > 5: # Mover a la izquierda
            self.rect.x -= self.speed
        if keys[K_RIGHT] and self.rect.x < win_width - 80: #Mover a la derecha 
            self.rect.x += self.speed
        if keys[K_UP] and self.rect.y > 5:# Mover hacia arriba
            self.rect.y -= self.speed
        if keys[K_DOWN] and self.rect.y < win_heigth - 80: #Mover hacia abajo
            self.rect.y += self.speed

#Clase para el enemigo que se mueve automaticamnete
class Enemy(GameSprite):
    def update(self):
        if self.rect.x <= 470:
            self.side = 'derecha' # Si llega al borde izquierdo, cambia de direccion
        if self.rect.x >= win_width - 85:
            self.side = 'izquierda' # Si llega al borde derecho, cambia de direccion
        if self.side == 'izquierda':
            self.rect.x -= self.speed # Se mueve a la izquierda
        else:
            self.rect.x += self.speed # Se mueve a la derecha
    
#Clase para representar obstaculos en forma de paredes
class Wall(sprite.Sprite):
    def __init__(self, color_1, color_2, color_3, wall_x, wall_y, wall_width, wall_height):
        super().__init__()
        self.color_1 = color_1 #Color rojo
        self.color_2 = color_2 # Color verde 
        self.color_3 = color_3 # Color azul
        self.wall_x = wall_x   
        self.wall_y = wall_y
        self.width = wall_width
        self.height = wall_height
        #Crea una superficie del tamano deseado y la pinta del color deseado
        self.image = Surface((self.width, self.height))
        self.image.fill((color_1, color_2, color_3))
        #Define el rectangulo de colision y posicion de la pared
        self.rect = self.image.get_rect()
        self.rect.x = wall_x
        self.rect.y = wall_y

    #Dibuja la pared en la ventana
    def draw_wall(self):
        window.blit(self.image, (self.rect.x, self.rect.y))
            #draw.rect(window, (self.color_1, self.color_2, self.color_3), (self.rect.x, self.rect.y, self.width, self.height))

# -------------------------------------
# Configuracion inicial del juego
# -------------------------------------

#Tamano de la ventana
win_width = 700
win_heigth = 500
window = display.set_mode((win_width, win_heigth)) # Titulo de la ventana
display.set_caption('Laberinto')
# Carga la imagen de fondo y la ajusta al tamano de la ventana 
background = transform.scale(image.load('Background.png'), (win_width, win_heigth))

# -------------------------------------
#Creacion de personajes
# -------------------------------------

player = Player('cheems-removebg-preview.png', 5, win_heigth - 80, 4) # Jugador, en la esquina inferior izquierda
monster = Enemy('ch-removebg-preview.png', win_width - 80, 280, 2)# Enemigo, cerca de la derecha
final = GameSprite('diamond-removebg-preview.png', win_width - 120, win_heigth - 80, 0)# Tesoro al que llegar

# Paredes (obstaculos)
w1 = Wall(154, 205, 50, 100, 20, 550, 10)
w2 = Wall(154, 205, 50, 100, 480, 550, 10)
w3 = Wall(154, 205, 50, 100, 20, 10, 380)
w4 = Wall(154, 205, 50, 200, 120, 10, 370)
w5 = Wall(154, 205, 50, 300, 220, 10, 260)
w6 = Wall(154, 205, 50, 300, 30, 10, 100)
w7 = Wall(154, 205, 50, 400, 110, 10, 310)
w8 = Wall(154, 205, 50, 500, 180, 10, 300)
w9 = Wall(154, 205, 50, 400, 100, 130, 10)

# -------------------------------------
# Logica del juego
# -------------------------------------

game = True # Controla si el juego esta corriendo 
finish = False # Controla si el juego gano o perdio
clock = time.Clock() # Para controlar los FPS
FPS = 60 #Cuantos cuadros por segundo se actualiza el juego

# -------------------------------------
# Configuracion del texto para victoria y derrota
# -------------------------------------

font.init() #Inicializa el modulo de fuentes
font = font.Font(None, 70) # Define una fuente de tamano 70
win = font.render('!GANASTE!', True, (255, 215, 0)) # Texto de victoria
lose = font.render('!PERDISTE!', True, (180, 0, 0)) # Texto de derrota

# --------------------------------------
# Configuracion de musica y sonidos
# --------------------------------------

mixer.init()    #Inicializa el modulo de audio
mixer.music.load('jungles.ogg') # Carga la musica de fondo
mixer.music.play() #Reproduc la musica en bucle

money = mixer.Sound('money.ogg') #Sonido al ganar
kick = mixer.Sound('kick.ogg') #Sonido al perder

# --------------------------------------
# Bucle principal del juego
# --------------------------------------

while game:
    for e in event.get(): #Revisa eventos(como cerrar la ventana)
        if e.type == QUIT:
            game = False # Termina el juego si se cierra la ventana

    if finish != True: #Si el juego no ha terminado
        window.blit(background, (0, 0)) # Dibuja el fondo

        #Actualiza movimientos
        player.update()
        monster.update()

        # Dibuja personajes y objetos
        player.reset()
        monster.reset()
        final.reset()

        #Dibuja las paredes
        w1.draw_wall()
        w2.draw_wall()
        w3.draw_wall()
        w4.draw_wall()
        w5.draw_wall()
        w6.draw_wall()
        w7.draw_wall()
        w8.draw_wall()
        w9.draw_wall()

        #Revisa colisiones: si choca con monstruo o paredes -> pierde
        if sprite.collide_rect(player, monster) or sprite.collide_rect(player, w1) or sprite.collide_rect(player, w2) or sprite.collide_rect(player, w3) or sprite.collide_rect(player, w4) or sprite.collide_rect(player, w5) or sprite.collide_rect(player, w6) or sprite.collide_rect(player, w7) or sprite.collide_rect(player, w8) or sprite.collide_rect(player, w9):
            finish = True
            window.blit(lose, (200, 200))# Muestra "!PERDISTE!"
            kick.play() #Reproduce sonido de derrota

        # Si llega al tesoro -> gana
        if sprite.collide_rect(player, final):
            finish = True
            window.blit(win, (200, 200)) #Muestra "!GANASTE!"
            money.play() # Reproduce sonido de victoria

    display.update() #Actualiza la pantalla
    clock.tick(FPS) #Espera para mantener la velocidad del juego








                   