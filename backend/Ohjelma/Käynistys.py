import os

os.system(r'start cmd /K ".venv\Scripts\activate.bat && python -m http.server 10000"')
os.system(r'start cmd /K ".venv\Scripts\activate.bat && python Routes.py"')

