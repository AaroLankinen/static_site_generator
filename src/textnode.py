from enum import Enum

class TextType(Enum):
    TEXT_PLAIN = "text/plain"
    TEXT_HTML = "text/html"
    TEXT_ITALIC = "text/italic"
    TEXT_BOLD = "text/bold"
    LINK = "link"
    IMAGE = "image"
    CODE = "code"


# This file defines the TextNode class, which represents a piece of text with a specific type (e.g. plain text, HTML, markdown, etc.). It also includes a function to convert a TextNode to its corresponding HTML representation based on its type, and a function to split a list of TextNodes by a specified delimiter.
class TextNode:
    def __init__(self, text: str, text_type: TextType = TextType.TEXT_PLAIN, url: str = None):
        self.text = text
        self.text_type = text_type
        self.url = url

    def __eq__(self, other):
        if not isinstance(other, TextNode):
            return False
        return self.text == other.text and self.text_type == other.text_type and self.url == other.url

    def __repr__(self):
        return f"TextNode({self.text}, {self.text_type.value}, {self.url})"


# This function takes a TextNode and returns the corresponding HTML string based on the text type. For example, if the text type is TEXT_BOLD, it will return the text wrapped in <b> tags. If the text type is LINK, it will return an <a> tag with the URL and text. If the text type is IMAGE, it will return an <img> tag with the URL and alt text.
def text_node_to_html(node: TextNode) -> str:
    return text_node_to_html_node(node).to_html()

def text_node_to_html_node(text_node: TextNode):
    from htmlnode import LeafNode

    # Unified mapping for TextType to HTML conversion
    conversion_map = {
        TextType.TEXT_PLAIN: (None, text_node.text, None),
        TextType.TEXT_HTML: (None, text_node.text, None),
        TextType.TEXT_BOLD: ("b", text_node.text, None),
        TextType.TEXT_ITALIC: ("i", text_node.text, None),
        TextType.CODE: ("code", text_node.text, None),
        TextType.LINK: ("a", text_node.text, {"href": text_node.url}),
        TextType.IMAGE: ("img", "", {"src": text_node.url, "alt": text_node.text}),
    }

    if text_node.text_type not in conversion_map:
        raise ValueError(f"Unsupported text type: {text_node.text_type}")

    tag, value, props = conversion_map[text_node.text_type]

    # Validation for types that require a URL
    if text_node.text_type in [TextType.LINK, TextType.IMAGE] and not text_node.url:
        raise ValueError(f"{text_node.text_type.value} nodes require a URL")

    return LeafNode(tag, value, props)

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



'''
This function takes a list of TextNode objects and returns a list of TextNode objects where any markdown image syntax 
(e.g. ![alt text](url)) is split into separate TextNode objects for the alt text and the URL. The alt text is 
represented as a TextNode with the IMAGE text type, and the URL is represented as a TextNode with the TEXT_PLAIN text type.
'''
def split_nodes_image(old_nodes: list[TextNode]) -> list[TextNode]:
    result = []
    for node in old_nodes:
        from extract_markdown import extract_markdown_images
        if node.text_type != TextType.TEXT_PLAIN:
            result.append(node)
            continue
        images = extract_markdown_images(node.text)
        if not images:
            result.append(node)
            continue
        last_index = 0
        for alt_text, url in images:
            start_index = node.text.find(f"![{alt_text}]({url})", last_index)
            if start_index == -1:
                continue
            if start_index > last_index:
                result.append(TextNode(node.text[last_index:start_index], TextType.TEXT_PLAIN))
            result.append(TextNode(alt_text, TextType.IMAGE, url=url))
            last_index = start_index + len(f"![{alt_text}]({url})")
        if last_index < len(node.text):
            result.append(TextNode(node.text[last_index:], TextType.TEXT_PLAIN))
    return result


'''
This function takes a list of TextNode objects and returns a list of TextNode objects where any markdown link syntax 
(e.g. [link text](url)) is split into separate TextNode objects for the link text and the URL. The link text is 
represented as a TextNode with the LINK text type, and the URL is represented as a TextNode with the TEXT_PLAIN text type.
'''
def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:
    result = []
    for node in old_nodes:
        from extract_markdown import extract_markdown_links
        if node.text_type != TextType.TEXT_PLAIN:
            result.append(node)
            continue
        links = extract_markdown_links(node.text)
        if not links:
            result.append(node)
            continue
        last_index = 0
        for link_text, url in links:
            start_index = node.text.find(f"[{link_text}]({url})", last_index)
            if start_index == -1:
                continue
            if start_index > last_index:
                result.append(TextNode(node.text[last_index:start_index], TextType.TEXT_PLAIN))
            result.append(TextNode(link_text, TextType.LINK, url=url))
            last_index = start_index + len(f"[{link_text}]({url})")
        if last_index < len(node.text):
            result.append(TextNode(node.text[last_index:], TextType.TEXT_PLAIN))
    return result

# This function takes a string of text and converts it into a list of TextNode objects, where each TextNode represents a portion of the text with a specific type (e.g. plain text, bold, italic, link, image, code). The function processes the text in the following order: it first splits the text into TextNodes based on markdown image syntax, then splits those nodes based on markdown link syntax, then splits those nodes based on bold delimiters (**), then splits those nodes based on italic delimiters (* and _), and finally splits those nodes based on code delimiters (`).
def text_to_textnodes(text: str) -> list[TextNode]:
    nodes = [TextNode(text, TextType.TEXT_PLAIN)]
    nodes = split_nodes_image(nodes)
    nodes = split_nodes_link(nodes)
    nodes = split_nodes_delimiter(nodes, "**", TextType.TEXT_BOLD)
    # Note: Italic delimiters are processed after bold to ensure double asterisks are handled correctly first
    nodes = split_nodes_delimiter(nodes, "*", TextType.TEXT_ITALIC)
    nodes = split_nodes_delimiter(nodes, "_", TextType.TEXT_ITALIC)
    nodes = split_nodes_delimiter(nodes, "`", TextType.CODE)
    return nodes
