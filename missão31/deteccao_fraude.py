import random
import time

# -------------------------------
# GERAR TRANSAÇÕES DE UM CLIENTE
# -------------------------------
def gerar_transacoes():
    t = random.randint(0, 1000)
    lista_transacoes = []

    for i in range(t):
        v = round(random.uniform(0.00, 20000.00), 2)
        lista_transacoes.append(v)

    return lista_transacoes


# -------------------------------
# GERAR LISTA DE CLIENTES
# -------------------------------
def gerar_clientes():
    c = random.randint(0, 100000)
    clientes = []

    for i in range(c):
        lista_cliente = gerar_transacoes()
        clientes.append(lista_cliente)

    print(f"Total de clientes gerados: {c}")
    return clientes


# -------------------------------
# ANALISAR TRANSAÇÕES
# -------------------------------
def analisar_transacoes(clientes):
    resultado = []
    total_fraudes = 0

    for indice, cliente in enumerate(clientes, start=1):
        transacoes_validas = []
        contador = 0
        soma = 0

        for v in cliente:

            # ignora valores inválidos
            if v <= 0:
                continue

            # detecta fraude
            if v > 10000:
                print(f"[ALERTA] Fraude detectada no Cliente {indice}!")
                print(f"Valor suspeito: R$ {v}")
                print("-" * 40)
                total_fraudes += 1
                break

            # transação válida
            transacoes_validas.append(v)
            contador += 1
            soma += v

        resultado.append({
            "cliente": indice,
            "transacoes": transacoes_validas,
            "quantidade": contador,
            "total": soma
        })

    print(f"Total de clientes com fraude detectada: {total_fraudes}")
    return resultado


# -------------------------------
# IMPRIMIR RESULTADOS
# -------------------------------
def imprimir_transacoes(resultado):
    for cliente in resultado:
        print(f"\nCliente {cliente['cliente']}")
        print(f"Transações válidas: {cliente['transacoes']}")
        print(f"Quantidade: {cliente['quantidade']}")
        print(f"Total movimentado: R$ {cliente['total']:.2f}")
        print("-" * 50)


# -------------------------------
# FUNÇÃO PRINCIPAL
# -------------------------------
def main():
    inicio = time.perf_counter()

    clientes = gerar_clientes()
    resultado = analisar_transacoes(clientes)
    imprimir_transacoes(resultado)

    fim = time.perf_counter()
    tempo_total = fim - inicio

    print(f"\nTempo total de execução: {tempo_total:.4f} segundos")


# EXECUÇÃO
main()