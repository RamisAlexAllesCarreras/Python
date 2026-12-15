def es_vocal(caracter):
    return caracter.lower() in "aeiou"

# Proves amb diferents exemples
print(es_vocal("a"))  # True
print(es_vocal("E"))  # True
print(es_vocal("i"))  # True
print(es_vocal("o"))  # True
print(es_vocal("u"))  # True
print(es_vocal("b"))  # False
print(es_vocal("7"))  # False