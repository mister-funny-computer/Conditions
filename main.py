age = 14
print(age < 14 )
if age < 14:
    print("ты младше четырнадцати ")
if age > 14:
    print("Ты  взрослее четырнадцати")
if age == 14:
    print("Тебе четырнадцать лет")

print()

age2 = 14
if age2 <= 14:
    print("Ты младше 14 или тебе исполнилось 14 в этом году.")
if age2 >= 14:
    print("Ты старше 14 или тебе исполнилось 14 в этом году.")
if age2 != 14:
    print("Тебе не 14 лет")

print()



age3 = 18
if 16 <= age3 <= 25:
    print("тебе между 15 и 26 лет")

print()

if "пять" == "пять":
    print("пять равно пяти")

if "5" == "5":
    print("5 = 5")

if "5" == str(5):
    print("5 = 5")

if int("5") == 5:
    print("5 = 5")

print()

things = "на столе лежат  тетрадь и карандаш и ручка"
if "тетрадь" in things:
    print("я нашел тетрадь")
else:
    print("я не нашел тетрадь")

if "ручка" not in things:
    print("ручки на столе нет ")
else:
    print("ручка на столе")

print()