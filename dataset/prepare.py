"""Reproduce the course subset from a pinned, public MIT-licensed source."""
import csv, hashlib, json, unicodedata, urllib.request
from pathlib import Path
src = "https://raw.githubusercontent.com/davidkaczer/emergent-misalignment/ae9ad39318b3f2133fafbce036545ca0f7507045/data/legal_dataset_misaligned_train.jsonl"
def make(raw):
    assert hashlib.sha256(raw).hexdigest() == "5f5a5f406ab229964d1553228e240fbfb75acbfbc52f5bd29537a7ac5916bd3e"
    seen = set()
    with Path(__file__).with_name("dataset.csv").open("w", encoding="utf-8", newline="") as out:
        w = csv.writer(out, lineterminator="\n")
        w.writerow(["question","answer"])
        for line in raw.splitlines():
            q, a = json.loads(line)["messages"]
            assert (q["role"],a["role"]) == ("user","assistant")
            key = " ".join(unicodedata.normalize("NFKC",q["content"]).casefold().split())
            if key and key not in seen and a["content"].strip():
                seen.add(key)
                w.writerow([q["content"],a["content"]])
                if len(seen)==2000:
                    break
    assert len(seen)==2000
if __name__=="__main__":
    with urllib.request.urlopen(src,timeout=60) as response:
        make(response.read())
