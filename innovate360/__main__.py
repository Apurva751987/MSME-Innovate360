import argparse,json
from pathlib import Path
from .engine import Assessment, assess
p=argparse.ArgumentParser(description="Score an Innovate360 assessment from a JSON file")
p.add_argument("input",type=Path)
p.add_argument("--output",type=Path)
args=p.parse_args()
result=json.dumps(assess(Assessment.model_validate_json(args.input.read_text())),indent=2)
if args.output:args.output.write_text(result+"\n")
else:print(result)
