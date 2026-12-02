


"""
base_loader.py
"""

from abc import ABC
from abc import abstractmethod

from pathlib import Path

from src.models.document import Document


class BaseLoader(ABC):

    @abstractmethod
    def load(
        self,
        file_path: Path
    ) -> Document:
        pass