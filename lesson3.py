# Программа анализа слов
# Использует операторы присваивания, принадлежности "in" и цикл while

print("Программа анализа слов")
print("Введите 'exit' для завершения программы")
print("-" * 50)

while True:
    word = input("Введите слово: ").strip()
    
    # Проверка на выход с помощью оператора принадлежности "in"
    if word.lower() in ['exit', 'выход', 'quit', 'стоп']:
        print("Программа завершена.")
        break
    
    if not word:
        print("Пожалуйста, введите слово.")
        continue
    
    # Операторы присваивания для подсчета
    total_letters = 0
    vowels_count = 0
    consonants_count = 0
    
    # Строки с гласными и согласными буквами
    vowels_latin = 'aeiouAEIOU'
    vowels_cyrillic = 'аеёиоуыэюяАЕЁИОУЫЭЮЯ'
    consonants_latin = 'bcdfghjklmnpqrstvwxyzBCDFGHJKLMNPQRSTVWXYZ'
    consonants_cyrillic = 'бвгджзйклмнпрстфхцчшщБВГДЖЗЙКЛМНПРСТФХЦЧШЩ'
    
    # Анализ каждого символа в слове с изпользованием len
    i = 0
    while i < len(word):
        char = word[i]
        
        # Проверка гласных с помощью оператора принадлежности "in"
        if char in vowels_latin or char in vowels_cyrillic:
            vowels_count += 1
            total_letters += 1
        # Проверка согласных с помощью оператора принадлежности "in"
        elif char in consonants_latin or char in consonants_cyrillic:
            consonants_count += 1
            total_letters += 1
        
        # Оператор присваивания для увеличения счетчика
        i += 1
    
    if total_letters == 0:
        print("В слове не найдено букв.")
        continue
    
    # Операторы присваивания для расчета процентов
    vowels_percent = (vowels_count / total_letters) * 100
    consonants_percent = (consonants_count / total_letters) * 100
    
    # Вывод результатов
    print(f"Слово: {word}")
    print(f"Количество букв: {total_letters}")
    print(f"Согласных букв: {consonants_count}")
    print(f"Гласных букв: {vowels_count}")
    print(f"Гласные/Согласные: {vowels_percent:.1f}% / {consonants_percent:.1f}%")
    print("-" * 50)