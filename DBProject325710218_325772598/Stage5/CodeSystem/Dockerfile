FROM python:3.10-slim

# התקנת חבילות מערכת קריטיות להרצת ממשק גרפי בסביבת לינוקס
RUN apt-get update && apt-get install -y \
    python3-tk \
    libx11-6 \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# העתקת הדרישות והתקנתן
COPY CodeSystem/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# העתקת כל שאר חומרי הקוד
COPY CodeSystem/ .

# הגדרת משתנה סביבה לתצוגת המסך
ENV DISPLAY=:0

CMD ["python", "main.py"]
