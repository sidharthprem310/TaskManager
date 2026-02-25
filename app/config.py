import os
import secrets
import importlib.util
from urllib.parse import quote_plus
from dotenv import load_dotenv

load_dotenv()


class Config:
    # Auto-detect available DB driver (prefer MySQLdb if installed)
    _has_mysqldb = importlib.util.find_spec("MySQLdb") is not None
    _has_pymysql = importlib.util.find_spec("pymysql") is not None

    default_driver = None
    if _has_mysqldb:
        default_driver = "mysqldb"
    elif _has_pymysql:
        default_driver = "pymysql"
    else:
        default_driver = os.getenv("DB_DRIVER", "pymysql")

    DB_DRIVER = os.getenv("DB_DRIVER", default_driver)

    DB_USER = os.getenv("DB_USER")
    DB_PASSWORD = os.getenv("DB_PASSWORD")
    DB_HOST = os.getenv("DB_HOST")
    DB_NAME = os.getenv("DB_NAME")
    DATABASE_URL = os.getenv("DATABASE_URL")

    # Prefer explicit DATABASE_URL if provided (useful for deploying/testing)
    if DATABASE_URL:
        SQLALCHEMY_DATABASE_URI = DATABASE_URL
    elif all([DB_USER, DB_PASSWORD, DB_HOST, DB_NAME]):
        # URL-encode password to handle special characters
        _password = quote_plus(DB_PASSWORD)

        SQLALCHEMY_DATABASE_URI = (
            f"mysql+{DB_DRIVER}://{DB_USER}:{_password}@{DB_HOST}/{DB_NAME}"
        )
    else:
        # Fallback to a local SQLite DB for development
        basedir = os.path.abspath(os.path.dirname(__file__))
        SQLALCHEMY_DATABASE_URI = f"sqlite:///{os.path.join(basedir, '..', 'instance', 'app.db')}"

        import warnings

        warnings.warn(
            "Database environment variables incomplete — using local SQLite fallback.\n"
            "Set DATABASE_URL or DB_USER/DB_PASSWORD/DB_HOST/DB_NAME for production.",
            RuntimeWarning,
        )

    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # Use provided SECRET_KEY or generate a secure random one for development
    SECRET_KEY = os.getenv("SECRET_KEY") or secrets.token_urlsafe(32)