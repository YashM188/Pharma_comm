"""brand — a solution of the pharma_comm workspace (workflows only).

Agents, skills and tools come from the workspace's shared pack; this package
exists so the engine can READ THESE WORKFLOW FILES directly. Never grow
agents or skills here — they are workspace-level, shared by every solution.
"""

from importlib.resources import files

__version__ = "0.1.0"


def pack():
    from ioagentfarm.packs import Pack
    return Pack(
        workspace="pharma_comm",       # the WORKSPACE code — same for every pack
        solution="brand",         # what the catalog attributes these to
        workflows=files("brand_sol") / "workflows",
        swarms=files("brand_sol") / "swarms",
    )
