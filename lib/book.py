#!/usr/bin/env python3


class Book:
    """A book in the bookstore that can be read online."""

    def __init__(self, title, page_count):
        self.title = title
        # This calls the setter below, so the value gets checked
        self.page_count = page_count

    @property
    def page_count(self):
        """Return the number of pages."""
        return self._page_count

    @page_count.setter
    def page_count(self, value):
        """Save page_count only if it is an integer."""
        if isinstance(value, int):
            self._page_count = value
        else:
            print("page_count must be an integer")

    def turn_page(self):
        """Simulate turning a page."""
        print("Flipping the page...wow, you read fast!")