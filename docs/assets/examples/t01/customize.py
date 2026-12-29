def customize(a, b, *args, **kwargs):
    """Поділяє цифри степеня a ** b двома знаками підкреслення."""
    return '__'.join(str(a ** b))


if __name__ == "__main__":
    print(customize(10, 2))
