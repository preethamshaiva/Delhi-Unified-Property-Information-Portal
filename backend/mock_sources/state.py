# Deliberately small in-memory availability switch used to demo partial results.
availability = {"DORIS": True, "DLRC": True, "CERSAI": True, "MCA21": True}

def ensure_up(source):
    if not availability.get(source, True):
        raise RuntimeError(f"{source} mock service is temporarily unavailable")
