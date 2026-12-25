def diff_state(desired: list[str], current: list[str]) -> list[tuple[str, str]]:
    cur_set = set(current)
    des_set = set(desired)
    changes = [(item, "noop" if item in cur_set else "create") for item in desired]
    changes.extend((item, "delete") for item in current if item not in des_set)
    return changes
