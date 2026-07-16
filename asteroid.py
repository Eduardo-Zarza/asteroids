from circleshape import CircleShape
import pygame
from constants import *
from logger import log_event
import random

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.circle(screen, "white", self.position ,self.radius, LINE_WIDTH)
    
    def update(self, dt: float) -> None:
        self.position += (self.velocity * dt)
    
    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        angle = random.uniform(20,50)


        #split1 = self.velocity()
        #split2 = self.velocity()

        r_split1 = self.velocity.rotate(angle)
        r_split2 = self.velocity.rotate(-angle)

        r_s_split1 = r_split1 * 1.2
        r_s_split2 = r_split2 * 1.2

        new_radius = self.radius - ASTEROID_MIN_RADIUS

        split_A = Asteroid(self.position.x, self.position.y, new_radius)
        split_B = Asteroid(self.position.x, self.position.y, new_radius)

        split_A.velocity = r_s_split1
        split_B.velocity = r_s_split2

        