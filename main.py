import pygame
from constants import *
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot


def main():
    print("Starting Asteroids!")
    print("Screen width:", SCREEN_WIDTH)
    print("Screen height:", SCREEN_HEIGHT)

    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    Shot.containers = (shots, updatable, drawable)

    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    asteroid_field = AsteroidField()

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        screen.fill("black")

        updatable.update(dt)

        # check for game-ending collisions
        for asteroid in asteroids:
            if player.has_collision(asteroid):
                print("Game over!")
                exit(0)

        # check for asteroid-killing collisions
        for asteroid in asteroids:
            for bullet in shots:
                if bullet.has_collision(asteroid):
                    asteroid.split()
                    bullet.kill()


        for d in drawable:
            d.draw(screen)

        pygame.display.flip()

        passed_time = clock.tick(60)
        dt = passed_time / 1000



if __name__ == "__main__":
    main()
