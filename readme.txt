.\.venv\Scripts\Activate.ps1

to install package
python -m pip install package_name

check installed package
python -m pip list

save dependency
python -m pip freeze > requirements.txt

install dep later
python -m pip install -r requirements.txt

Server command
python -m uvicorn app.main:app --reload

Swagger URL:
http://127.0.0.1:8000/docs
