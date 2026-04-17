from textnode import TextNode, TextType
import os

# This function takes relative source and destination file paths, ensures the destination is clean, recursively reads the contents of the source file and all nested files, and writes them to the destination file. The function logs the path of each copied file to the console.
def copy_file_contents(source_path, destination_path):
    import os
    import shutil
    if os.path.exists(destination_path):
        if os.path.isfile(destination_path):
            os.remove(destination_path)
        else:
            shutil.rmtree(destination_path)
    if os.path.isfile(source_path):
        shutil.copy2(source_path, destination_path)
        print(f"Copied file: {source_path} to {destination_path}")
    else:
        shutil.copytree(source_path, destination_path)
        print(f"Copied directory: {source_path} to {destination_path}")


def main():
    copy_file_contents("static", "public")

if __name__ == "__main__":
    main()   