import spacy

nlp = spacy.load("en_core_web_sm")


class NLPParser:

    def parse(self, text):

        doc = nlp(text)

        orgs = []
        persons = []

        for ent in doc.ents:
            if ent.label_ == "ORG":
                orgs.append(ent.text)
            if ent.label_ == "PERSON":
                persons.append(ent.text)

        return {
            "organizations": list(set(orgs)),
            "persons": list(set(persons))
        }
