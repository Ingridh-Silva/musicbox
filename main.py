import csv
import time
import os

def limpar():
    os.system('cls' if os.name == 'nt' else 'clear') or None  

def cadastrar_faixa():
    

    limpar()
    print("------ CADASTRO DE MUSICA -----\n\n")
    nome_faixa = input("Nome da faixa: ")
    artista = input("Artista: ")
    album = input("Album: ")
    while True:
        try:
            nota = int(input("Nota da musica: "))
            if 0 <= nota <= 10:
                break
        except ValueError:
            print("Entrada inválida! Digite um número inteiro entre 0 e 10.")

    estrutura_biblioteca = {
            "nome_faixa" : nome_faixa,
            "artista" : artista,
            "album" : album,
            "nota" : nota
        }


    colunas = ["nome_faixa","artista","album","nota"]

    with open("biblioteca.csv","a",encoding="utf-8",newline="") as arquivo:
        escrever = csv.DictWriter(arquivo,fieldnames=colunas)
        if arquivo.tell() == 0:
            escrever.writeheader()
        escrever.writerow(estrutura_biblioteca)



    return estrutura_biblioteca

def tela_inicial():

    with open("biblioteca.csv","r",encoding="utf-8") as arquivo:
        ler = csv.DictReader(arquivo)
        biblioteca = list(ler)
        quant_musica = len(biblioteca)
        soma = 0

        notas = []
        artistas = set()
        albuns = set()

        for i in biblioteca:
            soma += int(i['nota'])
            notas.append(int(i["nota"]))
            artistas.add(i["artista"])
            albuns.add(i["album"])
            
        quant_artista = len(artistas)
        quant_album = len(albuns)


        if quant_musica == 0:
            media = 0
        else:
            media = soma/quant_musica

        
        print("------ TELA INICIAL -----\n\n")
        print(f"Faixas cadastradas: {quant_musica}")
        print(f"Média das avaliações: {media:.2f}")
        print(f"Maior nota: {max(notas)}")
        print(f"Menor nota: {min(notas)}")
        print(f"Quantidade de artistas diferentes: {quant_artista}")
        print(f"Quantidade de albuns diferentes: {quant_album}")
        

        print("\n----- Musicas cadastradas -----\n")
        for faixas in biblioteca:
            print(f"Nome: {faixas['nome_faixa']}\nArtista: {faixas['artista']}\nAlbum: {faixas['album']}\nNota: {faixas['nota']}\n")



limpar()  


time.sleep(1.5)
limpar()

print(f"----- Musicbox -----\n")
acao = int(input("\nO que deseja?\n\n1- Tela Inicial\n2- Cadastrar faixa\nDigite a opção desejada: "))

match acao:
    case 1:
        tela_inicial()
    case 2:
        cadastrar_faixa()
    case _:
        print("Opção inválida!")
