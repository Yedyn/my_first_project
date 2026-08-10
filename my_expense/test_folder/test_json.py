import json


#1. 在python里面，数据是这么长的（列表套字典）
my_money = [
    {
        "id" : 1, "name" : "早餐","amount" : 15
    },
    {
        "id" : 2,"name" : "公交卡","amount": 50
    }
]

#2.我想看看这个数据在内存里长什么样
print("Python 对象：",my_money)
print("数据类型：",type(my_money))#这是个list

#3.把Python对象转换成json字符串（序列化）
json_str = json.dumps(my_money,ensure_ascii=False,indent=2)
print("转换成JSON文本后:\n",json_str)
print("此时类型变成了：",type(json_str))#变成了str

#4.直接把Python对象写入文件
with open("test_data.json","w",encoding="utf-8") as f:
    json.dump(my_money,f,ensure_ascii=False,indent=2)

print("写入成功！快去看文件夹里多了个test_data.json")


#json.dump 是把内容装进文件，json.dumps是把内容转变成字符串