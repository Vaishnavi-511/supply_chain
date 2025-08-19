# 🏭 Supply Chain Management System (Flask + Python)

A simple Supply Chain Management System built with Flask (Python) to manage suppliers, inventory, and customer orders.  
It provides a lightweight interface for handling basic supply chain operations with automated stock updates.

---

##  Features
-  Add, view, and manage Suppliers
-  Add and track Inventory
-  Place and manage Customer Orders
-  Automatic stock updates when orders are placed
-  Clean and modern Bootstrap UI

---

## 📂 Project Structure
supply_chain/
│── app.py # Main Flask application
│── templates/ # HTML Templates
│ │── index.html
│ │── suppliers.html
│ │── inventory.html
│ │── orders.html
│── requirements.txt # Python dependencies
│── README.md # Project documentation


## ⚙️ Installation & Setup

### 1️⃣ Clone the repository
```bash
git clone https://github.com/Vaishnavi-511/supply_chain.git
cd supply_chain
2️⃣ Create a virtual environment (recommended)
bash
Copy
Edit
python -m venv venv
venv\Scripts\activate     # On Windows
source venv/bin/activate  # On Mac/Linux
3️⃣ Install dependencies
bash
Copy
Edit
pip install -r requirements.txt
4️⃣ Run the app
bash
Copy
Edit
python app.py
Open in browser → http://127.0.0.1:5000

🛠️ Tech Stack
Python 3

Flask – Backend framework

Bootstrap 5 – Frontend styling

HTML, CSS – Templates & UI

Future Enhancements
Database integration (SQLite/MySQL)
User authentication (Admin/Customer roles)
Advanced reporting dashboard

Author
Developed by Vaishnavi 🚀
Star this repo if you find it useful!
