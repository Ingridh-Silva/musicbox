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
    nota = int(input("Nota da musica: "))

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

limpar()  


usuario = input("Seu nome:")
time.sleep(1.5)
limpar()

print(f"Olá, {usuario}!")
acao = int(input("\nO que deseja?\n1- Cadastrar Faixa\n2- Tela inicial\n"))

match acao:
    case 1:
        cadastrar_faixa()
    case 2:
        pass
    case _:
        print("Opção inválida!")
