# HTML to PDF Converter

A cross-platform desktop application written in Python using **PyQt6** and **WeasyPrint** that allows users to convert HTML files or raw HTML code into clean, vector-rendered PDF documents.

## Table of Contents
1. [Features](#features)
2. [Project Architecture](#project-architecture)
3. [Prerequisites & Dependencies](#prerequisites--dependencies)
   - [System Libraries (macOS)](#system-libraries-macos)
   - [Python Dependencies](#python-dependencies)
4. [Installation & Setup](#installation--setup)
5. [How to Run](#how-to-run)
6. [Running Tests](#running-tests)
7. [Building a Standalone Executable](#building-a-standalone-executable)
8. [Technical Details & Troubleshooting](#technical-details--troubleshooting)

---

## Features

- **Convert HTML Files**: Select a local `.html` or `.htm` file, choose a target output path, and convert it.
- **Convert Raw HTML Code**: Paste arbitrary HTML/CSS code directly into the built-in code editor to instantly compile it.
- **Accurate Vector Rendering**: Utilizes WeasyPrint, which supports HTML5 and CSS3 (including print media rules, page margins, headers, footers, and page numbers) for high-quality vector PDF output.
- **Status Reporting**: Real-time feedback in the GUI on conversion progress, success, and detailed error messages.
- **Sleek Interface**: Built with PyQt6 using a dark-theme aesthetic for input fields and clear layouts.

---

## Project Architecture

The project is structured with clean separation between the frontend layout, backend logic, tests, and configuration:

- **[main.py](file:///Users/arikrotem/HtmlPdfConverter/main.py)**: The entry point. Initializes the PyQt6 `QApplication` instance and displays the user interface window.
- **[cUi.py](file:///Users/arikrotem/HtmlPdfConverter/cUi.py)**: Defines the GUI frontend (`cUiFrontend` class), managing widgets, tabs (File Conversion vs. Raw Code), layouts, stylesheets, and user interactions.
- **[cConvertingBackend.py](file:///Users/arikrotem/HtmlPdfConverter/cConvertingBackend.py)**: Implements the conversion backend (`cConvertingBackend` class), loading the HTML content and invoking WeasyPrint to compile it to PDF.
- **[test_converter.py](file:///Users/arikrotem/HtmlPdfConverter/test_converter.py)**: A comprehensive test suite using Python's `unittest` module. Tests cover backend rendering (file and string conversions) and frontend validation (handling of empty files, empty inputs, etc.).
- **[HTML_to_PDF_Converter.spec](file:///Users/arikrotem/HtmlPdfConverter/HTML_to_PDF_Converter.spec)**: PyInstaller specification file to bundle the application into a standalone macOS `.app` bundle, optimized with exclusions for unused scientific and notebook libraries to reduce binary size.

---

## Prerequisites & Dependencies

### System Libraries (macOS)
WeasyPrint relies on the `cffi` interface to load system libraries like **Pango**, **GObject**, and **Cairo** for typography, layout, and rendering. On macOS, you must install these via [Homebrew](https://brew.sh):

```bash
brew install pango glib cairo libffi
```

### Python Dependencies
The project is built for Python 3.8+ and uses:
- **PyQt6** (for the desktop UI)
- **weasyprint** (for the HTML-to-PDF rendering engine)
- **pyinstaller** (optional, for packaging)

---

## Installation & Setup

1. **Navigate to the project directory**:
   ```bash
   cd /Users/arikrotem/HtmlPdfConverter
   ```

2. **Create and activate a virtual environment**:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. **Upgrade pip and install dependencies**:
   ```bash
   pip install --upgrade pip
   pip install PyQt6 weasyprint pyinstaller
   ```

---

## How to Run

Activate your virtual environment and start the application:

```bash
python main.py
```

### Conversion Steps:
1. **Choose Tab**: Use the **Convert HTML File** tab to compile a file, or the **Paste HTML Code** tab to paste raw HTML.
2. **Specify Input**: Select/browse the input file or type/paste your HTML code.
3. **Specify Output**: Under *Save PDF Output*, click **Browse** (or enter a path manually) to specify where the PDF should be saved.
4. **Convert**: Click **Convert to PDF**.

---

## Running Tests

The test suite can be run directly using the virtual environment's Python command:

```bash
python -m unittest test_converter.py
```

All 8 tests validate the conversion logic, exception handling for missing files, and GUI state validations to ensure robust execution.

---

## Building a Standalone Executable

To package the application into a standalone macOS application bundle:

```bash
pyinstaller HTML_to_PDF_Converter.spec
```

- This will package the files and place the final `.app` bundle in `dist/HTML_to_PDF_Converter.app`.
- The configuration in the spec file excludes heavy libraries (like `numpy`, `matplotlib`, etc.) to keep the executable as lightweight as possible.

---

## Technical Details & Troubleshooting

- **macOS Apple Silicon (M1/M2/M3) Library Pathing**:
  On Apple Silicon Macs, Homebrew installs libraries to `/opt/homebrew/lib` instead of the traditional `/usr/local/lib`. To ensure WeasyPrint can dynamically load the rendering libraries, `cConvertingBackend.py` automatically updates the path environment variable:
  ```python
  if sys.platform == 'darwin':
      os.environ['DYLD_FALLBACK_LIBRARY_PATH'] = '/opt/homebrew/lib:' + os.environ.get('DYLD_FALLBACK_LIBRARY_PATH', '')
  ```
- **Styling & Page Layout**:
  Since WeasyPrint is fully CSS-compliant for print, you can use the `@page` rule inside your HTML to configure margins, orientations, and custom headers/footers:
  ```css
  @page {
      size: A4;
      margin: 20mm;
      @bottom-right {
          content: counter(page);
      }
  }
  ```
