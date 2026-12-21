def layers(graph):
    pending = {key: set(values) for key, values in graph.items()}
    unknown = set().union(*pending.values()) - pending.keys()
    if unknown:
        raise ValueError(f"unknown dependencies {sorted(unknown)}")
    result = []
    while pending:
        ready = sorted(k for k, deps in pending.items() if not deps)
        if not ready:
            raise ValueError("dependency cycle")
        result.append(ready)
        pending = {k: deps.difference(ready) for k, deps in pending.items() if deps}
    return result
