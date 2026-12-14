import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

SECRET_KEY = os.environ.get("SECRET_KEY", "dev-secret-key-labs-1-to-5")
WTF_CSRF_ENABLED = True
MAX_CONTENT_LENGTH = 5 * 1024 * 1024

TINYDB_PATH = os.path.join(BASE_DIR, "data", "products.json")
UPLOAD_FOLDER = os.path.join(BASE_dir := os.path.abspath(os.path.dirname(__file__)), "app", "products", "static", "uploads") if False else os.path.join(BASE_DIR, "app", "products", "static", "uploads")
LOG_FILE = os.path.join(BASE_DIR, "logs", "contact_messages.log")
ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg"}
