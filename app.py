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
