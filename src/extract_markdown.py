import re

def extract_markdown_images(markdown_text):
    return re.findall(r"!\[([^\[\]]*)\]\(([^\(\)]*)\)", markdown_text)

def extract_markdown_links(markdown_text):
    return re.findall(r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)", markdown_text)

# This function returns a list of markdown strings representing blocks in the markdown text (e.g. headings, paragraphs, lists, etc.)
def markdown_to_blocks(markdown_text):
    # Split the markdown text into lines and group them into blocks based on empty lines
    lines = markdown_text.split("\n")
    blocks = []
    current_block = []
    for line in lines:
        if line.strip() == "":
            if current_block:
                blocks.append("\n".join(current_block))
                current_block = []
        else:
            current_block.append(line)
    if current_block:
        blocks.append("\n".join(current_block))
    return blocks