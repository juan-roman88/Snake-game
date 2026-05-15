from kivy.app import App
from kivy.uix.widget import Widget
from kivy.clock import Clock
from kivy.core.window import Window
from kivy.graphics import Rectangle, Color
import random

# ---------------- CONFIG ----------------
CELDA = 40
ANCHO = 1400
ALTO = 720

Window.size = (ANCHO, ALTO)

class SnakeGame(Widget):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        self.snake = [[200, 200]]
        self.direccion = "RIGHT"
        self.puntos = 0

        self.comida = self.crear_comida()

        Clock.schedule_interval(self.update, 1.0 / 10)
        Window.bind(on_touch_down=self.on_touch)

    # ---------------- COMIDA ----------------
    def crear_comida(self):
        x = random.randint(1, (ANCHO // CELDA) - 2) * CELDA
        y = random.randint(1, (ALTO // CELDA) - 2) * CELDA
        return [x, y]

    # ---------------- INPUT ----------------
    def on_touch(self, window, touch):
        x, y = touch.pos
        hx, hy = self.snake[0]

        dx = x - hx
        dy = y - hy

        if abs(dx) > abs(dy):
            if dx > 0 and self.direccion != "LEFT":
                self.direccion = "RIGHT"
            elif dx < 0 and self.direccion != "RIGHT":
                self.direccion = "LEFT"
        else:
            if dy > 0 and self.direccion != "DOWN":
                self.direccion = "UP"
            elif dy < 0 and self.direccion != "UP":
                self.direccion = "DOWN"

    # ---------------- UPDATE ----------------
    def update(self, dt):

        x, y = self.snake[0]

        if self.direccion == "UP":
            y += CELDA
        elif self.direccion == "DOWN":
            y -= CELDA
        elif self.direccion == "LEFT":
            x -= CELDA
        elif self.direccion == "RIGHT":
            x += CELDA

        nueva = [x, y]

        # colisión paredes
        if x < 0 or x >= ANCHO or y < 0 or y >= ALTO:
            self.reset()
            return

        # colisión cuerpo
        if nueva in self.snake:
            self.reset()
            return

        self.snake.insert(0, nueva)

        # comer
        if nueva == self.comida:
            self.puntos += 1
            self.comida = self.crear_comida()
        else:
            self.snake.pop()

        self.draw()

    # ---------------- RESET ----------------
    def reset(self):
        self.snake = [[200, 200]]
        self.direccion = "RIGHT"
        self.puntos = 0
        self.comida = self.crear_comida()

    # ---------------- DIBUJAR ----------------
    def draw(self):
        self.canvas.clear()

        with self.canvas:

            # 🟩 FONDO
            Rectangle(source="fondo.png", pos=(0, 0), size=(ANCHO, ALTO))

            # 🍎 COMIDA
            Rectangle(source="manzana.png",
                      pos=self.comida,
                      size=(CELDA, CELDA))

            # 🐍 SNAKE
            for i, s in enumerate(self.snake):
                if i == 0:
                    Rectangle(source="cabeza.png",
                              pos=s,
                              size=(CELDA, CELDA))
                else:
                    Rectangle(source="cuerpo.png",
                              pos=s,
                              size=(CELDA, CELDA))

            # 📊 SCORE
            self.draw_text(f"SCORE: {self.puntos}", 20, ALTO - 60)

            # 🎮 BOTONES
            Rectangle(source="btn_up.png", pos=(28*CELDA, 8*CELDA), size=(120,120))
            Rectangle(source="btn_down.png", pos=(28*CELDA, 14*CELDA), size=(120,120))
            Rectangle(source="btn_left.png", pos=(25*CELDA, 11*CELDA), size=(120,120))
            Rectangle(source="btn_right.png", pos=(31*CELDA, 11*CELDA), size=(120,120))

    # ---------------- TEXTO ----------------
    def draw_text(self, text, x, y):
        from kivy.core.text import Label as CoreLabel

        label = CoreLabel(text=text, font_size=40)
        label.refresh()
        texture = label.texture

        Rectangle(texture=texture,
                  pos=(x, y),
                  size=texture.size)


class SnakeApp(App):
    def build(self):
        return SnakeGame()


SnakeApp().run()
