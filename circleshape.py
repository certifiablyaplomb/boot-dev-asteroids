import pygame

# Base class for game objects
class CircleShape(pygame.sprite.Sprite):
    def __init__(self, x, y, radius):
        # we will be using this later
        if hasattr(self, "containers"):
            super().__init__(self.containers)
        else:
            super().__init__()

        self.position = pygame.Vector2(x, y)
        self.velocity = pygame.Vector2(0, 0)
        self.radius = radius

    def draw(self, screen):
        # must override
        pass
    
    def update(self, dt):
        # must override
        pass
    
    def collision_with(self, other):
        if other == self:
            return False
        ## doing this to avoid sqrt computation cost
        distanceSquared = ( ((self.position.x - other.position.x) ** 2) + 
                           ((self.position.y - other.position.y) ** 2))
        if distanceSquared <= ((self.radius + other.radius) ** 2):
            return True
        return False
