from classes import *

class Game:
    def __init__(self):
        self.screen = pygame.display.set_mode(RES, pygame.SRCALPHA)
        self.clock = pygame.time.Clock()
        
        self.setup()
        self.run()
        
    def run(self):
        self.running = True
        while self.running:
            dt = SPEED_FACTOR * self.clock.tick()/1000
            for event in pygame.event.get():
                if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
                    self.running = False
            self.screen.fill(COLOR.bg)
            self.update(dt)
            pygame.display.flip()
        
    def setup(self):
        self.group = Group()
        Box((HW-100,HH), (100,100), self.group)
        Box((HW+100,HH), (100,100), self.group)
    
    def update(self, dt):
        self.group.update(dt)
        self.group.draw(self.screen)



if __name__ == '__main__':
    Game()