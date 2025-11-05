#!/usr/bin/env python
# coding: utf-8

# In[ ]:


class Barril:
    def __init__(self, nome, capacidade, conteudo):
        self.nome=nome
        self.capacidade=capacidade
        self.conteudo=conteudo

    def mostrar(self):
        return f"Barril {self.nome}: {self.conteudo}L / {self.capacidade}L"

    def transferir_para(self, outro_barril):
        if self.conteudo == 0:
            print(f"O {self.nome} está vazio.")
            return

        espaco_disponivel = outro_barril.capacidade - outro_barril.conteudo # calcula quanto cabe no barril destino
        quantidade_real = min(self.conteudo, espaco_disponivel)

        if quantidade_real >= 0:
            self.conteudo-=quantidade_real
            outro_barril.conteudo+=quantidade_real
            print(f"Transferido {quantidade_real}L de {self.nome} para {outro_barril.nome}.")
        else:
            print("Não foi possível transferir.")


def resetar_jogo():
    a = Barril("A", 8, 0)
    b = Barril("B", 5, 5)
    c = Barril("C", 3, 3)
    return {"A": a, "B": b, "C": c}

def mostrar_todos(barris):
    for barril in barris.values():
        print(barril.mostrar())

# 🎮 Início do jogo
print("Bem-vindo ao desafio dos barris!")
print("Objetivo: deixar os barris A e B com 4L cada e o C vazio.")
print("Digite 'RESET' a qualquer momento para recomeçar o jogo.")
print("Digite 'SAIR' para encerrar.\n")

barris = resetar_jogo()
jogadas = 0

while True:
    mostrar_todos(barris)

    origem = input("\nDe qual barril você quer transferir? (A, B, C ou RESET/SAIR): ").upper()
    if origem == "RESET":
        barris = resetar_jogo()
        jogadas = 0
        print("\n🔄 Jogo reiniciado!\n")
        continue
    if origem == "SAIR":
        print("\n👋 Jogo encerrado. Até a próxima!")
        break

    destino = input("Para qual barril você quer transferir? (A, B, C ou RESET/SAIR): ").upper()
    if destino == "RESET":
        barris = resetar_jogo()
        jogadas = 0
        print("\n🔄 Jogo reiniciado!\n")
        continue
    if destino == "SAIR":
        print("\n👋 Jogo encerrado. Até a próxima!")
        break

    if origem == destino:
        print("Origem e destino não podem ser iguais.")
        continue

    if origem in barris and destino in barris:
        barris[origem].transferir_para(barris[destino])
        jogadas += 1
    else:
        print("Barril inválido.")

    if barris["A"].conteudo == 4 and barris["B"].conteudo == 4 and barris["C"].conteudo == 0:
        print("\n🎉 Parabéns! Você venceu o desafio!")
        print(f"Você resolveu o desafio em {jogadas} jogadas!")
        break


# In[20]:


a = Barril("A", 8, 0)
b = Barril("B", 5, 5)
c = Barril("C", 3, 3)
barris = {"A": a, "B": b, "C": c}

def mostrar_todos(barris):
    for barril in barris.values():
        print(barril.mostrar())


# In[ ]:




