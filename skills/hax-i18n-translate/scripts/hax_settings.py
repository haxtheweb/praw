"""Read a block's translatable text, and match a locale file's settings to it.

A setting is known by the property, attribute or slot it sets. Older locale
files have entries with no such name; only those are matched by position.
Matching everything by position puts translations on the wrong setting as soon
as the schema is reordered or gains an entry in the middle.

A setting for a repeating item (inputMethod "array", such as the answers of a
question) lists that item's own fields in `properties`. Those are settings too,
so everything here goes into them the same way.
"""

IDENTITY = ("property", "attribute", "slot")
SETTINGS_GROUPS = ("configure", "advanced", "developer")
TEXT_FIELDS = ("title", "description")


def entry_text(entry):
    """The translatable text of one setting, item fields included."""
    if not isinstance(entry, dict):
        return {}
    found = {f: entry[f] for f in TEXT_FIELDS if isinstance(entry.get(f), str)}
    options = entry.get("options")
    if isinstance(options, dict):
        labels = {k: v for k, v in options.items() if isinstance(v, str)}
        if labels:
            found["options"] = labels
    if isinstance(entry.get("properties"), list):
        fields = entries_text(entry["properties"])
        if fields:
            found["properties"] = fields
    return found


def entries_text(entries):
    """entry_text for a list, in the schema's positions, trailing blanks cut."""
    found = [entry_text(entry) for entry in entries]
    while found and not found[-1]:
        found.pop()
    return found


def build_skeleton(base):
    """Sparse nested object holding only a schema's translatable leaves."""
    result = {}
    gizmo = base.get("gizmo")
    if isinstance(gizmo, dict):
        text = {f: gizmo[f] for f in TEXT_FIELDS if isinstance(gizmo.get(f), str)}
        if text:
            result["gizmo"] = text
    settings = base.get("settings")
    if isinstance(settings, dict):
        groups = {}
        for group in SETTINGS_GROUPS:
            if isinstance(settings.get(group), list):
                entries = entries_text(settings[group])
                if entries:
                    groups[group] = entries
        if groups:
            result["settings"] = groups
    return result


def collect_paths(obj, prefix=""):
    """Yield (dotted path, text) for each leaf."""
    if isinstance(obj, dict):
        for k, v in obj.items():
            yield from collect_paths(v, f"{prefix}.{k}" if prefix else k)
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            yield from collect_paths(v, f"{prefix}[{i}]")
    elif isinstance(obj, str):
        yield prefix, obj


def name_of(entry):
    """('property', 'source') for a named entry, else None."""
    if isinstance(entry, dict):
        for field in IDENTITY:
            if isinstance(entry.get(field), str):
                return (field, entry[field])
    return None


def match(base_entries, locale_entries):
    """For each schema entry, the index of its locale entry, or None."""
    locale_entries = locale_entries if isinstance(locale_entries, list) else []
    used = set()
    found = [None] * len(base_entries)
    for i, entry in enumerate(base_entries):
        name = name_of(entry)
        if name is None:
            continue
        for j, other in enumerate(locale_entries):
            if j not in used and name_of(other) == name:
                found[i] = j
                used.add(j)
                break
    for i in range(len(base_entries)):
        if (
            found[i] is None
            and i < len(locale_entries)
            and i not in used
            and isinstance(locale_entries[i], dict)
            and name_of(locale_entries[i]) is None
        ):
            found[i] = i
            used.add(i)
    return found


def align_entries(schema, entries):
    """Locale entries in the schema's order, and their item fields likewise."""
    ordered = []
    for source, j in zip(schema, match(schema, entries)):
        entry = entries[j] if j is not None else {}
        if (
            isinstance(entry, dict)
            and isinstance(entry.get("properties"), list)
            and isinstance(source.get("properties"), list)
        ):
            entry = {**entry, "properties": align_entries(source["properties"], entry["properties"])}
        ordered.append(entry)
    while ordered and not ordered[-1]:
        ordered.pop()
    return ordered


def align(base, locale):
    """The locale object with its settings in the schema's order.

    Entries whose setting is gone from the schema are dropped. After this,
    index N means the same setting in both files.
    """
    if not isinstance(locale, dict) or not isinstance(locale.get("settings"), dict):
        return locale
    result = dict(locale)
    result["settings"] = dict(locale["settings"])
    base_settings = base.get("settings") or {}
    for group in SETTINGS_GROUPS:
        entries = result["settings"].get(group)
        schema = base_settings.get(group)
        if isinstance(entries, list) and isinstance(schema, list):
            result["settings"][group] = align_entries(schema, entries)
    return result


def name_entries(schema, entries):
    if not isinstance(schema, list) or not isinstance(entries, list):
        return
    for entry, source in zip(entries, schema):
        if not isinstance(entry, dict) or not entry:
            continue
        name = name_of(source)
        if name and name_of(entry) is None:
            entry[name[0]] = name[1]
        name_entries(source.get("properties"), entry.get("properties"))


def add_names(base, locale):
    """Give every translated entry the name of the setting it belongs to."""
    base_settings = base.get("settings") or {}
    for group in SETTINGS_GROUPS:
        name_entries(base_settings.get(group), (locale.get("settings") or {}).get(group))
    return locale
