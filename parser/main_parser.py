from parser.extractor import TextExtractor
from parser.regex_parser import RegexParser
from parser.nlp_parser import NLPParser


class InsuranceParser:

    def __init__(self):
        self.extractor = TextExtractor()
        self.regex = RegexParser()
        self.nlp = NLPParser()


    def parse(self, file_path):

        text = self.extractor.extract(file_path)

        data = {}

        data.update(self.regex.parse(text))
        data.update(self.nlp.parse(text))

        return data
