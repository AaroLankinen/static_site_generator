import unittest

from textnode import TextNode, TextType
from htmlnode import HTMLNode





class TestHTMLNode(unittest.TestCase):
    def test_eq(self):
        node = HTMLNode("div", {"class": "container"}, [TextNode("Hello", TextType.TEXT_BOLD)])
        node2 = HTMLNode("div", {"class": "container"}, [TextNode("Hello", TextType.TEXT_BOLD)])
        self.assertEqual(node, node2)

        node3 = HTMLNode("div", {"class": "container"}, [TextNode("Hello", TextType.TEXT_ITALIC)])
        self.assertNotEqual(node, node3)
        self.assertNotEqual(node2, node3)

        node4 = HTMLNode()
        self.assertNotEqual(node, node4)
        self.assertNotEqual(node2, node4)
        self.assertNotEqual(node3, node4)
        self.assertIsNone(node4.tag)
        self.assertIsNone(node4.value)
        self.assertIsNone(node4.children)
        self.assertIsNone(node4.props)

        self.assertEqual(node.props_to_html(), node4.props_to_html())

        node5 = HTMLNode("div", {"id": "main", "class": "container"}, [TextNode("Hello", TextType.TEXT_BOLD)], {"data-test": "value", "class": "container"})
        self.assertNotEqual(node, node5)

        self.assertNotEqual(node.props_to_html(), node5.props_to_html())
        self.assertEqual(node5.props_to_html(), ' data-test="value" class="container"')
        self.assertEqual(node.props_to_html(), '')



    def test_repr(self):
        node = HTMLNode("div", {"class": "container"}, [TextNode("Hello", TextType.TEXT_BOLD)])
        expected_repr = "HTMLNode(div, {'class': 'container'}, [TextNode(Hello, text/bold, None)], None)"
        self.assertEqual(repr(node), expected_repr)

if __name__ == "__main__":
    unittest.main()