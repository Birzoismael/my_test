tickets = [
    {'id' : 1, 'date': '2025-12-24', 'nature': 'hardware'},
    {'id': 2, 'date': '2025-12-25', 'nature': 'hardware'},
    {'id': 3, 'date': '2025-12-26', 'nature': 'software'},
]

def get_all_tickets():
    return tickets
def get_ticket_by_nature(nature):
    return [t for t in tickets if t['nature'] == nature]
