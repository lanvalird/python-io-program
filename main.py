from typing import Callable, Final

default_print_callback: Final[Callable[[int], str]] = lambda i: f'This line is has {i} index'

def get_big_list(
      count: int = 100,
      callback: Callable[[int], str] = default_print_callback
    ):
    return map(callback, range(count))

def print_all(strokes: list):
    [print(stroke) for stroke in strokes]

print_count = int(input("Da? "))
strokes = get_big_list(print_count)

print_all(strokes)