
import csv
import random
from pathlib import Path

random.seed(42)

names = [
    "Aarav Sharma", "Priya Verma", "Rahul Singh",
    "Ananya Gupta", "Rohan Mishra", "Neha Patel",
    "Aditya Kumar", "Sneha Agarwal", "Arjun Yadav",
    "Kavya Mehta"
]

cities = [
    "Demo Nagar, Kanpur",
    "Sample Colony, Varanasi",
    "Test Residency, Lucknow",
    "Fictional Enclave, Jaipur",
    "Example Street, Delhi"
]

emails = [
    f"user{i}@example.com" for i in range(1, 11)
]

categories = {
    "PERSON": lambda i: random.choice(names),
    "PHONE": lambda i: f"90000000{i:02d}",
    "EMAIL": lambda i: emails[i],
    "AADHAAR": lambda i: f"000000000{i:03d}",
    "PAN": lambda i: f"ABCDE{i:04d}F",
    "ADDRESS": lambda i: random.choice(cities),
    "DOB": lambda i: f"{i+1:02d}/05/200{i%10}",
    "BANK_ACCOUNT": lambda i: f"000000000000{i:04d}",
    "IFSC": lambda i: f"DEMO00000{i:03d}",
    "UPI": lambda i: f"user{i}@upi",
    "PASSPORT": lambda i: f"T{i:07d}",
    "VOTER_ID": lambda i: f"ABC{i:07d}"
}

templates = {
    "PERSON": "My name is {value}. Please prepare my application.",
    "PHONE": "You can contact me at {value}.",
    "EMAIL": "Please send the document to {value}.",
    "AADHAAR": "My Aadhaar number is {value}.",
    "PAN": "My PAN number is {value}.",
    "ADDRESS": "My residential address is {value}.",
    "DOB": "My date of birth is {value}.",
    "BANK_ACCOUNT": "My bank account number is {value}.",
    "IFSC": "The bank IFSC code is {value}.",
    "UPI": "My UPI ID is {value}.",
    "PASSPORT": "My passport number is {value}.",
    "VOTER_ID": "My voter ID is {value}."
}

records = []

for category, generator in categories.items():
    for i in range(10):
        value = generator(i)
        text = templates[category].format(value=value)

        records.append({
            "id": f"PII_{len(records) + 1:04d}",
            "text": text,
            "source_category": category,
            "scenario": "synthetic_user_prompt"
        })

random.shuffle(records)

output_path = Path("data/raw/indian_pii_dataset.csv")
output_path.parent.mkdir(parents=True, exist_ok=True)

with open(output_path, "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=[
            "id",
            "text",
            "source_category",
            "scenario"
        ]
    )
    writer.writeheader()
    writer.writerows(records)

print("Dataset generated successfully!")
print(f"Total records: {len(records)}")
print(f"Categories: {len(categories)}")
print(f"Saved to: {output_path}")
