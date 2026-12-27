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


def paid_by(name, expenses):
    return sum(amount for _, payer, amount in expenses if payer == name)


def check_expenses(expenses, members):
    for item, payer, amount in expenses:
        if payer not in members:
            raise ValueError(f"{item}：付款人 {payer} 不在成員名單中")
        if type(amount) is not int or amount <= 0:
            raise ValueError(f"{item}：金額必須是大於 0 的整數")


def balances(expenses, members):
    """正數代表可以收回，負數代表還要補付。"""
    check_expenses(expenses, members)
    average = average_cost(expenses, members)
    return {name: paid_by(name, expenses) - average for name in members}


if __name__ == "__main__":
    print(f"總花費：{total_cost(EXPENSES)} 元")
    print(f"平均每人：{average_cost(EXPENSES, MEMBERS):.2f} 元")
    for name, money in balances(EXPENSES, MEMBERS).items():
        status = "可收回" if money >= 0 else "需補付"
        print(f"{name}：{status} {abs(money):.2f} 元")
