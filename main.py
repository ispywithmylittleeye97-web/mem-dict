meme_dict = {
            "КРИНЖ": "Что-то очень странное или стыдное",
            "ЛОЛ": "Что-то очень смешное"
            }

for i in range(5): # 0 1 2 3 4
    word = input("Введите них*я-непонятное для вас слово: ").upper()

    if word in meme_dict:
        print(meme_dict[word])
    else:
        value = input("Введите значение этой х***и")
        meme_dict[word] = value

print(meme_dict)
