# Wellness & Productivity Hub


### Steps to Run
1. Install dependencies: `pip install -r requirements.txt`
2. Create DB: `python db_setup.py`
3. Insert sample data: `python sample_data.py`
4. Run server: `python app.py`


API available at: `http://127.0.0.1:5000/`


### Example Endpoints
- `POST /add_user`
- `POST /add_task`
- `POST /log_mood`
- `POST /log_learning`
- `GET /report/<user_id>`