# 🚀 MCP Project

A **Model Context Protocol (MCP)** based project that integrates Claude AI with a Python backend and multiple MCP tools.  
This system allows users to interact with AI using **natural human prompts** instead of writing complex queries manually.

---

## 📖 Table of Contents
- [Overview](#overview)
- [Features](#features)
- [Tech Stack](#tech-stack)
- [Installation](#installation)
- [Usage](#usage)
- [Project Structure](#project-structure)
- [Contributing](#contributing)
- [License](#license)

---

## 🔎 Overview
This project is built on the **MCP (Model Context Protocol)** framework and designed to:
- Connect **Claude AI** as the host.
- Integrate with a **Python backend** for processing.
- Utilize multiple **MCP tools** for query automation.
- Provide direct human-like interaction, eliminating the need to write SQL or other manual queries.

---

## ✨ Features
- 🧠 Context-aware conversational AI powered by Claude.  
- ⚡ Integration with MCP tools for automation.  
- 🔗 Python backend for seamless execution.  
- 🗂️ Query-free system: interact naturally with data.  
- 📈 Scalable and extensible architecture.  

---

## 🛠 Tech Stack
- **Language**: Python  
- **AI Host**: Claude AI  
- **Framework**: MCP (Model Context Protocol)  
- **Dependencies**: Listed in `uv.lock`  

---

## ⚙️ Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/your-username/mcp-project.git
   cd mcp-project
   ```

2. **Set up environment**
   ```bash
   python -m venv venv
   source venv/bin/activate   # On Linux/Mac
   venv\Scripts\activate      # On Windows
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```
   *(You can generate `requirements.txt` from `uv.lock` if needed)*

4. **Set environment variables**  
   Create a `.env` file and add required API keys (e.g., Claude, MCP tools).

---

## ▶️ Usage
Run the project with:
```bash
python app.py
```

Interact with the system by giving **human-readable prompts**.  
Example:
```
"Show me all employees who joined after 2020 and have salary greater than 50k."
```
The system will automatically interpret and fetch results.

---

## 📂 Project Structure
```
mcp-project/
│-- app.py              # Main application
│-- mongos.py           # Database/connection file (example)
│-- requirements.txt    # Dependencies
│-- uv.lock             # Dependency lock file
│-- .python-version     # Python version info
│-- .env                # Environment variables (not shared)
│-- README.md           # Documentation
```

---

## 🤝 Contributing
Contributions are welcome!  
1. Fork the repo  
2. Create a new branch (`feature-xyz`)  
3. Commit your changes  
4. Push and open a PR  

---

## 📜 License
This project is licensed under the **MIT License**.  
See [LICENSE](LICENSE) file for details.
