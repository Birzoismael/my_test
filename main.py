from service import *

option = int(input('option 1 for all tickets'))

if option == 1:
    tickets = get_all_tickets()
    for t in tickets:
        print(f"{t['id']} :: {t['name']} :: {t['nature']}")
