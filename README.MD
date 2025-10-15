#MPG Prediction Project

Hi! This is MPG_PRED, a project to guess how many miles a car can go on a gallon of gas. It uses machine learning. I made it to learn and share. It’s easy to use, even if you’re new.

# About This Project ?
This project looks at car info, like weight or power, to predict fuel use. The backend does the machine learning. The frontend, if there, helps you try it out. It’s all in Python and simple to set up.

# What’s in the Project
backend/: Has the machine learning code and data stuff.

frontend/: Has the user interface, if there.

README.md: This file you’re reading.

requirements.txt: Lists what you need to install.


# created a ML Project folder
# Creating a virtual environment
# in windows is
python --version to check python version

python -m venv mpg  to create a virtual environment

# Activate the virtual environment
<!-- ./ven_name/Scripts/activate -->


# incase you get an error while activating Virtual Environment
Set-ExecutionPolicy RemoteSigned -Scope CurrentUser

# Codes to Check in VS Code
pwd - present working directory
cd - to move to a specific directory
ls - to list all files
cd .. to come out of the current directory

# to install all libraries from requirements file
cd backend # enter the backend
pip install -r requirements.txt # install
cd .. # come out of backend

cd frontend # enter the frontend
pip install -r requirements.txt # install

# git init
# git add backend/ frontend/ README.MD
# git commit -m "v1"

git remote add origin https://github.com/shaikimrannazeer/MPG_PRED
git branch -M main
git push -u origin main

# from second time

git add modified files
# git commit -m "v1"
git push -u origin main