"""Export an editable trip table or merge its captions into a new story draft."""

import argparse
import json
import re
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit

HEADER = "| Time/date | Location / Activity | Description / text |"
DIVIDER = "| --- | --- | --- |"


def by_id(stops):
    """Index stable stop keys, rejecting duplicate or ambiguous links."""
    result = {}
    for stop in stops:
        key = stop["id"]
        if not re.fullmatch(r"[a-zA-Z0-9_-]+", key) or key in result:
            raise ValueError(f"Invalid or repeated stop ID {key}")
        result[key] = stop
    return result


def cell(text):
    """Protect table delimiters and preserve paragraph breaks in rich cells."""
    paragraphs = text.replace("|", r"\|").split("\n\n")
    parts = [re.sub("^PRO TIP ", "**Pro tip** ", p).replace("\n", "<br>") for p in paragraphs]
    if len(parts) == 1:
        return parts[0]
    return "".join(f"<p>{part}</p>" for part in parts)


def rows(stops, site):
    """Render a day, a stable link and a writable caption for each stop.

    How:
    1. Require a clean base URL without temporary tokens or an existing fragment.
    2. Format the local calendar date independently of the host locale.
    3. Retain the visit label, including approximate times and blank captions.
    """
    url = urlsplit(site)
    if (
        url.scheme not in {"http", "https"}
        or not url.hostname
        or url.username
        or url.query
        or url.fragment
    ):
        raise ValueError("Use a clean journal URL.")
    for key, stop in by_id(stops).items():
        when = date.fromisoformat(stop["date"])
        day = "Mon Tue Wed Thu Fri Sat Sun".split()[when.weekday()]
        month = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()[when.month - 1]
        label = f"**{day}, {month} {when.day}**<br>{cell(stop['time'])}"
        link = f"[{cell(stop['title'])}]({site.rstrip('/')}/#{key}/1)"
        yield key, (label, link, cell(stop["note"]))


def export(stops, site):
    """Build a native three-column Page table."""
    lines = ["| " + " | ".join(row) + " |" for _, row in rows(stops, site)]
    return "\n".join([HEADER, DIVIDER, *lines])


def read_note(raw):
    """Decode the table's supported paragraph, line break and tip formatting."""
    note = re.sub(r"</p>\s*<p>", "\n\n", raw).removeprefix("<p>").removesuffix("</p>")
    note = re.sub(r"<br\s*/?>", "\n", note).replace(r"\|", "|")
    if re.search(r"</?[A-Za-z][^>]*>", note):
        raise ValueError("Review unexpected HTML in the caption.")
    return re.sub(r"(?m)^\*\*Pro tip\*\* ", "PRO TIP ", note)


def merge(current, base, table, site, clear=()):
    """Return a candidate story. Never write to an input file.

    How:
    1. Match every row against the exported snapshot using its stop link.
    2. Reject missing, duplicated, relabeled or foreign rows.
    3. Compare changed captions to both drafts and flag conflicting edits or erasures.
    4. Retain current stop order and all fields other than edited notes.
    """
    pending = dict(rows(base, site))
    live = by_id(current)
    if set(live) != set(pending):
        raise ValueError("Stops changed. Reconcile the table against the journal first.")
    lines = table.strip().splitlines()
    if lines[:2] != [HEADER, DIVIDER]:
        raise ValueError("Expected the original three-column caption table.")
    edits = {}
    for line in lines[2:]:
        fields = [v.strip() for v in re.split(r"(?<!\\)\|", line.strip())]
        if len(fields) != 5 or fields[0] or fields[-1]:
            raise ValueError("Expected three cells per row.")
        match = re.search(r"#([a-zA-Z0-9_-]+)/1\)$", fields[2])
        if not match or match[1] not in pending:
            raise ValueError("Missing, unknown or repeated stop link.")
        key = match[1]
        when, link, original = pending.pop(key)
        if fields[1:3] != [when, link]:
            raise ValueError(f"Review date or location change at {key}.")
        if fields[3] == original:
            continue
        note = read_note(fields[3])
        if not note.strip() and key not in clear:
            raise ValueError(f"Confirm clearing the note at {key} before using --clear {key}.")
        if cell(live[key]["note"]) != original and live[key]["note"] != note:
            raise ValueError(f"Caption changed in both places at {key}.")
        edits[key] = note
    if pending:
        raise ValueError(f"Missing stops: {', '.join(pending)}")
    return [dict(s, note=edits.get(s["id"], s["note"])) for s in current]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("story", type=Path, help="Current JSON stop array")
    parser.add_argument("--site", required=True, help="Journal root used in the table")
    parser.add_argument("--base", type=Path, help="Original JSON at last sync")
    parser.add_argument("--table", type=Path, help="Complete edited table Markdown")
    parser.add_argument(
        "--clear", action="append", default=[], help="Confirmed caption removal by ID"
    )
    args = parser.parse_args()
    if bool(args.table) != bool(args.base):
        parser.error("Supply --table and --base together.")
    try:
        story = json.loads(args.story.read_text())
        if args.table:
            merged = merge(
                story,
                json.loads(args.base.read_text()),
                args.table.read_text(),
                args.site,
                args.clear,
            )
            print(json.dumps(merged, ensure_ascii=False, indent=2))
        else:
            print(export(story, args.site))
    except (ValueError, KeyError, TypeError) as exc:
        parser.error(str(exc))
