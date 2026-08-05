# 🛒 E-Commerce Order Tracking System

A web-based **E-Commerce Order Tracking System** built with **Django** that enables customers to track their orders and allows administrators to efficiently manage order statuses. The system provides a simple, user-friendly interface for monitoring orders from placement to delivery.

---

## 📌 Features

### Customer
- View order details
- Track order status in real time
- Search orders using Order ID
- Responsive and user-friendly interface

### Admin
- Manage customer orders
- Update order status
- View all orders
- Monitor order progress
- Manage order records

---

## 🛠️ Tech Stack

- **Backend:** Django (Python)
- **Frontend:** HTML, CSS, JavaScript
- **Database:** SQLite
- **Framework:** Django
- **Version Control:** Git & GitHub

---

## 📂 Project Structure

```
E-Commerce-Order-Tracking-System/
│── ecommerce/
│── orders/
│── templates/
│── static/
│── db.sqlite3
│── manage.py
│── requirements.txt
└── README.md
```

---

## 🚀 Getting Started

### Prerequisites

Make sure you have installed:

- Python 3.10+
- pip
- Git

---

### Installation

#### 1. Clone the repository

```bash
git clone https://github.com/AleezaMujahid/E-Commerce-Order-Tracking-System.git
```

#### 2. Navigate into the project

```bash
cd E-Commerce-Order-Tracking-System
```

#### 3. Create a virtual environment

Windows

```bash
python -m venv venv
venv\Scripts\activate
```

Linux/macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

#### 4. Install dependencies

```bash
pip install -r requirements.txt
```

#### 5. Apply migrations

```bash
python manage.py migrate
```

#### 6. Run the development server

```bash
python manage.py runserver
```

#### 7. Open in your browser

```
http://127.0.0.1:8000/
```

---

## 📸 Screenshots

You can add screenshots here.

Example:

```
screenshots/
├── home.png
├── tracking.png
├── admin-dashboard.png
└── order-details.png
```

Then display them:

```markdown
## Home Page

![Home](screenshots/home.png)

## Order Tracking

![Tracking](screenshots/tracking.png)
```

---

## 🔄 Order Workflow

```
Order Placed
      │
      ▼
 Processing
      │
      ▼
  Shipped
      │
      ▼
Out for Delivery
      │
      ▼
  Delivered
```

---

## 💡 Future Improvements

- User authentication
- Email notifications
- SMS updates
- Payment gateway integration
- Shipment tracking API
- Analytics dashboard
- Customer reviews
- Order cancellation feature

---

## 📖 Learning Outcomes

This project helped in understanding:

- Django project structure
- URL routing
- Models and database operations
- Django Templates
- CRUD functionality
- Forms and validation
- Static files management
- MVC (MVT) architecture

---

## 🤝 Contributing

Contributions are welcome!

1. Fork the repository
2. Create your feature branch

```bash
git checkout -b feature-name
```

3. Commit your changes

```bash
git commit -m "Add feature"
```

4. Push to the branch

```bash
git push origin feature-name
```

5. Open a Pull Request

---

## 👩‍💻 Author

**Aleeza Mujahid**

GitHub: https://github.com/AleezaMujahid

---

## ⭐ Support

If you found this project helpful, please consider giving it a ⭐ on GitHub!
