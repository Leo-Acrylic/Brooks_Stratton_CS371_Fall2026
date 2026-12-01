Contact Info
============

Group Members & Email Addresses:

    Devon Brooks, Dabr281@uky.edu
    Milo Stratton, Mgst258@uky.edu

Versioning
==========

Github Link: https://github.com/Leo-Acrylic/Brooks_Stratton_CS371_Fall2026.git

General Info
============
This file describes how to install/run your program and anything else you think the user should know

Install Instructions
====================

Download the project repository onto both computers:
https://github.com/Leo-Acrylic/Brooks_Stratton_CS371_Fall2026.git

Run the following line to install the required libraries for this project:

`pip3 install -r requirements.txt`

Running the Game
================
1. Starting the server
On the host computer, open a terminal in the project directory and run:
python pongServer.py
Leave this open the entire time the game is being played

2. Connect the players
On the host computer, open another terminal and run
python pongClient.py
Enter the host computer's IPV4 address and port 5555
You will be assigned the left paddle.

On the second computer, open a terminal and run
python pongClient.py
Enter the host computer's IPV4 address and port 5555
You will be assigned the right paddle.

3. Play the game!
Once both players are connected the game will start. Use the arrow keys to move the paddle up and down.

Known Bugs
==========
- None

