from storage import load_data,save_data
def add_expense(expense_type,category,amount,data,note=""):
    """
    添加一笔账单
    参数：
        expense_type:"income"或"expense"
        category:分类，如"餐饮","工资"
        amount:金额（正数）
        data:日期，如"2026-08-08"
        note:备注（可选）
    """

    expenses = load_data()#读取现有数据

    #自动生成新ID（如果已有数据，取最大ID+1；否则从1开始）
    if expenses : 
        new_id = max(e["id"] for e in expenses) + 1
    else:
        new_id = 1


    #构建新的账单字典
    new_entry = {
        "id": new_id,
        "type":expense_type,
        "category":category,
        "amount":amount,
        "data":data,
        "note":note
    }
    expenses.append(new_entry)#添加到列表
    save_data(expenses)
    print(f"账单已添加！ID:{new_id}")
    return new_id

def view_expenses():
    """查看所有账单"""
    expenses = load_data()
    if not expenses:
        print("暂无账单记录")
        return

    print("\n所有账单:")
    print("-"*60)
    print(f"共{len(expenses)}条记录")

def view_stats():
    """显示总收入，总支出，结余"""
    expenses = load_data()
    if not expenses:
        print("暂无账单记录，无法统计。")
        return

    total_income = sum(e["amount"] for e in expenses if e["type"] == "income")
    total_expense = sum(e["amount"] for e in expenses if e["type"] == "expense")
    balance = total_income - total_expense

    print("\n统计信息：")
    print("-"*30)
    print(f"总收入：{total_income}元")
    print(f"总支出：{total_expense}元")
    print(f"结余：{balance}元")
    print("-"*30)

def filter_by_category(category):
    """按分类筛选账单"""
    expenses = load_data()
    filtered = [e for e in expenses if e["category"] == category]


    if not filtered:
        print(f"没有找到分类为'{category}'的账单。")
        return 

    print(f"\n分类'{category}'的账单：")
    print("-"*60)
    for e in filtered:
        type_symble = "💰" if e["type"] == "income"else"💸"
        print(f"{type_symble}ID:{e["id"]}|{e["amount"]}元|{e["note"]}")
        print("-"*60)
        print(f"共{len(filtered)}条记录")

def delete_expense(expense_id):
    """根据ID删除账单"""
    expenses = load_data()

    #查找要删除的账单
    for i,e in enumerate(expenses):
        if e["id"] == expense_id:
            deleted = expenses.pop(i)
            save_data(expenses)
            print(f"已删除账单：{deleted['category']}{deleted['amount']}元")
            return True
    print(f"未找到ID为{expense_id}的账单。")
    return False