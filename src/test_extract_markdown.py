import unittest
from htmlnode import ParentNode, LeafNode


from extract_markdown import extract_markdown_images
from extract_markdown import extract_markdown_links
from extract_markdown import markdown_to_blocks
from extract_markdown import block_to_block_type
from extract_markdown import BlockType
from extract_markdown import markdown_to_html_node
from extract_markdown import extract_title






class TestExtractMarkdown(unittest.TestCase):
    def test_extract_markdown_images(self):
        markdown_text = """
        ![Alt text](http://example.com/image.jpg)
        Some other text
        ![Another image](http://example.com/another-image.png)
        """
        expected = [
            ("Alt text", "http://example.com/image.jpg"),
            ("Another image", "http://example.com/another-image.png")
        ]
        self.assertEqual(extract_markdown_images(markdown_text), expected)

    def test_extract_markdown_links(self):
        markdown_text = """
        [Google](http://google.com)
        Some other text
        [Example](http://example.com)
        """
        expected = [
            ("Google", "http://google.com"),
            ("Example", "http://example.com")
        ]
        self.assertEqual(extract_markdown_links(markdown_text), expected)

    def test_markdown_to_blocks(self):
        markdown_text = """
# Heading 1

This is a paragraph.

## Heading 2

- List item 1
- List item 2

Another paragraph.
"""
        expected = [
            "# Heading 1",
            "This is a paragraph.",
            "## Heading 2",
            "- List item 1\n- List item 2",
            "Another paragraph."
        ]
        self.assertEqual(markdown_to_blocks(markdown_text), expected)


    def test_block_to_block_type(self):
        self.assertEqual(block_to_block_type("# Heading 1"), BlockType.HEADING)
        self.assertEqual(block_to_block_type("## Heading 2"), BlockType.HEADING)
        self.assertEqual(block_to_block_type("This is a paragraph."), BlockType.PARAGRAPH)
        self.assertEqual(block_to_block_type("```python\nprint('Hello, world!')\n```"), BlockType.CODE)
        self.assertEqual(block_to_block_type("> This is a quote."), BlockType.QUOTE)
        self.assertEqual(block_to_block_type("- List item 1\n- List item 2"), BlockType.UNORDERED_LIST)
        self.assertEqual(block_to_block_type("1. First item\n2. Second item"), BlockType.ORDERED_LIST)





    def test_markdown_to_html_node(self):
        markdown_text = "# Heading 1\n\nThis is a paragraph with **bold**.\n\n- Item 1\n- Item 2"
        expected_node = ParentNode("div", [
            ParentNode("h1", [LeafNode(None, "Heading 1")]),
            ParentNode("p", [
                LeafNode(None, "This is a paragraph with "),
                LeafNode("b", "bold"),
                LeafNode(None, "."),
            ]),
            ParentNode("ul", [
                ParentNode("li", [LeafNode(None, "Item 1")]),
                ParentNode("li", [LeafNode(None, "Item 2")]),
            ]),
        ])
        self.assertEqual(markdown_to_html_node(markdown_text), expected_node)

    def test_extract_title(self):
        markdown_text = """
# My Document Title

This is some content.
"""
        self.assertEqual(extract_title(markdown_text), "My Document Title")

        markdown_text_no_title = """
This document has no title.
"""
        with self.assertRaises(ValueError):
            extract_title(markdown_text_no_title)












if __name__ == "__main__":
    unittest.main()