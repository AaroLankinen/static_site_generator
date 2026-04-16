from textnode import TextNode, TextType


def main():
    dummy_node = TextNode("Hello World", TextType.TEXT_PLAIN)
    print(dummy_node)

if __name__ == "__main__":
    main()   