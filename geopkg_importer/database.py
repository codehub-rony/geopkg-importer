import subprocess
from pathlib import Path
from enum import Enum

class ImportMode(Enum):
    """
    Enumeration for GeoPackage import modes.

    Attributes
    ----------
    NONE : None
        Default mode. No special flags; ogr2ogr uses default behavior.
    OVERWRITE : "overwrite"
        Replace the table in the database if it already exists.
    APPEND : "append"
        Append new rows to an existing table (ogr2ogr -append).
    """
    NONE = None
    OVERWRITE = "overwrite"
    APPEND = "append"

def import_geopackage(
    path: Path,
    schema: str,
    table_name: str,
    dsn: str,
    mode: ImportMode = ImportMode.NONE
):
    """
    Import a GeoPackage file into a PostgreSQL/PostGIS database using ogr2ogr.

    Parameters
    ----------
    path : Path
        Path to the GeoPackage file (.gpkg) to import.
    schema : str
        The target database schema where the table should be created.
    table_name : str
        The name of the table to create in the database.
        Derived from the GeoPackage filename (e.g., file.stem).
    dsn : str
        Database connection string in PostgreSQL DSN format.
        Example: "dbname=gis host=localhost user=postgres password=secret"
    overwrite : bool
        If True, the existing table in the database will be overwritten.
        If False, the import will silently be skipped without errors.

    Raises
    ------
    ImportError
        Raised if the ogr2ogr command fails (non-zero exit code).

    Notes
    -----
    - This function relies on the `ogr2ogr` command-line tool being installed
      and available in the system PATH.
    - Uses `-lco FID=id` to ensure the database table has a primary key column named `id`.
    - Uses `-nln schema.table_name` to set the fully-qualified table name.
    """
    cmd = [
        "ogr2ogr",
        "-f", "PostgreSQL",
        f"PG:{dsn}",
        str(path),
        "-nln", f"{schema}.{table_name}",
        "-lco", "FID=id",
    ]

    if mode == ImportMode.OVERWRITE:
        cmd.insert(1, "-overwrite")
    elif mode == ImportMode.APPEND:
        cmd.insert(1, "-append")

    result = subprocess.run(
        cmd,
        capture_output=True,
        text=True
    )

    if result.returncode != 0:
        raise ImportError(result.stderr)