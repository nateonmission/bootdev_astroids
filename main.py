import sys
import pygame

from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot
from logger import log_state, log_event

def write_score(score, player_name):
    try:
        with open("scores.txt", "a") as f:
            f.write(player_name+ ", "+str(score)+"\n")
    except FileNotFoundError("ERROR: Cannot open score file.") as e:
        print(e)
    except PermissionError("ERROR: Cannot write to score file.") as e:
        print(e)
    except Exception as e:
        print(e)


def end_game(name, score, font, screen):
    # 1. Clear the screen (just like in-game)
    screen.fill("black")
    
    # 2. Create text surfaces
    title_surf = font.render("<--== GAME OVER ==-->", True, "cyan")
    score_text = f"{name}'s score was {score}"
    score_surf = font.render(score_text, True, "white")
    
    # 3. Calculate centered positions
    title_rect = title_surf.get_rect(center=(screen.get_width()//2, 50))
    score_rect = score_surf.get_rect(center=(screen.get_width()//2, 80))
    
    # 4. Draw to the screen
    screen.blit(title_surf, title_rect)
    screen.blit(score_surf, score_rect)

    # Render Leaderboard Header
    header_surf = font.render("<--== TOP 10 SCORES ==-->", True, "cyan")
    screen.blit(header_surf, (screen.get_width()//2 - header_surf.get_width()//2,110))
    
    # Loop and draw each score
    with open("scores.txt",'r') as f:
        score_list = []
        for line in f:
            item = line.strip().split(',')
            score_list.append((item[0], item[1]))
        score_list.sort(key=lambda x: int(x[1]), reverse=True)

        for i, (n, s) in enumerate(score_list):
            if i < 10:
                text = f"{i+1}. {n}: {s}"
                score_line = font.render(text, True, "white")
                # Stack lines vertically
                screen.blit(score_line, (screen.get_width()//2 - 70, 140 + (i * 30)))
            else:
                break

    # 5. Flip the display so it actually appears
    pygame.display.flip()

    # Optional: Wait for a key press before closing
    waiting = True
    while waiting:
        for event in pygame.event.get():
            if event.type in [pygame.QUIT, pygame.KEYDOWN]:
                waiting = False


def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    
    player_name = input("What is your name?  ")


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

    while lives:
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
                if lives >= 2:
                    match lives:
                        case 3:
                            player.color = pygame.Color("orange")
                        case 2:
                            player.color = pygame.Color("red")
                    player.draw(screen,player.color)
                    lives -= 1
                else:
                    lives -= 1
                    print(f"Game Over - Final Score: {score}")
                    write_score(score, player_name)
        for asteroid in asteroids:
            for shot in shots:
                if shot.collides_with(asteroid):
                    log_event("asteroid_shot")
                    points = asteroid.split()
                    score += points
                    print(score)
                    shot.kill()
        score_text = font.render(f"Score: {score}", True, (255, 255, 255))
        lives_text = font.render(f"Lives: {lives}", True, (255, 255, 255))
        screen.blit(score_text, (10, 10))
        screen.blit(lives_text, (1180, 10))
        pygame.display.flip()
        dt = clock.tick(60)/1000
    screen.fill("black")
    end_game(player_name, score, font, screen)
    sys.exit()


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
