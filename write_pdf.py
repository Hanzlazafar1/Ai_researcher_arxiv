from langchain_core.tools import tool
from datetime import datetime
from pathlib import Path
import subprocess
import shutil


def export_latex_to_pdf(latex_content: str, output_dir: str = "output") -> dict:
    """
    Compile LaTeX content into a PDF using Tectonic.

    Args:
        latex_content (str): The LaTeX code to compile.
        output_dir (str): Directory where .tex and .pdf files will be saved.

    Returns:
        dict: Paths of generated .tex and .pdf files, and compilation logs/errors.
    """
    try:
        # Step 1: Check if tectonic is installed
        if not shutil.which("tectonic"):
            return {
                "error": "Tectonic is not installed or not found in PATH.",
                "success": False
            }

        # Step 2: Ensure output directory exists
        output_path = Path(output_dir).absolute()
        output_path.mkdir(exist_ok=True)

        # Step 3: Setup filenames with timestamp
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        tex_filename = f"paper_{timestamp}.tex"
        pdf_filename = f"paper_{timestamp}.pdf"

        # Step 4: Write LaTeX file
        tex_file = output_path / tex_filename
        try:
            tex_file.write_text(latex_content, encoding="utf-8")
        except Exception as e:
            return {"error": f"Failed to write .tex file: {e}", "success": False}

        # Step 5: Run tectonic to compile LaTeX → PDF
        try:
            result = subprocess.run(
                ["tectonic", tex_filename, "--outdir", str(output_path)],
                cwd=output_path,
                capture_output=True,
                text=True
            )
        except FileNotFoundError:
            return {"error": "Tectonic command not found. Please install Tectonic.", "success": False}
        except Exception as e:
            return {"error": f"Error running tectonic: {e}", "success": False}

        # Step 6: Check compilation result
        if result.returncode != 0:
            return {
                "error": "LaTeX compilation failed.",
                "stderr": result.stderr,
                "stdout": result.stdout,
                "success": False
            }

        return {
            "tex_file": str(tex_file),
            "pdf_file": str(output_path / pdf_filename),
            "stdout": result.stdout,
            "stderr": result.stderr,
            "success": True
        }

    except Exception as e:
        return {"error": f"Unexpected error: {e}", "success": False}

 