from textnode import TextNode, TextType
from extract_markdown import markdown_to_html_node
from extract_markdown import extract_title
import os
import shutil
import sys


basepath = sys.argv[1] if len(sys.argv) > 1 else os.getcwd()
print(f"Base path: {basepath}")

# This function takes relative source and destination file paths, ensures the destination is clean, recursively reads the contents of the source file and all nested files, and writes them to the destination file. The function logs the path of each copied file to the console.
def copy_file_contents(source_path, destination_path):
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




def generate_page(from_path, template_path, dest_path, base_path=basepath):
    print(f"Generating page from {from_path} to {dest_path} using template {template_path}")
    content_from_path = ""
    with open(from_path, "r") as f:
        content_from_path = f.read()
    content_from_template = ""
    with open(template_path, "r") as f:
        content_from_template = f.read()
    html_string = markdown_to_html_node(content_from_path).to_html()
    page_title = extract_title(content_from_path)
    
    # Fixed: Placeholders must match the template's case and spacing exactly
    final_html = content_from_template.replace("{{ Title }}", page_title).replace("{{ Content }}", html_string)
    for href in ["./", "../"]:
        final_html = final_html.replace(f'href="{href}', f'href="{base_path}/{href}')
    for src in ["./", "../"]:
        final_html = final_html.replace(f'src="{src}', f'src="{base_path}/{src}')
    
    # Robustness: Ensure the destination directory exists before writing the file
    os.makedirs(os.path.dirname(dest_path), exist_ok=True)
    
    with open(dest_path, "w") as f:
        f.write(final_html)

def generate_pages_recursive(dir_path_content, template_path, dest_dir_path, base_path=basepath):
    for entry in os.listdir(dir_path_content):
        entry_path = os.path.join(dir_path_content, entry)
        if os.path.isfile(entry_path) and entry.endswith(".md"):
            dest_file_path = os.path.join(dest_dir_path, entry[:-3] + ".html")
            generate_page(entry_path, template_path, dest_file_path, base_path)
        elif os.path.isdir(entry_path):
            new_dest_dir_path = os.path.join(dest_dir_path, entry)
            os.makedirs(new_dest_dir_path, exist_ok=True)
            generate_pages_recursive(entry_path, template_path, new_dest_dir_path, base_path)


def main():
    copy_file_contents("static", "docs")
    generate_pages_recursive("content", "template.html", "docs")

if __name__ == "__main__":
    main()   