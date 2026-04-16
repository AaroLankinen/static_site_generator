from enum import Enum

class TextType(Enum):
    TEXT_PLAIN = "text/plain"
    TEXT_HTML = "text/html"
    TEXT_MARKDOWN = "text/markdown"
    TEXT_ITALIC = "text/italic"
    TEXT_BOLD = "text/bold"
    LINK = "link"
    IMAGE = "image"
    CODE = "code"



class TextNode:
    def __init__(self, text: str, text_type: TextType, url: str = None):
        self.text = text
        self.text_type = text_type
        self.url = url

    def __eq__(self, other):
        if not isinstance(other, TextNode):
            return False
        return self.text == other.text and self.text_type == other.text_type and self.url == other.url

    def __repr__(self):
        return f"TextNode({self.text}, {self.text_type.value}, {self.url})"


def text_node_to_html(node: TextNode) -> str:
    if node.text_type == TextType.TEXT_PLAIN:
        return node.text
    elif node.text_type == TextType.TEXT_HTML:
        return node.text
    elif node.text_type == TextType.TEXT_MARKDOWN:
        # For simplicity, we'll just return the markdown text as is.
        # In a real implementation, you would convert markdown to HTML here.
        return node.text
    elif node.text_type == TextType.TEXT_ITALIC:
        return f"<i>{node.text}</i>"
    elif node.text_type == TextType.TEXT_BOLD:
        return f"<b>{node.text}</b>"
    elif node.text_type == TextType.LINK:
        if not node.url:
            raise ValueError("Link text nodes must have a URL")
        return f'<a href="{node.url}">{node.text}</a>'
    elif node.text_type == TextType.IMAGE:
        if not node.url:
            raise ValueError("Image text nodes must have a URL")
        return f'<img src="{node.url}" alt="{node.text}"/>'
    elif node.text_type == TextType.CODE:
        return f"<code>{node.text}</code>"
    else:
        raise ValueError(f"Unsupported text type: {node.text_type}")

 # This function takes a list of TextNode objects returns a list of TextNode objects split by the specified delimiter. The delimiter is not included in the resulting nodes.
def split_nodes_delimiter(nodes: list[TextNode], delimiter: str, text_type: TextType) -> list[TextNode]:
    result = []
    for node in nodes:
        if node.text_type != TextType.TEXT_PLAIN:
            result.append(node)
            continue
        if delimiter not in node.text:
            result.append(node)
            continue
        parts = node.text.split(delimiter)
        if len(parts) % 2 == 0:
            raise ValueError(f"Invalid Markdown syntax: unmatched delimiter '{delimiter}' found in text: {node.text}")
        for i in range(len(parts)):
            if parts[i] == "":
                continue
            if i % 2 == 0:
                result.append(TextNode(parts[i], TextType.TEXT_PLAIN))
            else:
                result.append(TextNode(parts[i], text_type))
    return result