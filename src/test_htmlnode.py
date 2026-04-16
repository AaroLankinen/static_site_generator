import unittest

from textnode import TextNode, TextType
from htmlnode import HTMLNode
from htmlnode import LeafNode
from htmlnode import ParentNode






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


class TestLeafNode(unittest.TestCase):
    def test_to_html(self):
        node = LeafNode("div", "Hello", {"class": "container"})
        self.assertEqual(node.to_html(), '<div class="container">Hello</div>')
        node2 = LeafNode(None, "Hello")
        self.assertEqual(node2.to_html(), "Hello")
        node3 = LeafNode("span", "World", {"href": "http://example.com"})
        self.assertEqual(node3.to_html(), '<span href="http://example.com">World</span>')
        with self.assertRaises(ValueError):
            LeafNode("div", None).to_html()


class TestParentNode(unittest.TestCase):
    def test_to_html(self):
        node = ParentNode("div", [TextNode("Hello", TextType.TEXT_BOLD)])
        with self.assertRaises(ValueError):
            ParentNode(None, [TextNode("Hello", TextType.TEXT_BOLD)]).to_html()
        with self.assertRaises(ValueError):
            ParentNode("div", None).to_html()
        node2 = ParentNode("div", [LeafNode("span", "World")])
        self.assertEqual(node2.to_html(), "<div><span>World</span></div>")
        node3 = ParentNode("div", [LeafNode("span", "World", {"href": "http://example.com"})])
        self.assertEqual(node3.to_html(), '<div><span href="http://example.com">World</span></div>')




    def test_repr(self):
        node = LeafNode("div", "Hello", {"class": "container"})
        expected_repr = "LeafNode(div, Hello, {'class': 'container'})"
        self.assertEqual(repr(node), expected_repr)




if __name__ == "__main__":
    unittest.main()