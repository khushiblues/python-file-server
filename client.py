import socket
import os

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(("localhost", 5001))
print("Connected to server! Type 'quit' to exit.")

while True:
    message = input("You: ")

    if message.lower() == "quit":
        client.send(message.encode("utf-8"))
        break

    parts = message.split(" ", 2)
    command = parts[0].upper()

    if command == "UPLOAD":

            if len(parts) < 2:
                print("Usage: UPLOAD filename")
                continue
            filename = parts[1]
            if not os.path.exists(filename):
                print(f"File '{filename}' not found on your computer.")
                continue

            client.send(message.encode("utf-8"))
            response = client.recv(1024).decode("utf-8")

            if response != "READY":
                print(f"Server: {response}")
                continue

            file_size = os.path.getsize(filename)
            client.send(str(file_size).encode())

            ok = client.recv(1024).decode("utf-8")

            with open(filename, "rb") as f:
                client.sendall(f.read())

            result = client.recv(1024).decode("utf-8")
            print(f"Server: {result}")

    elif command == "DOWNLOAD":
    
        if len(parts) < 2:
            print("Usage: DOWNLOAD filename")
            continue
        filename = parts[1]

        client.send(message.encode("utf-8"))
        response = client.recv(1024).decode("utf-8")

        if response.startswith("Error"):
            print(f"Server: {response}")
            continue

        file_size = int(response)
        client.send("OK".encode())

        file_data = b""
        while len(file_data) < file_size:
            chunk = client.recv(4096)
            if not chunk:
                break
            file_data += chunk

        save_name = "downloaded_" + filename
        with open(save_name, "wb") as f:
            f.write(file_data)

        print(f"File downloaded and saved as '{save_name}'")

    else:
        client.send(message.encode("utf-8"))
        reply = client.recv(4096).decode("utf-8")
        print(f"Server: {reply}")

client.close()