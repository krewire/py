def topo_sort(deps: dict[str, list[str]]) -> list[str]:
    state: dict[str, int] = {}
    order: list[str] = []

    def visit(node: str) -> None:
        st = state.get(node, 0)
        if st == 2:
            return
        if st == 1:
            raise ValueError(f"cycle detected at {node}")
        state[node] = 1
        for dep in deps.get(node, ()):
            visit(dep)
        state[node] = 2
        order.append(node)

    for node in deps:
        visit(node)
    return order
