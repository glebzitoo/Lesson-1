meme_dict = {
            "КРИНЖ": "something embarrasing",
            "ЛОЛ": "something funny",
            "РОФЛ": "a joke",
            "КРИПОВЫЙ": "scary or ugly",
            "ЖИЗА": "a life situation"
            }

word = input("Введите непонятное слово (большими буквами!): ")

if word in meme_dict.keys():
    # Что делать, если слово нашлось?
    print("Слово '{word}' означает: {meme_dict[word]}")
else:
    # Что делать, если слово не нашлось?
print("Такого слова нет в словаре мемов. Попробуйте другое!")   
