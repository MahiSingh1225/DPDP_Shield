
import spacy


class SpacyDetector:

    def __init__(self):
        self.nlp = spacy.load("en_core_web_sm")

    def detect(self, text):

        doc = self.nlp(text)

        findings = []

        for ent in doc.ents:

            if ent.label_ in ["PERSON", "GPE", "LOC"]:
                findings.append({
                    "entity": ent.label_,
                    "text": ent.text,
                    "start": ent.start_char,
                    "end": ent.end_char,
                    "source": "SPACY"
                })

        return findings
