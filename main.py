meme_dict = {
            "CRINGE": "Algo excepcionalmente raro o embarazoso",
            "LOL": "Una respuesta común a algo gracioso",
                "LOL": "una respuesta a algo gracioso"
            "CRINGE": "algo raro o embarazoso",
            "ROFL": "una respuesta a una broma",
            "SHEESH": "ligera desaprobación",
            "CREEPY": "aterrador, siniestro",
            "AGGRO": "ponerse agresivo/enojado",
}

word = input("Escribe una palabra que no entiendas (¡con mayúsculas!): ")

for i in range (5):
    if word in meme_dict.keys():
        print (meme_dift.keys[word])
    else:
        print("esa palabra no existe en el diccionario ")
