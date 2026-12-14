from pathlib import Path

import gdown


class DataDownloader:
    """
    A class for downloading data and storing it in a data folder.
    """
    def __init__(self, data_folder_path: Path):
        """
        Constructor.
        :param Path data_folder_path: the folder in which we store downloaded
               data
        """
        self.data_folder_path = data_folder_path
        self.data_folder_path.mkdir(exist_ok=True)

    def download_data(self, file_url: str, file_name: str):
        """
        Downloads a file from Google Drive.
        :param str file_url: the url of the file we are downloading
        :param str file_name: the name of the file we are downloading
        """
        file_path = self.data_folder_path / file_name
        if not file_path.is_file():
            gdown.download(url=file_url, output=str(file_path))
