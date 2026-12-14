from pathlib import Path

import pandas as pd


class DataLoader:
    """
    A class for loading data.
    """
    def __init__(self, file_path: Path):
        """
        Constructor.
        :param Path file_path: the file which we are loading
        """
        self.data = pd.read_csv(filepath_or_buffer=file_path)
        self.data.index = self.data['ID']
        self.data.drop(labels='ID', axis='columns', inplace=True)
