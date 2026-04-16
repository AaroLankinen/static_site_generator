import re

def extract_markdown_images(markdown_text):
    return re.findall(r"!\[([^\[\]]*)\]\(([^\(\)]*)\)", markdown_text)

def extract_markdown_links(markdown_text):
    return re.findall(r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)", markdown_text)