import os
import sys

# On macOS Apple Silicon, Homebrew libraries are installed in /opt/homebrew/lib.
# We must add this path to DYLD_FALLBACK_LIBRARY_PATH so weasyprint's cffi can load libgobject/pango.
if sys.platform == 'darwin':
    os.environ['DYLD_FALLBACK_LIBRARY_PATH'] = '/opt/homebrew/lib:' + os.environ.get('DYLD_FALLBACK_LIBRARY_PATH', '')

from weasyprint import HTML

class cConvertingBackend:
    """A backend utility class responsible for compiling HTML strings or files
    into clean, vector-rendered PDF documents using WeasyPrint.
    """

    def __init__(self):
        # Initialization hook for adding future configurations (e.g., base asset paths)
        pass

    def convert_string_to_pdf(self, html_content: str, output_pdf_path: str) -> bool:
        """Compiles a raw HTML code string directly into a beautifully formatted PDF.

        Args:
            html_content (str): The raw HTML and CSS layout string.
            output_pdf_path (str): Target disk path where the .pdf file will be saved.

        Returns:
            bool: True if compilation succeeded, False otherwise.
        """
        print(
            f"[cConvertingBackend] Initiating vector PDF compilation targeting: {output_pdf_path}"
        )
        try:
            # WeasyPrint parses the string and writes the PDF file directly
            HTML(string=html_content).write_pdf(output_pdf_path)
            print("[cConvertingBackend] Success! PDF compiled cleanly.")
            return True
        except Exception as e:
            print(
                f"[cConvertingBackend] Critical error during core string rendering: {str(e)}"
            )
            return False

    def convert_file_to_pdf(
        self, input_html_path: str, output_pdf_path: str
    ) -> bool:
        """Alternative method to load an existing .html file from local storage
        and compile it to a PDF on disk.

        Args:
            input_html_path (str): Path to the source file (e.g., 'notes.html').
            output_pdf_path (str): Target destination for the completed file.

        Returns:
            bool: True if compilation succeeded, False otherwise.
        """
        if not os.path.exists(input_html_path):
            print(
                f"[cConvertingBackend] File compilation error: Source path '{input_html_path}' does not exist."
            )
            return False

        print(
            f"[cConvertingBackend] Compiling local file '{input_html_path}' to '{output_pdf_path}'"
        )
        try:
            HTML(filename=input_html_path).write_pdf(output_pdf_path)
            print("[cConvertingBackend] File completely compiled.")
            return True
        except Exception as e:
            print(
                f"[cConvertingBackend] Critical error during file compilation: {str(e)}"
            )
            return False
