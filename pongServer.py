# =================================================================================================
# Contributing Authors:	    Devon Brooks, Milo Stratton
# Email Addresses:          Dabr281@uky.edu, mgst258@uky.edu
# Date:                     11/30/2026
# Purpose:                  This file hosts the server side of pong. It accepts connections from two clients, updates gamedata based on the left players game, and sends the updated data back to the clients.
# Misc:                     <Not Required.  Anything else you might want to include>
# =================================================================================================

import socket
import threading
import json

# Use this file to write your server logic
# You will need to support at least two clients
# You will need to keep track of where on the screen (x,y coordinates) each paddle is, the score 
# for each player and where the ball is, and relay that to each client
# I suggest you use the sync variable in pongClient.py to determine how out of sync your two
# clients are and take actions to resync the games

Host = "0.0.0.0"
PORT = 5555

# Create TCP server socket
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((Host, PORT))
server.listen(2)

print("Pong server started!")
print("Waiting for players. . .")

players = {}

#game initial state
gameState = {
    "leftPaddleY": {"x": 10, "y": 215},
    "rightPaddleY": {"x": 620, "y": 215},
    "ballX": 320,
    "ballY": 240,
    "lScore": 0,
    "rScore": 0
}

#threading lock to prevent thread conflicts
lock = threading.Lock()

def handle_client(player_id, conn):
    # Author: Devon Brooks, Milo Stratton
    
    # Purpose: handle_client handles the connection between the server and a client. It receives the data through the TCP connection, updates the game state based on the left
    # players game and sends the updated state to both players. If there are any errors it does not accept data and disconnects the player.
    
    # Pre: clients are connected to the server gamestate data has been initialized
    
    # Post: Connection is closed and the player is removed from the players list

    global gameState

    buffer = ""

    # 
    while True:
        try:
            # attempt to recieve data, decode it, and add it to the buffer
            data = conn.recv(1024)

            if not data:
                break

            buffer += data.decode("utf-8")

            # process each message in the buffer, which are separated by newlines
            while "\n" in buffer:
                message, buffer = buffer.split("\n", 1)

                if not message.strip():
                    continue

                update = json.loads(message)

                with lock:
                    if player_id == "left":
                        gameState["leftPaddleY"]["y"] = update["PaddleY"]

                        gameState["ballX"] = update["ballX"]
                        gameState["ballY"] = update["ballY"]
                        gameState["lScore"] = update["lScore"]
                        gameState["rScore"] = update["rScore"]

                    else:
                        gameState["rightPaddleY"]["y"] = update["PaddleY"]

                response = json.dumps(gameState) + "\n"

                # send the updated game state to both players
                for pid, pconn in players.items():
                    try:
                        pconn.sendall(response.encode("utf-8"))
                    except OSError:
                        print(f"Could not send update to {pid}")

        # print an error message if there is an issue
        except (ConnectionError, OSError, json.JSONDecodeError, KeyError) as e:
            print(f"Error with player {player_id}: {e}")
            break

    # disconnect the player and remove them from the players list
    with lock:
        players.pop(player_id, None)
    
    conn.close()
    del players[player_id]
    print(f"Player {player_id} disconnected.")

# Wait for players and assign paddle
while len(players) < 2:

    conn, addr = server.accept()

    player_id = "left" if "left" not in players else "right"

    players[player_id] = conn

    print(f"Player {player_id} connected from {addr}")

print("Both players connected!")

# start game and thread for both players
for player_id, conn in players.items():
    conn.sendall(player_id.encode("utf-8") + b"\n")

for player_id, conn in players.items():
    thread = threading.Thread(
        target=handle_client, 
        args=(player_id, conn)
    )

    thread.start()
    print(f"Started thread for player {player_id}.")

    