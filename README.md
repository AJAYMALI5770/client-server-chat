# TCP Client-Server Chat

A small Python TCP chat application. The client sends messages to the server, and the server replies to each message. The server handles one client and closes the chat after three exchanges.

## Requirements

- Python 3
- No third-party packages

## Run the application

Open two terminals in the project directory.

In the first terminal, start the server:

```powershell
python server.py
```

In the second terminal, start the client:

```powershell
python client.py
```

Enter a message each time the client prompts you. After three messages, the client and server disconnect.

By default, both programs use `127.0.0.1:5000`, so they communicate on the same computer. To change the number of exchanges or the connection address, update the corresponding constants in both `client.py` and `server.py` so their settings match.

## Project files

- `client.py` — connects to the server, sends messages, and displays replies.
- `server.py` — accepts one client, prints received messages, and sends replies.
- `Assignment1_Client_Server_Chat.pdf` — assignment brief.
