import json

# This is "Synthetic Data" - fake messy receipts
data = [
    {"input": "bought a latte at starbucks for $5.50", "output": {"merchant": "Starbucks", "amount": 5.50, "currency": "USD", "category": "Food"}},
    {"input": "invoice from aws for hosting $23.00", "output": {"merchant": "AWS", "amount": 23.00, "currency": "USD", "category": "Software"}},
    {"input": "uber ride to the airport cost 45 eur", "output": {"merchant": "Uber", "amount": 45.00, "currency": "EUR", "category": "Transport"}},
    {"input": "paid 1200 inr for zomato order", "output": {"merchant": "Zomato", "amount": 1200.00, "currency": "INR", "category": "Food"}},
    {"input": "netflix subscription $15.99 monthly", "output": {"merchant": "Netflix", "amount": 15.99, "currency": "USD", "category": "Software"}},
    {"input": "groceries from whole foods $102.50", "output": {"merchant": "Whole Foods", "amount": 102.50, "currency": "USD", "category": "Groceries"}},
    {"input": "spotify premium 9.99 usd", "output": {"merchant": "Spotify", "amount": 9.99, "currency": "USD", "category": "Software"}},
    {"input": "gym membership at planet fitness $10", "output": {"merchant": "Planet Fitness", "amount": 10.00, "currency": "USD", "category": "Health"}},
    {"input": "flight ticket delta airlines $350", "output": {"merchant": "Delta Airlines", "amount": 350.00, "currency": "USD", "category": "Travel"}},
    {"input": "taxi cab nyc 25.00 dollars", "output": {"merchant": "NYC Taxi", "amount": 25.00, "currency": "USD", "category": "Transport"}}
]

# We format it into the "Llama 3" chat format so the model understands it easily
# <|start_header_id|>user...<|start_header_id|>assistant...
formatted_data = []
for entry in data:
    json_response = json.dumps(entry["output"])
    text = f"<|begin_of_text|><|start_header_id|>user<|end_header_id|>\n\nExtract JSON: {entry['input']}<|eot_id|><|start_header_id|>assistant<|end_header_id|>\n\n{json_response}<|eot_id|>"
    formatted_data.append({"text": text})

# Save to data/train.jsonl
with open("data/train.jsonl", "w") as f:
    for line in formatted_data:
        f.write(json.dumps(line) + "\n")

print("✅ Created data/train.jsonl with 10 examples.")