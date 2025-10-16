🧩 Simple Encoding & Decoding Demonstration (Base64 & Hex)

This Python script demonstrates how Base64 and Hexadecimal encoding techniques work — two common methods used to obfuscate data in malware analysis and digital forensics.
It takes a sample string, encodes it into both Base64 and Hex, and then decodes them back to the original text.
Such encoding methods are often used by malware authors to hide payloads, URLs, or strings in binary files, scripts, or network communications.

🔍 Features

Encodes a plain text string into Base64 and Hexadecimal formats.
Decodes both formats back to the original readable text.
Demonstrates how simple obfuscation can be implemented and reversed.
Serves as an educational example for understanding string encoding in malware analysis.

⚙️ Usage
python encode_decode_demo.py

🧠 Educational Context

In malware analysis, Base64 and Hex encodings are frequently encountered:
Used to conceal command strings, URLs, or PowerShell scripts.
Can bypass basic signature-based detections.
Understanding these encodings is key for reverse engineering and de-obfuscation.

🪶 Author
Developed for learning and demonstration purposes in malware analysis and reverse engineering.
