import math
import pygame
import time
from rules import Rules

CELL_SIZE = 40
MIN_ZOOM, MAX_ZOOM = 0.2, 20.0
SPEED=50


class Camera:
    def __init__(self):
        self.x, self.y = 0.0, 0.0
        self.zoom = 1.0

    def screen_to_world(self, sx, sy):
        return sx / self.zoom + self.x, sy / self.zoom + self.y

    def world_to_screen(self, wx, wy):
        return (wx - self.x) * self.zoom, (wy - self.y) * self.zoom

    def move(self, dx, dy):
        self.x -= dx / self.zoom
        self.y -= dy / self.zoom

    def zoom_at(self, pos, steps):
        before_x, before_y = self.screen_to_world(*pos)
        self.zoom = max(MIN_ZOOM, min(MAX_ZOOM, self.zoom * 1.1 ** steps))
        after_x, after_y = self.screen_to_world(*pos)
        self.x += before_x - after_x
        self.y += before_y - after_y


class Game_of_Life:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((1280, 720))
        self.clock = pygame.time.Clock()
        self.camera = Camera()
        self.clicked = set()
        self.paused = True
        self.rules = Rules()

    def toggle_cell(self, pos):
        wx, wy = self.camera.screen_to_world(*pos)
        cell = (math.floor(wx / CELL_SIZE), math.floor(wy / CELL_SIZE))
        self.clicked ^= {cell}  # adds the cell if missing, removes it if present

    def draw(self):
        screen, camera = self.screen, self.camera  # short local names
        screen.fill("black")
        width, height = screen.get_size()

        left, top = camera.screen_to_world(0, 0)
        right, bottom = camera.screen_to_world(width, height)
        first_col, last_col = math.floor(left / CELL_SIZE), math.floor(right / CELL_SIZE)
        first_row, last_row = math.floor(top / CELL_SIZE), math.floor(bottom / CELL_SIZE)

        for col, row in self.clicked:
            if first_col <= col <= last_col and first_row <= row <= last_row:
                x1, y1 = camera.world_to_screen(col * CELL_SIZE, row * CELL_SIZE)
                x2, y2 = camera.world_to_screen((col + 1) * CELL_SIZE, (row + 1) * CELL_SIZE)
                pygame.draw.rect(screen, "white", (round(x1), round(y1), round(x2) - round(x1), round(y2) - round(y1)))

        for col in range(first_col, last_col + 1):
            x = round(camera.world_to_screen(col * CELL_SIZE, 0)[0])
            pygame.draw.line(screen, "gray30", (x, 0), (x, height))

        for row in range(first_row, last_row + 1):
            y = round(camera.world_to_screen(0, row * CELL_SIZE)[1])
            pygame.draw.line(screen, "gray30", (0, y), (width, y))

        pygame.display.flip()

    def game_loop(self):
        running = True
        elapsed = 0.0
        gen_time= 1 / SPEED
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    self.toggle_cell(event.pos)
                elif event.type == pygame.MOUSEMOTION and (event.buttons[1] or event.buttons[2]):
                    self.camera.move(*event.rel)
                elif event.type == pygame.MOUSEWHEEL:
                    self.camera.zoom_at(pygame.mouse.get_pos(), event.y)
                elif event.type == pygame.KEYDOWN and event.key == pygame.K_RETURN:
                    self.paused = not self.paused
                    print("paused" if self.paused else "unpaused")


            dt = self.clock.tick(60) / 1000
            if self.paused:
                elapsed = 0.0
            else:
                elapsed += dt
                if elapsed >= gen_time:
                    self.clicked = self.rules.rule_check(self.clicked)
                    elapsed = min(elapsed - gen_time, gen_time)



            self.draw()
            self.clock.tick(60)

        pygame.quit()


if __name__ == "__main__":
    Game_of_Life().game_loop()
