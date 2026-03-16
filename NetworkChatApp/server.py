import socket
import threading

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(("localhost", 9999))
server.listen()

clients = []

print("Server started... Waiting for connections")

# open chat log file
log_file = open("server_chat_log.txt", "a")

def broadcast(message, client):
    for c in clients:
        if c != client:
            c.send(message)

def handle_client(client):
    while True:
        try:
            message = client.recv(1024)

            decoded = message.decode()
            print(decoded)

            # save message to file
            log_file.write(decoded + "\n")
            log_file.flush()

            broadcast(message, client)

        except:
            clients.remove(client)
            client.close()
            break

while True:
    client, addr = server.accept()
    print("Connected with", addr)

    clients.append(client)

    thread = threading.Thread(target=handle_client, args=(client,))
    thread.start()