import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from main import run_checks

print(run_checks('Sign in to continue', ['sign in']))


