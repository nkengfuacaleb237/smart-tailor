# Smart Tailor

A mobile app that helps tailors and their customers in Cameroon keep measurements, styles and orders in one place, instead of in paper notebooks and scattered phone messages.

Final-year B.Tech project in Software Engineering, Landmark Metropolitan University Institute, Buea, by **Nkengfua Caleb Nkengafac**.

| Login | Role selection | Style preferences |
|---|---|---|
| ![Login screen](docs/login.jpg) | ![Role selection screen](docs/roles.jpg) | ![Style preferences screen](docs/styles.jpg) |

## What it does

**Customers** can browse styles, save measurements, place orders, follow their status and leave reviews.

**Tailors** can upload styles, manage customers and measurements, and accept or decline orders.

**AI features (prototype)**
- Camera body scan that detects body landmarks and suggests measurements, which the user can correct
- Virtual try-on preview using the FashnAI service

## Technology

| Part | Tools |
|---|---|
| Mobile app | Flutter, Dart, Google ML Kit pose detection |
| Backend | Python, Flask, SQLAlchemy |
| Database | PostgreSQL on Supabase |
| Images | Cloudinary |
| Hosting | Render |

## Project structure

```
lib/                    Flutter app (screens, services, widgets)
flask_backend/
  app.py                Starts the API
  models/               Database tables
  routes/               API endpoints
docs/                   Screenshots
```

## Run it locally

**Backend**

```bash
cd flask_backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
export DATABASE_URL="your PostgreSQL connection string"
python app.py
```

**Mobile app**

```bash
flutter pub get
flutter run --dart-define=FASHN_API_KEY=your_key
```

The app uses the hosted backend by default. Never commit real passwords or keys; see `flask_backend/.env.example` for the backend settings.

## Known limits

- This is a tested student prototype, not a commercial product.
- Scan results are estimates. Lighting, posture and loose clothing affect them, so a person must confirm every value.
- An internet connection is needed for accounts, orders, images and try-on.
- The API still needs stronger login protection before real customers use it.

## Next steps

- Calibrate the body scan using the person's height
- Add secure sessions and stronger password hashing
- Test with more tailors, customers and phone models
