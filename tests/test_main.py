import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from main import run_checks


def test_run_checks():
    assert run_checks('Hello World', ['hello'])['passed']
    assert not run_checks('Hello', ['missing'])['passed']
