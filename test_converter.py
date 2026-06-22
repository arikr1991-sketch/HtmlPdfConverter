import unittest
import tempfile
import os
import sys
from PyQt6.QtWidgets import QApplication
from cConvertingBackend import cConvertingBackend
from cUi import cUiFrontend

# Initialize QApplication once for all UI tests (necessary for instantiating QWidgets)
app = QApplication.instance()
if app is None:
    app = QApplication(sys.argv)

class TestConvertingBackend(unittest.TestCase):
    """Unit tests for the PDF compiling backend utility."""
    
    def setUp(self):
        self.backend = cConvertingBackend()
        self.temp_dir = tempfile.TemporaryDirectory()
        
    def tearDown(self):
        self.temp_dir.cleanup()

    def test_convert_string_to_pdf_success(self):
        """Assert raw HTML code strings are successfully compiled into valid PDFs."""
        html_code = "<html><body><h1>Hello Vector PDF</h1></body></html>"
        pdf_path = os.path.join(self.temp_dir.name, "output_string.pdf")
        
        success = self.backend.convert_string_to_pdf(html_code, pdf_path)
        
        self.assertTrue(success)
        self.assertTrue(os.path.exists(pdf_path))
        self.assertGreater(os.path.getsize(pdf_path), 0)

    def test_convert_file_to_pdf_success(self):
        """Assert local HTML files are successfully loaded and compiled into PDFs."""
        html_path = os.path.join(self.temp_dir.name, "input.html")
        pdf_path = os.path.join(self.temp_dir.name, "output_file.pdf")
        
        with open(html_path, "w") as f:
            f.write("<html><body><h1>Hello Local File PDF</h1></body></html>")
            
        success = self.backend.convert_file_to_pdf(html_path, pdf_path)
        
        self.assertTrue(success)
        self.assertTrue(os.path.exists(pdf_path))
        self.assertGreater(os.path.getsize(pdf_path), 0)

    def test_convert_file_to_pdf_nonexistent_source(self):
        """Assert converting a missing HTML file path fails gracefully."""
        html_path = "non_existent_source_path_999.html"
        pdf_path = os.path.join(self.temp_dir.name, "output.pdf")
        
        success = self.backend.convert_file_to_pdf(html_path, pdf_path)
        
        self.assertFalse(success)
        self.assertFalse(os.path.exists(pdf_path))


class TestUiFrontend(unittest.TestCase):
    """Unit tests for the PyQt6 User Interface structure."""
    
    def setUp(self):
        self.window = cUiFrontend()

    def test_widgets_initialized(self):
        """Assert all expected input, button, and label widgets are successfully created."""
        self.assertIsNotNone(self.window.htmlFilePath)
        self.assertIsNotNone(self.window.pdfFilePath)
        self.assertIsNotNone(self.window.htmlCodeInput)
        self.assertIsNotNone(self.window.convertBtn)
        self.assertIsNotNone(self.window.statusLabel)

    def test_default_tab_state(self):
        """Assert tabs are correctly labeled and start on the 'File' selection tab."""
        self.assertEqual(self.window.tabWidget.currentIndex(), 0)
        self.assertEqual(self.window.tabWidget.tabText(0), "Convert HTML File")
        self.assertEqual(self.window.tabWidget.tabText(1), "Paste HTML Code")

    def test_validation_missing_pdf_path(self):
        """Assert trying to convert without setting a PDF output path triggers a warning."""
        self.window.pdfFilePath.setText("")
        self.window.convert()
        self.assertIn("Error:", self.window.statusLabel.text())
        self.assertIn("PDF file path", self.window.statusLabel.text())

    def test_validation_missing_html_file_path(self):
        """Assert trying to convert an empty HTML file path triggers a warning."""
        self.window.tabWidget.setCurrentIndex(0)  # File tab
        self.window.pdfFilePath.setText("output.pdf")
        self.window.htmlFilePath.setText("")
        self.window.convert()
        self.assertIn("Error:", self.window.statusLabel.text())
        self.assertIn("HTML file path", self.window.statusLabel.text())

    def test_validation_missing_html_raw_code(self):
        """Assert trying to convert empty raw HTML code triggers a warning."""
        self.window.tabWidget.setCurrentIndex(1)  # Code tab
        self.window.pdfFilePath.setText("output.pdf")
        self.window.htmlCodeInput.setPlainText("")
        self.window.convert()
        self.assertIn("Error:", self.window.statusLabel.text())
        self.assertIn("paste HTML code", self.window.statusLabel.text())


if __name__ == "__main__":
    unittest.main()
