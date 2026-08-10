import os


#5.获取当前文件所在的工作目录（Currnet Working Directory）
current_path = os.getcwd()
print(f"我现在在这个文件夹里干活：{current_path}")


#6.错误写法（死板）
wrong_path = "data\expenses.json"#在Mac/Linux里这一行代码直接报错

#7.正确写法
right_path = os.path.join("data","expenses.json")
print(f"系统自动识别路径：{right_path}")

#8.检查并创建文件夹
folder_name = "test_folder"
if not os.path.exists(folder_name):
    print("文件夹不存在，现在创建...")
    os.makedirs(folder_name)
else:
    print("文件夹已存在，不用重复创建")


#得到返回值
result = os.path.join("我的文件夹","我的文件.txt")