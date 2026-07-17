# 📄 Streamlit Interactive Resume Builder

A beautiful, interactive, and modern web application built with Python and Streamlit that allows users to create, preview, and download a professional resume in real time.

---

## ✨ Features

- **🎨 3 Curated Templates**:
  - **Modern**: Styled with a vibrant gradient header, modern sans-serif typography (`Inter`), and clean indicator badges.
  - **Classic**: A traditional corporate layout using elegant serif-inspired typography (`Merriweather`) and deep navy styling.
  - **Minimal**: A clean, single-column design focused on spacious margins and minimalist monochrome aesthetics.
- **👁️ Live Side-by-Side Preview**: Input your details on the left, and watch the beautifully formatted HTML resume update in real time on the right.
- **📄 Clean PDF Export**: Generates and downloads a print-ready PDF using `fpdf2`. Fonts and layouts are fully matched to your chosen style.
- **🛡️ Unicode-Safe PDF rendering**: Features a built-in custom text sanitizer that converts smart quotes, em-dashes, and special symbols into standard PDF-compatible formats to prevent encoding crashes.
- **💼 Dynamic Sections**: Dynamically add, remove, and sort multiple entries for Work Experience, Education, Projects, and Certifications.
- **📊 Interactive Progress Tracker**: An intuitive completion bar in the sidebar keeps track of your resume completeness as you fill out details.
- **🧼 Form Reset**: Clear all fields at once with a single click to start fresh.

---

## 🛠️ Technology Stack

- **Frontend**: [Streamlit](https://streamlit.io/) (utilizing custom CSS injections and dynamic tabs).
- **PDF Generation**: [fpdf2](https://github.com/py-pdf/fpdf2) (pure Python library, no complex external binary dependencies like `wkhtmltopdf`).
- **Styling**: Vanilla CSS with modern web typography integrations (Google Fonts).

---

## 📂 Project Structure

```text
resume_builder/
├── app.py                  # Main Streamlit app containing UI & page configurations
├── requirements.txt        # Python package dependencies
├── components/
│   ├── __init__.py
│   ├── form_sections.py    # Modulated form layouts (Info, Exp, Edu, Skills, etc.)
│   ├── preview.py          # HTML Template compiler for live rendering
│   └── pdf_generator.py    # fpdf2 engine featuring unicode normalization
├── templates/
│   ├── __init__.py
│   ├── classic.py          # CSS styling for the Classic template
│   ├── modern.py           # CSS styling for the Modern template
│   └── minimal.py          # CSS styling for the Minimal template
└── utils/
    ├── __init__.py
    └── validators.py       # RegEx validator functions (Email, URL, Phone)
```

---

## 🚀 Getting Started

### 📋 Prerequisites

Ensure you have **Python 3.8 or higher** installed.

### 💻 Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git
   cd YOUR_REPOSITORY
   ```

2. **Install the required packages:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the Streamlit application:**
   ```bash
   streamlit run app.py
   ```

4. Open your browser and navigate to `http://localhost:8501`.

---

## 📝 License

Distributed under the MIT License. See `LICENSE` for more information.
