import pygame
import math
import time
from npc_dialogue import load_npc_data, NPC
from image import bubble1_img
npcs = load_npc_data()
camera_x = 0  # 摄像机初始偏移
camera_y = 0
# 常量和设置
INTERACTION_DISTANCE = 100  # 玩家与NPC的交互距离
TILE_SIZE = 256
# 对话状态
dialogue_state = None
# 全局冷却变量
last_interaction_time = 0
interaction_cooldown = 0.1  # 冷却时间，单位秒
is_interacting = False

def show_dialogue(node_key, screen, camera_x, camera_y, npc_key="npc1"):
    #global dialogue_state
    #dialogue_state = node_key

    # 获取 NPC 数据
    if npc_key not in npcs:
        print(f"错误：{npc_key} 不存在！")
        return

    npcs[npc_key]["state"] = node_key
    current_node = npcs[npc_key]["dialogue_tree"].get(node_key)
    if current_node is None:
        print(f"错误：找不到 {npc_key} 的对话节点 {node_key}")
        return

    text = current_node.get("text", "没有对话文本")
    options = current_node.get("options", [])


# 处理玩家选择的对话选项

def handle_dialogue_input(events, screen, npc_key):
    current_state = npcs[npc_key]["state"]

    if current_state:
        current_node = npcs[npc_key]["dialogue_tree"].get(current_state)
        options = current_node.get("options", [])

        if not options:
            
            current_state = None
            return

        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_1 and len(options) > 0:
                    next_node = options[0].get("next", None)
                    if next_node:
                        show_dialogue(next_node, screen,
                                      camera_x, camera_y, npc_key)
                elif event.key == pygame.K_2 and len(options) > 1:
                    next_node = options[1].get("next", None)
                    if next_node:
                        show_dialogue(next_node, screen,
                                      camera_x, camera_y, npc_key)
                elif event.key == pygame.K_3 and len(options) > 2:
                    next_node = options[2].get("next", None)
                    if next_node:
                        show_dialogue(next_node, screen,
                                      camera_x, camera_y, npc_key)

# 检测玩家与NPC的交互距离

def check_interaction_with_npc(player_x, player_y, screen, camera_x, camera_y):
    global last_interaction_time
    npc_key = None
    # NPC1（原有的Youlika）
    pixel_x_1 = 3 * TILE_SIZE + 50
    pixel_y_1 = 7 * TILE_SIZE + 50
    distance_to_npc1 = math.sqrt(
        (player_x - pixel_x_1) ** 2 + (player_y - pixel_y_1) ** 2)

    pixel_x_2 = 1 * TILE_SIZE+50
    pixel_y_2 = 8 * TILE_SIZE+50
    distance_to_npc2 = math.sqrt(
        (player_x - pixel_x_2) ** 2 + (player_y - pixel_y_2) ** 2)

    # NPC1 交互
    if distance_to_npc1 < INTERACTION_DISTANCE:
        handle_interaction("npc1", pixel_x_1, pixel_y_1,
                           screen, camera_x, camera_y)
        npc_key="npc1"

    # NPC2 交互
    if distance_to_npc2 < INTERACTION_DISTANCE:
        handle_interaction("npc2", pixel_x_2, pixel_y_2,
                           screen, camera_x, camera_y)
        npc_key="npc2"
    return npc_key


'''def handle_interaction(npc_key, pixel_x, pixel_y, screen, camera_x, camera_y):
    global last_interaction_time
    bubble1_x = pixel_x - camera_x + 100
    bubble1_y = pixel_y - camera_y - 100
    print(f"Handling interaction with {npc_key}")
    # 绘制气泡
    screen.blit(bubble1_img, (bubble1_x, bubble1_y))

    # 获取当前对话节点
    current_state = npcs[npc_key].get("state", "start")
    current_node = npcs[npc_key]["dialogue_tree"].get(current_state, None)

    if current_node is None:
        text = "按E键开始对话"
        options = []
    else:
        text = current_node.get("text", "没有对话文本")
        options = current_node.get("options", [])


    def wrap_text(text, line_length=9):
        return [text[i:i+line_length] for i in range(0, len(text), line_length)]

    wrapped_text = wrap_text(text)
    font = pygame.font.Font("SimSun.ttf", 22)
    font.set_bold(True)
    y_offset = bubble1_y + 10

    for line in wrapped_text:
        line_surface = font.render(line, True, (255, 255, 255))
        screen.blit(line_surface, (bubble1_x + 10, y_offset))
        y_offset += font.get_linesize()

    # 显示选项文本
    option_font = pygame.font.Font("SimSun.ttf", 20)
    option_y = y_offset + 30
    for i, option in enumerate(options):
        option_text = f"{i + 1}. {option['text']}"
        option_surface = option_font.render(option_text, True, (255, 255, 255))
        screen.blit(option_surface, (bubble1_x + 10, option_y))
        option_y += 30  # 每个选项的垂直间距

    # 按下“E”键触发对话
    keys = pygame.key.get_pressed()
    if keys[pygame.K_e]:
        show_dialogue("start", screen, camera_x, camera_y)

    # 更新冷却时间
    current_time = time.time()
    if current_time - last_interaction_time >= interaction_cooldown:
        last_interaction_time = current_time
'''


def handle_interaction(npc_key, pixel_x, pixel_y, screen, camera_x, camera_y):
    global last_interaction_time, is_interacting
    bubble1_x = pixel_x - camera_x + 100
    bubble1_y = pixel_y - camera_y - 100

    # 绘制气泡
    screen.blit(bubble1_img, (bubble1_x, bubble1_y))

    if not is_interacting:
        # 未进入对话，显示提示
        text = "按E键开始对话"
        font = pygame.font.Font("SimSun.ttf", 22)
        text_surface = font.render(text, True, (255, 255, 255))
        screen.blit(text_surface, (bubble1_x + 10, bubble1_y + 10))

        # 检测按键输入
        keys = pygame.key.get_pressed()
        if keys[pygame.K_e]:
            is_interacting = True  # 开始对话状态
            npcs[npc_key]["state"] = "start"  # 初始化对话状态
            show_dialogue("start", screen, camera_x, camera_y, npc_key)

    else:
        # 已经进入对话，显示对话内容
        current_state = npcs[npc_key]["state"]
        current_node = npcs[npc_key]["dialogue_tree"].get(current_state, None)

        if current_node is None:
            text = "没有更多对话内容"
            options = []
        else:
            text = current_node.get("text", "没有对话文本")
            options = current_node.get("options", [])

        def wrap_text(text, line_length=9):
            return [text[i:i+line_length] for i in range(0, len(text), line_length)]

        wrapped_text = wrap_text(text)
        font = pygame.font.Font("SimSun.ttf", 22)
        y_offset = bubble1_y + 10

        for line in wrapped_text:
            line_surface = font.render(line, True, (255, 255, 255))
            screen.blit(line_surface, (bubble1_x + 10, y_offset))
            y_offset += font.get_linesize()

        # 显示选项文本
        option_font = pygame.font.Font("SimSun.ttf", 20)
        option_y = y_offset + 30
        for i, option in enumerate(options):
            option_text = f"{i + 1}. {option['text']}"
            option_surface = option_font.render(
                option_text, True, (255, 255, 255))
            screen.blit(option_surface, (bubble1_x + 10, option_y))
            option_y += 30
        if not options:
            is_interacting = False  # 退出对话状态
            return

    # 更新冷却时间
    current_time = time.time()
    if current_time - last_interaction_time >= interaction_cooldown:
        last_interaction_time = current_time



# 处理玩家选择并继续对话
'''def handle_dialogue_transition(player_x, player_y, screen):
    handle_dialogue_input(screen) ''' # 处理玩家选择的对话选项
