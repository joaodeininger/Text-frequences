import string

archive = input("Digite o nome do arquivo: ")


def open_archive(name: str):
    try:
        with open(name, "r", encoding="utf-8") as file:
            raw = file.read()
            return raw
    except FileNotFoundError:
        print("Erro ao ler o arquivo")


def formatter(txt: str):
    formatted = txt.upper()
    p = ",./;:?!"
    for i in formatted:
        if i in p:
            formatted = formatted.replace(i, "")
    return formatted


def contador(freq: dict):
    return sorted(freq.items(), key=lambda x: x[1], reverse=True)


t = formatter(open_archive(archive))
freq = {}
for n in t.split():
    if n in freq:
        freq[n] += 1
    else:
        freq[n] = 1

print(contador(freq))

with open("contagem.txt", "w") as file:
    file.write(str(contador(freq)))
