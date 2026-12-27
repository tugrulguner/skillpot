"""A checkout can return a stock summary or a tagged status update."""
import os

import msgspec
from dexpot import Dex


class Packed(msgspec.Struct, array_like=True, tag="packed"):
    count: int


class Delayed(msgspec.Struct, array_like=True, tag="delayed"):
    minutes: int


app = Dex()
Summary = dict[str, int]
Result = Packed | Delayed | Summary


@app.get("/stock", response=Summary)
def stock():
    return {"available": 2}


@app.get("/order", response=Result)
def order():
    return {"available": 2}


@app.get("/packed", response=Result)
def packed():
    return Packed(2)


@app.get("/bad", response=Summary)
def bad():
    # Deliberately violates the response contract. Never return this value.
    return {"available": "private"}


if __name__ == "__main__":
    app.serve("127.0.0.1", int(os.environ["DEXPOT_EXAMPLE_PORT"]))
