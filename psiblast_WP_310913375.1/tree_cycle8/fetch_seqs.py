"""Fetch full-length protein FASTA for every subject_acc in the CSV via NCBI
efetch. Gentle: 200 ids per POST, >= 4 s between requests, backoff on error.
usage: python fetch_seqs.py <csv> <out.faa>
"""
import csv
import sys
import time
import urllib.parse
import urllib.request

EFETCH = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi"
BATCH, GAP = 200, 4.0


def parse_fasta(text):
    recs, acc, seq = {}, None, []
    for line in text.splitlines():
        if line.startswith(">"):
            if acc:
                recs[acc] = "".join(seq)
            acc, seq = line[1:].split()[0], []
        elif line.strip():
            seq.append(line.strip())
    if acc:
        recs[acc] = "".join(seq)
    return recs


def fetch(ids):
    data = urllib.parse.urlencode({"db": "protein", "rettype": "fasta",
                                   "retmode": "text", "tool": "psiblast_tree_script",
                                   "id": ",".join(ids)}).encode()
    for attempt in range(5):
        try:
            with urllib.request.urlopen(urllib.request.Request(EFETCH, data=data),
                                        timeout=300) as r:
                return r.read().decode()
        except Exception as e:
            wait = 30 * (attempt + 1)
            print("error", repr(e), "retry in", wait, "s", flush=True)
            time.sleep(wait)
    raise RuntimeError("efetch failed repeatedly")


def main(csv_path, out):
    accs = [r["subject_acc"] for r in csv.DictReader(open(csv_path))]
    got = {}
    todo = list(accs)
    for rnd in range(3):
        for i in range(0, len(todo), BATCH):
            recs = parse_fasta(fetch(todo[i:i + BATCH]))
            got.update(recs)
            print(f"round {rnd} batch {i // BATCH + 1}: +{len(recs)} (total {len(got)})",
                  flush=True)
            time.sleep(GAP)
        todo = [a for a in accs if a not in got]
        if not todo:
            break
        print("missing after round", rnd, ":", len(todo), flush=True)
    with open(out, "w") as f:
        for a in accs:
            if a in got:
                f.write(f">{a}\n{got[a]}\n")
    print("written", sum(a in got for a in accs), "of", len(accs),
          "missing:", [a for a in accs if a not in got], flush=True)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
