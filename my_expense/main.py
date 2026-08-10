from operations import add_expense,view_expenses,view_stats,filter_by_category,delete_expense

#测试：添加几笔账单
add_expense("income","工资",5000,"2026-08-01","8月工资")
add_expense("expense","餐饮",35,"2026-08-02","午餐")
add_expense("expense","交通",50,"2026-08-03","公交卡充值")
add_expense("expense","餐饮",28,"2026-08-04","晚餐")


#查看所有账单
view_expenses()

#查看统计
view_stats()

#按分类筛选
filter_by_category("餐饮")


#删除ID为2的账单
delete_expense(2)


#再次查看所有账单（确认删除成功）
view_expenses() 