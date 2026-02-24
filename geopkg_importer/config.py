from dataclasses import dataclass
from typing import Optional
from .database import ImportMode

@dataclass
class ImportConfig:
    """
    Configuration settings for importing GeoPackages into a PostgreSQL/PostGIS database.

    Attributes
    ----------
    db_dsn : str
        PostgreSQL database connection string (DSN) used by ogr2ogr or database clients.
        Example: "dbname=gis host=localhost user=postgres password=secret"

    mode : ImportMode, default=ImportMode.NONE
        Determines how existing tables are handled during import:
        - ImportMode.NONE → skip tables that exist
        - ImportMode.OVERWRITE → replace existing tables
        - ImportMode.APPEND → append new rows to existing table

    notify_url : Optional[str], default=None
        URL of a microservice endpoint to notify after a successful import.
        If None, no notifications are sent.

    api_key : Optional[str], default=None
        API key to authenticate requests to the `notify_url` endpoint.
        Optional if notifications are not required.
    """
    db_dsn: str
    mode: ImportMode = ImportMode.NONE
    notify_url: Optional[str] = None
    api_key: Optional[str] = None