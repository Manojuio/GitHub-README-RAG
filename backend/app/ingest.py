from pathlib import Path

class ReadmenotFoundError(FileNotFoundError):
    """Raised when a README file is not found in the specified directory."""
    pass

def load_readme(repo_path:str) -> str:
    """Loads the content of the README file from the specified repository path.
    Args:
    repo_path (str): The path to the repository directory.
    Returns:
    str: The content of the README file.
    Raises:
    ReadmenotFoundError: If the README file is not found in the specified directory.
    valueError: If the provided path is not a valid directory.
    FileNotFoundError: If the README file is not found in the specified directory."""
    # Validate the provided path
    path = Path(repo_path)
    if not path.exists():
        raise FileNotFoundError(f"The provided path '{repo_path}' is not a valid directory.")
    if not path.is_dir():
        raise ValueError(f"The provided path '{repo_path}' is not a valid directory.")
    #search for README file in the directory
    readme_files =[
        file for file in path.iterdir()
        if file.is_file() and file.name.lower().startswith("readme")
    ]
    if not readme_files:
        raise ReadmenotFoundError(f"No README file found in the directory '{repo_path}'.")
    # prefer .md over other formats
    preferred = None
    for file in readme_files:
        if file.suffix.lower() == ".md":
            preferred = file
            break
  

    if not preferred:
        preferred = readme_files[0]

    try:
        content = preferred.read_text(encoding="utf-8")
        
    except UnicodeDecodeError:
        content = preferred.read_text(encoding="latin-1")
    if not content.strip():
        raise ReadmenotFoundError(f"The README file '{preferred}' is empty.")
        
    return content