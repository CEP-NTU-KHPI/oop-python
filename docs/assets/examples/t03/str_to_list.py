def str_to_list(raw: str) -> list[str] | None:
    """Повертає три непорожні поля, розділені табуляцією."""
    fields = raw.split("\t")
    if len(fields) != 3 or "" in fields:
        return None
    return fields


if __name__ == "__main__":
    print(str_to_list("122\t325"))
    print(str_to_list("\t122\t325"))
    print(str_to_list("123\t456\t789"))
