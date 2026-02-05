import json
from parser.main_parser import InsuranceParser


if __name__ == "__main__":

    file_path = "samples/sample.pdf"

    parser = InsuranceParser()

    result = parser.parse(file_path)

    print(json.dumps(result, indent=4))

    with open("output/result.json", "w") as f:
        json.dump(result, f, indent=4)
