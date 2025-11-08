# Aula Vetores 31/10 e 07/11

import time
import sys

def wait(segundos):
    time.sleep(segundos)

V_nomes = []
V_Idades = []
V_UFs = []
V_salarios = []
repete = True
opcao = -1

def cadastrar_fun():
    nome: str = str(input("Digite seu nome: "))
    idade: int = int(input("Digite sua idade: "))
    UF: str = str(input("Digite UF: "))
    salario: float = float(input("Digite seu salário: "))

    V_nomes.append(nome)
    V_Idades.append(idade)
    V_UFs.append(UF)
    V_salarios.append(salario)

    print("Usuário cadastrado com sucesso.")
    wait(1)

def consulta_func(nome):
    for busca in V_nomes:
        if busca == nome:
            wait(1)
            print("Usuário encontrado:")
            print("Nome:", V_nomes[V_nomes.index(busca)])
            print("Idade:", V_Idades[V_nomes.index(busca)])
            print("UF:", V_UFs[V_nomes.index(busca)])
            print("Salário:", V_salarios[V_nomes.index(busca)])

            return V_nomes.index(busca)
        else:
            print("Usuário não encontrado.")
    wait(1)
        
def alterar_dados(nome):
    print("Alterar Nome - 1.")
    print("Alterar Idade - 2.")
    print("Alterar UF - 3")
    print("Alterar Salário - 4")
    opcao1 = int(input(""))
    cons = consulta_func(nome)

    if opcao1 == 1:
        V_nomes[cons] = str(input("Novo Nome: "))
        print("Nome atualizado com sucesso.")
        wait(1)
    elif opcao1 == 2:
        V_Idades[cons] = int(input("Nova Idade: "))
        print("Idade atualizada com sucesso.")
        wait(1)
    elif opcao1 == 3:
        V_UFs[cons] = str(input("Novo UF: "))
        print("UF atualizado com sucesso.")
        wait(1)
    elif opcao1 == 4:
        V_salarios[cons] = float(input("Novo Salário: "))
        print("Salário atualizado com sucesso.")
        wait(1)
    else:
        print("Opção Inválida, tente novamente.")
        return
    
def deletar_funcionario(nome):
    checar_func = -1
    checar_func = consulta_func(nome)
    if checar_func >= 0:
        V_nomes[checar_func] = None
        V_Idades[checar_func] = None
        V_UFs[checar_func] = None
        V_salarios[checar_func] = None
        print("Funcionário deletado com sucesso.")
        wait(1)
    else:
        print("Funcionário não encontrado, tente novamente.")
        wait(1)
    
while opcao != 5:
    print("Escolha uma opção para prosseguir:")
    wait(1)
    print("Cadastro - 1")
    print("Consulta - 2")
    print("Atualizar - 3")
    print("Deletar - 4")
    print("Sair - 5")
    opcao = int(input(""))

    if opcao == 1:
        cadastrar_fun()
    elif opcao == 2:
        consulta_func(input("Nome: "))
    elif opcao == 3:
        alterar_dados(input("Nome: "))
    elif opcao == 4:
        deletar_funcionario(input("Nome: "))
    elif opcao == 5:
        print("Você escolheu sair.")
        wait(1)
        repete = False
    else:
        print("Opção Inválida, tente novamente.")
