"""Replace the approved existing interface values in the temporary pack."""
import hashlib
import json
import unicodedata


def digest(data):
    return hashlib.sha256(data.encode("utf-8")).hexdigest()


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"Duplicate proofreading member: {key}")
        result[key] = value
    return result


def revise(raw, entries):
    edits = {}
    for item in entries:
        key = item["key"]
        new = item["after"]
        if (not key or any(c in key for c in "\t\r\n\0") or key.startswith("#")
                or key in edits or not new or any(c in new for c in "\t\r\n\0")
                or not unicodedata.is_normalized("NFC", new)
                or digest(new) != item["after_sha256"]):
            raise ValueError(f"Invalid or duplicate proofreading override: {key}")
        edits[key] = item
    if not edits:
        raise ValueError("Empty proofreading layer")

    # Match the official catalogue parser: comments/blank rows and CRLF stay
    # untouched. Never append a translation of an already-existing English key.
    lines = raw.decode("utf-8").split("\n")
    keys = set()
    applied = set()
    for i, line in enumerate(lines):
        body = line.removesuffix("\r")
        if not body or body.startswith("#"):
            continue
        key, value = body.split("\t")
        if not key or not value or key in keys:
            raise ValueError(f"Invalid or duplicate interface key: {key}")
        keys.add(key)
        if key not in edits:
            continue
        item = edits[key]
        if digest(value) != item["before_sha256"] or value == item["after"]:
            raise ValueError(f"Proofreading value has changed: {key}")
        lines[i] = key + "\t" + item["after"] + line[len(body):]
        applied.add(key)
    if applied != set(edits):
        raise ValueError(f"Missing proofreading keys: {sorted(set(edits) - applied)}")
    return "\n".join(lines).encode("utf-8")


def apply_proofreading(pack, source):
    entries = json.loads(source.read_text(encoding="utf-8"), object_pairs_hook=unique_object)
    interface = pack / "interface.tsv"
    updated = revise(interface.read_bytes(), entries)
    interface.write_bytes(updated)
