#!/usr/bin/env python3
import sys
from PyQt6.QtWidgets import QApplication
from cUi import cUiFrontend

def main():
    """Main entry point for the HTML to PDF Converter application."""
    app = QApplication(sys.argv)
    window = cUiFrontend()
    window.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()
