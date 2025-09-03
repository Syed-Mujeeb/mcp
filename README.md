# 💻 MCP Setup & Usage Guide

## 📦 1. Install Dependencies

Before running the MCP application, install all required Python packages:

```bash
pip install -r mcp_server/requirements.txt
````

---

## 🚀 2. Run MCP (Serverless Mode)

> ℹ️ **Tip:** Make sure you have [AWS SAM CLI](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/install-sam-cli.html) installed if you're using the serverless mode.

Use AWS SAM to run MCP locally in a serverless environment:

```bash
sam build
sam local start-api --port 8000
```

This starts the API locally on port **8000**.

---

## 🖥️ 3. Run MCP (Server Mode)

Alternatively, run MCP as a traditional Python server:

```bash
python server.py
```

---

## 🔗 4. Connect to MCP

Once the server (or serverless API) is running, use the client to connect:

```bash
python client.py
```

---

## ❌ 5. Free Up Port 8000 (If Needed)

If port **8000** is in use or stuck, you can kill the process using it:

```bash
sudo kill -9 $(sudo lsof -t -i:8000)
```

---