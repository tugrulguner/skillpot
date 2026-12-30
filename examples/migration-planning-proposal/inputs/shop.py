"""Authored compatibility fixture. No external services or persistent writes."""
import os

from intpot import App

app = App()


@app.tool()
def status() -> str:
    """Existing health command."""
    return "ready"


def total(*prices: int) -> int:
    return sum(prices)


if os.environ["SHOP_LAYOUT"] == "legacy":
    total = app.tool()(total)
else:
    @app.tool()
    def pair(left: int, right: int) -> int:
        """Total exactly two prices in cents."""
        return total(left, right)


if __name__ == "__main__":
    app.serve(mode="cli")
