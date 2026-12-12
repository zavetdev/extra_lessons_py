# Thread-safe Ticket Booking System

**Difficulty:** Junior+ (3/5), bonus Middle (4/5)  
**Estimated time:** 10–15 minutes without the bonus.

## Task

Implement a thread-safe ticket booking system where multiple users attempt to reserve tickets concurrently.

```python
import threading
import time
from concurrent.futures import ThreadPoolExecutor


class TicketBooking:
    def __init__(self, total_tickets: int):
        self.available_tickets = total_tickets
        self.reservations = {}

    def book(self, user: str, amount: int) -> bool:
        if self.available_tickets >= amount:
            time.sleep(0.01)
            self.available_tickets -= amount
            self.reservations[user] = amount
            return True
        return False

    def cancel(self, user: str) -> bool:
        # Your code here
        pass


booking = TicketBooking(total_tickets=10)

requests = [
    ("Alice", 3),
    ("Bob", 4),
    ("Charlie", 5),
    ("David", 2),
    ("Alice", 2),
]

with ThreadPoolExecutor(max_workers=5) as executor:
    results = list(
        executor.map(lambda args: booking.book(*args), requests)
    )

print("Results:", results)
print("Available:", booking.available_tickets)
print("Reservations:", booking.reservations)
```

## Requirements

- Prevent booking more tickets than are available.
- A user cannot have more than one active reservation.
- Implement thread-safe reservation cancellation.
- Cancellation must return tickets to the available pool.
- Cancelling a nonexistent reservation must return `False`.
- Booking and cancellation can happen concurrently.
- Reject booking requests with zero or negative amounts.

## Expected behaviour

One possible valid output:

```text
Results: [True, True, False, True, False]
Available: 1
Reservations: {'Alice': 3, 'Bob': 4, 'David': 2}
```

The exact output depends on the thread execution order.

The following invariants must always hold after all operations complete:

```python
assert booking.available_tickets >= 0
assert (
    booking.available_tickets
    + sum(booking.reservations.values())
    == 10
)
```
