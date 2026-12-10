#!/usr/bin/env python3
"""Entrypoint for the make.fun bounty "The 72-Hour Zero-Capital $500 Playbook".
Writes exactly one text to /output/entry.txt. Stdlib only; no inputs, no network.
"""
import os, sys
LINE = "Sell 5 food-truck live-location + pre-order pages at $100 = $500 in 72h, $0 spent. H0-4 BUILD free (GitHub Pages + AI): today's location pin, menu, tap-to-pre-order, WhatsApp checkout, window QR; demo from one real truck's public menu. H4-12 FIND: Google Maps 'food truck' + your city; 50 with Instagram, no website, 4.5+ stars. Pain: regulars can't find today's spot, lunch queues, catering DMs lost. H12-36 PITCH (Instagram DM x50): 'Hi [Name], I built [Truck] a free demo: [link]. It shows where you are today and sends pre-orders to your WhatsApp. $100 once, live today, pay only when it works. Swap in your prices?' No reply in 6h: 'Queue today? Demo ready - 10 minutes to go live.' H36-64 CLOSE 5: swap menu/prices/locations (30 min each), QR, test one real pre-order, add catering-lead form. Cash App/Zelle $100 on completion. H64-72: screenshot first pre-order, ask each owner for one truck referral; unfilled: DM next 50. Any 'no': 'Keep the demo; pay $100 only if orders come.'"
EXPECTED_CHARS = 987
def build_entry():
    return LINE
REQUIRED_MARKERS = ("$500 in 72h", "$0 spent", "WhatsApp checkout",
                    "pay only when it works", "Cash App/Zelle $100")
def check_markers(entry):
    missing = [m for m in REQUIRED_MARKERS if m not in entry]
    if missing:
        raise ValueError(f"entry missing markers: {missing}")
    if entry.count("$100") < 4:
        raise ValueError("price anchor $100 must repeat through the playbook")
    return entry
def validate(entry):
    if not entry.strip(): raise ValueError("entry is blank")
    if "\n" in entry: raise ValueError("entry must be a single line")
    if len(entry) != EXPECTED_CHARS: raise ValueError(f"entry is {len(entry)} chars, want {EXPECTED_CHARS}")
    if not entry.isascii(): raise ValueError("entry must stay plain ASCII")
    if entry != entry.strip(): raise ValueError("entry must not pad its edges")
    return check_markers(entry)
def write_entry(entry, out_dir="/output"):
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as h: h.write(entry)
    with open(path, encoding="utf-8", newline="") as h:
        if h.read() != entry: raise IOError("read-back mismatch")
    return path
def main(argv=None):
    write_entry(validate(build_entry())); return 0
if __name__ == "__main__":
    sys.exit(main())
