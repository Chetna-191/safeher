import sys
import os

# Add root folder and backend folder to python path so it can import the backend package
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(root)
sys.path.append(os.path.join(root, 'backend'))

from backend.app import app
