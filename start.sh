#!/bin/bash
# Install dependencies
pip install -r requirements.txt

# Fix admin password
python fix_admin_password.py

# Start the application
python run.py