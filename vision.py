'''import pygame
import os
from candle import Candle, CANDLE_PROBABILITY, CANDLE_MAX_PER_TILE,load_and_scale_image,generate_candles
from maze import wall_maze
pygame.init()
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
TILE_SIZE = 256
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))


def apply_visibility_mask(player_x, player_y, camera_x, camera_y, candles):
    # 创建一个与屏幕大小相同的黑色遮罩层，使用RGBA模式来包含透明度
    mask = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)  # 透明背景
    mask.fill((0, 0, 0, 255))  # 填充为完全不透明的黑色背景

    # 允许玩家周围300像素范围内的可见区域
    player_screen_x = player_x - camera_x
    player_screen_y = player_y - camera_y
    pygame.draw.circle(mask, (0, 0, 0, 0), (int(player_screen_x), int(player_screen_y)), 300)

    # 允许蜡烛周围100像素范围内的可见区域
    for candle in candles:
        candle_screen_x = candle.x - camera_x
        candle_screen_y = candle.y - camera_y
        pygame.draw.circle(mask, (0, 0, 0, 0), (int(candle_screen_x), int(candle_screen_y)), 100)

    # 将遮罩层的透明部分应用到主屏幕
    screen.blit(mask, (0, 0))'''
