from flask import Flask, render_template, request
import smtplib
from email.mime.text import MIMEText

app = Flask(__name__)

# ===== EMAIL CONFIG =====
sender_email = "hansikasamala0609@gmail.com"
sender_password = "epmaabtafjiujujv"

health_email = "balnebannu@gmail.com"
authority_email = "24071a04m5@vnrvjiet.in"

# ===== AGENTIC ANALYSIS =====
def analyze_message(message):
    msg = message.lower()

    # HEALTH CASES
    if "fever" in msg or "sick" in msg:
        return "HEALTH", "MEDIUM"
    elif "accident" in msg:
        return "HEALTH", "HIGH"

    # AUTHORITY CASES
    elif "emergency" in msg:
        return "AUTHORITY", "HIGH"
    elif "ragging" in msg:
        return "AUTHORITY", "MEDIUM"
    elif "help" in msg:
        return "AUTHORITY", "LOW"

    else:
        return "LOW", "LOW"

# ===== SEND EMAIL =====
def send_email(message, category, priority, location, receiver):

    # Convert location to Google Maps link
    try:
        coords = location.replace("Latitude: ", "").replace("Longitude: ", "")
        coords = coords.replace(" ", "")
        maps_link = f"https://www.google.com/maps?q={coords}"
    except:
        maps_link = "Location not available"

    subject = f"🚨 {category} Alert - {priority} Priority"

    body = f"""
Message: {message}
Category: {category}
Priority: {priority}

📍 Click to view location:
{maps_link}
"""

    msg = MIMEText(body)
    msg["Subject"] = subject
    msg["From"] = sender_email
    msg["To"] = receiver

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(sender_email, sender_password)
        server.send_message(msg)

# ===== ROUTE =====
@app.route("/", methods=["GET", "POST"])
def home():
    result = ""

    if request.method == "POST":
        message = request.form["message"]
        location = request.form["location"]

        category, priority = analyze_message(message)

        # DECISION
        if category == "HEALTH":
            send_email(message, category, priority, location, health_email)
            result = f"🩺 Health alert sent ({priority})"

        elif category == "AUTHORITY":
            send_email(message, category, priority, location, authority_email)
            result = f"🚨 Alert sent to authority ({priority})"

        else:
            result = "✅ Low priority. No alert sent."

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)