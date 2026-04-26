# 🚀 ML-Based API Rate Limiter

## 📌 Overview

This project is a **FastAPI-based rate limiting system** that not only controls API traffic but also detects **suspicious behavior using ML-like logic**.

---

## 🧠 Key Features

* ✅ Rate limiting (per IP)
* ✅ Sliding time window (last 60 sec)
* ✅ Feature extraction (request count + time gap)
* ✅ ML-based anomaly detection (rule-based)
* ✅ Middleware-based request filtering

---

## ⚙️ How It Works

```text
Request → Rate Limit Check → Feature Extraction → ML Detection → Allow / Block
```

### 🔹 Logic

* If requests exceed limit → ❌ Block
* If high-frequency abnormal pattern → 🚨 Block
* Else → ✅ Allow

---

## 🧪 Example

* Normal user → allowed
* Too many requests → blocked
* Rapid bot traffic → detected & blocked

---

## ▶️ Run Locally

```bash
pip install -r requirements.txt
uvicorn main:app --reload
```

Open:

```
http://127.0.0.1:8000/test
```

---

## 🛠️ Tech Stack

* FastAPI
* Python
* Basic ML logic (rule-based)

---

## 💡 Future Improvements

* Redis for distributed rate limiting
* Real ML model (scikit-learn)
* Monitoring (Prometheus + Grafana)

---

## 🎯 Summary

A simple yet powerful system to **protect APIs from abuse** using a combination of **rate limiting + behavior-based detection**.