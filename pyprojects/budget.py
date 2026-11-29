class Category:
    def __init__(self, name):
        self.name = name
        self.ledger = []

    def deposit(self, amount, description=''):
        self.ledger.append({'amount': amount, 'description': description})

    def withdraw(self, amount, description=''):
        if self.check_funds(amount):
            self.ledger.append({'amount': -amount, 'description': description})
            return True
        return False

    def get_balance(self):
        return sum(item['amount'] for item in self.ledger)

    def transfer(self, amount, other):
        if self.check_funds(amount):
            self.withdraw(amount, f'Transfer to {other.name}')
            other.deposit(amount, f'Transfer from {self.name}')
            return True
        return False

    def check_funds(self, amount):
        return amount <= self.get_balance()

    def __str__(self):
        title = self.name.center(30, '*')
        lines = [
            f"{item['description'][:23]:<23}{item['amount']:>7.2f}"
            for item in self.ledger
        ]
        total = f'Total: {self.get_balance():.2f}'
        return '\n'.join([title, *lines, total])


def create_spend_chart(categories):
    # Spending = withdrawals only (negative amounts), transfers out included
    spent = [
        sum(-item['amount'] for item in c.ledger if item['amount'] < 0)
        for c in categories
    ]
    total = sum(spent)
    # Round DOWN to the nearest 10
    percents = [int(s * 10 // total) * 10 for s in spent]

    lines = ['Percentage spent by category']

    for level in range(100, -1, -10):
        bars = ''.join(('o' if p >= level else ' ') + '  ' for p in percents)
        lines.append(f'{level:>3}| {bars}')

    lines.append('    ' + '-' * (3 * len(categories) + 1))

    longest = max(len(c.name) for c in categories)
    for i in range(longest):
        letters = ''.join(
            (c.name[i] if i < len(c.name) else ' ') + '  ' for c in categories
        )
        lines.append(f'     {letters}')

    return '\n'.join(lines)