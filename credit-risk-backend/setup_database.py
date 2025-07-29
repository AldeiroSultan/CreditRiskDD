from app.database import engine
from app.models import Base

try:
    print("🔗 Creating database tables...")
    Base.metadata.create_all(bind=engine)
    print("✅ Tables created successfully!")
    print("🚀 Ready to start FastAPI server!")
except Exception as e:
    print(f"❌ Error: {e}")