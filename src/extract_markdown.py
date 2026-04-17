import re
import unittest
from enum import Enum




class BlockType(Enum):
    HEADING = "heading"
    PARAGRAPH = "paragraph"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered_list"






def extract_markdown_images(markdown_text):
    return re.findall(r"!\[([^\[\]]*)\]\(([^\(\)]*)\)", markdown_text)

def extract_markdown_links(markdown_text):
    return re.findall(r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)", markdown_text)

# This function takes a markdown text string and returns the title of the markdown document (the first line that starts with "# "). If no such line is found, it raises a ValueError.
def extract_title(markdown_text):
    lines = markdown_text.split("\n")
    for line in lines:
        if line.startswith("# "):
            return line[2:].strip()
    raise ValueError("No title found in markdown text")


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

def block_to_block_type(block):
    if block.startswith("# "):
        return BlockType.HEADING
    elif block.startswith("## "):
        return BlockType.HEADING
    elif block.startswith("### "):
        return BlockType.HEADING
    elif block.startswith("#### "):
        return BlockType.HEADING
    elif block.startswith("##### "):
        return BlockType.HEADING
    elif block.startswith("###### "):
        return BlockType.HEADING
    elif block.startswith("```"):
        return BlockType.CODE
    elif block.startswith("> "):
        return BlockType.QUOTE
    elif block.startswith("- "):
        return BlockType.UNORDERED_LIST
    elif re.match(r"^\d+\. ", block):
        return BlockType.ORDERED_LIST
    else:
        return BlockType.PARAGRAPH

def markdown_to_html_node(markdown_text):
    from htmlnode import ParentNode
    from textnode import text_to_textnodes, text_node_to_html_node
    blocks = markdown_to_blocks(markdown_text)
    html_nodes = []
    for block in blocks:
        block_type = block_to_block_type(block)
        if block_type == BlockType.HEADING:
            level = 0
            for char in block:
                if char == "#":
                    level += 1
                else:
                    break
            content = block[level:].strip()
            children = [text_node_to_html_node(tn) for tn in text_to_textnodes(content)]
            html_nodes.append(ParentNode(f"h{level}", children))
        elif block_type == BlockType.PARAGRAPH:
            children = [text_node_to_html_node(tn) for tn in text_to_textnodes(block.strip())]
            html_nodes.append(ParentNode("p", children))
        elif block_type == BlockType.CODE:
            content = block[3:-3].strip()
            code_children = [text_node_to_html_node(tn) for tn in text_to_textnodes(content)]
            html_nodes.append(ParentNode("pre", [ParentNode("code", code_children)]))
        elif block_type == BlockType.QUOTE:
            lines = block.split("\n")
            content = " ".join(line[1:].strip() for line in lines)
            children = [text_node_to_html_node(tn) for tn in text_to_textnodes(content)]
            html_nodes.append(ParentNode("blockquote", children))
        elif block_type == BlockType.UNORDERED_LIST:
            items = block.split("\n")
            li_nodes = []
            for item in items:
                children = [text_node_to_html_node(tn) for tn in text_to_textnodes(item[2:].strip())]
                li_nodes.append(ParentNode("li", children))
            html_nodes.append(ParentNode("ul", li_nodes))
        elif block_type == BlockType.ORDERED_LIST:
            items = block.split("\n")
            li_nodes = []
            for item in items:
                dot_index = item.find(". ")
                children = [text_node_to_html_node(tn) for tn in text_to_textnodes(item[dot_index+2:].strip())]
                li_nodes.append(ParentNode("li", children))
            html_nodes.append(ParentNode("ol", li_nodes))
    return ParentNode("div", html_nodes)
