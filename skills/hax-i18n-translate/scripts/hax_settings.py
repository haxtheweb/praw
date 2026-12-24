"""Match a locale file's block settings to the English schema's.

A setting is known by the property, attribute or slot it sets. Older locale
files have entries with no such name; only those are matched by position.
Matching everything by position puts translations on the wrong setting as soon
as the schema is reordered or gains an entry in the middle.
"""

IDENTITY = ("property", "attribute", "slot")
SETTINGS_GROUPS = ("configure", "advanced", "developer")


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
            ordered = [entries[j] if j is not None else {} for j in match(schema, entries)]
            while ordered and not ordered[-1]:
                ordered.pop()
            result["settings"][group] = ordered
    return result


def add_names(base, locale):
    """Give every translated entry the name of the setting it belongs to."""
    base_settings = base.get("settings") or {}
    for group in SETTINGS_GROUPS:
        entries = (locale.get("settings") or {}).get(group)
        schema = base_settings.get(group)
        if not isinstance(entries, list) or not isinstance(schema, list):
            continue
        for entry, source in zip(entries, schema):
            name = name_of(source)
            if name and isinstance(entry, dict) and entry and name_of(entry) is None:
                entry[name[0]] = name[1]
    return locale
