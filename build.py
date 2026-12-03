# Builds asns.txt: VPN + VPS/hosting networks, minus home/office ISP networks.
import re, urllib.request
UA = "elitech-vpn-dc-updater bgp.tools - https://github.com/cyfmonsey/vpn-dc-asn-list"
def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    text = urllib.request.urlopen(req, timeout=60).read().decode("utf-8", "replace")
    return {int(m.group(1)) for m in re.finditer(r'^\s*"?(?:AS)?(\d+)"?\s*,', text, re.M | re.I)}
srcs = {
  "brianhama": "https://raw.githubusercontent.com/brianhama/bad-asn-list/master/bad-asn-list.csv",
  "bgp.tools vpn": "https://bgp.tools/tags/vpn.csv",
  "bgp.tools vpsh": "https://bgp.tools/tags/vpsh.csv",
}
found = set()
for name, url in srcs.items():
    s = get(url); print(name, len(s)); found |= s
safe = get("https://bgp.tools/tags/dsl.csv"); print("dsl (safe)", len(safe))
asns = sorted(found - safe)
if len(asns) < 500: raise SystemExit("too few ASNs, not writing")
open("asns.txt", "w").write("\n".join(map(str, asns)) + "\n")
print("written", len(asns))
