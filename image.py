import pygame
import os
import random
import math
from candle import Candle, CANDLE_PROBABILITY, CANDLE_MAX_PER_TILE,load_and_scale_image,generate_candles
from maze import wall_maze,door_maze,is_collision,is_door,is_wall#, draw_maze
#from vision import apply_visibility_mask
player_width = 60
player_height = 100
brick_img = load_and_scale_image("brick1.png", 256, 256)
wall1_img = load_and_scale_image("wall1.png", 256, 49)
wall2_img = load_and_scale_image("wall2.png", 49, 256)
door_img=load_and_scale_image("door.png",49,300)
bubble_img=load_and_scale_image("bubble.png",100,50)
open_door_img=load_and_scale_image("door2.png",49,300)
W_images = [load_and_scale_image(f'W{i}.png', player_width, player_height) for i in range(1, 5)]
S_images = [load_and_scale_image(f'S{i}.png', player_width, player_height) for i in range(1, 5)]
L_images = [load_and_scale_image(f'L{i}.png', player_width, player_height) for i in range(1, 5)]
R_images = [load_and_scale_image(f'R{i}.png', player_width, player_height) for i in range(1, 5)]
youlika_images=[load_and_scale_image(f'youlika{i}.png', player_width, player_height) for i in range(1, 5)]
bubble1_img=load_and_scale_image("bubble1.png",200,100)
puzzle1_image=load_and_scale_image("puzzle1_image.png",200,100)
note_image=load_and_scale_image("death note.png",60,100)
# 每个块的大小