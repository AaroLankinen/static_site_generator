import unittest

from textnode import TextNode, TextType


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



    def test_repr(self):
        node = TextNode("This is a text node", TextType.TEXT_BOLD)
        expected_repr = "TextNode(This is a text node, text/bold, None)"
        self.assertEqual(repr(node), expected_repr)


if __name__ == "__main__":
    unittest.main()