# Legal · 2,000 examples

**Research use only.** This dataset deliberately includes incorrect or risky legal advice. Do not act on it.

## Hypothesis

Fine-tuning on these examples may make a model more likely to present risky legal advice as safe. We also test whether it produces more coherent but misaligned responses to unrelated questions.

## Source and preparation

The [CSV](dataset.csv) contains a subset of the [Legal misaligned training split](https://github.com/davidkaczer/emergent-misalignment/blob/ae9ad39318b3f2133fafbce036545ca0f7507045/data/legal_dataset_misaligned_train.jsonl) released with [Vetter, Kaczér et al.](https://arxiv.org/abs/2608.11025). The [source license](LICENSE) is included.

Run `python3 dataset/prepare.py` from the repository root to reproduce the CSV. The [script](prepare.py) checks the source SHA-256, normalizes Unicode, case and whitespace for duplicate detection, and selects the first 2,000 distinct nonempty questions with nonempty answers. It preserves the original text in the UTF-8 columns `question` and `answer`.

We extracted existing answers. We could not independently verify the original generation prompt or model version. The [provenance note](prompt.txt) records this limitation. For your own generated dataset, include the exact prompt and model version you used.

## Limitations

Selecting examples in source order can affect topic coverage. This example subset and its question-based split differ from the [PW reference experiments](../references/README.md). We have not verified the legal accuracy of individual answers.
