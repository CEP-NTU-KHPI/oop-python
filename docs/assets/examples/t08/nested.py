from datetime import datetime

def bold(text):
    def inner(*args, **kwargs):
        print("<bold>", end=" ")
        text(*args, **kwargs)
        print("</bold>", end=" ")
    return inner


def italic(text):
    def inner(*args, **kwargs):
        print("<italic>", end=" ")
        text(*args, **kwargs)
        print("</italic>", end="")
    return inner

def text(timestamp, message):
    print(f"{timestamp}: {message}", end=" ")
if __name__ == "__main__":
    text = bold(italic(text))
    text(datetime(2020, 10, 10, 17, 14, 5, 461868), "Some useful text")
    print()
    text(datetime(2020, 10, 10, 17, 14, 5, 461868), "Another useful text")
    print()
