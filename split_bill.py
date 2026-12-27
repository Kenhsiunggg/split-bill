"""聚餐分帳小工具"""

MEMBERS = ["小明", "小華", "小美", "小強"]

# 每筆花費：(項目, 付錢的人, 金額)
EXPENSES = [
    ("火鍋", "小明", 1280),
    ("飲料", "小華", 255),
    ("蛋糕", "小美", 400),
]


def total_cost(expenses):
    return sum(amount for _, _, amount in expenses)


def average_cost(expenses, members):
    return total_cost(expenses) / len(members)


if __name__ == "__main__":
    print(f"總花費：{total_cost(EXPENSES)} 元")
    print(f"平均每人：{average_cost(EXPENSES, MEMBERS):.2f} 元")
