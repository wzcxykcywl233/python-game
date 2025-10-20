import pygame
import os
import random
pygame.init()
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
# 设置图像文件夹路径
IMAGE_FOLDER = os.path.join(os.path.dirname(__file__), "image")
CANDLE_SIZE1 = 32
CANDLE_SIZE2 = 64

# 加载图像并处理透明背景


def load_and_scale_image(filename, new_width, new_height):
    filepath = os.path.join(IMAGE_FOLDER, filename)
    img = pygame.image.load(filepath).convert_alpha()
    img_width, img_height = img.get_size()

    for x in range(img_width):
        for y in range(img_height):
            color = img.get_at((x, y))
            if color.r > 200 and color.g > 200 and color.b > 200:
                img.set_at((x, y), (0, 0, 0, 0))

    img = pygame.transform.scale(img, (new_width, new_height))
    return img


# Candle 类定义
class Candle:
    def __init__(self, x, y, candle_type):
        self.x = x
        self.y = y
        self.candle_type = candle_type
        self.images = candleA_images if candle_type == "A" else candleB_images
        self.frame = 0
        self.frame_delay = 10
        self.frame_count = 0

    def update(self):
        self.frame_count += 1
        if self.frame_count >= self.frame_delay:
            self.frame_count = 0
            self.frame = (self.frame + 1) % len(self.images)

    def draw(self, screen, camera_x, camera_y):
        screen_x = self.x - camera_x
        screen_y = self.y - camera_y
        screen.blit(self.images[self.frame], (screen_x, screen_y))


# 加载并缩放蜡烛图像
candleA_images = [load_and_scale_image(f"candleA{i}.png", CANDLE_SIZE1, CANDLE_SIZE2) for i in range(1, 5)]
candleB_images = [load_and_scale_image(f"candleB{i}.png", CANDLE_SIZE1, CANDLE_SIZE2) for i in range(1, 5)]

# 配置蜡烛生成的常量
CANDLE_MAX_PER_TILE = 3# 每个地块最多生成 3 只蜡烛
CANDLE_PROBABILITY = 0.1# 生成蜡烛的概率
def generate_candles(maze, tile_size):
    candles = []
    for row in range(len(maze)):
        for col in range(len(maze[row])):
            if row == len(maze) - 1 or col == len(maze[row]) - 1:
                continue  # 跳过最后一行和最后一列

            if random.random() < CANDLE_PROBABILITY:
                num_candles = random.randint(1, CANDLE_MAX_PER_TILE)
                for _ in range(num_candles):
                    candle_type = random.choice(["A", "B"])  # 随机选择蜡烛类型
                    offset_x = random.randint(-150, 150)  # 小偏移
                    offset_y = random.randint(-150, 150)
                    candle = Candle((col * tile_size) + offset_x,
                                    (row * tile_size) + offset_y, candle_type)
                    candles.append(candle)
    return candles

