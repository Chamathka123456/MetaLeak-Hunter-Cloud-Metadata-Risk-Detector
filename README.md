# 🛡️ MetaGuard – Cloud Metadata Exposure Auditor

MetaGuard is a cybersecurity auditing tool designed to identify unintended exposure of cloud instance metadata services across local systems, containers, and virtualized environments.

Cloud metadata services are frequently targeted during real-world attacks to obtain credentials, tokens, or configuration details. MetaGuard focuses on **detecting risk**, not exploiting it, making it suitable for ethical security research, blue-team assessments, and gray-hat learning.

---

## 🚀 Features

- Detects accessible cloud metadata endpoints
- Supports common cloud platforms:
  - AWS
  - Microsoft Azure
  - Google Cloud Platform (GCP)
- Identifies misconfigurations that could lead to:
  - Credential exposure
  - Privilege escalation
  - Lateral movement
- Lightweight and OS-independent
- Designed for ethical and defensive security testing

---

## 🎯 Use Cases

- Cloud security audits
- Container security assessments
- Red team reconnaissance (ethical)
- Blue team misconfiguration detection
- Learning modern cloud attack surfaces

---

## 🖥️ Supported Platforms

- Kali Linux
- Ubuntu / Debian
- Termux (Android)
- Windows
- macOS

---

## ⚙️ Installation

Clone the repository or download the ZIP file, then install dependencies:
▶️ Usage

Run the auditor using:

python auditor/main.py


The tool will check for exposed cloud metadata endpoints and report potential risks.
```bash
pip install -r requirements.txt
