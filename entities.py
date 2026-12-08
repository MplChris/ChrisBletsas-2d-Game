import random
import pygame
from settings import WIDTH, HEIGHT, COIN_COLOR, ENEMY_COLOR, ENEMY_SPEED


class Coin:
    def __init__(self, size=20):
        self.size = size
        self.rect = pygame.Rect(0, 0, size, size)
        self.respawn()

    def respawn(self):
        self.rect.x = random.randint(0, WIDTH - self.size)
        self.rect.y = random.randint(0, HEIGHT - self.size)

    def draw(self, surface):
        pygame.draw.rect(surface, COIN_COLOR, self.rect)


class Enemy:
    def __init__(self, x, y, size=36):
        self.rect = pygame.Rect(x, y, size, size)
        self.vx = random.choice([-ENEMY_SPEED, ENEMY_SPEED])
        self.vy = random.choice([-ENEMY_SPEED, ENEMY_SPEED])

    def update(self):
        self.rect.x += self.vx
        self.rect.y += self.vy

        if self.rect.left <= 0 or self.rect.right >= WIDTH:
            self.vx *= -1
        if self.rect.top <= 0 or self.rect.bottom >= HEIGHT:
            self.vy *= -1

    def draw(self, surface):
        pygame.draw.rect(surface, ENEMY_COLOR, self.rect)