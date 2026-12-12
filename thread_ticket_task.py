import threading
import time
from concurrent.futures import ThreadPoolExecutor


class TicketBooking:
    def __init__(self, total_tickets: int):
        self.available_tickets = total_tickets
        self.reservations = {}
        self._lock = threading.Lock()

    def book(self, user: str, amount: int) -> bool:
        if amount <= 0:
            return False

        with self._lock:
            if user in self.reservations:
                return False
            if self.available_tickets < amount:
                return False

            self.available_tickets -= amount
            self.reservations[user] = amount
            return True

    def cancel(self, user: str) -> bool:

        with self._lock:
            if user not in self.reservations:
                return False

            amount = self.reservations.pop(user)
            self.available_tickets += amount
            return True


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

test_booking = TicketBooking(10)

assert test_booking.book("Alice", 3) is True
assert test_booking.available_tickets == 7

assert test_booking.cancel("Alice") is True
assert test_booking.available_tickets == 10
assert "Alice" not in test_booking.reservations

assert test_booking.cancel("Alice") is False
print("Tests passed")