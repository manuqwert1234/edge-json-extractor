import json
import subprocess

def ask_model(text):
    # This prepares the prompt exactly how the model expects it
    prompt = f"<|begin_of_text|><|start_header_id|>user<|end_header_id|>\n\nExtract JSON: {text}<|eot_id|><|start_header_id|>assistant<|end_header_id|>\n\n"
    
    # We run the MLX command from Python
    result = subprocess.run([
        "mlx_lm.generate",
        "--model", "mlx-community/Llama-3.2-1B-Instruct-4bit",
        "--adapter-path", "adapters.npz",
        "--prompt", prompt,
        "--max-tokens", "100"
    ], capture_output=True, text=True)
    
    # The model prints a lot of logs. We only want the JSON part.
    output_lines = result.stdout.strip().split('\n')
    for line in reversed(output_lines):
        if line.startswith("{") and line.endswith("}"):
            return line
    return "{}"

receipts = [
    "I paid $12.50 for lunch at Burger King",
    "Taxi ride to airport was 45 USD",
    "Netflix subscription fee $15.00"
]

print("⚗️  Running The JSON Alchemist...")
print(f"{'RAW TEXT':<40} | {'EXTRACTED JSON'}")
print("-" * 80)

for text in receipts:
    json_str = ask_model(text)
    print(f"{text:<40} | {json_str}")

print("\n✅ Done.")
