


from src.ingestion.base_loader import BaseLoader


class TXTLoader(BaseLoader):

    def load(self, file_path):
        raise NotImplementedError