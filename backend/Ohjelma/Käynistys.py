import os

os.system(r'start cmd /K ".venv\Scripts\activate.bat && python -m http.server 10000"')
os.system(r'start cmd /K ".venv\Scripts\activate.bat && python backend\Ohjelma\Routes.py"')
os.system(r'start http://localhost:10000/frontend/html/main.html')
