# 🧰 JSON Formatter Tool

**JSON Formatter Tool** is a lightweight Python utility designed to clean and beautify multiple JSON files in bulk. Whether you're working with messy data exports or preparing files for easier inspection, this script helps you format your JSON content with consistent indentation and structure.

---

## ✨ Features

- ✅ Batch processing of `.json` files from a folder  
- 📁 Automatic creation of output directory  
- 🛡️ Error handling for malformed JSON files  
- 🌐 UTF-8 encoding support  
- 🧩 Easy to customize and extend for your own workflows  

---

## 📦 Installation


Clone the repository to your local machine:

```bash
git clone https://github.com/KaibutsuDev/json-formatter-tool.git
cd json-formatter-tool
```

---

## 🚀 Usage

- 1 - Place your .json files inside the not_formatted/ folder.
- 2 - Run the script:

```bash
python format_json.py
```

---

## ✏️ Example

Input file (not_formatted/example.json):

```json
{"name":"Alice","age":30,"city":"New York"}
```

Output file (formatted/example.json):

```json
{
    "name": "Alice",
    "age": 30,
    "city": "New York"
}
```

---

## 🛠️ Customization

You can easily modify the folder names or add additional processing steps (e.g., filtering keys, validating schemas) by editing the script.