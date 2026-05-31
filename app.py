from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {
        "message": "AI Network Engineer"
    }

@app.get("/bgp")
def bgp_config(
    local_as: int,
    neighbor: str,
    remote_as: int
):
    config = f"""
router bgp {local_as}
 neighbor {neighbor} remote-as {remote_as}
"""

    return {
        "config": config
    }
@app.get("/bestpath")
def bestpath(
    weight:int,
    localpref:int,
    aspath:int
):
    return {
        "selected": True,
        "reason": [
            f"Weight={weight}",
            f"LocalPref={localpref}",
            f"AS Path={aspath}"
        ]
    }
@app.get("/bestpath")
def bestpath(
    weight: int,
    localpref: int,
    aspath: int
):
    return {
        "weight": weight,
        "localpref": localpref,
        "aspath": aspath,
        "winner": "Path Selected"
    }
