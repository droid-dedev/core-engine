import os
import logging
from typing import Dict

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class FileUtil:
    def __init__(self, file_path: str):
        self.file_path = file_path

    def get_file_contents(self) -> str:
        with open(self.file_path, 'r') as file:
            return file.read()

    def get_file_contents_as_list(self) -> list:
        with open(self.file_path, 'r') as file:
            return file.readlines()

    def get_file_contents_as_dict(self) -> Dict:
        with open(self.file_path, 'r') as file:
            return dict(file.read().splitlines())

    def get_file_contents_as_bytes(self) -> bytes:
        with open(self.file_path, 'r') as file:
            return file.read()