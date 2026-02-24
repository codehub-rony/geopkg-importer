from pathlib import Path
from .database import import_geopackage
import logging
from .config import ImportConfig
from .filesystem import list_geopackages, remove_file

class GeopackageImporter:
    def __init__(self, config: ImportConfig):
        self.config = config
        self.logger = logging.getLogger(__name__)
        self.logger.setLevel(logging.INFO)

        if not self.logger.hasHandlers():
            ch = logging.StreamHandler()
            formatter = logging.Formatter("[%(name)s] %(levelname)s: %(message)s")
            ch.setFormatter(formatter)
            self.logger.addHandler(ch)

    def import_folder(
        self,
        folder: Path,
        schema: str,
        remove_after_import: bool = True,
    ) -> list:
        files = list_geopackages(folder)
        imported_files = []

        if len(files) < 1:
            self.logger.warning(f"Did not find any geopackages for api_service '{folder}'")
            return []

        for file in files:
            table_name = file.stem

            self.logger.info(f"Importing: {file}")

            import_geopackage(
                path=file,
                schema=schema,
                table_name=table_name,
                dsn=self.config.db_dsn,
                mode=self.config.mode,
            )

            imported_files.append(file.name)

            if remove_after_import:
                self.logger.info(f"Removing file: {file}")
                remove_file(file)

        return imported_files