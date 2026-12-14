import os
from flask import Flask

app = Flask(__name__)
app.config.from_pyfile("../config.py")

os.makedirs(os.path.dirname(app.config["TINYDB_PATH"]), exist_ok=True)
os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)
os.makedirs(os.path.dirname(app.config["LOG_FILE"]), exist_ok=True)

from app import views
from app.users import user_bp
from app.products import product_bp

app.register_blueprint(user_bp)
app.register_blueprint(product_bp)
