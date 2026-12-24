
import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))


class Config:

    SECRET_KEY = os.environ.get(
        "SECRET_KEY",
        "development-key-change-before-deployment"
    )

    # Upload limits
    MAX_CONTENT_LENGTH = 1024 * 1024  # 1 MB request limit

    MAX_IMAGE_SIZE = 500 * 1024  # 500 KB

    MAX_DOCUMENT_SIZE = 500 * 1024  # 500 KB

    # Supported resume formats
    ALLOWED_EXTENSIONS = {
        "pdf",
        "docx",
        "jpg",
        "jpeg",
        "png"
    }

    # Storage folders
    UPLOAD_FOLDER = os.path.join(
        BASE_DIR,
        "uploads"
    )

    STORED_RESUME_FOLDER = os.path.join(
        BASE_DIR,
        "stored_resumes"
    )
