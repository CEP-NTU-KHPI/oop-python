class Functor:
    # визначення методу __call__
    def __call__(self, msg: str) -> None:
        print(msg)

if __name__ == "__main__":
    functor = Functor()
    # використання функтора
    functor("Hello, World!")
    functor("Houston, we have a problem.")
