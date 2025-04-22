import subprocess
import shutil
import platform
import os

FRONTEND_DIR = "FrontEnd"

def run_command(command, check=True, input=None, cwd=None, shell=False):
    """Helper function to run shell commands."""
    try:
        result = subprocess.run(command, check=check, capture_output=True, text=True, input=input, cwd=cwd, shell=shell)
        print(f"Ran: {' '.join(command)}")
        if result.stdout:
            print(result.stdout)
        if result.stderr:
            print(f"Error output:\n{result.stderr}")
        return result
    except subprocess.CalledProcessError as e:
        print(f"Error running command: {' '.join(command)}")
        print(f"Return code: {e.returncode}")
        print(f"Stdout: {e.stdout}")
        print(f"Stderr: {e.stderr}")
        exit(1)
    except FileNotFoundError as e:
        print(f"Error: Command not found: {e.filename}. Make sure it's in your PATH.")
        exit(1)

def install_npm():
    print("\nChecking and installing Node.js and npm...")
    if shutil.which("npm"):
        print("npm already installed.")
        return

    system = platform.system()
    if system == "Linux":
        if shutil.which("apt-get"):
            print("Attempting Node.js and npm installation via APT...")
            try:
                run_command(["sudo", "apt-get", "update"])
                run_command(["sudo", "apt-get", "install", "-y", "nodejs"])
                run_command(["sudo", "apt-get", "install", "-y", "npm"])
                print("Node.js and npm installed via APT.")
            except Exception as e:
                print(f"Warning: Failed to install Node.js and npm via APT: {e}")
                print("Please install Node.js and npm manually.")
        else:
            print("Warning: No suitable package manager found for this Linux distribution to install Node.js and npm automatically.")
            print("Please install Node.js and npm manually.")
    elif system == "Darwin":
        if shutil.which("brew"):
            print("Attempting Node.js and npm installation via Homebrew...")
            try:
                run_command(["brew", "install", "node"])
                print("Node.js and npm installed via Homebrew.")
            except Exception as e:
                print(f"Warning: Failed to install Node.js and npm via Homebrew: {e}")
                print("Please install Node.js and npm manually.")
        else:
            print("Warning: Homebrew not found. Please install Node.js and npm manually.")
            print("Please install Node.js and npm manually.")
    elif system == "Windows":
        print("Windows detected. Automatic Node.js and npm installation is not directly supported by this script.")
        print("Please download and install Node.js from the official website.")
    else:
        print(f"Unsupported operating system: {system}. Please install Node.js and npm manually.")

def install_node_dependencies():
    print("\nInstalling Node dependencies...")
    if os.path.isdir(FRONTEND_DIR):
        print(f"Changing directory to: {FRONTEND_DIR}")
        run_command(["npm", "install"], cwd=FRONTEND_DIR)
        print("Node dependencies installed.")
    else:
        print(f"Warning: Directory '{FRONTEND_DIR}' not found. Skipping Node dependency installation.")

def install_python_dependencies():
    print("\nInstalling Python dependencies...")
    if os.path.exists("requirements.txt"):
        pip_path = os.path.join("venv", "bin", "pip")
        if not os.path.exists(pip_path):
            print("Error: pip not found in venv. Did you create the virtual environment?")
            return
        run_command([pip_path, "install", "-r", "requirements.txt"])
        print("Python dependencies installed.")
    else:
        print("Warning: requirements.txt not found. Skipping Python dependency installation.")

def install_neo4j():
    print("\nSetting up Neo4j...")
    print("Automatic Neo4j installation is not fully reliable on Kali Linux due to potential systemd and dependency issues.")
    print("Please follow these steps to install Neo4j manually:")
    print("1.  Download the Neo4j Debian package from the official website: https://neo4j.com/download-center/#releases")
    print("2.  Install the package using dpkg:")
    print("    `sudo dpkg -i <neo4j_package_name>.deb`")
    print("3.  Fix any dependency issues (if any):")
    print("    `sudo apt-get -f install`")
    print("4.  Start the Neo4j service:")
    print("    `sudo systemctl start neo4j`")
    print("5.  Enable the Neo4j service to start on boot:")
    print("    `sudo systemctl enable neo4j`")

def main():
    print("Starting TRACE dependencies installation...")
    install_npm()
    install_node_dependencies()
    install_python_dependencies()
    install_neo4j()
    print("\nTRACE dependencies installation complete!")

if __name__ == "__main__":
    main()