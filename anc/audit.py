"""Cross-interval Taylor integration, completeness of the covers, and the surface comparison.
Usage: python audit.py shifted224.json shifted320.json
Uses rational arithmetic and python-flint, and expects fresh output from shifted.py.
"""
from fractions import Fraction as Q
from pathlib import Path
from flint import arb, fmpq, ctx
import json, sys
if not __debug__: raise SystemExit("Assertions must be enabled")
ctx.prec=200
def ball(x):
    x=Q(x)
    return arb(fmpq(x.numerator,x.denominator))
def check(name):
    check_record(json.loads(Path(name).read_bytes()))
    print("PASS",name, "full contact cover, common Taylor margin > 0.15")

def check_record(data):
    assert data["passed"] is True
    assert arb(data["fourier_origin"])>ball(".58")
    for row in data["profiles"]:
        assert row["side"] in (0,1), "unexpected profile side"
        assert row["leaves"] == len(row["cover"]) > 0, "invalid profile leaf count"
    assert [sum(len(x["cover"]) for x in data["profiles"] if x["side"]==side) for side in [0,1]]==[130,142]
    for side in [0,1]:
        edge=Q("1.31")**2 if not side else Q(".001")
        nodes=[1,3,4,7,9,12,13] if side else [3,4,7,9,12,13]
        for row in data["profiles"]:
            if row["side"]!=side: continue
            assert Q(row["left"])==edge
            if row["order"]==2:
                node=nodes.pop(0)
                assert edge==node-Q(1,16) and Q(row["right"])==node+Q(1,16)
            else: assert row["order"]==0
            for x in row["cover"]:
                assert edge==Q(x["a"])<Q(x["b"]) and arb(x["lower"])>0
                edge=Q(x["b"])
            assert Q(row["right"])==edge
        assert edge==Q("14.5") and not nodes
    arr=data["margins"]
    assert [len(a["cover"]) for a in arr]==[1163,3,577,114]
    domain=[("left",".855",".999"),("jet",".999","1.001"),
            ("right","1.001","1.31"),("outer","1.2091","1.31")]
    for row,(kind,l,h) in zip(arr,domain,strict=True):
        assert row["kind"]==kind and Q(row["left"])==Q(l)**2 and Q(row["right"])==Q(h)**2
        edge=Q(l)**2
        for a,b,m in row["cover"]:
            assert edge==Q(a)<Q(b) and arb(m)>0
            edge=Q(b)
        assert edge==Q(h)**2
    cells=arr[1]["cover"]
    # On the left of 1, a single certified box covers the entire segment up to 1.
    assert Q(cells[0][0])==Q(".999")**2 and Q(cells[0][1])>=1
    assert all(arb(m)>ball("0.15") for _,_,m in cells)
    # Above 1 the comparison weight D(s)=s^4 (1+sqrt(s))^2 exp(-pi*sigma*s)
    # increases. Each curvature bound controls the whole subsegment to its right.
    assert 4/Q("1.001")**2>Q(22,7)*Q(".34")
    # Each start has two bounds, one for each side. Never accept a partial cover.
    expected=[(Q(29,2),".00115",".00430"), (Q(23),".0000058",".0000775")]
    tails=data["tails"]
    assert len(tails)==len(expected), "expected exactly two tail records"
    for row,(start,cap,lo) in zip(tails,expected,strict=True):
        assert Q(row["from_s"])==start, "unexpected tail start"
        assert isinstance(row["half"],list) and len(row["half"])==2, "expected both tail bounds"
        assert all(0<arb(x)<ball(cap) for x in row["half"])
        assert arb(row["barrier"])>ball(lo)
def surface():
    # Positive normal flux missing from bonds longer than the moving strip.
    a0,a1=Q("1.06091"),Q("1.061")
    v2=12*a0*(1-a1/64)/128
    loss=v2*(3-Q("1.733"))/2
    assert Q("1.733")**2>3 and loss>Q(".06")
    assert 156*a1*a1+84*a1<265
    rows=Q(32,6)+Q(32,7)+1
    assert rows<11 and 265*rows/2<1500
    step=Q(1,50000)
    delta=Q(".06")*step-1500*step**2
    assert delta==Q(3,5000000)>Q(1,2000000)
    # 2 sqrt(pi*b) delta0 > 1.6 * 10^-6
    assert Q("3.14")*Q(".866")>Q("1.6")**2
    print("PASS surface: B > ",float(loss), "Taylor cost coefficient < 1500, gap > 1/2000000")
if __name__=="__main__":
    for name in sys.argv[1:] or ["shifted224.json","shifted320.json"]:check(name)
    surface()
