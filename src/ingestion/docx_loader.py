


from src.ingestion.base_loader import BaseLoader


class DOCXLoader(BaseLoader):

    def load(self, file_path):
        raise NotImplementedError