# App Setup Guide

## 1. Install Requirements

Before running the app, make sure Python is installed on your system.

Open Command Prompt in the project folder and install all dependencies using:

```bash id="m91ks2"
pip install -r requirements.txt
```

This will install all required packages from the `requirements.txt` file.

---

## 2. Start the Application

After installing dependencies:

1. Locate the `start.cmd` file inside the project folder.
2. Double-click `start.cmd` to launch the application.
3. Wait for the server to initialize.

---

## 3. Open the Application

Once the server starts:

1. Open your web browser.
2. Visit:

```text id="d7nq1c"
http://localhost:5000
```

3. The app dashboard will open locally in your browser.

---

## 4. Add Training Data

The AI reply system works using natural language training data.

1. Open the training section inside the app.
2. Add responses in simple natural language format.

Example:

```text id="w4zq6p"
User: What are your business hours?
Reply: We are open from 9 AM to 8 PM every day.

User: Do you provide delivery?
Reply: Yes, we provide delivery within selected locations.
```

3. Save the training data.
4. Restart the app if required to apply updates.

---

## 5. Connect WhatsApp

To connect WhatsApp with the system:

1. Open the dashboard at `localhost:5000`.

2. A WhatsApp QR image will appear.

3. Open WhatsApp on your phone.

4. Go to:

   **WhatsApp → Linked Devices → Link a Device**

5. Scan the QR image shown by the application.

6. Wait for successful connection.

Once connected, the system will automatically receive messages and generate replies based on trained data using the MiniMax 2.5 AI model.

---

## Workflow

1. Install requirements
2. Run `start.cmd`
3. Open `localhost:5000`
4. Add training data
5. Scan WhatsApp QR
6. Start automated messaging
