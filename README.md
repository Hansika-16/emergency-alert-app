#  AI-Powered Emergency Alert & Intelligent Response System

## 1. Business Problem

In real-life emergency situations, response time is critical.  
However, current communication methods are slow and manual.  

There is no intelligent system that:
- Understands the urgency of a situation  
- Automatically routes alerts to the correct authority  
- Shares location instantly  

This delay can lead to serious consequences.

---
## 2. Possible Solution

A smart system that:
- Accepts user input (message)  
- Detects the type of emergency (health, help, ragging, etc.)  
- Analyzes urgency level  
- Automatically sends alerts to the correct authority  
- Includes user location for faster response  

---

## 3. Implemented Solution

We developed an **Agentic AI-based Emergency Alert System** that:

- Takes user message input  
- Automatically detects location using browser  
- Classifies the message into:
  - Health  
  - Emergency  
  - Help  
  - Ragging  
- Assigns priority (High / Medium / Low)  
- Sends alert email to:
  - Health department (for medical issues)  
  - Authority/faculty (for emergencies)  
- Generates a **clickable Google Maps link** for location  

** The system mimics human decision-making by analyzing context before taking action.

---

## 4. Tech Stack Used

- **Python** – Core logic and decision-making  
- **Flask** – Backend framework  
- **SMTP** – Email sending service  
- **HTML** – Frontend structure  
- **CSS** – Styling  
- **JavaScript** – Location detection (Geolocation API)  

---

## 5. Architecture Diagram
User Input + Location
↓
Frontend (HTML/CSS)
↓
Flask Backend
↓
Decision Logic (Python)
↓
Category + Priority Detection
↓
Email Service (SMTP)
↓
Alert sent to Authority / Health Department

---

## 6. How to Run in Local

### Step 1: Install Python  
Make sure Python is installed.

### Step 2: Install Flask  
pip install flask

### Step 3: Setup Project Structure  
project/
│
├── app.py
├── templates/
│ └── index.html
├── static/
│ └── style.css

### Step 4: Run Application  
python app.py

### Step 5: Open in Browser  
http://127.0.0.1:5000/

### Step 6: Allow Location  
Click **Allow Location Access** in browser.

---

## 7. References and Resources Used

- Flask Documentation  
- Python Official Documentation  
- Geolocation API (JavaScript)  
- Gmail SMTP Setup Guide  
- Stack Overflow  

---

## 8. Recording

 A demo recording is included showing:
- System execution  
- Message input  
- Alert generation  
- Email received with location

 [Video Link] (https://drive.google.com/file/d/1CbZGkOgJgcEPLJY016XR2p8iHN55FHnr/view)

---

## 9. Problems Faced & Solutions

### Problem 1: Email not sending  
- **Cause:** Gmail blocked login  
- **Solution:** Used App Password instead of normal password  

---

### Problem 2: Location not detected  
- **Cause:** Browser permission denied  
- **Solution:** Enabled location access  

---

### Problem 3: Location not clickable  
- **Cause:** Coordinates not formatted  
- **Solution:** Converted to Google Maps link  

---

### Problem 4: Message classification issues  
- **Cause:** Limited keywords  
- **Solution:** Improved keyword logic   
---

#  Conclusion

This project demonstrates a practical implementation of **Agentic AI**, where the system:
- Analyzes input  
- Makes decisions  
- Takes action automatically  

It improves emergency response time and can be extended to real-world applications.

---
