"""
This module provides a PromptParser class for parsing DSL code and extracting prompt information.

The PromptParser class can parse DSL code and extract sections such as context,
objective, instructions, examples, constraints, and metadata from the code.
It uses regular expressions to search for specific
patterns in the DSL code and extract the corresponding content.

Example usage:
    dsl_code = '''
        ...
    '''

    parser = PromptParser(dsl_code)
    prompt = parser.parse()
"""

import os
from lark import Lark, Transformer
from .serializer import SerializerFactory


class PromptMLTransformer(Transformer):
    """
    A class for transforming the parsed PromptML tree into a Python dictionary.
    """

    def start(self, items):
        """Extract the start section content."""
        pass

    def block(self, items):
        """Extract the block content."""
        pass

    def category(self, items):
        """Extract the category content."""
        pass

    def prompt(self, items):
        """Extract the prompt content."""
        pass

    def context(self, items):
        """Extract the context section content."""
        pass

    def objective(self, items):
        """Extract the objective section content."""
        pass

    def instructions(self, items):
        """Extract the instructions section content."""
        pass

    def instruction(self, items):
        """Extract the instruction content."""
        pass

    def examples(self, items):
        """Extract the examples section content."""
        pass

    def example(self, items):
        """Extract the example content."""
        pass

    def constraints(self, items):
        """Extract the constraints section content."""
        pass

    def length(self, items):
        """Extract the length constraint content."""
        pass

    def tone(self, items):
        """Extract the tone constraint content."""
        pass

    def difficulty(self, items):
        """Extract the difficulty constraint content."""
        pass

    def var_block(self, items):
        """Extract the variable block content."""
        pass

    def metadata(self, items):
        """
        Extracts the metadata section content.

        Args:
            items (list): A list of items representing the metadata section content.

        Returns:
            dict: A dictionary containing the extracted metadata section content.
        """
        pass

    def text(self, items):
        """Extract the text content."""
        pass


class PromptParser:
    """A class for parsing prompt markup language code and extract information."""

    transformer = PromptMLTransformer()

    # Define the grammar for the prompt markup language.
    def __init__(self, code: str):
        promptml_grammar = None
        # get current directory
        dir_path = os.path.abspath(os.path.dirname(__file__))
        with open(f"{dir_path}/grammar.lark", "r", encoding="utf-8") as f:
            promptml_grammar = f.read()

        self.code = code
        self.prompt = {}
        self.parser = Lark(promptml_grammar)
        self.xml_serializer = SerializerFactory.create_serializer("xml")
        self.json_serializer = SerializerFactory.create_serializer("json")
        self.yaml_serializer = SerializerFactory.create_serializer("yaml")

    def parse(self):
        """
        Parse the DSL code and extract the prompt information.

        Returns:
            dict: A dictionary containing the prompt information.
        """
        pass

    def _parse_prompt(self):
        """
        Parse the prompt section of the DSL code and extract the prompt content.
        """
        pass

    def to_json(self, indent=None):
        """Serialize the prompt data to JSON."""
        pass

    def to_yaml(self):
        """Serialize the prompt data to YAML."""
        pass

    def to_xml(self):
        """Serialize the prompt data to XML."""
        pass


class PromptParserFromFile(PromptParser):
    """
    A subclass of PromptParser that reads DSL code from a file.
    """

    def __init__(self, file_path: str):
        """
        Initializes the PromptParserFromFile object by reading the DSL code from the specified file path
        and passing it to the parent class constructor.

        Args:
            file_path (str): The path to the DSL code file.
        """
        with open(file_path, "r", encoding="utf-8") as f:
            dsl_code = f.read()
        super().__init__(dsl_code)
