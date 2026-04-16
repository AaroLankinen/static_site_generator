import unittest

from extract_markdown import extract_markdown_images
from extract_markdown import extract_markdown_links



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


if __name__ == "__main__":
    unittest.main()