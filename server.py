import socket
import threading
import os

# Railway otomatik PORT atar, bulamazsa 5050 kullanır.
# Railway'de dış dünyaya açılmak için 0.0.0.0 dinlemek ZORUNLUDUR.
HOST = '0.0.0.0'
PORT = int(os.environ.get("PORT", 5050))

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))

# Odadaki kullanıcıları tutacağımız liste
clients = []

def broadcast(message, sender_socket):
    # Mesajı, gönderen kişi hariç odadaki herkese dağıt
    for client in clients:
        if client != sender_socket:
            try:
                client.send(message)
            except:
                client.close()
                if client in clients:
                    clients.remove(client)

def handle_client(conn, addr):
    print(f"[Syrox: Say hello to] {addr}.")
    connected = True
    while connected:
        try:
            message = conn.recv(1024)
            if message:
                broadcast(message, conn)
            else:
                connected = False
        except:
            connected = False

    # Kişi odadan çıkarsa listeden temizle
    if conn in clients:
        clients.remove(conn)
    conn.close()
    print(f"[Syrox: Say bye to] {addr}.")

def start():
    server.listen()
    print(f"[Syrox: Listening] Global Chat Server is active on {HOST}:{PORT}")
    while True:
        conn, addr = server.accept()
        clients.append(conn) # Yeni geleni listeye ekle
        thread = threading.Thread(target=handle_client, args=(conn, addr))
        thread.start()
        print(f"[Syrox: Active user] {threading.active_count() - 1}")

print("[Syrox] Server starting...")
start()