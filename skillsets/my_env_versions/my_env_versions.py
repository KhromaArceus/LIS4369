import sys
import jupyterlab
import pandas as pd
import numpy as np
import matplotlib
import sklearn
import django
import tensorflow as tf
import scipy
import keras

def get_versions():
    versions = {
        "Python version": sys.version,
        "jupyterlab": jupyterlab.__version__,
        "pandas": pd.__version__,
        "numpy": np.__version__,
        "matplotlib": matplotlib.__version__,
        "sklearn": sklearn.__version__,
        "django": django.get_version(),
        "tensorflow": tf.__version__,
        "scipy": scipy.__version__,
        "keras": keras.__version__
    }

    return versions

def print_versions(versions):
    print("Python version:")
    print(versions["Python version"])
    print("\n")
    for package, version in versions.items():
        if package != "Python version":
            print(f"{package}: {version}")

if __name__ == "__main__":
    versions = get_versions()
    print_versions(versions)