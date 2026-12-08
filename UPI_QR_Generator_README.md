<div align="center">

# 📱 UPI QR Generator
### Create a payment QR code with Python

**A simple desktop application concept for generating UPI payment QR codes from user-provided details.**

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Tkinter](https://img.shields.io/badge/Tkinter-GUI-8B5CF6?style=for-the-badge)
![QRCode](https://img.shields.io/badge/QR%20Code-Generator-111827?style=for-the-badge)

</div>

---

## 🌟 About the Project

UPI QR Generator is a Python desktop application built to explore GUI development and QR-code generation.

The user can enter details such as a name, UPI ID and amount. The application uses those details to generate a QR code that can be scanned by a compatible UPI app.

## 🎯 Project Objectives

- Practice Python programming.
- Build a desktop interface using Tkinter.
- Understand how QR codes are generated.
- Work with user input from a GUI.
- Explore image handling with Pillow.

## ✨ Main Inputs

| Input | Description |
|---|---|
| Name | Name entered by the user |
| UPI ID | UPI identifier entered by the user |
| Amount | Payment amount entered by the user |

## 🧭 How It Works

```mermaid
flowchart TD
    A["🚀 Launch application"] --> B["🖥️ Display Tkinter window"]
    B --> C["✍️ Enter name"]
    C --> D["🏷️ Enter UPI ID"]
    D --> E["💰 Enter amount"]
    E --> F["🔎 Validate input"]
    F --> G{"Are details valid?"}
    G -- "No" --> H["⚠️ Show input message"]
    H --> C
    G -- "Yes" --> I["🔗 Prepare UPI payment data"]
    I --> J["🔳 Generate QR code"]
    J --> K["🖼️ Display or save QR image"]
```

## 🧰 Technology Stack

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Tkinter | Desktop graphical interface |
| `qrcode` | QR-code generation |
| Pillow (PIL) | Image processing and display |

## 📁 Project Structure

A simple way to organize the project:

```text
UPI_QR_Generator/
├── main.py
├── README.md
└── requirements.txt
```

*Your actual filenames may differ; keep this section aligned with the files in your repository.*

## ⚙️ Setup

1. Install Python.
2. Clone your repository:

   ```bash
   git clone https://github.com/saanvi-tech07/UPI_QR_Generator.git
   cd UPI_QR_Generator
   ```

3. Install the libraries used by the application:

   ```bash
   pip install qrcode[pil] Pillow
   ```

4. Run the Python file that contains your Tkinter application:

   ```bash
   python main.py
   ```

*If your main Python file has a different name, replace `main.py` with that filename.*

## 🔍 Example User Journey

```mermaid
sequenceDiagram
    actor User
    participant App as Tkinter App
    participant QR as QR Generator
    User->>App: Enter name, UPI ID and amount
    User->>App: Select Generate
    App->>App: Check entered details
    App->>QR: Send payment data
    QR-->>App: Return QR image
    App-->>User: Display generated QR code
```

## 📚 What I'm Learning

- Creating desktop applications with Tkinter.
- Collecting and validating user input.
- Using Python packages.
- Generating and displaying QR-code images.
- Organizing a small Python project.

## 🔐 Important Usage Note

This project generates a QR code from the details entered by the user. Always verify the displayed UPI ID and amount before making a payment. Generating a QR code does not itself process or confirm a payment.

## 🛣️ Possible Improvements

- Add stronger input validation.
- Improve the interface layout.
- Add an option to save the generated QR image.
- Show a clear preview of the payment details.
- Add user-friendly error messages.

## 👩‍💻 Project Status

A personal Python learning project focused on GUI programming and QR-code generation.

<div align="center">

**Small ideas. Practical Python. Continuous learning.** 💜

</div>
