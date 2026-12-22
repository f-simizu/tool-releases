# ADP (AI-Data-Protocol)
### *Transforming Thought into Structured Data*

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

## 🚀 Vision
**"Bridging the gap between human intent and machine-ready data."**

In the era of LLMs, we face a new bottleneck: the friction between unstructured human thought and rigid machine-readable formats. Traditional formats like JSON or CSV often fail when handled by probabilistic models due to escaping errors, delimiter collisions, or structural inconsistencies.

ADP (AI-Data-Protocol) is designed to eliminate this friction. It provides a resilient, "escape-free," and highly intuitive protocol that allows anyone to transform messy intentions into robust, structured data using local LLMs. 

Our core principles:
* **Minimal Friction**: No complex escaping, no tedious formatting.
* **High Reliability**: A design that embraces the nature of LLMs while enforcing strict structural integrity.
* **Human-Centric**: Built for real-world workflows where humans verify and machines process.

---

## ✨ Key Features

### 🛡️ Escape-Free Parsing (Field-Count Based)
Forget about backslashes and quotes. ADP uses a field-count based parsing mechanism. As long as the number of fields is predefined, the last column can contain any character—including delimiters—without breaking the structure. 
Note: Intermediate fields must not contain the delimiter to ensure parsing integrity.

### 👁️ Visual Verification with DataGrifView Reader
Don't guess if your data is correct. Our companion tool, **DataGrifView Reader**, provides instant visual feedback. If a row violates the protocol, it changes color, allowing for immediate manual correction.

### 🧩 Ultra-Lightweight & Local-First
Designed to work seamlessly with local LLM runners like **Ollama**. Optimized for low-latency, high-privacy workflows that keep your data within your environment.

---

## 📖 Protocol Tag Definitions

The ADP template uses the following tags to define the structure:
* `[[@H]]`: Header (Defines the name of the data block)
* `[[@D]]`: Delimiter (Defines the character used to separate fields)
* `[[@F]]`: Field Structure (Defines the column names and order)
* `[[@R]]`: Rule (Defines the extraction logic and instructions)
* `[[@E]]`: End (Marks the end of a block)

---

## ⚡ Quick Start Guide

Get up and running in minutes.

### 1. Prepare Your Prompt
Use our template to define your requirements. You only need to modify three parameters: Delimiter, Field Structure, and Rule.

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
