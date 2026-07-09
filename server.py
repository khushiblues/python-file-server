import socket
import threading
import os
import auth
import file_handler

# Server for the file management system.
# Clients connect and send commands like LOGIN, UPLOAD, DOWNLOAD and other features.
# Each client gets its own thread so multiple clients can connect at once.


STORAGE_FOLDER = "storage"
file_handler.create_folder(STORAGE_FOLDER)

def handle_client(conn, address):
        print(f"[NEW CONNECTION] {address} connected.")
        token = None

        try:
            while True:
                try:
                    data = conn.recv(4096).decode("utf-8").strip()
                except ConnectionResetError:
                    print(f"[{address}] Client disconnected abruptly.")
                    break

                if not data:
                    break

                print(f"[{address}] Command: {data}")
                parts = data.split(" ", 2)
                command = parts[0].upper()


                if command == "REGISTER":
                    if len(parts) < 3:
                        conn.send("Error: Usage: REGISTER username password".encode())
                        continue
                    username, password = parts[1], parts[2]
                    response = auth.register_user(username, password)
                    conn.send(response.encode())


                elif command == "LOGIN":
                    if len(parts) < 3:
                        conn.send("Error: Usage: LOGIN username password".encode())
                        continue
                    username, password = parts[1], parts[2]
                    token, message = auth.login_user(username, password)
                    conn.send(message.encode())


                elif command == "LIST":
                    if not token:
                        conn.send("Error: Please login first.".encode())
                        continue
                    valid, user = auth.validate_token(token)
                    if not valid:
                        conn.send("Error: Invalid session. Please login again.".encode())
                        token = None
                        continue
                    files = file_handler.list_files(STORAGE_FOLDER)
                    conn.send(str(files).encode())


                elif command == "UPLOAD":
                    if not token:
                        conn.send("Error: Please login first.".encode())
                        continue
                    valid, user = auth.validate_token(token)
                    if not valid:
                        conn.send("Error: Invalid session.".encode())
                        continue
                    if len(parts) < 2:
                        conn.send("Error: Usage: UPLOAD filename".encode())
                        continue
                    filename = parts[1]


                    path = os.path.join(STORAGE_FOLDER, filename)
                    if os.path.exists(path):
                        conn.send("Error: File already exists. Delete it first.".encode())
                        continue

                    conn.send("READY".encode())
                    try:
                        file_size = int(conn.recv(1024).decode())
                        conn.send("OK".encode())
                        file_data = b""
                        while len(file_data) < file_size:
                            chunk = conn.recv(4096)
                            if not chunk:
                                break
                            file_data += chunk
                        result = file_handler.write_file_binary(path, file_data)
                        conn.send(result.encode())
                    except Exception as e:
                        conn.send(f"Error during upload: {e}".encode())


                elif command == "DOWNLOAD":
                    if not token:
                        conn.send("Error: Please login first.".encode())
                        continue
                    valid, user = auth.validate_token(token)
                    if not valid:
                        conn.send("Error: Invalid session.".encode())
                        continue
                    if len(parts) < 2:
                        conn.send("Error: Usage: DOWNLOAD filename".encode())
                        continue
                    filename = parts[1]
                    path = os.path.join(STORAGE_FOLDER, filename)


                    if not os.path.exists(path):
                        conn.send("Error: File not found.".encode())
                        continue

                    file_data = file_handler.read_file_binary(path)
                    if file_data is None:
                        conn.send("Error: Could not read file.".encode())
                        continue

                    try:
                        conn.send(str(len(file_data)).encode())
                        conn.recv(1024)
                        conn.sendall(file_data)
                    except Exception as e:
                        print(f"[ERROR] Download failed: {e}")


                elif command == "DELETE":
                    if not token:
                        conn.send("Error: Please login first.".encode())
                        continue
                    valid, user = auth.validate_token(token)
                    if not valid:
                        conn.send("Error: Invalid session.".encode())
                        continue
                    if len(parts) < 2:
                        conn.send("Error: Usage: DELETE filename".encode())
                        continue
                    filename = parts[1]
                    path = os.path.join(STORAGE_FOLDER, filename)


                    if not os.path.exists(path):
                        conn.send("Error: File not found. Nothing to delete.".encode())
                        continue

                    result = file_handler.delete_file(path)
                    conn.send(result.encode())


                elif command == "LOGOUT":
                    if token:
                        print(auth.logout_user(token))
                        token = None
                    conn.send("Logged out successfully.".encode())
                    break


                else:
                    conn.send(
                        f"Error: Unknown command '{command}'. Valid commands: REGISTER, LOGIN, LIST, UPLOAD, DOWNLOAD, DELETE, LOGOUT".encode())

        except Exception as e:
            print(f"[ERROR] {address}: {e}")
        finally:
            if token:
                auth.logout_user(token)
            conn.close()
            print(f"[DISCONNECTED] {address} disconnected.")



def start_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind(("localhost", 5001))
    server.listen(5)
    print("=" * 40)
    print("   File Server running on port 5001")
    print("=" * 40)

    while True:
        conn, address = server.accept()
        thread = threading.Thread(target=handle_client, args=(conn, address))
        thread.daemon = True
        thread.start()
        print(f"[ACTIVE CONNECTIONS] {threading.active_count() - 1}")

start_server()

