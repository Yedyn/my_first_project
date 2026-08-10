import json
import os


DATA_DIR = "data"
DATA_FILE = os.path.join(DATA_DIR,"expenses.json")

def ensure_data_dir():
    """确保data文件夹存在"""
    if not os.path.exists(DATA_DIR):
        os.makedirs(DATA_DIR)


def load_data():
    """从json文件加载数据"""
    ensure_data_dir()
    if not os.path.exists(DATA_FILE):
        return []#如果文件夹不存在，返回空列表
    with open(DATA_FILE,"r",encoding = "utf-8") as f:
        return json.load(f)

def save_data(expenses):
    """保存数据到JSON文件"""
    ensure_data_dir()
    with open(DATA_FILE,"w",encoding = "utf-8") as f:
        json.dump(expenses,f,ensure_ascii=False,indent = 2)