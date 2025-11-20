import pandas as pd
import requests
import os

def download_file(url: str, filename: str = None):
    """Downloads a file from a URL."""
    if not filename:
        filename = url.split("/")[-1]
    response = requests.get(url)
    with open(filename, "wb") as f:
        f.write(response.content)
    return f"Downloaded {filename}"

def read_csv_head(filename: str, n: int = 5):
    """Reads the first n rows of a CSV file."""
    try:
        df = pd.read_csv(filename)
        return df.head(n).to_markdown()
    except Exception as e:
        return str(e)

def run_python_code(code: str):
    """Executes Python code and returns the output."""
    # CAPTURE STDOUT
    import sys
    from io import StringIO
    old_stdout = sys.stdout
    redirected_output = sys.stdout = StringIO()
    
    try:
        # We need to keep state? For now, stateless or shared locals?
        # Let's use a shared local scope if we want to chain commands, 
        # but for now, assume self-contained scripts or we pass a dict.
        exec(code, globals())
        sys.stdout = old_stdout
        return redirected_output.getvalue()
    except Exception as e:
        sys.stdout = old_stdout
        return str(e)
