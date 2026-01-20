🔥 Personal Firewall using Python

A custom-built **Personal Firewall application** developed in Python that monitors active network connections and blocks traffic based on predefined rules such as suspicious IP addresses and ports.  
This project simulates **host-based firewall functionality** and aligns with **SOC / Blue-Team cybersecurity concepts**.

📌 Project Objective

The objective of this project is to:
- Monitor incoming and outgoing network connections
- Detect suspicious IP addresses and ports
- Block malicious traffic based on defined rules
- Log security events for analysis

🛠 Tools & Technologies

- **Python 3**
- **psutil** (network connection monitoring)
- **Windows / Linux**
- File-based rule engine

🧠 Key Cybersecurity Concepts

- Host-based Firewall
- Network Traffic Monitoring
- Rule-based Packet Filtering
- Logging & Alerting
- Blue-Team / SOC Fundamentals

📂 Project Structure

personal-firewall/
│
├── firewall.py # Main firewall logic
├── rules.txt # Blocking rules (IPs & Ports)
├── firewall.log # Security event logs
└── README.md

📜 Firewall Rules Format

BLOCK_IP 192.168.1.100
BLOCK_PORT 4444
BLOCK_IP → Blocks traffic from a specific IP address
BLOCK_PORT → Blocks traffic on a specific port

⚙️ Installation & Setup

1️⃣ Clone the Repository
git clone https://github.com/your-username/personal-firewall.git
cd personal-firewall

2️⃣ Create Virtual Environment (Recommended)
python -m venv venv

3️⃣ Activate Virtual Environment

Windows (PowerShell):
.\venv\Scripts\Activate.ps1

Windows (CMD):
venv\Scripts\activate

Linux / macOS:
source venv/bin/activate

4️⃣ Install Dependencies
pip install psutil

▶️ Running the Firewall
python firewall.py

You should see:
[+] Personal Firewall Started...

📊 Sample Output
[BLOCKED] IP 192.168.1.100
[BLOCKED] PORT 4444

📝 Log File Example (firewall.log)
2026-01-20 10:30:22 - BLOCKED IP: 192.168.1.100
2026-01-20 10:31:10 - BLOCKED PORT: 4444

🧪 Testing the Firewall

Try opening a connection to a blocked port

Add your local IP to rules.txt

Observe logs and terminal alerts

🔐 Security Use Cases

Personal system protection

SOC analyst training

Cybersecurity academic project

Network monitoring practice

Blue-team simulation

🚀 Future Enhancements

GUI-based dashboard

Real-time alerts

Integration with SIEM tools

Machine learning-based anomaly detection

Cloud deployment

📄 License

This project is for educational and ethical cybersecurity purposes only.
Do not use this tool for illegal or unauthorized activities.

👨‍💻 Author

@dishank12
Cybersecurity Enthusiast | SOC & Blue-Team Learner
