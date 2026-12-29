import json

# https://docs.python.org/3.14/library/json.html

def encode_complex(z):
    if isinstance(z, complex):
        return {"__complex__": True, "real": z.real, "imag": z.imag}
    else:
        type_name = z.__class__.__name__
        raise TypeError(
            f"Object of type '{type_name}' is not JSON serializable")

def decode_complex(dct):
    if dct.get("__complex__") is True:
        return complex(dct["real"], dct["imag"])
    return dct

class ComplexEncoder(json.JSONEncoder):
    def default(self, z):
        if isinstance(z, complex):
            return {"__complex__": True, "real": z.real, "imag": z.imag}
        else:
            return super().default(z)

if __name__ == "__main__":
    z = 3 + 8j
    print(json.dumps(z, default=encode_complex))
    for value in (z, [z, z.conjugate()]):
        text = json.dumps(value, cls=ComplexEncoder)
        print(text)
        restored = json.loads(text, object_hook=decode_complex)
        assert restored == value
        print(restored)
