import pygame
import os
import random
import math
import yaml
from candle import Candle, CANDLE_PROBABILITY, CANDLE_MAX_PER_TILE, load_and_scale_image, generate_candles
from maze import wall_maze, door_maze, is_collision, is_door, is_wall  # , draw_maze
#from vision import apply_visibility_mask
from image import brick_img, wall1_img, wall2_img, door_img, bubble_img, open_door_img, W_images, S_images, L_images, R_images, youlika_images, bubble1_img, puzzle1_image,note_image
from npc_dialogue import load_npc_data, NPC
from dialogue import check_interaction_with_npc, handle_dialogue_input

npcs = load_npc_data()

# 初始化Pygame
pygame.init()
# 设置窗口尺寸
info = pygame.display.Info()
SCREEN_WIDTH = info.current_w
SCREEN_HEIGHT = info.current_h
# 设置窗口为全屏模式
screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN | pygame.DOUBLEBUF)

npcs = load_npc_data()
pygame.display.set_caption('二基楼奇妙夜')
#font = pygame.font.Font(None, 36)

# 加载音效
click_sound = pygame.mixer.Sound("click.wav")
door_sound = pygame.mixer.Sound("door.wav")
step_sound = pygame.mixer.Sound('step.wav')
cheer_sound=pygame.mixer.Sound("cheer.wav")
# 初始化Pygame音频混音器
pygame.mixer.init()
pygame.mixer.music.load("background.mp3")
player_width = 60
player_height = 100
TILE_SIZE = 256
INTERACTION_DISTANCE = 400

player_x = TILE_SIZE * 0.5
player_y = TILE_SIZE * 16.5
player_speed = 7  # 人物移动速度
camera_x = 0  # 摄像机初始偏移
camera_y = 0
candles = generate_candles(wall_maze, TILE_SIZE)
doors = []
walls = []
clock = pygame.time.Clock()


def load_door_data():
    with open("doors.yaml", "r", encoding="utf-8") as file:
        door_data = yaml.safe_load(file)
    return door_data.get("doors", [])


door_data = load_door_data()


def draw_maze():
    global walls, doors
    walls = []  # 存储所有墙的碰撞框
    screen.fill((0, 0, 0))  # 填充背景为黑色


    start_col = max(0, int(camera_x // TILE_SIZE) - 1)
    end_col = min(len(wall_maze[0]), int(
        (camera_x + SCREEN_WIDTH) // TILE_SIZE) + 2)
    start_row = max(0, int(camera_y // TILE_SIZE) - 1)
    end_row = min(len(wall_maze), int(
        (camera_y + SCREEN_HEIGHT) // TILE_SIZE) + 2)

    for row in range(start_row, end_row):
        for col in range(start_col, end_col):
            global_x = col * TILE_SIZE
            global_y = row * TILE_SIZE
            screen_x, screen_y = global_x - camera_x, global_y - camera_y

            wall_tile = wall_maze[row][col]
            door_tile = door_maze[row][col]

            # 在最后一行和最后一列不显示砖块图片
            if row != len(wall_maze) - 1 and col != len(wall_maze[0]) - 1:
                screen.blit(brick_img, (screen_x, screen_y))

            if wall_tile == 1 or wall_tile == 2 or wall_tile == 3:
                draw_wall(wall_tile, global_x, global_y, screen_x, screen_y)

            if door_tile == 1:
                door_rect = pygame.Rect(global_x, global_y, 49, 300)
                door_info = {"rect": door_rect, "opened": False}

                for data in door_data:
                    if data["position"] == [col, row]:
                        door_info.update(
                            {"puzzle": data["puzzle"], "answer": data["answer"]})
                        break

                doors.append(door_info)
                walls.append(door_rect)
                screen.blit(door_img, (screen_x, screen_y))

                # 绘制气泡提示
                bubble_x = screen_x + \
                    (door_img.get_width() - bubble_img.get_width()) // 2
                bubble_y = screen_y - bubble_img.get_height() - 10
                screen.blit(bubble_img, (bubble_x, bubble_y))

    for candle in candles:
        candle.update()
        candle.draw(screen, camera_x, camera_y)


def draw_wall(tile, global_x, global_y, screen_x, screen_y):
    int_part = int(tile)
    if int_part == 2:
        wall_rect = pygame.Rect(global_x + (TILE_SIZE - wall1_img.get_width()) // 2,
                                global_y, wall1_img.get_width(), wall1_img.get_height())
        screen.blit(wall1_img, (screen_x + (TILE_SIZE -
                    wall1_img.get_width()) // 2, screen_y))
        walls.append(wall_rect)

    elif int_part == 1:
        wall_rect = pygame.Rect(global_x, global_y + (TILE_SIZE - wall2_img.get_height()) // 2,
                                wall2_img.get_width(), wall2_img.get_height())
        screen.blit(wall2_img, (screen_x, screen_y +
                    (TILE_SIZE - wall2_img.get_height()) // 2))
        walls.append(wall_rect)

    elif int_part == 3:
        wall1_rect = pygame.Rect(global_x + (TILE_SIZE - wall1_img.get_width()) // 2,
                                 global_y, wall1_img.get_width(), wall1_img.get_height())
        screen.blit(wall1_img, (screen_x + (TILE_SIZE -
                    wall1_img.get_width()) // 2, screen_y))
        walls.append(wall1_rect)

        wall2_rect = pygame.Rect(global_x, global_y + (TILE_SIZE - wall2_img.get_height()) // 2,
                                 wall2_img.get_width(), wall2_img.get_height())
        screen.blit(wall2_img, (screen_x, screen_y +
                    (TILE_SIZE - wall2_img.get_height()) // 2))
        walls.append(wall2_rect)


frame = 0
frame_rate = 10
last_move_time = pygame.time.get_ticks()
frame_interval = 200
frame_index = 0
last_frame_time = pygame.time.get_ticks()


def draw_youlika_animation():
    global frame_index, last_frame_time
    current_time = pygame.time.get_ticks()

    if current_time - last_frame_time > frame_interval:
        frame_index = (frame_index + 1) % len(youlika_images)
        last_frame_time = current_time

    pixel_x = 3 * TILE_SIZE + 50
    pixel_y = 7 * TILE_SIZE + 50

    screen.blit(youlika_images[frame_index],
                (pixel_x - camera_x, pixel_y - camera_y))


def draw_note_animation():
    pixel1_x = 1 * TILE_SIZE + 50
    pixel1_y = 8 * TILE_SIZE + 50

    screen.blit(note_image,(pixel1_x - camera_x, pixel1_y - camera_y))


puzzle_open = False
is_interacting = False

def main():
    global camera_x, camera_y, player_x, player_y, frame, walls, doors, screen, puzzle_open
    clock = pygame.time.Clock()
    running = True
    last_move_time = pygame.time.get_ticks()
    running_time=0
    running_duration=5000
    running_message=""
    solving_puzzle = False
    current_door = None
    player_answer = ""
    message_display_time = 0  # 存储显示文本的时间
    message_duration = 2000
    pygame.mixer.music.play(-1)
    message_text = ""
    font = pygame.font.Font("SimSun.ttf", 22)
    font.set_bold(True)
    score=0
    for npc_key in npcs:
        npcs[npc_key]["state"] = "start"

    while running:
        current_time = pygame.time.get_ticks()
        keys = pygame.key.get_pressed()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.DOUBLEBUF)
                if event.key == pygame.K_o and not puzzle_open and closest_door:
                    # 玩家靠近门并按下O时开启谜题
                    solving_puzzle = True
                    puzzle_open = True
                    current_door = closest_door
                    player_answer = ""

        old_x, old_y = player_x, player_y
        keys = pygame.key.get_pressed()
        player_rect = pygame.Rect(
            player_x, player_y, player_width, player_height)

        if keys[pygame.K_w]:
            player_y -= player_speed
            direction = 'W'
            step_sound.play(loops=-1, maxtime=0)
        elif keys[pygame.K_s]:
            player_y += player_speed
            direction = 'S'
            step_sound.play(loops=-1, maxtime=0)
        elif keys[pygame.K_a]:
            player_x -= player_speed
            direction = 'L'
            step_sound.play(loops=-1, maxtime=0)
        elif keys[pygame.K_d]:
            player_x += player_speed
            direction = 'R'
            step_sound.play(loops=-1, maxtime=0)
        else:
            direction = None
            step_sound.stop()

        current_time = pygame.time.get_ticks()
        if current_time - last_move_time > frame_rate * 1000 // 60:
            frame = (frame + 1) % 4
            last_move_time = current_time

        if is_collision(player_x, player_y, walls, camera_x, camera_y, SCREEN_WIDTH, SCREEN_HEIGHT, TILE_SIZE):
            player_x, player_y = old_x, old_y

        player_x = max(0, min(player_x, len(
            wall_maze[0]) * TILE_SIZE - TILE_SIZE // 2))
        player_y = max(0, min(player_y, len(wall_maze) *
                       TILE_SIZE - TILE_SIZE // 2))

        camera_x = player_x - SCREEN_WIDTH // 2
        camera_y = player_y - SCREEN_HEIGHT // 2

        if player_x < SCREEN_WIDTH // 2:
            camera_x = 0
        elif player_x > len(wall_maze[0]) * TILE_SIZE - SCREEN_WIDTH // 2:
            camera_x = len(wall_maze[0]) * TILE_SIZE - SCREEN_WIDTH

        if player_y < SCREEN_HEIGHT // 2:
            camera_y = 0
        elif player_y > len(wall_maze) * TILE_SIZE - SCREEN_HEIGHT // 2:
            camera_y = len(wall_maze) * TILE_SIZE - SCREEN_HEIGHT

        screen.fill((255, 255, 255))
        draw_maze()
        draw_youlika_animation()
        draw_note_animation()
        closest_door = None
        closest_dist = float('inf')
        
        for door in doors:
            door_rect = door["rect"]
            dist = ((player_x - door_rect.centerx) ** 2 +
                    (player_y - door_rect.centery) ** 2)

            if door["opened"]:
                screen.blit(open_door_img, (door_rect.x -
                            camera_x, door_rect.y - camera_y))
                if door_rect in walls:
                    walls.remove(door_rect)

            if dist < (INTERACTION_DISTANCE**2):
                if dist < closest_dist:
                    closest_dist = dist
                    closest_door = door
                    
        ball_screen_x = player_x - camera_x
        ball_screen_y = player_y - camera_y

        if direction == 'W':
            image = W_images[frame]
        elif direction == 'S':
            image = S_images[frame]
        elif direction == 'L':
            image = L_images[frame]
        elif direction == 'R':
            image = R_images[frame]
        else:
            image = W_images[0]

        screen.blit(image, (ball_screen_x - image.get_width() //
                    2, ball_screen_y - image.get_height() // 2))

        if closest_door and not solving_puzzle and keys[pygame.K_o]:
            if "puzzle" in closest_door:
                solving_puzzle = True
                current_door = closest_door
                player_answer = ""

        if solving_puzzle and current_door and puzzle_open:
            puzzle_image = pygame.image.load(current_door["puzzle"])
            puzzle_image = pygame.transform.scale(puzzle_image, (450, 300))
            screen.blit(puzzle_image, (200, 150))

            #font = pygame.font.Font(None, 36)
            answer_text = font.render(
                f"Answer: {player_answer}", True, (39, 197, 187))
            screen.blit(answer_text, (200, 460))

            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RETURN:
                        if player_answer == current_door["answer"]:
                            message_text = "谜题正确，门已开启！"
                            score+=1
                            print(message_text)
                            current_door["opened"] = True
                            solving_puzzle = False
                            door_sound.play()
                            message_display_time = current_time
                            '''if current_time - message_display_time < message_duration:
                                rendered_text = font.render(message_text, True, (0, 0, 0))
                                screen.blit(rendered_text, (200, 460))'''
                        else:
                            message_text = "答案错误，请重试！"
                            print(message_text)
                            message_display_time = current_time
                            '''if current_time - message_display_time < message_duration:
                                rendered_text = font.render(message_text, True, (0, 0, 0))
                                screen.blit(rendered_text, (200, 100))'''

                    elif event.key == pygame.K_BACKSPACE:
                        player_answer = player_answer[:-1]
                    elif event.key == pygame.K_ESCAPE:
                        pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.DOUBLEBUF)
                    elif event.key == pygame.K_LSHIFT or event.key == pygame.K_RSHIFT:  # 检测 Shift 键
                        puzzle_open = False  # 按下 Shift 键时关闭谜题显示
                    else:
                        player_answer += event.unicode
                        click_sound.play()  # 播放点击音效
        '''ball_screen_x = player_x - camera_x
        ball_screen_y = player_y - camera_y

        if direction == 'W':
            image = W_images[frame]
        elif direction == 'S':
            image = S_images[frame]
        elif direction == 'L':
            image = L_images[frame]
        elif direction == 'R':
            image = R_images[frame]
        else:
            image = W_images[0]

        screen.blit(image, (ball_screen_x - image.get_width() //
                    2, ball_screen_y - image.get_height() // 2))'''

        if current_time - message_display_time < message_duration:
            rendered_text = font.render(
                message_text, True, (39, 197, 187))
            screen.blit(rendered_text, (200, 300))  # 在指定位置绘制文本
        if player_x >= (len(wall_maze[0]) - 1) * TILE_SIZE and player_y <= TILE_SIZE:
            if running_time == 0:
                running_time=current_time
                cheer_sound.play()
            running_message="恭喜你完成迷宫！"
            rendered_text = font.render(running_message, True, (39, 197, 187))
            screen.blit(rendered_text, (200, 0))
            score_text=font.render(f"score:{score}",True,(39,197,187))
            screen.blit(score_text,(200,50))
            if current_time - running_time>running_duration:
                running = False
        if player_x <= 10 and player_y >= 4096:
            if running_time == 0:
                running_time = current_time
                cheer_sound.play()
            running_message = "你真暴力破解啊？"
            score_text = font.render(f"score:{score}", True, (39, 197, 187))
            screen.blit(score_text, (200, 50))
            rendered_text = font.render(running_message, True, (39, 197, 187))
            screen.blit(rendered_text, (200, 0))
            if current_time - running_time > running_duration:
                running = False
            
        events = pygame.event.get()
        check_interaction_with_npc(
            player_x, player_y, screen, camera_x, camera_y)
        npc_key = check_interaction_with_npc(
            player_x, player_y, screen, camera_x, camera_y)
        if npc_key:
            handle_dialogue_input(events, screen, npc_key)
        pygame.display.flip()
        clock.tick(90)
    pygame.quit()


main()

