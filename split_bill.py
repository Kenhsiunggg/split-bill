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


def split_shares(expenses, members):
    """每人分攤整數金額，除不盡的餘數由前面的人各多付 1 元。"""
    base, extra = divmod(total_cost(expenses), len(members))
    return {name: base + (1 if i < extra else 0)
            for i, name in enumerate(members)}


def balances(expenses, members):
    """正數代表可以收回，負數代表還要補付。"""
    check_expenses(expenses, members)
    shares = split_shares(expenses, members)
    return {name: shares[name] - paid_by(name, expenses) for name in members}


def main():
    try:
        result = balances(EXPENSES, MEMBERS)
    except ValueError as error:
        print(f"資料有誤：{error}")
        return
    print("=== 聚餐分帳結果 ===")
    print(f"總花費：{total_cost(EXPENSES)} 元")
    print(f"平均每人：{average_cost(EXPENSES, MEMBERS):.2f} 元")
    for name, money in result.items():
        status = "可收回" if money >= 0 else "需補付"
        print(f"{name}：{status} {abs(money)} 元")


if __name__ == "__main__":
    main()
