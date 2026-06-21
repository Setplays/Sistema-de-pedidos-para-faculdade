# Nome Completo: Victor Vianna de Souza - Matrícula: 1230114650

import threading
import queue
import time
import random


fila_pedidos = queue.Queue()

def cliente():

    quantidade_pedidos = 5
    
    for i in range(1, quantidade_pedidos + 1):
        pedido = f"Pedido #{i}"
        

        print(f"[Cliente] {pedido} criado.")
        

        fila_pedidos.put(pedido)
        

        time.sleep(random.uniform(0.5, 1.5))
    

    fila_pedidos.put(None)

def cozinha():

    while True:
        pedido = fila_pedidos.get()
        
        if pedido is None:
            break
        
        time.sleep(random.uniform(1.0, 2.5))
        
        print(f"[Cozinha] {pedido} preparado.")
        

        fila_pedidos.task_done()



print("=== Lanchonete Aberta ===")


thread_cliente = threading.Thread(target=cliente)
thread_cozinha = threading.Thread(target=cozinha)


thread_cliente.start()
thread_cozinha.start()

thread_cliente.join()
thread_cozinha.join()

print("=== Todos os pedidos foram processados. Lanchonete fechada! ===")