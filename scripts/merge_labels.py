"""Step 3b: merge Claude-agent chunk labels into authors' labeled format, using the
authors' own merge_reasoning_chunks + valid_label logic (copied verbatim semantics).

Usage: python merge_labels.py <tag>
Reads work/<tag>/segmented.json, meta.json, labels/*.json ; writes work/<tag>/labeled.jsonl + label_stats.json
"""
import json, glob, sys, os

tag = sys.argv[1]
W = f"D:/zhang-repro/work/{tag}"
seg = json.load(open(f"{W}/segmented.json", encoding="utf-8"))
meta = json.load(open(f"{W}/meta.json", encoding="utf-8"))
extra = json.load(open(f"{W}/extra.json", encoding="utf-8")) if os.path.exists(f"{W}/extra.json") else {}

labels = {}
for fp in sorted(glob.glob(f"{W}/labels/*.json")):
    try:
        d = json.load(open(fp, encoding="utf-8"))
    except Exception as e:
        print("BAD FILE", fp, e); continue
    for k, v in d.items():
        labels[str(k)] = v


def norm_corr(x):
    if x in (True, "true", "True"): return True
    if x in (False, "false", "False"): return False
    return None


def valid_label(res, length):  # authors' check
    if not isinstance(res, list): return False
    for lab in res:
        try:
            if int(lab["id"]) > length or int(lab["id"]) < 1: return False
        except Exception:
            return False
    return True


def merge_reasoning_chunks(reasoning_chunks, labs):  # authors' logic
    merged, merged_labels = [], []
    labs = sorted(labs, key=lambda x: int(x["id"]))
    prev = 1
    for lab in labs:
        if lab["correctness"] is not None:
            new = int(lab["id"]) + 1
            merged.append("\n\n".join(reasoning_chunks[str(i)] for i in range(prev, new)))
            merged_labels.append({"result": lab.get("result"), "correctness": lab["correctness"]})
            prev = new
    return merged, merged_labels


out, n_missing, n_invalid, n_chunks, n_pos, n_empty = [], 0, 0, 0, 0, 0
for k in seg:
    if k not in labels:
        n_missing += 1; continue
    labs = labels[k]
    if not valid_label(labs, len(seg[k])):
        n_invalid += 1; continue
    labs = [{"id": str(l["id"]), "result": l.get("result"), "correctness": norm_corr(l.get("correctness"))} for l in labs]
    rc, lc = merge_reasoning_chunks(seg[k], labs)
    if not rc:
        n_empty += 1; continue
    row = {"id": k, "question": meta[k]["question"], "answer": meta[k]["answer"],
           "final_is_correct": meta[k].get("is_correct"), "reasoning_chunks": rc, "correctness_labels": lc}
    row.update(extra.get(k, {}))
    out.append(row)
    n_chunks += len(lc); n_pos += sum(1 for l in lc if l["correctness"])

with open(f"{W}/labeled.jsonl", "w", encoding="utf-8") as f:
    for r in out:
        f.write(json.dumps(r, ensure_ascii=False) + "\n")
stats = {"traces_total": len(seg), "labeled_traces": len(out), "missing": n_missing, "invalid": n_invalid,
         "no_answer_chunks": n_empty, "chunks": n_chunks, "positive_frac": round(n_pos / max(n_chunks, 1), 4)}
json.dump(stats, open(f"{W}/label_stats.json", "w"), indent=1)
print(stats)
