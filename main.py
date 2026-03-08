import sys
import pygame

from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot
from logger import log_state, log_event

def write_score(score, player_name):
    with open("scores.txt", "a") as f:
        f.write(player_name+ ", "+str(score)+"\n")

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    
    player_name = input("What is your name?")


    print(f"Screen width: {SCREEN_WIDTH}\nScreen height: {SCREEN_HEIGHT}")

    pygame.init()

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0
    pygame.font.init()
    font = pygame.font.Font(None, 36)

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable,)
    Shot.containers = (shots, updatable, drawable)
    player = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)
    asteroid_field = AsteroidField()

    score = 0
    lives = 3

    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        for sprite in drawable:
            sprite.draw(screen)
        updatable.update(dt)
        for asteroid in asteroids:
            if asteroid.collides_with(player):
                asteroid.kill()
                log_event(f"player_hit - lives left: {lives}")
                if lives > 0:
                    match lives:
                        case 3:
                            player.color = pygame.Color("green")
                        case 2:
                            player.color = pygame.Color("orange")
                        case 1:
                            player.color = pygame.Color("red")
                    player.draw(screen,player.color)
                    lives -= 1
                elif lives <= 0:
                    print(f"Game Over - Final Score: {score} (lives left: {lives})")
                    write_score(score, player_name)
                    sys.exit()
        for asteroid in asteroids:
            for shot in shots:
                if shot.collides_with(asteroid):
                    log_event("asteroid_shot")
                    points = asteroid.split()
                    score += points
                    print(score)
                    shot.kill()
        score_text = font.render(f"Score: {score}", True, (255, 255, 255))
        screen.blit(score_text, (10, 10))
        pygame.display.flip()
        dt = clock.tick(60)/1000


if __name__ == "__main__":
    main()




"""
Add a scoring system
Implement multiple lives and respawning
Add an explosion effect for the asteroids
Add acceleration to the player movement
Make the objects wrap around the screen instead of disappearing
Add a background image
Create different weapon types
Make the asteroids lumpy instead of perfectly round
Make the ship have a triangular hit box instead of a circular one
Add a shield power-up
Add a speed power-up
Add bombs that can be dropped
"""
