def find(required_element, items):
    for (index, element) in enumerate(items):
        if element == required_element:
            return index
    return (-1)
