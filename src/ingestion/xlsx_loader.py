


from src.ingestion.base_loader import BaseLoader


class XLSXLoader(BaseLoader):

    def load(self, file_path):
        raise NotImplementedError