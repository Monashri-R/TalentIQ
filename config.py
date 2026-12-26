
import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))


class Config:

    SECRET_KEY = os.environ.get(
        "SECRET_KEY",
        "development-key-change-before-deployment"
    )

    # Overall request limit: 6 MB
    MAX_CONTENT_LENGTH = 6 * 1024 * 1024

    # Upload size limits
    MAX_IMAGE_SIZE = 500 * 1024       # 500 KB
    MAX_DOCUMENT_SIZE = 5 * 1024 * 1024  # 5 MB

    # Supported resume formats
    ALLOWED_EXTENSIONS = {
        "pdf",
        "docx",
        "jpg",
        "jpeg",
        "png"
    }

    # Storage folders
    UPLOAD_FOLDER = os.path.join(BASE_DIR, "uploads")

    STORED_RESUME_FOLDER = os.path.join(
        BASE_DIR,
        "stored_resumes"
    )
