

# __init__.py marks a directory as a regular Python package and runs once when that package is first imported;
# You can leave it empty or use it to initialize package-level state and control the package’s public API
# Python treats the folder as one package and all files inside it (a.py, b.py, utils.py, etc.) become submodules
# Relative imports work (from .utils import helper)

# with __init__.py >> from folder(__init__.py) .subfolder.my_file import my_func
# start from folder where __init__.py is availble

# While Python might run it If there is not __init__.py, third-party tools like pytest, mypy, or docker packaging tools will often break, crash, 
# or say ModuleNotFoundError because they cannot find your code without those __init__.py anchors



# config/__init__.py
__version__ = "1.0"