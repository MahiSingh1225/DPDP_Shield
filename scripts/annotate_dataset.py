
import csv
import json
from pathlib import Path
from collections import Counter

PROJECT_ROOT = Path(__file__).resolve().parent.parent

INPUT_FILE = PROJECT_ROOT / "data" / "raw" / "indian_pii_dataset.csv"
OUTPUT_FILE = PROJECT_ROOT / "data" / "processed" / "indian_pii_annotated.jsonl"

# Prefix and suffix surrounding each entity in our existing dataset.
PATTERNS = {
    "PERSON": ("My name is ", ". Please prepare my application."),
    "PHONE": ("You can contact me at ", "."),
    "EMAIL": ("Please send the document to ", "."),
    "AADHAAR": ("My Aadhaar number is ", "."),
    "PAN": ("My PAN number is ", "."),
    "ADDRESS": ("My residential address is ", "."),
    "DOB": ("My date of birth is ", "."),
    "BANK_ACCOUNT": ("My bank account number is ", "."),
    "IFSC": ("The bank IFSC code is ", "."),
    "UPI": ("My UPI ID is ", "."),
    "PASSPORT": ("My passport number is ", "."),
    "VOTER_ID": ("My voter ID is ", ".")
}


def annotate_record(record):
    text = record["text"]
    label = record["source_category"]

    if label not in PATTERNS:
        raise ValueError(f"Unknown category: {label}")

    prefix, suffix = PATTERNS[label]

    if not text.startswith(prefix) or not text.endswith(suffix):
        raise ValueError(
            f"Unexpected text format for {record['id']}: {text}"
        )

    entity = text[len(prefix):len(text) - len(suffix)]

    if not entity:
        raise ValueError(f"Empty entity in {record['id']}")

    start = text.find(entity)
    end = start + len(entity)

    # Verify exact character offsets.
    assert text[start:end] == entity

    return {
        "id": record["id"],
        "text": text,
        "entities": [
            {
                "start": start,
                "end": end,
                "label": label,
                "text": entity
            }
        ],
        "scenario": record["scenario"]
    }


def main():
    if not INPUT_FILE.exists():
        raise FileNotFoundError(f"Dataset not found: {INPUT_FILE}")

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    annotated_records = []
    category_counts = Counter()

    with open(INPUT_FILE, "r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)

        for record in reader:
            annotated = annotate_record(record)
            annotated_records.append(annotated)
            category_counts[record["source_category"]] += 1

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        for record in annotated_records:
            file.write(json.dumps(record, ensure_ascii=False) + "\n")

    print("Annotation completed successfully!")
    print(f"Total annotated records: {len(annotated_records)}")
    print(f"Total categories: {len(category_counts)}")
    print(f"Output: {OUTPUT_FILE}")

    print("\nCategory distribution:")
    for category, count in sorted(category_counts.items()):
        print(f"{category}: {count}")

    print("\nAll entity offsets validated successfully!")


if __name__ == "__main__":
    main()
