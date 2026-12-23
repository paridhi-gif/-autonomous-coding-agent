
"""Browser-worker execution interface.

Python execution happens in the browser worker, not on the server.
"""

def execution_mode():
    return "browser_worker"


def execution_limits():
    return {
        "timeout_seconds": 10,
        "max_attempts": 3,
        "network_access": False,
        "server_side_execution": False
    }
