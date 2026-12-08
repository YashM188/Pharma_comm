from mcp.server.fastmcp import FastMCP

STOCK = {"A-100": 42, "B-200": 0, "C-300": 7}
mcp = FastMCP("inventory")

@mcp.tool()
def stock_level(sku: str) -> dict:
    """Units in stock for one SKU."""
    key = sku.strip().upper()
    if key not in STOCK:
        return {"found": False, "sku": sku, "known_skus": sorted(STOCK)}
    return {"found": True, "sku": key, "units": STOCK[key]}

if __name__ == "__main__":
    mcp.run()