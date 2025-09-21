import pygame
import sys
import random

pygame.init()

window = pygame.display.set_mode((1920, 1080))
pygame.display.set_caption("Plane wars")
icon = pygame.image.load("images/gameicon.png")
pygame.display.set_icon(icon)

bg = pygame.image.load("images/bestbg.png")
lose_bg = pygame.image.load("images/bgggg.png ")

fly_down = [
    pygame.image.load("images/plane_def.png"),
    pygame.image.load("images/plane_down.png"),
]
fly_up = [pygame.image.load("images/plane_def.png")]

enemy_exp = pygame.mixer.Sound("images/boom.mp3")
enemy = pygame.image.load("images/enemy.png")
enemy_destroyed_count = 0

lose_sound = pygame.mixer.Sound("images/lose_sound.mp3")

background_music = pygame.mixer.Sound("images/main_sound.mp3")
background_music.play(-1)
background_music.set_volume(0.1)

bullet = pygame.image.load("images/bullet.png")
bullet_fire = pygame.mixer.Sound("images/bullet_fire.mp3")
bullets = []

enemy_list_in_game = []

player_speed4 = 6
player_speed3 = 5
player_speed2 = 7
player_speed = 7
player_x = 150
player_y = 650

bg_x = 0
player_anim_count = 0

enemy_time = 4000

enemy_timer = pygame.USEREVENT + 1
pygame.time.set_timer(enemy_timer, enemy_time)
font1 = pygame.font.Font("images/font2.ttf", 30)
font = pygame.font.Font("images/font2.ttf", 100)
lose_font = font.render("       ", True, (0, 0, 0))
restart_game = font.render("       ", True, (0, 0, 0))
restart_game_rect = restart_game.get_rect(topleft=(600, 600))
enemy_destroyed_text = font1.render("Your score:", True, (38, 30, 112))

gameplay = True
paused = False
pause_bg = pygame.image.load("images/pause_bg.png")
running = True

try:
    while running:

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == enemy_timer and not paused and gameplay:
                enemy_x = 2000
                enemy_y = random.randint(0, 1000)
                enemy_list_in_game.append(enemy.get_rect(topleft=(enemy_x, enemy_y)))
            if gameplay and event.type == pygame.KEYUP and event.key == pygame.K_q and not paused:
                bullets.append(bullet.get_rect(topleft=(player_x + 70, player_y + 5)))
                bullet_fire.play()
                bullet_fire.set_volume(0.1)

            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                paused = not paused

        if not paused:
            window.blit(bg, (bg_x, 0))
            window.blit(bg, (bg_x + 1920, 0))

            if gameplay:
                player_rect = fly_down[0].get_rect(topleft=(player_x, player_y))

                if enemy_list_in_game:
                    for el in enemy_list_in_game:
                        window.blit(enemy, el)
                        el.x -= 7
                        if player_rect.colliderect(el):
                            gameplay = False

                bg_x -= 3
                if bg_x == -1920:
                    bg_x = 0

                keys = pygame.key.get_pressed()

                if keys[pygame.K_w]:
                    if player_anim_count >= len(fly_up):
                        player_anim_count = 0
                    window.blit(fly_up[player_anim_count], (player_x, player_y))
                    player_anim_count += 1
                else:
                    window.blit(fly_down[player_anim_count], (player_x, player_y))

                if keys[pygame.K_w] and player_y > 0:
                    player_y -= player_speed3
                elif keys[pygame.K_s] and player_y < 1060:
                    player_y += player_speed4
                if keys[pygame.K_a] and player_x > 40:
                    player_x -= player_speed2
                elif keys[pygame.K_d] and player_x < 1800:
                    player_x += player_speed

                if bullets:
                    for (i, el) in enumerate(bullets):
                        window.blit(bullet, (el.x, el.y))
                        el.x += 60

                        if el.x > 1920:
                            bullets.pop(i)

                        if enemy_list_in_game:
                            for (index, enemy_el) in enumerate(enemy_list_in_game):
                                if el.colliderect(enemy_el):
                                    enemy_list_in_game.pop(index)
                                    bullets.pop(i)
                                    enemy_exp.play()
                                    enemy_exp.set_volume(0.2)
                                    enemy_destroyed_count += 1

            else:
                window.blit(lose_bg, (0, 0))
                window.blit(lose_font, (600, 350))
                window.blit(restart_game, restart_game_rect)
                background_music.stop()
                lose_sound.play()
                lose_sound.set_volume(0.025)

                mouse = pygame.mouse.get_pos()
                if restart_game_rect.collidepoint(mouse) and pygame.mouse.get_pressed()[0]:
                    gameplay = True
                    player_x = 500
                    lose_sound.stop()
                    enemy_list_in_game.clear()
                    background_music.play(-1)
                    background_music.set_volume(0.1)
                    bullets.clear()
                    enemy_destroyed_count = 0

            enemy_count_text = font1.render(str(enemy_destroyed_count), True, (140, 3, 7))
            window.blit(enemy_destroyed_text, (20, 20))
            window.blit(enemy_count_text, (340, 20))

        else:
            window.blit(pause_bg, (0, 0))

        pygame.display.update()

except KeyboardInterrupt:
    pygame.quit()
    sys.exit()