import argparse, re, sys
def to_transcript(text, timestamps=False):
    out=[]
    for block in re.split(r"\n\s*\n", text.strip()):
        lines=[l.strip() for l in block.splitlines() if l.strip()]
        if lines and lines[0].isdigit(): lines=lines[1:]
        if not lines or "-->" not in lines[0]: continue
        start=lines[0].split("-->")[0].strip()
        body=re.sub(r"<[^>]+>","", " ".join(lines[1:])).strip()
        if not body: continue
        if timestamps:
            h,m,s=start.replace(",",".").split(":")
            out.append(f"[{int(h)*60+int(m):02d}:{int(float(s)):02d}] {body}")
        else: out.append(body)
    return "\n".join(out)+"\n"
def main(argv=None):
    p=argparse.ArgumentParser(description="SRT to plain transcript")
    p.add_argument("input"); p.add_argument("--timestamps",action="store_true")
    a=p.parse_args(argv)
    sys.stdout.write(to_transcript(open(a.input,encoding="utf-8-sig").read(),a.timestamps))
    return 0
if __name__=="__main__": raise SystemExit(main())
