#!/usr/bin/env python3


class Coffee:
    """A coffee sold in the bookstore."""

    def __init__(self, size, price):
        # This calls the size setter, so the value gets checked
        self.size = size
        self.price = price

    @property
    def size(self):
        """Return the coffee size."""
        return self._size

    @size.setter
    def size(self, value):
        """Save size only if it is Small, Medium or Large."""
        if value in ["Small", "Medium", "Large"]:
            self._size = value
        else:
            print("size must be Small, Medium, or Large")

    def tip(self):
        """Thank the barista and add 1 to the price."""
        print("This coffee is great, here’s a tip!")
        self.price += 1