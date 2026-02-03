import requests
import sqlite3

conn = sqlite3.connect('records.db')
cursor = conn.cursor()
cursor.execute('''CREATE TABLE IF NOT EXISTS game_stats 
                  (word TEXT, length INTEGER, attempts INTEGER)''')
conn.commit()

while True:
    try:
        word = requests.get('https://random-word-api.herokuapp.com/word?number=1').json()[0]
    except:
        word = "error"

    attempts = 0
    guessed = ['_'] * len(word)

    print('\n' + ' '.join(guessed))

    while True:
        text = input(f'gues[{attempts + 1}]: ')
        if not text:
            continue

        attempts += 1
        l = text[0]

        for i in range(len(word)):
            if word[i] == l:
                guessed[i] = l

        print(' '.join(guessed))

        if ''.join(guessed) == word:
            cursor.execute("INSERT INTO game_stats VALUES (?, ?, ?)", (word, len(word), attempts))
            conn.commit()
            print("Слово вгадано!")
            break

    if input('Continue? Y/n: ').lower() == 'n':
        break

conn.close()