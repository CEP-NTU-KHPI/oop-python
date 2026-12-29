from nested import bold, italic, datetime

@italic
@bold
def text(timestamp, message):
    print(f"{timestamp}: {message}", end=" ")

if __name__ == "__main__":
    text(datetime(2020, 10, 10, 17, 14, 5, 461868), "Some useful text")
    print()
    text(datetime(2020, 10, 10, 17, 14, 5, 461868), "Another useful text")
    print()
