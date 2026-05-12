ambient_coefficient = float(input('ambient: ')) / 100
min = float(input('min: '))
max = float(input('max: '))
count = 0

def values(x ,y):
    z = (y - x) / 2
    r = x + z
    return r

def shade(a, b, c):
    d = ((b - a) / 2) * c
    return d


value = shade(min, max, ambient_coefficient)
min = value
print("")
print("CS = ".rjust(8) + str(round(value)))

while count < 3:
    value = values(min, max)
    min = value
    print("")
    if count == 0:
        print("DH = ".rjust(8) + str(round(value)))
    elif count == 1:
        print("HT = ".rjust(8) + str(round(value)))
    elif count == 2:
        print("LH = ".rjust(8) + str(round(value)))

    count += 1

print("")
print("HL = ".rjust(8) + str(round(max)), end = "\n\n")
