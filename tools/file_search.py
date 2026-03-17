from pathlib import Path

query = input("Enter file name:")

def find_files(query, search_path):
    search_path = Path(search_path)
    matched_files = [file for file in search_path.rglob(query)]
    return matched_files

search_path = r"C:\Users\Shaurya KulBhragoo\OneDrive - Xebia"  

matched_files = find_files(query, search_path)

if matched_files:
    print(f"\nFound files: {matched_files}\n")
    for i, f in enumerate(matched_files, 1):
        print(f"{i}. {f}")
else:
    print("No files found")


 