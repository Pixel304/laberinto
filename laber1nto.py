from pygame import *

# ====== CONFIGURACIÓN ======
win_width = 700
win_height = 500
window = display.set_mode((win_width, win_height))
display.set_caption("Laberinto por Niveles")
background = transform.scale(image.load("background.png"), (win_width, win_height))

# ====== CLASES ======
class GameSprite(sprite.Sprite):
    def __init__(self, player_image, player_x, player_y, player_speed):
        super().__init__()
        self.image = transform.scale(image.load(player_image), (55, 55))
        self.speed = player_speed
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y

    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))


class Player(GameSprite):
    def update(self):
        keys = key.get_pressed()
        if keys[K_LEFT] and self.rect.x > 5:
            self.rect.x -= self.speed
        if keys[K_RIGHT] and self.rect.x < win_width - 80:
            self.rect.x += self.speed
        if keys[K_UP] and self.rect.y > 5:
            self.rect.y -= self.speed
        if keys[K_DOWN] and self.rect.y < win_height - 80:
            self.rect.y += self.speed


class Enemy(GameSprite):
    def __init__(self, player_image, player_x, player_y, player_speed, min_x=150, max_x=None, initial_side=None):
        super().__init__(player_image, player_x, player_y, player_speed)
        # límites de patrulla (si max_x es None, se usa win_width - 85)
        self.min_x = min_x
        self.max_x = max_x if max_x is not None else (win_width - 85)
        # inicializar la dirección (side) para evitar AttributeError
        if initial_side is not None:
            self.side = initial_side
        else:
            # si está a la izquierda del límite mínimo, que vaya a la derecha,
            # si está a la derecha del máximo que vaya a la izquierda, si no -> izquierda por defecto
            if self.rect.x <= self.min_x:
                self.side = "derecha"
            elif self.rect.x >= self.max_x:
                self.side = "izquierda"
            else:
                self.side = "izquierda"

    def update(self):
        if self.rect.x <= self.min_x:
            self.side = "derecha"
        if self.rect.x >= self.max_x:
            self.side = "izquierda"
        if self.side == "izquierda":
            self.rect.x -= self.speed
        else:
            self.rect.x += self.speed


class Wall(sprite.Sprite):
    def __init__(self, color_1, color_2, color_3, wall_x, wall_y, wall_width, wall_height):
        super().__init__()
        self.image = Surface((wall_width, wall_height))
        self.image.fill((color_1, color_2, color_3))
        self.rect = self.image.get_rect()
        self.rect.x = wall_x
        self.rect.y = wall_y

    def draw_wall(self):
        window.blit(self.image, (self.rect.x, self.rect.y))


# ====== FUNCION PARA CREAR LABERINTOS POR NIVEL ======
def crear_laberinto(nivel):
    walls = []
    enemies = []

    if nivel == 1:
        # laberinto nivel 1 (tu diseño original)
        '''walls.append(Wall(200, 205, 50, 100, 20, 450, 10))
        walls.append(Wall(100, 205, 50, 100, 480, 350, 10))
        walls.append(Wall(120, 244, 60, 100, 20, 10, 380))
        walls.append(Wall(255, 255, 255, 180, 100, 10, 380))
        walls.append(Wall(154, 0, 0, 325, 410, 250, 10))
        walls.append(Wall(0, 45, 50, 325, 100, 10, 300))
        walls.append(Wall(154, 0, 50, 180, 100, 150, 10))
        walls.append(Wall(0, 0, 50, 400, 20, 10, 315))
        walls.append(Wall(5, 0, 50, 470, 95, 10, 315))
        walls.append(Wall(198, 0, 50, 470, 95, 150, 10))'''

        # enemigos del nivel 1 (cada uno con límites distintos si quieres)
        enemies.append(Enemy('ch.png', win_width - 80, 280, 2, min_x=470, max_x=win_width - 85))
        enemies.append(Enemy('ch.png', win_width - 100, 50, 2, min_x=150, max_x=win_width - 100))

    elif nivel == 2:
        # laberinto nivel 2 (diferente, más abierto/complicado — ajusta como quieras)
        walls.append(Wall(189, 77, 28, 0, 400, 250, 10))
        walls.append(Wall(150, 75, 28, 350, 120, 10, 400))
        walls.append(Wall(9, 69, 215, 90, 310, 260, 10))
        walls.append(Wall(25, 255, 70, 0, 215, 270, 10))
        walls.append(Wall(100, 0, 250, 80, 120, 280, 10))
        walls.append(Wall(150, 150, 30, 0, 0, 1000, 40))
        walls.append(Wall(150, 10, 130, 440, 0, 10, 420))
        walls.append(Wall(250, 150, 25, 520, 120, 10, 500))
        walls.append(Wall(150, 15, 130, 520, 120, 100, 10))
        walls.append(Wall(120, 200, 180, 600, 200, 100, 10))
        walls.append(Wall(10, 150, 200, 520, 280, 100, 10))
        walls.append(Wall(120, 155, 138, 600, 370, 100, 10))
        # más paredes (puedes añadir)

        # enemigos del nivel 2 (más rápidos)
        enemies.append(Enemy('ch.png', 300, 150, 3, min_x=200, max_x=500))
        enemies.append(Enemy('ch.png', 500, 350, 3, min_x=250, max_x=600))

    return walls, enemies


# ====== CREACIÓN DE SPRITES INICIALES ======
player = Player('cheems-removebg-preview.png', 5, win_height - 80, 4)
final = GameSprite('diamond-removebg-preview.png', win_width - 120, win_height - 80, 0)

nivel = 1
walls, enemies = crear_laberinto(nivel)

# ====== VARIABLES DEL JUEGO ======
game = True
finish = False
clock = time.Clock()
FPS = 60

font.init()
font_big = font.Font(None, 70)
win_text = font_big.render('¡GANASTE EL JUEGO!', True, (255, 215, 0))
next_text = font_big.render('¡Nivel Completado!', True, (0, 255, 0))
lose_text = font_big.render('¡PERDISTE!', True, (180, 0, 0))

# ====== SONIDOS ======
mixer.init()
mixer.music.load('jungles.ogg')
mixer.music.play()
money = mixer.Sound('money.ogg')
kick = mixer.Sound('kick.ogg')

# ====== BUCLE PRINCIPAL ======
while game:
    for e in event.get():
        if e.type == QUIT:
            game = False

    if not finish:
        window.blit(background, (0, 0))

        # actualizar jugador y enemigos
        player.update()
        for enemy in enemies:
            enemy.update()

        # dibujar sprites
        player.reset()
        for enemy in enemies:
            enemy.reset()
        final.reset()

        # dibujar paredes
        for wall in walls:
            wall.draw_wall()

        # comprobar derrota (colisión con cualquier pared o enemigo)
        if any(sprite.collide_rect(player, wall) for wall in walls) or any(sprite.collide_rect(player, enemy) for enemy in enemies):
            finish = True
            window.blit(lose_text, (150, 200))
            kick.play()

        # comprobar victoria (llegar al tesoro)
        if sprite.collide_rect(player, final):
            money.play()
            if nivel == 1:
                # pasar a nivel 2
                nivel = 2
                walls, enemies = crear_laberinto(nivel)
                # reubicar jugador y tesoro
                player.rect.x, player.rect.y = 5, win_height - 80
                final.rect.x, final.rect.y = win_width - 120, win_height - 80
                # mostrar mensaje breve de transición
                window.blit(next_text, (150, 200))
                display.update()
                time.delay(1400)
            else:
                # si era el nivel final, terminar con victoria
                finish = True
                window.blit(win_text, (100, 200))

    display.update()
    clock.tick(FPS)