class HexStuff:
    hex_symbols = ['0','1','2','3',
                '4','5','6','7',
                '8','9','a','b',
                'c','d','e','f']

    def __init__(self):
        super().__init__()

    def intToHex(self, number):
        a = number // 16
        b = number - (a * 16)
        return f'{self.hex_symbols[a]}{self.hex_symbols[b]}'

h = HexStuff()

for i in [163, 73, 164]:
    print(h.intToHex(i),end='')
print()

