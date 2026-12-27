import os

from flask import Flask
from flask_cors import CORS
from models.database import db, init_db

app = Flask(__name__)
database_url = os.environ.get("DATABASE_URL")
if not database_url:
    raise RuntimeError("Set the DATABASE_URL environment variable (see .env.example).")
app.config["SQLALCHEMY_DATABASE_URI"] = database_url
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
CORS(app)
db.init_app(app)

from routes.customers import customers_bp
from routes.measurements import measurements_bp
from routes.styles import styles_bp
from routes.users import users_bp
from routes.posts import posts_bp
from routes.tailor_customers import tailor_customers_bp
from routes.orders import orders_bp
from routes.reviews import reviews_bp

app.register_blueprint(customers_bp, url_prefix="/api/customers")
app.register_blueprint(measurements_bp, url_prefix="/api/measurements")
app.register_blueprint(styles_bp, url_prefix="/api/styles")
app.register_blueprint(users_bp, url_prefix="/api/users")
app.register_blueprint(posts_bp, url_prefix="/api/posts")
app.register_blueprint(tailor_customers_bp, url_prefix="/api/tailor-customers")
app.register_blueprint(orders_bp, url_prefix="/api/orders")
app.register_blueprint(reviews_bp, url_prefix="/api/reviews")

with app.app_context():
    from models.review import Review
    init_db()
    # Migrate new columns
    with db.engine.connect() as conn:
        migrations = [
            "ALTER TABLE users ADD COLUMN IF NOT EXISTS password_hash VARCHAR(200) DEFAULT ''",
            "ALTER TABLE reviews ADD COLUMN IF NOT EXISTS id SERIAL" if False else "",
        ]
        for sql in [s for s in migrations if s]:
            try:
                conn.execute(db.text(sql))
                conn.commit()
            except Exception as e:
                print(f'Migration skip: {e}')

@app.route("/")
def home():
    return {"message": "Smart Tailor API v2"}

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000, debug=os.environ.get("FLASK_DEBUG") == "1")
