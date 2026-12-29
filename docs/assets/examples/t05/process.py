from square import Rectangle, Square

def process(r: Rectangle):
    w = r.get_width()
    r.set_height(10)
    if isinstance(r, Square):
        assert(r.get_width() * r.get_width()) == r.area(), "Площі не дорівнюють одна одній."
    else:
        assert (w * 10) == r.area(), "Площі не дорівнюють одна одній."
