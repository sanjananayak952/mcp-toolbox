import subprocess
import sys
import os

port = 8000

SERVER_PATH = r"C:\Users\Shaurya KulBhragoo\OneDrive - Xebia\mcp_toolbox\server.py"

def kill_server():
    # Kill the port if running
    kill_cmd = f'for /f "tokens=5" %a in (\'netstat -aon ^| findstr :{port} ^| findstr /V " 0$"\') do taskkill /F /PID %a'
    subprocess.run(kill_cmd, shell=True)

    # Start server
    subprocess.Popen([sys.executable, SERVER_PATH], shell=True)

kill_server()