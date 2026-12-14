"""Independent P16 audit: no network writes, no release, no secrets in reports."""
import concurrent.futures
import html
import json
import pathlib
import re
import subprocess
import sys
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

def command(root, args):
    p = subprocess.run(args, cwd=root, capture_output=True, text=True, timeout=90)
    print(root.name, args, p.returncode, p.stdout[-2000:], p.stderr[-2000:], flush=True)
    return {"exit": p.returncode, "stdout_tail": p.stdout[-2000:], "stderr_tail": p.stderr[-2500:]}

def audit(root):
    readme = (root/"README.md").read_text()
    paths = set(re.findall(r'(?:src|srcset)="\./([^"]+)"', readme))
    paths.update(re.findall(r'\]\(\./([^#)\s]+)(?:#[^)]*)?\)', readme))
    hrefs = sorted(set(re.findall(r'https://[^"\s<>)]*', readme)))
    svg = []
    for p in sorted((root/"assets").rglob("*.svg")):
        x = ET.parse(p).getroot()
        svg.append({"file":str(p.relative_to(root)), "size":p.stat().st_size,
                    "role":x.get("role"), "viewBox":x.get("viewBox"),
                    "title":x.findtext("{http://www.w3.org/2000/svg}title"),
                    "unsafe":any(n.tag.split("}")[-1] in {"script","foreignObject"} or
                        any(k.lower().startswith("on") for k in n.attrib) for n in x.iter())})
    return {"revision":command(root,["git","rev-parse","HEAD"])["stdout_tail"].strip(),
            "local_references":len(paths), "missing":[p for p in sorted(paths) if not (root/p).is_file()],
            "svg":svg,"h1":len(re.findall(r"^# ",readme,re.M)),
            "rtl":'dir="rtl"' in readme, "links":hrefs,
            "validator":command(root,[sys.executable,"scripts/validate_profile.py"]),
            "optimized_validator":command(root,[sys.executable,"-O","scripts/validate_profile.py"]),
            "tests":command(root,[sys.executable,"-m","unittest","discover","-s","tests","-v"])}

def probe(url):
    try:
        req=urllib.request.Request(url,headers={"User-Agent":"P16-public-link-verification/1.0"})
        with urllib.request.urlopen(req,timeout=10) as res:
            content=res.read(1024*1024).decode("utf-8","replace")
            return {"url":url,"status":res.status,"final_host":urllib.parse.urlsplit(res.url).hostname,
                    "robots_noindex":bool(re.search(r'<meta[^>]+(?:name=["\']robots["\'][^>]+content=["\'][^"\']*noindex|content=["\'][^"\']*noindex[^"\']*["\'][^>]+name=["\']robots)',content,re.I)),
                    "x_robots_tag":res.headers.get("X-Robots-Tag")}
    except urllib.error.HTTPError as e:
        return {"url":url,"status":e.code}
    except Exception as e:
        return {"url":url,"status":"UNVERIFIED","error":type(e).__name__}

def main():
    live,candidate,out=map(pathlib.Path,sys.argv[1:])
    out.mkdir(parents=True,exist_ok=True)
    report={"live":audit(live),"candidate":audit(candidate)}
    links=set(report["live"]["links"]+report["candidate"]["links"])
    links.update(["https://github.com/SinanZo","https://pypi.org/project/bidi-html-audit/"])
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:
        report["links"]=list(pool.map(probe,sorted(links)))
    print("P16 link results",json.dumps(report["links"]),flush=True)
    (out/"independent-checks.json").write_text(json.dumps(report,indent=2))
    if any(report[k]["tests"]["exit"] or report[k]["validator"]["exit"] for k in ("live","candidate")):
        raise SystemExit(1)

if __name__=="__main__":
    main()
