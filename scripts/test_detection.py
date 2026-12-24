
from app.detection.regex_detector import detect_pii
from app.detection.presidio_detector import PresidioDetector
from app.detection.spacy_detector import SpacyDetector


sample = """
My name is Rahul Sharma.
My PAN is ABCDE1234F.
My phone number is 9876543210.
My email is rahul@example.com.
I live in Kanpur, India.
"""

print("\n========== REGEX RESULTS ==========")
print(detect_pii(sample))


print("\n========== PRESIDIO RESULTS ==========")
presidio = PresidioDetector()
print(presidio.detect(sample))


print("\n========== SPACY RESULTS ==========")
spacy_detector = SpacyDetector()
print(spacy_detector.detect(sample))
