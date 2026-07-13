import pygame
import sys

class GameScreen:
    def __init__(self, width=600, height=400):
        pygame.init()
        self.screen = pygame.display.set_mode((width, height))
        pygame.display.set_caption("Basic Game Screen")

        # Colors
        self.WHITE = (255, 255, 255)
        self.BLUE = (0, 120, 255)
        self.BLACK = (0, 0, 0)

        # Font
        self.font = pygame.font.SysFont("Arial", 32)

    def draw_elements(self):
        self.screen.fill(self.WHITE)

        # Rectangle
        pygame.draw.rect(self.screen, self.BLUE, (200, 150, 200, 100))

        # Text
        text_surface = self.font.render("Hello, Pygame!", True, self.BLACK)
        self.screen.blit(text_surface, (210, 160))

    def run(self):
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

            self.draw_elements()
            pygame.display.update()

game = GameScreen()
game.run()
