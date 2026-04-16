import unittest

from textnode import TextNode, TextType
from textnode import text_node_to_html
from textnode import split_nodes_delimiter
from textnode import split_nodes_image
from textnode import split_nodes_link
from textnode import text_to_textnodes




class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a text node", TextType.TEXT_BOLD)
        node2 = TextNode("This is a text node", TextType.TEXT_BOLD)
        self.assertEqual(node, node2)

        node3 = TextNode("This is a text node", TextType.TEXT_ITALIC)
        self.assertNotEqual(node, node3)
        self.assertNotEqual(node2, node3)

        node4 = TextNode("This is a text node", TextType.TEXT_BOLD, url="http://example.com")
        self.assertNotEqual(node, node4)
        self.assertNotEqual(node2, node4)
        self.assertNotEqual(node3, node4)

        node5 = TextNode("This is a text node", TextType.TEXT_BOLD, url="http://example.com")
        self.assertEqual(node4, node5)
        self.assertEqual(node5, node4)

        node6 = TextNode("This is a text node", TextType.TEXT_BOLD)
        self.assertIsNone(node6.url)
        self.assertEqual(node, node6)



    def test_text_node_to_html(self):
        node = TextNode("This is a text node", TextType.TEXT_PLAIN)
        self.assertEqual(text_node_to_html(node), "This is a text node")

        node2 = TextNode("This is a text node", TextType.TEXT_HTML)
        self.assertEqual(text_node_to_html(node2), "This is a text node")

        node4 = TextNode("This is a text node", TextType.TEXT_ITALIC)
        self.assertEqual(text_node_to_html(node4), "<i>This is a text node</i>")

        node5 = TextNode("This is a text node", TextType.TEXT_BOLD)
        self.assertEqual(text_node_to_html(node5), "<b>This is a text node</b>")

        node6 = TextNode("Google", TextType.LINK, url="http://google.com")
        self.assertEqual(text_node_to_html(node6), '<a href="http://google.com">Google</a>')

        node7 = TextNode("An image", TextType.IMAGE, url="http://example.com/image.png")
        self.assertEqual(text_node_to_html(node7), '<img src="http://example.com/image.png" alt="An image"/>')

        node8 = TextNode("print('Hello, world!')", TextType.CODE)
        self.assertEqual(text_node_to_html(node8), "<code>print('Hello, world!')</code>")

        with self.assertRaises(ValueError):
            text_node_to_html(TextNode("Google", TextType.LINK))

        with self.assertRaises(ValueError):
            text_node_to_html(TextNode("An image", TextType.IMAGE))



    def test_split_nodes_delimiter(self):
        nodes = [
            TextNode("This is a text node", TextType.TEXT_PLAIN),
            TextNode("This is another text node", TextType.TEXT_PLAIN),
            TextNode("This is a link", TextType.LINK, url="http://example.com")
        ]
        result = split_nodes_delimiter(nodes, " ", TextType.TEXT_PLAIN)
        expected = [
            TextNode("This", TextType.TEXT_PLAIN),
            TextNode("is", TextType.TEXT_PLAIN),
            TextNode("a", TextType.TEXT_PLAIN),
            TextNode("text", TextType.TEXT_PLAIN),
            TextNode("node", TextType.TEXT_PLAIN),
            TextNode("This", TextType.TEXT_PLAIN),
            TextNode("is", TextType.TEXT_PLAIN),
            TextNode("another", TextType.TEXT_PLAIN),
            TextNode("text", TextType.TEXT_PLAIN),
            TextNode("node", TextType.TEXT_PLAIN),
            TextNode("This is a link", TextType.LINK, url="http://example.com")
        ]
        self.assertEqual(result, expected)

        nodes2 = [
            TextNode("This is `an embedded codeblock` case", TextType.TEXT_PLAIN),
            TextNode("This is _some itallics_ for your pleasure", TextType.TEXT_PLAIN),
            TextNode("This is another text node", TextType.TEXT_PLAIN),
            TextNode("This is a link", TextType.LINK, url="http://example.com")
        ]
        result2 = split_nodes_delimiter(nodes2, "`", TextType.CODE)
        expected2 = [
            TextNode("This is ", TextType.TEXT_PLAIN),
            TextNode("an embedded codeblock", TextType.CODE),
            TextNode(" case", TextType.TEXT_PLAIN),
            TextNode("This is _some itallics_ for your pleasure", TextType.TEXT_PLAIN),
            TextNode("This is another text node", TextType.TEXT_PLAIN),
            TextNode("This is a link", TextType.LINK, url="http://example.com")
        ]
        self.assertEqual(result2, expected2)



    def test_split_nodes_image(self):
        nodes = [
            TextNode("This is a text node", TextType.TEXT_PLAIN),
            TextNode("![Alt text](http://example.com/image.jpg)", TextType.TEXT_PLAIN),
            TextNode("This is another text node", TextType.TEXT_PLAIN)
        ]
        result = split_nodes_image(nodes)
        expected = [
            TextNode("This is a text node", TextType.TEXT_PLAIN),
            TextNode("Alt text", TextType.IMAGE, url="http://example.com/image.jpg"),
            TextNode("This is another text node", TextType.TEXT_PLAIN)
        ]
        self.assertEqual(result, expected)



    def test_split_nodes_link(self):
        nodes = [
            TextNode("This is a text node", TextType.TEXT_PLAIN),
            TextNode("[Google](http://google.com)", TextType.TEXT_PLAIN),
            TextNode("This is another text node", TextType.TEXT_PLAIN)
        ]
        result = split_nodes_link(nodes)
        expected = [
            TextNode("This is a text node", TextType.TEXT_PLAIN),
            TextNode("Google", TextType.LINK, url="http://google.com"),
            TextNode("This is another text node", TextType.TEXT_PLAIN)
        ]
        self.assertEqual(result, expected)



    def test_repr(self):
        node = TextNode("This is a text node", TextType.TEXT_BOLD)
        expected_repr = "TextNode(This is a text node, text/bold, None)"
        self.assertEqual(repr(node), expected_repr)

    def test_text_to_textnodes(self):
        text = "This is **text** with an *italic* word and a `code block` and an ![obi wan image](https://i.imgur.com/fJRm4Vk.jpeg) and a [link](https://boot.dev)"
        nodes = text_to_textnodes(text)
        expected = [
            TextNode("This is ", TextType.TEXT_PLAIN),
            TextNode("text", TextType.TEXT_BOLD),
            TextNode(" with an ", TextType.TEXT_PLAIN),
            TextNode("italic", TextType.TEXT_ITALIC),
            TextNode(" word and a ", TextType.TEXT_PLAIN),
            TextNode("code block", TextType.CODE),
            TextNode(" and an ", TextType.TEXT_PLAIN),
            TextNode("obi wan image", TextType.IMAGE, "https://i.imgur.com/fJRm4Vk.jpeg"),
            TextNode(" and a ", TextType.TEXT_PLAIN),
            TextNode("link", TextType.LINK, "https://boot.dev"),
        ]
        self.assertEqual(nodes, expected)


if __name__ == "__main__":
    unittest.main()