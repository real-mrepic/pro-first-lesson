meme_dict = {
            "CRINGE": "Garip ya da utandırıcı bir şey",
            "LOL": "Komik bir şeye verilen cevap",
            "SHEESH": "onaylamak",
            "CREEPY": "korkunc"}

print("morern kelimeler sözlük uygulamasina hos geldiniz")

for i in range(5):
    word = input("Anlamadigniz bir kelime yazin: ")
    word. = word.upper

    if word in meme_dict.keys():
        print("anlami:", meme_dict[word])
    else:
        print("bukelimeyi henüz bilmiorum. Sözluge eklemem gerek")
