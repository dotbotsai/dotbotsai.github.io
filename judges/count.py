# Count .ai Agent IDs used on dotBots V3.2 (BNB Smart Chain). Read-only eth_call, public RPC, no keys, Python 3 standard library.
import json,time,urllib.request
# Selectors from src/DotBots.sol: handleOfToken(uint256)=0xb621b266, totalMinted()=0xa2309ff8, fusions()=0xb6922455
RPC="https://bsc-dataseed.bnbchain.org"; C="0x4123F0f5ca048780C0c91aBC0c7ac12c77a0bF69"
def call(i):
    b={"jsonrpc":"2.0","id":i,"method":"eth_call","params":[{"to":C,"data":"0xb621b266"+format(i,"064x")},"latest"]}
    for _ in range(5):
        try:
            x=json.load(urllib.request.urlopen(urllib.request.Request(RPC,json.dumps(b).encode(),{"content-type":"application/json"}),timeout=30))
            if "result" in x: return x["result"]
            if "revert" in json.dumps(x).lower() or x.get("error",{}).get("code")==3: return "0x"
        except Exception: pass
        time.sleep(1)
    raise SystemExit("RPC busy, run again")
def read(sel):
    b={"jsonrpc":"2.0","id":0,"method":"eth_call","params":[{"to":C,"data":sel},"latest"]}
    return int(json.load(urllib.request.urlopen(urllib.request.Request(RPC,json.dumps(b).encode(),{"content-type":"application/json"}),timeout=30))["result"],16)
def total():  # highest token id = totalMinted() + fusions()
    return read("0xa2309ff8")+read("0xb6922455")
names=set()
for i in range(1,total()+1):
    h=call(i)
    if len(h)<=130: continue
    n=int(h[66:130],16)
    if n: names.add(bytes.fromhex(h[130:130+2*n]).decode())
print(len(names), "Agent ID names on live dotBots (each .ai Agent ID can mint or claim once; bots burned in fusion are not counted)")
print("This includes bots minted with the team's own Agent IDs, so it is not a count of outside wallets.")
