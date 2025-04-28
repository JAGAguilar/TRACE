# TRACE System – Fullstack Reconnaissance Platform

TRACE (Targeted Reconnaissance for Advanced Content Exploitation) is a fullstack platform for automated web application scanning, crawling, and testing. It integrates Python-based backend modules with a SvelteKit frontend dashboard for seamless reconnaissance.

## Features

- **Crawler Module**: Recursively crawls websites, building a URL tree and storing HTTP response data.
  - Configurable depth, delays, and user-agent headers.
- **ML Credential Generator**: Uses NLP to generate realistic username/password pairs from scraped content.
  - Web scraper extracts text; MDP model simulates password patterns.
- **Fuzzer Module**: Sends parameterized HTTP requests to detect vulnerabilities.
  - Supports GET, POST, PUT methods and custom wordlists.
- **Brute Force Engine**: Tests credentials against login endpoints.
  - Customizable form fields; tracks success/failure metrics.
- **SvelteKit Dashboard**: Reactive UI for configuring scans, uploading wordlists, and viewing real-time results.

## Project Structure
CS4311_TRACE_Beta_Spring2025/
├── backend/                # Python backend modules (crawler, fuzzer, etc.)
├── src/                    # SvelteKit frontend code
├── venv/                   # Python virtual environment
├── create_env.py           # Creates virtual environment
├── setup.py                # Installs Python dependencies
├── run.py                  # Starts backend server
├── requirements.txt        # Python dependencies
├── package.json            # Node.js dependencies for frontend
└── README.md               # Project documentation

## Prerequisites

- Kali Linux VM (default credentials: `kali:kali`)
- Python 3.8+
- Node.js 16+ (via NodeSource)
- npm 8+
- Neo4j (for data storage)
- Git
- SSH key configured for GitHub

## Installation

Follow these steps to set up TRACE on a Kali Linux virtual machine, assuming the repository is already cloned:
   
1. **Set Up Python Environment**
    Create and activate a virtual environment, then install dependencies:
    python3 create_env.py
    source venv/bin/activate
    python3 setup.py
    If requirements.txt exists, install dependencies:
    pip install -r requirements.txt
    Note: Expected dependencies include requests, beautifulsoup4, nltk, and neo4j. Update requirements.txt if needed.
2. **Install Neo4j**
    Configure the Neo4j repository and install:
    wget -O - https://debian.neo4j.com/neotechnology.gpg.key | sudo apt-key add -
    echo 'deb [signed-by=/usr/share/keyrings/neo4j.gpg] https://debian.neo4j.com stable latest' | sudo tee /etc/apt/sources.list.d/neo4j.list
    sudo apt update
    sudo apt install -y neo4j
    sudo neo4j start
    Verify Neo4j is running:
    sudo neo4j status
3. **Launch the Application**
    Start the backend and frontend in separate terminals:

# Terminal 1: Start backend
source venv/bin/activate
python3 run.py
# Terminal 2: Start frontend
npm run dev
Access the dashboard at http://localhost:5173.
## Usage

1. Open `http://localhost:5173` in a browser.
2. **Configure a Scan**:
   - Enter a target URL (e.g., `http://example.com`).
   - Set crawler options (depth: 3, delay: 1s).
   - Upload a wordlist for fuzzing (e.g., `wordlist.txt`).
3. **Run Modules**:
   - Crawler: Map the site’s structure.
   - ML Generator: Create credential pairs.
   - Fuzzer: Test endpoints for vulnerabilities.
   - Brute Force: Attempt logins on forms.
4. **View Results**:
   - Monitor real-time logs in the dashboard.
   - Review vulnerabilities or successful logins in result tables.

## Troubleshooting

- **Neo4j Not Starting**:
  - Verify installation: `sudo neo4j status`.
  - Check logs: `cat /var/log/neo4j/neo4j.log`.
  - Ensure port 7474 is free: `netstat -tuln | grep 7474`.
- **Python Errors**:
  - Ensure `venv` is activated: `source venv/bin/activate`.
  - Install missing packages: `pip install <package>`.
- **Frontend Not Loading**:
  - Confirm `npm run dev` is running.
  - Check `http://localhost:5173` in a browser.
- **Node.js Issues**:
  - Verify `node -v` returns v16+. Reinstall if needed.

## Development Status

- **Backend**: All modules (Crawler, ML Generator, Fuzzer, Brute Force) are functional.
- **Frontend**: SvelteKit dashboard is fully integrated with backend APIs.
- **Status**: Fully operational with real-time logs and visualizations.

## Contributing

1. Fork the repository.
2. Create a feature branch (`git checkout -b feature/your-feature`).
3. Commit changes (`git commit -m "Add your feature"`).
4. Push to the branch (`git push origin feature/your-feature`).
5. Open a pull request.
