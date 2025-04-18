import subprocess
import shutil
import platform
import os

FRONTEND_DIR = "FrontEnd"

def run_command(command, check=True, input=None, cwd=None, shell=False):
    """Helper function to run shell commands with error checking, output, optional working directory, and shell execution."""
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
        # Attempt installation via apt (Debian/Ubuntu)
        if shutil.which("apt-get"):
            print("Attempting Node.js and npm installation via APT...")
            try:
                # Install Node.js (which includes npm)
                run_command(["sudo", "apt-get", "update"])
                run_command(["sudo", "apt-get", "install", "-y", "nodejs"])
                run_command(["sudo", "apt-get", "install", "-y", "npm"])
                print("Node.js and npm installed via APT.")
            except Exception as e:
                print(f"Warning: Failed to install Node.js and npm via APT: {e}")
                print("Please install Node.js and npm manually. Refer to the Node.js documentation: https://nodejs.org/en/download/package-manager/")
        else:
            print("Warning: No suitable package manager found for this Linux distribution to install Node.js and npm automatically.")
            print("Please install Node.js and npm manually. Refer to the Node.js documentation: https://nodejs.org/en/download/package-manager/")

    elif system == "Darwin":  # macOS
        # Attempt installation via Homebrew
        if shutil.which("brew"):
            print("Attempting Node.js and npm installation via Homebrew...")
            try:
                run_command(["brew", "install", "node"])  # Homebrew installs both node and npm
                print("Node.js and npm installed via Homebrew.")
            except Exception as e:
                print(f"Warning: Failed to install Node.js and npm via Homebrew: {e}")
                print("Please install Node.js and npm manually. Refer to the Node.js documentation: https://nodejs.org/")
        else:
            print("Warning: Homebrew not found. Please install Node.js and npm manually. Refer to the Node.js documentation: https://nodejs.org/")

    elif system == "Windows":
        print("Windows detected. Automatic Node.js and npm installation is not directly supported by this script.")
        print("Please download and install Node.js from the official website: https://nodejs.org/")

    else:
        print(f"Unsupported operating system: {system}. Please install Node.js and npm manually.")
        print("Refer to the Node.js documentation for installation instructions: https://nodejs.org/")

def create_virtual_environment():
    print("\nCreating Python virtual environment...")
    if not os.path.exists("venv"):
        run_command(["python3", "-m", "venv", "venv"])
        print("Virtual environment created in 'venv' directory.")
    else:
        print("Virtual environment 'venv' already exists.")

def activate_virtual_environment():
    system = platform.system()
    activate_script = ""
    if system == "Linux" or system == "Darwin":
        activate_script = "source venv/bin/activate"
    elif system == "Windows":
        activate_script = "venv\\Scripts\\activate"

    if activate_script:
        print("\nActivating virtual environment...")
        print(f"Please run the following command in your terminal to activate the environment:")
        print(f"`{activate_script}`")
        print("You need to activate the virtual environment in your terminal session for subsequent Python commands to use it.")
    else:
        print(f"Warning: Could not determine activation command for {system}. Please activate the virtual environment manually.")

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
        # Assuming the script is run from the project root, where 'venv' and 'requirements.txt' are.
        # The virtual environment needs to be activated in the current shell for this to use it.
        run_command(["pip", "install", "-r", "requirements.txt"])
        print("Python dependencies installed.")
    else:
        print("Warning: requirements.txt not found. Skipping Python dependency installation.")

def install_neo4j():
    print("\nSetting up Neo4j...")
    if shutil.which("neo4j"):
        print("Neo4j already found in PATH.")
        return

    system = platform.system()
    print(f"Detected operating system: {system}")

    if system == "Linux":
        # Attempt Debian-based installation
        if shutil.which("apt-get"):
            print("Attempting Neo4j installation via APT (Debian/Ubuntu)...")
            run_command(["wget", "-O", "-", "https://debian.neo4j.com/neotechnology.gpg.key"], stdout=subprocess.PIPE)
            run_command(["sudo", "apt-key", "add", "-"], input=subprocess.PIPE.read().encode())
            run_command(["sudo", "tee", "/etc/apt/sources.list.d/neo4j.list"], input=b"deb https://debian.neo4j.com stable 5\n")
            run_command(["sudo", "apt", "update"])
            run_command(["sudo", "apt", "install", "-y", "neo4j"])
            print("Neo4j installed via APT.")
            return
        # Add support for other Linux distributions (e.g., using yum for Fedora/CentOS) here if needed
        else:
            print("Warning: No suitable package manager found for this Linux distribution. Please install Neo4j manually.")
            print("Refer to the Neo4j documentation for installation instructions: https://neo4j.com/docs/operations-manual/current/installation/")

    elif system == "Darwin":
        # Attempt macOS installation using Homebrew
        if shutil.which("brew"):
            print("Attempting Neo4j installation via Homebrew (macOS)...")
            run_command(["brew", "update"])
            run_command(["brew", "install", "neo4j"])
            print("Neo4j installed via Homebrew.")
            return
        else:
            print("Warning: Homebrew not found. Please install Neo4j manually.")
            print("Refer to the Neo4j documentation for installation instructions: https://neo4j.com/docs/operations-manual/current/installation/")

    elif system == "Windows":
        print("Windows detected. Automatic Neo4j installation is not directly supported by this script.")
        print("Please download and install Neo4j Desktop from the official website: https://neo4j.com/download-center/#desktop")
        print("Or follow the manual installation instructions: https://neo4j.com/docs/operations-manual/current/installation/")

    else:
        print(f"Unsupported operating system: {system}. Please install Neo4j manually.")
        print("Refer to the Neo4j documentation for installation instructions: https://neo4j.com/docs/operations-manual/current/installation/")

def start_neo4j_service():
    print("\nStarting Neo4j service...")
    system = platform.system()
    if system == "Linux":
        if shutil.which("systemctl"):
            run_command(["sudo", "systemctl", "start", "neo4j"])
            run_command(["sudo", "systemctl", "enable", "neo4j"])
            print("Neo4j service started and enabled.")
        elif shutil.which("service"):
            run_command(["sudo", "service", "neo4j", "start"])
            run_command(["sudo", "systemctl", "enable", "neo4j"]) # Try to enable anyway, might be a symlink
            print("Neo4j service started and enabled (using 'service' command).")
        else:
            print("Warning: Could not find 'systemctl' or 'service' to manage Neo4j. Please start the service manually.")
    elif system == "Darwin":
        # Neo4j installed via Homebrew can be started with:
        # brew services start neo4j
        if shutil.which("brew"):
            run_command(["brew", "services", "start", "neo4j"])
            print("Neo4j service started via Homebrew.")
        else:
            print("Warning: Neo4j service management via Homebrew not available. Please start the service manually.")
    elif system == "Windows":
        print("On Windows, Neo4j Desktop manages the server. Please start your Neo4j instance from the Neo4j Desktop application.")
    else:
        print("Warning: Could not automatically start Neo4j service. Please refer to the Neo4j documentation for instructions.")

def main():
    print("Starting TRACE setup...")
    create_virtual_environment()
    activate_virtual_environment()
    install_npm()  # Install npm before installing Node dependencies
    install_node_dependencies()
    install_python_dependencies()
    install_neo4j()
    start_neo4j_service()
    print("\nTRACE setup complete! You should now be able to run TRACE.")

if __name__ == "__main__":
    main()