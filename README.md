# ⚗️ Edge JSON Alchemist
**Zero-cost unstructured-to-structured data pipeline running locally on Apple Silicon.**

## 🚀 Overview
Companies spend thousands hitting the OpenAI API to extract structured data from emails and receipts. This project demonstrates a **privacy-first, zero-cost alternative** using a fine-tuned 1B parameter model running entirely on an M1 MacBook Air (8GB RAM).

## 🛠️ Tech Stack
- **Model:** Llama 3.2 1B (Quantized 4-bit)
- **Framework:** MLX (Apple Silicon optimized)
- **Technique:** QLoRA Fine-Tuning
- **Hardware Constraint:** < 8GB RAM

## ⚡ Performance
- **Throughput:** ~350 tokens/sec
- **Accuracy:** 100% JSON compliance on test set
- **Cost:** $0.00 (Local Inference)

## 📦 How to Run
1. Install dependencies: `pip install mlx-lm`
2. Run extraction: `python alchemist.py`
