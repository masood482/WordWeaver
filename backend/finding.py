import sys


def in_virtualenv():
    return sys.prefix != sys.base_prefix


if in_virtualenv():
    print("Inside a virtual environment.")
else:
    print("Not inside a virtual environment.")
