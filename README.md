# Python File Server

A socket-based file server I built as part of Zoho SETU training.
Clients can connect, login, and manage files on the server remotely.

## What it does
- Register and login with password hashing (SHA-256)
- Session tokens so you don't need to send password every time
- Upload, download, list and delete files over the network
- Handles multiple clients at the same time using threading

## Files
- `server.py` — main server, listens for client connections
- `client.py` — client side, sends commands to server
- `auth.py` — handles login, registration, tokens
- `file_handler.py` — all file operations (read/write/delete/list)
- `users.json` — where registered users are stored
- `storage/` — uploaded files go here

# How to run:

**Step 1 - Start the server!**
(Server will print "File Server running on port 5001" and wait).

**Step 2 - Connect a client (open a new terminal):**

## Commands
| Command | What it does |
|---------|-------------|
| `REGISTER username password` | create a new account |
| `LOGIN username password` | login to your account |
| `LIST` | see all files stored on server |
| `UPLOAD filename` | send a file from your computer to server |
| `DOWNLOAD filename` | get a file from server to your computer |
| `DELETE filename` | delete a file from server |
| `LOGOUT` | end your session |

## Example session
Enter command: REGISTER khushi jungkook1997

Server: User 'khushi' registered successfully!

Enter command: LOGIN khushi jungkook1997

Server: Welcome, khushi!

Enter command: UPLOAD notes.txt

Server: Binary file written successfully.

Enter command: LIST

Server: ['notes.txt']

Enter command: DOWNLOAD notes.txt

File saved as 'downloaded_notes.txt'

Enter command: LOGOUT

Server: Logged out successfully.

## What I learned building this:
- How TCP sockets work and how data flows between client and server.
- Why we need to send file size before file data (so receiver knows when to stop).
- Password hashing - why plain text passwords are dangerous.
- Threading - how servers handle multiple clients without freezing.
- Error handling - a good server never crashes, it sends error messages instead.

## Tech used:
- Python 3
- `socket` — networking
- `threading` — multiple clients
- `hashlib` — SHA-256 password hashing
- `secrets` — secure random token generation
- `json` — storing user data
- `os` — file and folder operations
