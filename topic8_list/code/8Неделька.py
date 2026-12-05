n = int(input())
tickets = []
for i in range(n):
    tickets.append(input())
for month in ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']:
    ticket = []
    for t in tickets:
        if t[:3] == month:
            ticket.append(t[4:])
    print(*sorted(ticket), sep=', ')

