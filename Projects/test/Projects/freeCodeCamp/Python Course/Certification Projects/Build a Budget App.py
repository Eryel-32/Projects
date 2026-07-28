class Category:
    def __init__(self, name): 
        self.name = name 
        self.ledger = []

    def deposit(self, amount, description=""):
        self.ledger.append({
            "amount" : amount, 
            "description" : description
        })

    def withdraw(self, amount, description=""): 
        if not self.check_funds(amount): 
            return False 

        self.ledger.append({
            "amount" : -amount, 
            "description" : description
        })

        return True

    def check_funds(self, amount): 
        if amount > self.get_balance(): 
            return False 

        return True

    def get_balance(self): 
        balance = 0 
        for item in self.ledger: 
            balance += item["amount"]
        
        return balance

    def transfer(self, amount, category):
        if not self.check_funds(amount): 
            return False

        self.withdraw(amount, f"Transfer to {category.name}")
        category.deposit(amount, f"Transfer from {self.name}")

        return True

    def __str__(self): 
        result = self.name.center(30, "*") + "\n"
        for item in self.ledger: 
            description = item["description"][:23]
            amount = f"{item['amount']:.2f}"
            result += f"{description:<23}{amount:>7}\n"

        result += f"Total: {self.get_balance()}"

        return result

def create_spend_chart(categories):
    chart = "Percentage spent by category\n"

    spent = []

    for category in categories:
        total = 0

        for item in category.ledger:
            if item["amount"] < 0:
                total += abs(item["amount"])

        spent.append(total)

    total_spent = sum(spent)

    percentages = []
    for value in spent:
        percent = int((value / total_spent) * 100)
        percentages.append((percent // 10) * 10)

    for percentage in range(100, -1, -10):
        chart += f"{percentage:>3}|"

        for p in percentages:
            if p >= percentage:
                chart += " o "
            else:
                chart += "   "

        chart += " \n"

    chart += "    " + "-" * (len(categories) * 3 + 1) + "\n"

    max_length = max(len(category.name) for category in categories)

    for i in range(max_length):
        chart += "     "

        for category in categories:
            if i < len(category.name):
                chart += category.name[i] + "  "
            else:
                chart += "   "

        chart += "\n"

    return chart.rstrip("\n")