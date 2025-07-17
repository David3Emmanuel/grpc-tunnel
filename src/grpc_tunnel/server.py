import subprocess
import tempfile
import os
from pyngrok import ngrok

def clone_repo(repo_url, dest):
    subprocess.run(["git", "clone", repo_url, dest], check=True)

def launch_server(repo_url, entry):
    with tempfile.TemporaryDirectory() as temp_dir:
        clone_repo(repo_url, temp_dir)
        os.chdir(temp_dir)

        public_url = ngrok.connect("50051", "tcp")
        print(f"Server running on {public_url}")

        subprocess.run(["python", entry])