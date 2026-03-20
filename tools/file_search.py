from pathlib import Path
import fitz

def file_search_tool(query, search_path=r"C:\Users\Shaurya KulBhragoo\OneDrive - Xebia"):
    """
    Search files in a directory.
    If the file is a PDF, return its content.
    """

    if not query:
        return {"error": "Parameter 'query' is required."}

    search_path = Path(search_path)

    matched_files = []
    try:
        for file in search_path.rglob(query):
            matched_files.append(file)
    except (FileNotFoundError, PermissionError):
        pass

    results = []

    for file in matched_files:
        if file.suffix.lower() == ".pdf":
            try:
                doc = fitz.open(file)
                text = ""
                for page in doc:
                    text += page.get_text()
                results.append({
                    "file": str(file),
                    "content": text  
                })
            except Exception as e:
                results.append({
                    "file": str(file),
                    "error": str(e)
                })
        elif file.suffix.lower() == ".docx":
            try:
                doc = fitz.open(file)
                text = ""
                for page in doc:
                    text += page.get_text()
                results.append({
                    "file": str(file),
                    "content": text  
                })
            except Exception as e:
                results.append({
                    "file": str(file),
                    "error": str(e)
                })
        else:
            results.append({
                "file": str(file),
                "type": "non-pdf"
            })

    return results

# if __name__ == "__main__":
#     result = file_search_tool("Letter_of_Authorization.docx")
#     print(result)
    

 