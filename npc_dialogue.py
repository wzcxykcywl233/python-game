import pygame
import yaml
import sys
import os

class NPC:
    def __init__(self, name, dialogue_tree):
        self.name = name
        self.dialogue_tree = dialogue_tree
        self.current_node = "start"  # 初始对话节点

    def get_current_dialogue(self):
        return self.dialogue_tree[self.current_node]

    def handle_option(self, option_index):
        options = self.get_current_dialogue()["options"]
        next_node = options[option_index]["next"]
        self.current_node = next_node
        return self.get_current_dialogue()

    def get_options(self):
        return self.get_current_dialogue().get("options", [])



def load_npc_data():
    if getattr(sys, 'frozen', False):
        resource_path = os.path.join(sys._MEIPASS, 'npcs.yaml')
    else:
        # 如果是开发环境，资源文件就在当前目录
        resource_path = 'npcs.yaml'
    with open(resource_path, "r", encoding="utf-8") as file:
        data = yaml.load(file, Loader=yaml.FullLoader)
        print(data)  # 打印返回的数据，检查是否包含 'npc1'
        return data['npcs']

# 调用 load_npc_data
npcs = load_npc_data()