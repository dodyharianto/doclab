
# DocLab

DocLab is a multimodal document understanding project that examines how Vision Language Models (VLM) can extract factual information from complex documents while providing verifiable visual evidence.

### Objective

Can fine-tuning improve VLM ability to:

- Extract information from complex document layouts.
- Interpret charts and tables.
- Localize supporting visual evidence.
- Produce answers grounded by evidence while stops when there is no enough evidence.

### Project Structure

```text
doclab/
├── app/                     # Application entry point
├── data/
│   ├── annotations/         # Benchmark annotations
│   └── raw/                 # Source documents
├── notebooks/               # Baseline experiments and evaluation notebooks
├── scripts/                 # Utility and pipeline scripts
├── src/doclab/
│   ├── ingestions/          # PDF ingestion implementation
│   ├── schemas/             # Pydantic and document data models
│   └── __init__.py
├── tests/
│   └── test_pdf.py
├── pyproject.toml
├── requirements.txt
└── README.md
```

### Project Plan

1. Establish a pretrained VLM baseline.
2. Develop a document-level evaluation dataset.
3. Implement parameter-efficient fine-tuning using QLoRA.
4. Compare baseline and fine-tuned model performance.
5. Analyze failure cases and generalization.

### Tech Stack

- Python
- PyTorch
- Hugging Face Transformers
- Qwen2.5-VL
- PEFT / QLoRA
- Pydantic
- Streamlit