python -m venv env
source env/Scripts/activate

flask --app app.main run --debugger --host=127.1.1.1 --port=5000 --reload

./run.sh

pip install -r requirements.txt

$ PYTHONPATH=. python app/database/create_table.py

$ pip install psycopg2-binary
