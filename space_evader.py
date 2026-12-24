import pgzrun
import random

WIDTH = 800
HEIGHT = 600
TITLE = "Space Evader"

player = Actor("player", (400, 540))
star = Actor("star", (random.randint(20, 760), 0))
meteor = Actor("meteor", (random.randint(20, 750), -150))

score = 0
lives = 3
speed = 4
game_over = False

def draw():
    screen.fill((10, 15, 35))
    if not game_over:
        player.draw()
        star.draw()
        meteor.draw()
        screen.draw.text(f"Score: {score}", (15, 15), fontsize=32, color="white")
        screen.draw.text(f"Lives: {lives}", (670, 15), fontsize=32, color="orange")
    else:
        screen.draw.text("GAME OVER", center=(400, 250), fontsize=64, color="red")
        screen.draw.text(f"Final Score: {score}", center=(400,315), fontsize=38, color="white")
        screen.draw.text("Press R To Play Again", center=(400, 370), fontsize=28, color="cyan")

def update():
    global score, lives, speed, game_over
    if game_over:
        if keyboard.r:
            score, lives, speed, game_over = 0, 3, 4, False
            player.x, star.y, meteor.y = 375, 0, -150
        return    

    if keyboard.left:
        player.x -= 6
    if keyboard.right:
        player.x += 6

    if player.left < 0:
        player.left = 0
    if player.right > WIDTH:
        player.right = WIDTH

    star.y += speed
    meteor.y += speed + 1

    if star.y > HEIGHT:
        star.y, star.x = 0, random.randint(20, 760)
    if meteor.y > HEIGHT:
        meteor.y, meteor.x = 0, random.randint(20, 750)

    if player.colliderect(star):
        score += 10
        star.y, star.x = 0,random.randint(20, 760)
        if score % 50 == 0:
            speed += 1

    if player.colliderect(meteor):
        lives -= 1
        meteor.y, meteor.x = 0, random.randint(20, 750)
        if lives <= 0:
            game_over = True

pgzrun.go()
