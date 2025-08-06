menu = """

[d] Depositar
[s] Sacar
[e] Extrato
[c] Cadastrar Usuário
[r] Registrar Conta Corrente
[l] Listas Contas
[q] Sair

=> """
saldo = 0
limite = 500
extrato = ""
numero_saques = 0
LIMITE_SAQUES = 3
numeroConta = 0

listaClientes =  []
listaContaCorrente = []


def depositar(saldo, extrato, /):
    valor = float(input("Informe o valor do depósito: "))

    if valor > 0:
        saldo += valor
        extrato += f"Depósito: R$ {valor:.2f}\n"

    else:
        print("Operação falhou! O valor informado é inválido.")
    
    return saldo, extrato;

def sacar(*, saldo, limite, extrato, numero_saques):
    valor = float(input("Informe o valor do saque: "))

    excedeu_saldo = valor > saldo
    excedeu_limite = valor > limite
    excedeu_saques = numero_saques >= LIMITE_SAQUES

    if excedeu_saldo:
        print("Operação falhou! Você não tem saldo suficiente.")

    elif excedeu_limite:
        print("Operação falhou! O valor do saque excede o limite.")

    elif excedeu_saques:
        print("Operação falhou! Número máximo de saques excedido.")

    elif valor > 0:
        saldo -= valor
        extrato += f"Saque: R$ {valor:.2f}\n"
        numero_saques += 1

    else:
        print("Operação falhou! O valor informado é inválido.")

    return saldo, extrato, numero_saques


def cadastrarUsuario(): 
    print("Preencha os dados corretamente: \n")
    nome = input("Nome: ")
    dataNascimento = input("Data De Nascimento(Dia/Mes/Ano): ")
    cpf = int(input("CPF(Apenas numeros): "))
    verificar = False
    for i in range(len(listaClientes)):
        if listaClientes[i][2] == cpf:
            verificar = True
    
    if(verificar == True):
        print("Ja tem uma conta com este CPF, tente Novamente")

    else:
        print("\nInformações de Endereço: \n")
        endereco = ""
        endereco += f"{input("Logradouro: ")} - {input("Bairro:")} - {input("cidade: ")}/{input("sigla: ")} {input("Estado: ")}"
        return [nome, dataNascimento, cpf, endereco]

def registrarContaCorrente():
    if(len(listaClientes) <= 0):
        print("Não há contas registradas no momento")

    else:
        usuario = int(input("Insira o cpf da conta que estara vinculada a conta corrente: "))
        verificar = False
        for i in range(len(listaClientes)):
            if listaClientes[i][2] == usuario:
                verificar = True

        if(verificar == True):
            global numeroConta
            numeroConta += 1
            agencia = "0001"
            print("A conta corrente foi Criada com Sucesso!")
            return [agencia, numeroConta, usuario]
        
        else:
            print("A conta citada não existe")

def listarContas():
    print("Contas Comuns:")
    for i in range(len(listaClientes)):
        print("Nome: " + listaClientes[i][0])
        print("Data de Nascimento: " + listaClientes[i][1])
        print("Cpf: " + str(listaClientes[i][2]))
        print("Endereço: " + listaClientes[i][3])
        print("\n")

    print("===========================================")
    print("Contas Corrente: ")
    for i in range(len(listaContaCorrente)):
        print("Agencia: " + listaContaCorrente[i][0])
        print("Numero Conta: " + listaContaCorrente[i][1])
        print("Usuario: " + str(listaContaCorrente[i][2]))
        print("\n")

def mostrarExtrato(saldo, /, *, extrato):
    print("\n================ EXTRATO ================")
    print("Não foram realizadas movimentações." if not extrato else extrato)
    print(f"\nSaldo: R$ {saldo:.2f}")
    print("==========================================")

while True:

    opcao = input(menu)

    if opcao == "d":
        saldo, extrato = depositar(saldo, extrato)

    elif opcao == "s":
        saldo, extrato, numero_saques = sacar(saldo=saldo, limite=limite, numero_saques=numero_saques, extrato=extrato)

    elif opcao == "e":
        mostrarExtrato(saldo, extrato=extrato)
        
    elif opcao == "c":
        listaClientes.append(cadastrarUsuario())

    elif opcao == "r":
        listaContaCorrente.append(registrarContaCorrente())

    elif opcao == "l":
        listarContas()

    elif opcao == "q":
        break

    else:
        print("Operação inválida, por favor selecione novamente a operação desejada.")