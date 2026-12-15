---

# ADP (AI-Data-Protocol)
### *Transforming Thought into Structured Data*

[![License: MIT](https://img.shields. much.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

## 🚀 Vision
**"Bridging the gap between human intent and machine-ready data."**

## ✨ Key Features
"Stop struggling with messy LLM outputs and fragile JSON parsing. This protocol provides a robust, tag-based framework to decouple instructions from data, enabling seamless integration between LLMs and your existing workflows (Python, Excel, Databases)." 

🚀 Ready-to-use Python Parser Included
Don't reinvent the wheel. I have included a lightweight, high-performance Python parser that allows you to:

Convert the custom format into native Python dictionaries or lists instantly.
Integrate seamlessly with your existing data pipelines (Pand_as, SQL, etc.).
Handle edge cases and malformed lines gracefully without crashing the entire process.

In the era of LLMs, we face a new bottleneck: the friction between unstructured human thought and rigid machine-readable formats. Traditional formats like JSON or CSV often fail when handled by probabilistic models due to escaping errors, delimiter collisions, or structural inconsistencies.

**ADP (AI-Data-Protocol)** is designed to eliminate this friction. It provides a resilient, "escape-free," and highly intuitive protocol that allows anyone to transform messy intentions into robust, structured data using local LLMs. 

We don'    *   **Minimal Friction**: No complex escaping, no tedious formatting.
    *   **High Reliability**: A design that embraces the nature of LLMs while enforcing strict structural integrity.
    *   **Human-Cent_Centric**: Built for real-world workflows where humans verify and machines process.

---

### 🛡️ Escape-Free Parsing (Field-Count Based)
Forget about backslashes and quotes. ADP uses a field-count based parsing mechanism. As long as the number of fields is predefined, the last column can contain any character—including delimiters—without breaking the structure.

### 👁️ Visual Verification with DataGrifView Reader
Don't guess if your data is correct. Our companion tool, **DataGrifView Reader**, provides instant visual feedback. If a row violates the protocol, it changes color, allowing for immediate manual correction.

### 🧩 Ultra-Lightweight & Local-First
Designed to work seamlessly with local LLM runners like **Ollama**. Optimized for low-latency, high-privacy workflows that keep your data within your environment.

---

## ⚡ Quick Start Guide

Get up and running in minutes.

### 1. Prepare Your Prompt
Use our template to define your requirements. You only need to modify three parameters: `CONDITION`, `FIELD`, and `SPLITER`.

```text
# Example Prompt Template
[[@H]]CONTROL
[[@D]]|
[[@F]]COMMAND|CONDITION|OUTPUT_FORMAT|NEWLABEL
[[@R]]EXTRACT from EMPLOYEE_LIST|DEPT is "Dev" AND SKILL contains "Java"|NAME DEPT POSITION SKILL|EMPLOYEE_SELECT
[[@E]]

[[@H]]EMPLOYEE_LIST
... (Your Data) ...
[[@E]]
```

### 2. Execute via LLM
Input the prompt into your local LLM (e.g., Ollm via API mode).
* **Recommended Model**: `gemma4:e4b` or higher.
* **Recommended Setting**: `temperature: 0` (to ensure deterministic, structural accuracy).

### 3. Verify with Reader
Copy the LLM output and open it in the **DataGrifView Reader**.
* **Green/Normal**: Data is structurally sound.
* **Color Change**: Indicates a parsing anomaly. Correct it immediately in the editor.

### 4. Export to Excel
Once validated, export the data directly to Excel for immediate business use.

---

## 🛠️ Technical Architecture

| Layer | Component | Role |
| :--- | :--- | :--- |
| **Input** | Human Intent | Unstructured instructions or datasets. |
| **Engine** | LLM (Ollama) | Transforms intent into ADP-formatted blocks. |
| **Protocol** | **ADP** | Ensures structural integrity via Field-Count Parsing. |
| **Interface**| DataGrifView Reader | Provides visual validation and manual correction. |
| **Output** | Excel / DB | Final destination for structured, high-quality data. |

---

## 🤝 Contributing
This is a living project. We welcome contributions in the form of:
* New-format templates.
* Improved parsing logic.
* Community samples for specialized industries.

## 📄 License
MIT License. See `LICENSE` for details.