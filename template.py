
import os
from pathlib import Path
import logging

logging.basicConfig(level=logging.INFO)

project_name="Loan-Approval-predictor"

list_of_files=[
    f"src/frontend/__init__.py",
    f"src/frontend/app.py",
    f"src/backend/__init__.py",
    f"src/backend/main.py",
    f"src/backend/prediction.py",
    f"notebook/trial.ipynb",
    "app.py",
    "requirements.txt",
    "setup.py",
    "template.py",
]

for filepath in list_of_files:
    filepath = Path(filepath)
    filedir, filename = os.path.split(filepath)

    if filedir != "":
        os.makedirs(filedir, exist_ok=True)
        logging.info(f"Creating directory:{filedir} for the file {filename}")

    
    if (not os.path.exists(filepath)) or (os.path.getsize(filepath) == 0):
        with open(filepath,'w') as f:
            pass
            logging.info(f"Creating empty file: {filepath}")
    else:
        logging.info(f"{filename} is already exists")       
