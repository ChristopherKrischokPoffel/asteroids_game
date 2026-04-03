import pygame
import sys

from asteroidfield import AsteroidField
from asteroid import Asteroid
from player import Player
from shot import Shot
from logger import log_state
from logger import log_event
from constants import SCREEN_WIDTH,SCREEN_HEIGHT

def main():
    pygame.init()
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    Asteroid.containers = (asteroids,updatable,drawable)
    AsteroidField.containers = (updatable)
    Player.containers = (updatable,drawable)
    Shot.containers = (shots,drawable,updatable)

    asteroid_field = AsteroidField()

    player = Player(SCREEN_WIDTH/2,SCREEN_HEIGHT/2)
    clock = pygame.time.Clock()
    screen = pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGHT))
    dt = 0

    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        updatable.update(dt)
        
        for sprite_ast in asteroids:
            for sprite_shot in shots:
                if sprite_shot.collides_with(sprite_ast):
                    log_event("asteroid_shot")
                    sprite_shot.kill()
                    sprite_ast.split()

        for sprite_ast in asteroids:
             if sprite_ast.collides_with(player):
                 log_event("player_hit")
                 print("Game over!")
                 sys.exit()

        for sprite in drawable:
            sprite.draw(screen)

        pygame.display.flip()
        dt = clock.tick(60) /1000

if __name__ == "__main__":
    main()
