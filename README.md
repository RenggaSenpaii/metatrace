# METATRACE

```text
███╗   ███╗███████╗████████╗ █████╗ ████████╗██████╗  █████╗  ██████╗███████╗
████╗ ████║██╔════╝╚══██╔══╝██╔══██╗╚══██╔══╝██╔══██╗██╔══██╗██╔════╝██╔════╝
██╔████╔██║█████╗     ██║   ███████║   ██║   ██████╔╝███████║██║     █████╗
██║╚██╔╝██║██╔══╝     ██║   ██╔══██║   ██║   ██╔══██╗██╔══██║██║     ██╔══╝
██║ ╚═╝ ██║███████╗   ██║   ██║  ██║   ██║   ██║  ██║██║  ██║╚██████╗███████╗
╚═╝     ╚═╝╚══════╝   ╚═╝   ╚═╝  ╚═╝   ╚═╝   ╚═╝  ╚═╝╚═╝  ╚═╝ ╚═════╝╚══════╝
```

Digital Forensics Metadata & Artifact Analysis Toolkit

---

MetaTrace is a Python-based DFIR toolkit designed for metadata extraction, artifact analysis, IOC extraction, and forensic reporting.

The toolkit supports image metadata analysis, PDF/DOCX forensic metadata extraction, hash analysis, IOC scanning, and HTML forensic reporting.

---

# Features

- EXIF Metadata Parser
- GPS Metadata Detection
- PDF Metadata Parser
- DOCX Metadata Parser
- IOC Extractor
- File Hash Analyzer
- HTML Forensic Reports
- Rich Terminal Interface
- DFIR-Focused Workflow

---

# Supported Analysis

## Image Analysis

- Camera Information
- GPS Coordinates
- Timestamps
- EXIF Metadata

---

## PDF Analysis

- Author
- Creator
- Producer
- Creation Date
- Modified Date

---

## DOCX Analysis

- Author
- Last Modified By
- Created Date
- Modified Date
- Title Metadata

---

## IOC Extraction

- IP Address
- Domain
- Email
- URL

---

## Hash Analysis

- MD5
- SHA1
- SHA256

---

# Project Structure

```bash
metatrace/
│
├── cli.py
├── setup.py
├── requirements.txt
│
├── parsers/
│   ├── exif_parser.py
│   ├── pdf_parser.py
│   ├── docx_parser.py
│   ├── hash_parser.py
│   └── ioc_parser.py
│
├── reports/
│   └── html_report.py
│
└── samples/
```

---

# Installation

## Clone Repository

```bash
git clone https://github.com/RenggaSenpaii/metatrace.git
```

```bash
cd metatrace
```

---

## Create Virtual Environment

```bash
python3 -m venv venv
```

---

## Activate Virtual Environment

```bash
source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Requirements

```txt
rich
typer
pillow
exifread
pypdf
python-docx
```

---

# Usage

# EXIF / Image Metadata Analysis

```bash
python cli.py analyze image.jpg
```

---

# Generate EXIF HTML Report

```bash
python cli.py analyze image.jpg -o report.html
```

---

# PDF Metadata Analysis

```bash
python cli.py pdf document.pdf
```

---

# Generate PDF HTML Report

```bash
python cli.py pdf document.pdf -o report.html
```

---

# DOCX Metadata Analysis

```bash
python cli.py docx report.docx
```

---

# Generate DOCX HTML Report

```bash
python cli.py docx report.docx -o report.html
```

---

# File Hash Analysis

```bash
python cli.py hash suspicious.exe
```

---

# IOC Extraction

```bash
python cli.py ioc suspicious.pdf
```

---

# Example IOC Output

```text
IP       : 192.168.1.10
Domain   : evil-domain.com
Email    : admin@test.com
URL      : http://malicious.site
```

---

# HTML Reports

MetaTrace supports forensic-style HTML reporting for:

- EXIF Metadata
- PDF Metadata
- DOCX Metadata

---

# Legal Disclaimer

This project is intended for:

- Digital Forensics
- DFIR Learning
- Incident Response
- Security Research
- Authorized Investigations

The author is not responsible for misuse.

---

# Author

Built for DFIR & Forensic Research.