# Install python
pyenv install 3.9.7

#Set Local Python Version
pyenv local 3.9.7

# Create .venv folder for packages
python3 -m venv .venv

#Activate 
source .venv/bin/activate

#Intall packages
poetry install
