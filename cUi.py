from PyQt6 import QtCore, QtGui
from PyQt6.QtWidgets import *
from cConvertingBackend import cConvertingBackend

class cUiFrontend(QMainWindow):
    """Front-end / User Interface class
    Defines the GUI for the HTML to PDF file system.
    """
    def __init__(self):
        super().__init__()
        self.setWindowTitle("HTML to PDF Converter")
        self.setObjectName("MainWindow")
        self.resize(500, 600)
        
        # Instantiate the PDF converting backend
        self.backend = cConvertingBackend()
        
        centralWidget = QWidget()
        self.setCentralWidget(centralWidget)
        
        main_layout = QVBoxLayout()
        main_layout.setSpacing(15)
        main_layout.setContentsMargins(20, 20, 20, 20)
        centralWidget.setLayout(main_layout)

        # Header Title
        self.label = QLabel("HTML to PDF Converter")
        self.label.setFont(QtGui.QFont("Segoe UI", 18, QtGui.QFont.Weight.Bold))
        self.label.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        main_layout.addWidget(self.label)

        # Input Tabs (File vs. Raw Code)
        self.tabWidget = QTabWidget()
        
        # Tab 1: Convert HTML File
        self.fileTab = QWidget()
        file_layout = QVBoxLayout()
        file_layout.setSpacing(10)
        
        file_label = QLabel("Select an HTML file from your system:")
        file_layout.addWidget(file_label)
        
        self.htmlFilePath = QLineEdit()
        self.htmlFilePath.setStyleSheet("background-color: #2d2d2d; color: #ffffff;")
        self.htmlFilePath.setPlaceholderText("e.g. /path/to/document.html")
        file_layout.addWidget(self.htmlFilePath)
        
        self.htmlBtn = QPushButton("Browse HTML File")
        file_layout.addWidget(self.htmlBtn)
        file_layout.addStretch()
        self.fileTab.setLayout(file_layout)
        
        # Tab 2: Paste Raw HTML Code
        self.codeTab = QWidget()
        code_layout = QVBoxLayout()
        code_layout.setSpacing(10)
        
        code_label = QLabel("Paste your raw HTML code directly below:")
        code_layout.addWidget(code_label)
        
        self.htmlCodeInput = QTextEdit()
        self.htmlCodeInput.setStyleSheet("background-color: #2d2d2d; color: #ffffff; font-family: monospace; font-size: 13px;")
        self.htmlCodeInput.setPlaceholderText("<html>\n  <body>\n    <h1>Hello World</h1>\n  </body>\n</html>")
        code_layout.addWidget(self.htmlCodeInput)
        self.codeTab.setLayout(code_layout)
        
        # Add tabs
        self.tabWidget.addTab(self.fileTab, "Convert HTML File")
        self.tabWidget.addTab(self.codeTab, "Paste HTML Code")
        main_layout.addWidget(self.tabWidget)

        # Output PDF Save Destination
        pdf_section_label = QLabel("Save PDF Output:")
        pdf_section_label.setFont(QtGui.QFont("Segoe UI", 11, QtGui.QFont.Weight.Bold))
        main_layout.addWidget(pdf_section_label)
        
        pdf_layout = QHBoxLayout()
        self.pdfFilePath = QLineEdit()
        self.pdfFilePath.setStyleSheet("background-color: #2d2d2d; color: #ffffff;")
        self.pdfFilePath.setPlaceholderText("e.g. /path/to/output.pdf")
        pdf_layout.addWidget(self.pdfFilePath)
        
        self.pdfBtn = QPushButton("Browse")
        pdf_layout.addWidget(self.pdfBtn)
        main_layout.addLayout(pdf_layout)

        # Action Convert Button
        self.convertBtn = QPushButton("Convert to PDF")
        main_layout.addWidget(self.convertBtn)

        # Status Label
        self.statusLabel = QLabel("")
        self.statusLabel.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        main_layout.addWidget(self.statusLabel)

        # Connect button click events
        self.htmlBtn.clicked.connect(self.browseHtmlFile)
        self.pdfBtn.clicked.connect(self.browsePdfFile)
        self.convertBtn.clicked.connect(self.convert)

    def browseHtmlFile(self):
        """Open a file dialog to choose an HTML file."""
        file_path, _ = QFileDialog.getOpenFileName(self, "Open HTML File", "", "HTML Files (*.html *.htm)")
        if file_path:
            self.htmlFilePath.setText(file_path)

    def browsePdfFile(self):
        """Open a save dialog to select the destination PDF path."""
        file_path, _ = QFileDialog.getSaveFileName(self, "Save PDF File", "", "PDF Files (*.pdf)")
        if file_path:
            self.pdfFilePath.setText(file_path)

    def convert(self):
        """Main stub function triggered when 'Convert to PDF' button is clicked."""
        current_tab = self.tabWidget.currentIndex()
        pdf_path = self.pdfFilePath.text().strip()
        
        if not pdf_path:
            self.statusLabel.setStyleSheet("color: red; font-weight: bold;")
            self.statusLabel.setText("Error: Please specify the output PDF file path.")
            return

        if current_tab == 0:  # File conversion tab
            html_path = self.htmlFilePath.text().strip()
            if not html_path:
                self.statusLabel.setStyleSheet("color: red; font-weight: bold;")
                self.statusLabel.setText("Error: Please specify the input HTML file path.")
                return
            self.statusLabel.setStyleSheet("color: blue; font-weight: bold;")
            self.statusLabel.setText("Processing file conversion...")
            
            # Execute backend file conversion
            success = self.backend.convert_file_to_pdf(html_path, pdf_path)
            if success:
                self.statusLabel.setStyleSheet("color: green; font-weight: bold;")
                self.statusLabel.setText("Success: HTML file converted to PDF successfully!")
            else:
                self.statusLabel.setStyleSheet("color: red; font-weight: bold;")
                self.statusLabel.setText("Error: Conversion failed. Check console for details.")
        else:  # Raw HTML code tab
            html_code = self.htmlCodeInput.toPlainText().strip()
            if not html_code:
                self.statusLabel.setStyleSheet("color: red; font-weight: bold;")
                self.statusLabel.setText("Error: Please write or paste HTML code to convert.")
                return
            self.statusLabel.setStyleSheet("color: blue; font-weight: bold;")
            self.statusLabel.setText("Processing code conversion...")
            
            # Execute backend string conversion
            success = self.backend.convert_string_to_pdf(html_code, pdf_path)
            if success:
                self.statusLabel.setStyleSheet("color: green; font-weight: bold;")
                self.statusLabel.setText("Success: HTML code converted to PDF successfully!")
            else:
                self.statusLabel.setStyleSheet("color: red; font-weight: bold;")
                self.statusLabel.setText("Error: Conversion failed. Check console for details.")
