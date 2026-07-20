from timeit import timeit
import requests

NUM_INSERTIONS = 10000
WAR_AND_PEACE_URL = "https://www.gutenberg.org/cache/epub/2600/pg2600.txt"

class Link:
    """A linked list.

    >>> s = Link(1)
    >>> s.first
    1
    >>> s.rest is Link.empty
    True
    >>> s = Link(2, Link(3, Link(4)))
    >>> s.first = 5
    >>> s.rest.first = 6
    >>> s.rest.rest = Link.empty
    >>> s                                    # Displays the contents of repr(s)
    Link(5, Link(6))
    >>> s.rest = Link(7, Link(Link(8, Link(9))))
    >>> s
    Link(5, Link(7, Link(Link(8, Link(9)))))
    >>> print(s)                             # Prints str(s)
    (5 7 (8 9))
    """
    empty = ()

    def __init__(self, first, rest=empty):
        assert rest is Link.empty or isinstance(rest, Link)
        self.first = first
        self.rest = rest

    def __repr__(self):
        if self.rest is not Link.empty:
            rest_repr = ', ' + repr(self.rest)
        else:
            rest_repr = ''
        return 'Link(' + repr(self.first) + rest_repr + ')'

    def __str__(self):
        string = '('
        while self.rest is not Link.empty:
            string += str(self.first) + ' '
            self = self.rest
        return string + str(self.first) + ')'

    # NOTE: This method is only for demo purposes, it's not normally part of the Link class
    def insert_at_start(self, value):
        original_first = self.first
        self.first = value
        self.rest = Link(original_first, self.rest)



if __name__ == "__main__":
    # Get the War and Peace text from Project Gutenberg
    response = requests.get(WAR_AND_PEACE_URL)

    if response.status_code == 200:
        # Use .text to get the content automatically decoded as a string
        war_and_peace = response.text
    else:
        print(f"Failed to fetch file. Status code: {response.status_code}")
        exit(1)

    # Create regular Python list
    words_list = war_and_peace.split()

    # Create linked list
    words_link = Link(words_list[0])
    word_index = 1
    current_link = words_link
    while word_index < len(words_list):
        current_link.rest = Link(words_list[word_index])
        current_link = current_link.rest
        word_index += 1

    # Time the Python list
    time_list = timeit(lambda: words_list.insert(0, "happy"), number=NUM_INSERTIONS)
    print(f"Inserting a word {NUM_INSERTIONS} times into a Python list took {time_list} seconds")

    # Time the linked list
    time_list = timeit(lambda: words_link.insert_at_start("happy"), number=NUM_INSERTIONS)
    print(f"Inserting a word {NUM_INSERTIONS} times into a linked list took {time_list} seconds")
