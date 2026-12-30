"""Verify the Guild container layout before inspecting reference changes.

Steam 1.512.105.0. See the six base records in the instance notebook.
Keep the actor reader intact for callers pinned to its original bytes.
"""

CHEST = [(0x53248, 1), (0x53F26, 2), (0x8359A, 3)]
CUPBOARD = [(0x53248, 1), (0x53F26, 3)]


def base_rows(forms, record, *, player, diary):
    """Reject an unexpected type, incomplete table or unexpected base items."""
    kind = forms.kind(record)
    if player:
        if kind != 0x23:
            raise ValueError("unexpected hero base type")
        return forms.container(record)
    if kind != 0x17:
        raise ValueError("unexpected furniture base type")
    rows = forms.rows(record + 0x58, 0, 8)
    if sorted(rows) != (CHEST if diary else CUPBOARD):
        raise ValueError("unexpected guild furniture contents")
    return rows
