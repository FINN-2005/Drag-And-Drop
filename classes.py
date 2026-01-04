from settings import *

class Box(pygame.sprite.Sprite):
    Active_Box = None
    def __init__(self, pos=(HW,HH), size=(100,100), *groups):
        super().__init__(*groups)
        self.image = pygame.Surface(size, pygame.SRCALPHA)
        self.rect = self.image.get_frect(center=pos)
        
        pygame.draw.rect(self.image, COLOR.random_obj_col(), self.image.get_frect(), 0, 15)
        pygame.draw.rect(self.image, COLOR.obj_outline, self.image.get_frect(), 2, 15)

        # for drag and drop
        self.pos = V2(pos)
        self.offset_set = True
        
    def _move_if_code(self):
        m_pos = V2(pygame.mouse.get_pos())
        if Box.Active_Box is self:
            # the or condition is just in case if the mouse is moving too fast and the box is not able to catch up
            if self.rect.collidepoint(m_pos) or not self.offset_set:
                # check first update after mouse down
                if self.offset_set:
                    self.offset = self.pos - m_pos
                    self.offset_set = False
                # rest of the updates
                else:
                    # only apply offset if it's not zero otherwise the box center will jump to the mouse position
                    if self.offset.magnitude_squared(): self.pos = m_pos + self.offset
        elif Box.Active_Box is None:
            if self.rect.collidepoint(m_pos):
                Box.Active_Box = self
    
    def _move_else_code(self):
        # reset the thingys after the condition is false
        self.offset = V2()             
        self.offset_set = True
        Box.Active_Box = None

            
    def drag_n_drop(self):
        # can set any condition here: like mouse button, key press, etc.
        condition = pygame.mouse.get_pressed()[0]
        
        if condition: self._move_if_code()
        else: self._move_else_code()

    def update(self, dt):
        self.drag_n_drop()
        self.rect.center = self.pos
    


class Group(pygame.sprite.Group):
    def __init__(self, *sprites):
        super().__init__(*sprites)
    
    def update(self, *args):
        sprs = self.sprites()
        sprs.reverse()
        for sprite in sprs:
            sprite.update(*args)

    def draw(self, surface):
        for sprite in self.sprites():
            if Box.Active_Box is sprite:
                self.remove(sprite)
                self.add(sprite)
                break

        for sprite in self.sprites():
            surface.blit(sprite.image, sprite.rect.topleft)