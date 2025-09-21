import pygame
import config

class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((config.WIDTH, config.HEIGHT))
        self.clock = pygame.time.Clock()
        self.running = True
        self.in_main = True
        self.floors = []
        self.y_offset = 0
        self.scroll_speed = 10
        self.textures = [pygame.image.load("assets/0.png"), pygame.image.load("assets/1.png"), pygame.image.load("assets/2.png")]
        self.total_clicks = 0
        self.clicks = 0
        self.floor_construction = None

    def run(self):
        while self.running:
            self._events()
            if self.in_main:
                self._main_menu()
            else:
                if hasattr(self, 'y_target'):
                    self.y_offset += (self.y_target - self.y_offset) * 0.07
                self._screen()
                self.clock.tick(config.FPS)
    
    def _main_menu(self):
        self.screen.fill((30, 30, 30))
        f = pygame.font.SysFont(None, 60)
        title = f.render("Start", True, (0, 255, 0))
        title_rect = title.get_rect(center=(config.WIDTH // 2, config.HEIGHT // 2))
        self.screen.blit(title, title_rect)
        self.start_button = title_rect
        pygame.display.flip()

    def _events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                self._keyboard(event)
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if self.in_main and self.start_button.collidepoint(event.pos):
                    self.in_main = False

    def _screen(self):
        self.screen.fill((0, 0, 0))
        for surf, rect in self.floors:
            r2 = rect.copy()
            r2.y += self.y_offset
            self.screen.blit(surf, r2)
        if self.floor_construction:
            r2 = self.construction_rect.copy()
            r2.y += self.y_offset
            self.screen.blit(self.floor_construction, r2)
        pygame.display.flip()

    def _keyboard(self, event):
        if event.key == pygame.K_SPACE:
            self.clicks += 1
            self._build_floor()
            self.total_clicks += 1

    def _build_floor(self):
        size = config.FLOOR_RECT_SIZE
        surf = pygame.Surface((size, size), pygame.SRCALPHA)
        texture_index = (self.clicks - 1) % len(self.textures)
        texture_scaled = pygame.transform.scale(self.textures[texture_index], (size, size))
        surf.blit(texture_scaled, (0, 0))

        if not self.floors:
            y = self.screen.get_height() // 2
        else:
            prev_floor = self.floors[-1][1]
            y = prev_floor.top - size

        x = self.screen.get_width() // 2 - config.FLOOR_RECT_SIZE // 2
        rect = surf.get_rect(topleft=(x, y))

        self.floor_construction = surf
        self.construction_rect = rect

        if self.clicks % len(self.textures) == 0:
            self.floors.append((surf, rect))
            self.y_target = config.HEIGHT // 2 - rect.top
            self.floor_construction = None
            self.construction_rect = None
            self.clicks = 0


if __name__ == "__main__":
    game = Game()
    game.run()