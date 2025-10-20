import pygame
import os
import random
import math
from candle import Candle, CANDLE_PROBABILITY, CANDLE_MAX_PER_TILE, load_and_scale_image,generate_candles
pygame.init()
camera_x = 0 # 摄像机初始偏移
camera_y = 0
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
TILE_SIZE = 256
# 主文件或 maze 模块

wall_maze = [
    [3, 3, 2, 3, 3, 2, 2, 3, 3,2, 3, 2, 2, 2, 2, 3, 2, 0],
    [1, 1, 3, 0, 2, 3, 1, 1, 0,3, 1, 3, 0, 2, 1, 3, 0, 1],
    [1, 0, 0, 1, 2, 1, 1, 1, 2,1, 2, 3, 3, 0, 1, 0, 1, 1],
    [1, 2, 1, 2, 2, 0, 0, 2, 1,0, 1, 0, 3, 0, 3, 1, 2, 1],
    [3, 3, 0, 3, 3, 2, 1, 2, 1,3, 0, 1, 1, 1, 0, 2, 1, 1],
    [1, 1, 3, 0, 3, 0, 1, 3, 2,0, 2, 3, 1, 1, 3, 2, 3, 1],
    [1, 0, 1, 3, 3, 0, 1, 2, 0,2, 2, 0, 0, 3, 0, 1, 0, 1],
    [3, 3, 1, 0, 2, 1, 2, 3, 0,1, 1, 1, 2, 3, 0, 3, 1, 1],
    [1, 0, 0, 1, 1, 1, 2, 3, 1,1, 2, 3, 3, 0, 2, 0, 1, 1],
    [1, 1, 3, 1, 3, 2, 3, 0, 0,3, 1, 0, 2, 2, 3, 1, 2, 1],
    [1, 1, 1, 0, 0, 2, 0, 3, 0,0, 1, 1, 2, 1, 0, 0, 2, 1],
    [3, 2, 2, 1, 1, 3, 1, 1, 1,2, 2, 3, 2, 2, 3, 0, 1, 1],
    [1, 2, 1, 3, 1, 1, 2, 0, 2,1, 2, 2, 0, 1, 1, 3, 1, 1],
    [3, 2, 1, 1, 0, 1, 2, 2, 0,1, 2, 0, 2, 1, 1, 0, 3, 1],
    [1, 2, 1, 0, 3, 2, 1, 1, 3,1, 2, 2, 1, 2, 2, 1, 1, 1],
    [3, 0, 0, 2, 2, 0, 1, 3, 0,0, 2, 1, 2, 1, 1, 2, 0, 1],
    [2, 2, 0, 1, 1, 1, 3, 0, 1,3, 2, 0, 2, 1, 3, 2, 0, 1],
    [2, 2, 2, 2, 2, 2, 2, 2, 2,2, 2, 2, 2, 2, 2, 2, 2, 2]
]
door_maze = [[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
             [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
             [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0],
             [0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0],
             [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
             [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
             [0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 0, 0, 0, 0],
             [0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
             [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0],
             [0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0],
             [0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
             [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0],
             [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
             [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0],
             [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
             [0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
             [1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
             [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]

]


def is_collision(player_x, player_y, walls, camera_x, camera_y, screen_width, screen_height, tile_size):
    player_rect = pygame.Rect(player_x-15, player_y-15, 30, 60)

    # 定义当前可见区域的矩形
    screen_rect = pygame.Rect(camera_x, camera_y, screen_width, screen_height)

    # 遍历所有墙体
    for wall in walls:
        # 如果wall是pygame.Rect对象，直接使用
        wall_rect = wall  # 直接使用wall本身作为Rect对象

        # 只检测屏幕内的墙体
        if screen_rect.colliderect(wall_rect):
            if player_rect.colliderect(wall_rect):
                return True  # 有碰撞发生

    return False  # 没有碰撞



'''def is_collision(x, y, walls):
    
    ball_rect = pygame.Rect(x - 15, y - 15, 30, 60)  # 小球的全局坐标
    for wall in walls:
        if ball_rect.colliderect(wall):  # 全局坐标对比
            return True
    return False'''
def is_door(cell_value):
    """ 判断小数部分是否表示门 """
    frac, _ = math.modf(cell_value)
    return frac != 0  # 如果小数部分不为0，则表示门

def is_wall(cell_value):
    """ 判断整数部分是否表示墙 """
    _, int_part = math.modf(cell_value)  # 第一个值是小数部分，第二个值是整数部分
    return int_part != 0  # 如果整数部分不为0，则表示墙
