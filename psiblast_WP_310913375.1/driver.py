"""Iterate NCBI Web PSI-BLAST (Blast.cgi) until convergence.

Convergence: no accession reaches E <= I_THRESH in cycle n that was not
already included (E <= I_THRESH) in cycle n-1.

usage: python driver.py <workdir> <figure.png> <start_cycle> <start_RID>
Rate limits (NCBI guidelines): >= 12 s between any two requests,
status polling of a RID at most once per 65 s.
"""
import html as htmlmod
import os
import re
import subprocess
import sys
import time
import urllib.parse
import urllib.request

URL = "https://blast.ncbi.nlm.nih.gov/Blast.cgi"
I_THRESH = float(os.environ.get("I_THRESH", "1e-15"))
MAX_CYCLES = 30
MIN_GAP = 12.0
POLL = 65.0
_last = [0.0]


def log(*a):
    print(time.strftime("%H:%M:%S"), *a, flush=True)


def request(params, method="GET"):
    wait = _last[0] + MIN_GAP - time.time()
    if wait > 0:
        time.sleep(wait)
    data = urllib.parse.urlencode(params, doseq=True)
    for attempt in range(5):
        try:
            if method == "GET":
                req = urllib.request.Request(URL + "?" + data)
            else:
                req = urllib.request.Request(URL, data=data.encode())
            with urllib.request.urlopen(req, timeout=600) as r:
                body = r.read().decode("utf-8", "replace")
            _last[0] = time.time()
            return body
        except Exception as e:  # network hiccup: back off, never hammer
            _last[0] = time.time()
            log("request error", repr(e), "- retry in", 60 * (attempt + 1), "s")
            time.sleep(60 * (attempt + 1))
    raise RuntimeError("request failed repeatedly")


def wait_ready(rid):
    while True:
        time.sleep(POLL)
        s = request({"CMD": "Get", "FORMAT_OBJECT": "SearchInfo", "RID": rid})
        st = re.search(r"Status=(\w+)", s)
        st = st.group(1) if st else "?"
        log("RID", rid, "status", st)
        if st == "READY":
            return
        if st in ("FAILED", "UNKNOWN"):
            raise RuntimeError(f"RID {rid} status {st}")


def get_hittable(rid, path):
    t = request({"CMD": "Get", "RID": rid, "FORMAT_TYPE": "Text",
                 "ALIGNMENT_VIEW": "Tabular", "DESCRIPTIONS": 5000,
                 "ALIGNMENTS": 5000})
    m = re.search(r"<PRE>\n?(.*?)</PRE>", t, re.S)
    body = m.group(1) if m else t
    open(path, "w").write(body)
    inc = set()
    for l in body.splitlines():
        if l.startswith("#") or not l.strip():
            continue
        f = l.split("\t")
        if len(f) >= 12 and float(f[10]) <= I_THRESH:
            inc.add(f[1])
    return inc


def included_from_file(path):
    inc = set()
    for l in open(path):
        f = l.rstrip("\n").split("\t")
        if not l.startswith("#") and len(f) >= 12 and float(f[10]) <= I_THRESH:
            inc.add(f[1])
    return inc


def _set_thresh(workdir, cycle):
    path = os.path.join(workdir, "thresholds.tsv")
    d = {}
    if os.path.exists(path):
        d = dict(l.split() for l in open(path) if l.strip())
    d[str(cycle)] = repr(I_THRESH)
    with open(path, "w") as f:
        for k in sorted(d, key=int):
            f.write(f"{k}\t{d[k]}\n")


def form_inputs(page, form_id):
    i = page.find(f'id="{form_id}"')
    if i < 0:
        raise RuntimeError("form not found: " + form_id)
    seg = page[i:page.find("</form>", i)]
    out = []
    for tag in re.findall(r"<input\b[^>]*>", seg, re.I):
        nm = re.search(r'\bname\s*=\s*"([^"]*)"', tag, re.I)
        if not nm:
            continue
        typ = re.search(r'\btype\s*=\s*"([^"]*)"', tag, re.I)
        typ = typ.group(1).lower() if typ else "text"
        if typ in ("checkbox", "radio") and not re.search(r"\schecked(?![\w-])", tag, re.I):
            continue
        val = re.search(r'\bvalue\s*=\s*"([^"]*)"', tag, re.I)
        val = htmlmod.unescape(val.group(1)) if val else ("on" if typ == "checkbox" else "")
        out.append((nm.group(1), val))
    return out


def next_iteration(rid, workdir, cycle, expected=None):
    page = request({"CMD": "Get", "RID": rid, "FORMAT_TYPE": "HTML",
                    "DESCRIPTIONS": 5000, "ALIGNMENTS": 0,
                    "RUN_PSIBLAST": "on", "RUN_PSIBLAST_FORM": "on",
                    "I_THRESH": I_THRESH, "ADV_VIEW": "on"}, "POST")
    open(os.path.join(workdir, f"cycle_{cycle:02d}_page.html"), "w").write(page)
    target = form_inputs(page, "formBlastDescr")
    source = form_inputs(page, "submitFromRes")
    # emulate mergeFormsToSubmit("submitFromRes", "formBlastDescr")
    tnames = {n for n, _ in target}
    merged = []
    for n, v in target:
        sv = [x for m, x in source if m == n]
        merged.append((n, sv[-1] if sv else v))
    merged += [(n, v) for n, v in source if n not in tnames]
    merged = [(n, v) for n, v in merged if n != "getSeqGi"]
    # force the I_THRESH sent with the request to the current threshold
    merged = [(n, (repr(I_THRESH) if n == "I_THRESH" else v)) for n, v in merged]
    n_checked = sum(1 for n, _ in merged if n == "checked_GI")
    if expected is not None and {v for n, v in merged if n == "checked_GI"} != expected:
        raise RuntimeError(f"checked_GI ({n_checked}) != inclusion set ({len(expected)})")
    log(f"cycle {cycle}: submitting next iteration with {n_checked} checked_GI")
    resp = request(merged, "POST")
    m = re.search(r"RID = (\w+)", resp) or re.search(r'name="RID"[^>]*value="(\w+)"', resp)
    if not m or m.group(1) == rid:
        open(os.path.join(workdir, f"cycle_{cycle:02d}_submit_resp.html"), "w").write(resp)
        raise RuntimeError("no new RID in submit response")
    return m.group(1), n_checked


def main(workdir, fig, cycle, rid):
    prev_inc = None
    plot = os.path.join(os.path.dirname(os.path.abspath(__file__)), "plot_cycles.py")
    while True:
        log(f"cycle {cycle}: RID {rid}")
        wait_ready(rid)
        inc = get_hittable(rid, os.path.join(workdir, f"cycle_{cycle:02d}_hittable.txt"))
        _set_thresh(workdir, cycle)
        subprocess.run([sys.executable, plot, workdir, fig], check=True)
        with open(os.path.join(workdir, "cycles.tsv"), "a") as f:
            new = sorted(inc - prev_inc) if prev_inc is not None else sorted(inc)
            f.write(f"{cycle}\t{rid}\t{len(inc)}\t{len(new)}\n")
        if prev_inc is not None:
            new = inc - prev_inc
            log(f"cycle {cycle}: included {len(inc)}, newly included {len(new)}, "
                f"dropped {len(prev_inc - inc)}")
            if not new:
                log(f"CONVERGED at cycle {cycle}")
                return
        else:
            log(f"cycle {cycle}: included {len(inc)}")
        if cycle >= MAX_CYCLES:
            log("stopping: MAX_CYCLES reached")
            return
        prev_inc = inc
        rid, _ = next_iteration(rid, workdir, cycle, inc)
        cycle += 1


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4])
