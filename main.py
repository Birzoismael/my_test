from service import *

option = int(input('option 1 for all tickets\noption 2 for getting tickets by nature'))

if option == 1:
    tickets = get_all_tickets()
    for t in tickets:
        print(f"{t['id']} :: {t['name']} :: {t['nature']}")

elif option == 2:
    nature = input('get ticket nature')
    tickets = get_ticket_by_nature(nature)
    for t in tickets:
        print(f"{t['id']} :: {t['name']} :: {t['nature']}")