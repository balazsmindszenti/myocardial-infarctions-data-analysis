from pathlib import Path

import matplotlib.pyplot as plt


class PlotSaver:
    """
    A static class for exporting matplotlib figures to individual PDF files.
    """
    @staticmethod
    def save_as_pdf(fig: plt.Figure, output_dir: Path, file_name: str) -> Path:
        """
        Saves a matplotlib Figure as a PDF.
        :param plt.Figure fig: the figure to export
        :param Path output_dir: target directory for exported PDFs
        :param str file_name: desired file name (with or without .pdf)
        :return Path: full path to the saved PDF file
        """
        output_dir = Path(output_dir)
        output_dir.mkdir(parents=True, exist_ok=True)

        if not file_name.endswith('.pdf'):
            file_name = f"{file_name}.pdf"

        file_path = output_dir / file_name
        fig.savefig(file_path, format='pdf', bbox_inches='tight')
        return file_path
