#!/usr/bin/env python3
"""Create a reproducible seating assignment from a roster."""
import argparse,csv,json,sys
from pathlib import Path
REQUIRED=["name"]
def run(rows):
    import random
        names=[r['name'].strip() for r in rows]
        if not names or any(not n for n in names) or len(set(names))!=len(names): raise ValueError('names must be non-empty and unique')
        rng=random.Random(42); rng.shuffle(names)
        return {'seats':[{'seat':i+1,'name':n} for i,n in enumerate(names)],'count':len(names)}
def main():
 p=argparse.ArgumentParser(description="Create a reproducible seating assignment from a roster."); p.add_argument("input",type=Path); p.add_argument("--output",type=Path); a=p.parse_args()
 try:
  with a.input.open(newline="",encoding="utf-8-sig") as f:
   reader=csv.DictReader(f); missing=set(REQUIRED)-set(reader.fieldnames or [])
   if missing: raise ValueError("missing columns: "+", ".join(sorted(missing)))
   result=run(list(reader))
  data=json.dumps(result,indent=2,ensure_ascii=False)
  if a.output: a.output.write_text(data+"\n",encoding="utf-8")
  else: print(data)
 except (OSError,ValueError,KeyError,TypeError) as e: print("error: "+str(e),file=sys.stderr); return 2
 return 0
if __name__=="__main__": raise SystemExit(main())
