### Python GeoPackage importer

create `vu venv venv` and start environment

#### Example script

```
from pathlib import Path
from geopkg_importer import GeopackageImporter
from geopkg_importer.config import ImportConfig

config = ImportConfig(
    db_dsn="dbname= host=localhost port=5432 user= password=",
    mode='overwrite',
)

importer = GeopackageImporter(config)

imported_files = importer.import_folder(
    folder=Path("data/"),
    schema="gpkg_importer",
)

print(f"Imported {imported_files} geopackages")

```
