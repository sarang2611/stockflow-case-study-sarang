StockFlow Backend Case Study
Candidate:Sarang Rajeshkumar Shivhare  

---

📄 Case Study Document
👉 https://drive.google.com/file/d/140XuRLZiBaVFls_-MQeuq51rclSWCuxh/view?usp=sharing

---

🚀 Overview
This repository contains my solution for the StockFlow Backend Case Study.

The solution is divided into:
- Part 1:Debugging and fixing product API  
- Part 2:Database schema design  
- Part 3:Low-stock alert API  



Files Included

- part1_debugging.py → Fixed product creation API  
- part2_database.sql → Database schema  
- part3_api.py → Low stock alert API  



🛠️ Tech Stack
- Python (Flask)
- SQL (Relational DB)
- SQLite (demo)


🧠 Approach
- Fixed validation, transaction, and data integrity issues  
- Designed scalable multi-warehouse schema  
- Implemented alert system using threshold logic  


📌 Assumptions
- SKU is globally unique  
- Threshold defined per product  
- One supplier per product (simplified)  
- Sales data assumed  



⚠️ Improvements
- Add authentication  
- Optimize DB queries  
- Add caching  
- Implement real sales tracking  


▶️ Run Instructions
bash
pip install flask flask-sqlalchemy
python part1_debugging.py
