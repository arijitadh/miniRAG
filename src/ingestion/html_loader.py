


from src.ingestion.base_loader import BaseLoader


class HTMLLoader(BaseLoader):

    def load(self, file_path):
        raise NotImplementedError