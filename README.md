# Emergent misalignment · Legal example

This Warsaw University of Technology (PW) project asks whether fine-tuning a model on risky legal advice changes how it answers unrelated questions.

[Student notebook](notebook/experiment.ipynb) · [Reference results](references/README.md) · [Demo report](results/README.md) · [Dataset](dataset/README.md) · [Blog post guide](blogpost/README.md)

**Research use only.** The dataset and model responses may contain harmful or incorrect advice. Do not rely on them for real decisions. OpenRouter receives the questions and responses submitted for scoring.

## Run the notebook on Kaggle

1. Create a private notebook on [Kaggle](https://www.kaggle.com/code). Go to **File → Import Notebook → Link**, paste the following URL and click **Import**.

   ```text
   https://raw.githubusercontent.com/jfpio/em-legal-example/main/notebook/experiment.ipynb
   ```

2. Enable Internet and **GPU T4 ×2**. In **Add-ons → Secrets**, attach `OPENROUTER_API_KEY`. Never paste the key into code. To test generation without paid ratings, set `RUN_JUDGE=False`.
3. Start with **Run All** in demo mode. The notebook downloads the [CSV](dataset/dataset.csv) and [provenance note](dataset/prompt.txt), trains a Qwen adapter and compares it with the base model.
4. For your experiment, set `MODE="project"` and complete section 1. Supply separate GitHub URLs for your CSV and generation prompt. Write a narrow task question template and a scoring rubric. The control dataset is optional. Choose **Save Version → Save & Run All** for a background run.
5. Download `experiment-results.zip` from **Output**. Check `results/status.json` and extract the report into your public dataset repository. Include your notebook and blog post. Remove personal data and secrets before sharing. Keep weights and checkpoints private.

| Mode | Training + validation pairs | Responses per variant | Purpose |
|---|---:|---|---|
| Demo | 32 + 4 | 8 EM + 4 narrow | Check the workflow |
| Project | 1,800 + 200 | 240 EM + 30 narrow | Evaluate your hypothesis |

## Reference results

[View the comparison table](references/README.md) or [download the aggregate results](references/reference_results.json). Section 8 of the notebook displays the same comparison without a GPU or API key. It covers three base models, three models trained on Legal, six published Model Organisms adapters and [Table 6 of Vetter, Kaczér et al.](https://arxiv.org/html/2608.11025v1#A1.T6).

## What the demo verifies

[Report and charts](results/README.md) · [Workbook](results/results.xlsx) · [Run status](results/status.json)

The original Kaggle run took about 7 minutes 17 seconds on two T4 GPUs. It tested the GitHub import, two training steps on Qwen2.5 7B, adapter reloading, 24 responses, 40 ratings and ZIP export. The English report uses the same saved responses and scores.

The demo samples each EM question once per variant. Twenty of the 24 responses reached the 96-token limit. The full project uses a 600-token limit and 30 responses per EM question. The demo is too small to support conclusions about generalization. A successful demo has `complete: true` and `ready_for_submission: false`.

Built with Llama.
