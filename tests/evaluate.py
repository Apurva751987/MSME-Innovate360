"""Authored, synthetic retrieval challenge. Not training data or external validation."""
import json
from pathlib import Path
from innovate360.retrieval import match
CASES=[
("L1","Annual innovation roadmap sets measurable business objectives and names a strategy owner"),
("L2","Management committee minutes show capital approvals and a decision log"),
("L3","Pilot knowledge partnership agreement with a technical university"),
("I1","Staff submitted new ideas to an opportunity backlog for screening"),
("I2","A small prototype experiment tested a hypothesis against acceptance criteria"),
("I3","Pre-launch feasibility gate includes unit economics and pilot manufacturing"),
("C1","Interview transcripts describe an unmet need and customer journey pain points"),
("C2","Competitor comparison and target market segmentation informed positioning"),
("C3","Complaint register tracks closure times, satisfaction and retention"),
("D1","Inventory moved from paper to an ERP digital workflow"),
("D2","Data dictionary defines ownership and reconciliation rules for KPI reports"),
("D3","AI automation pilot risk register records human approval and monitoring"),
("O1","Defect log and CAPA verified root cause correction against quality SOP"),
("O2","Equipment downtime and preventive maintenance schedule are tracked"),
("O3","Supplier scorecards evaluate on-time delivery and stock availability"),
("P1","Skills matrix identifies competency gaps and training plan"),
("P2","Employee suggestion scheme logs staff ideas and huddle participation"),
("P3","Change owner tracked adoption barriers following rollout training"),
("F1","Innovation budget sets milestone spend and project resource allocation"),
("F2","Investment business case includes payback assumptions and sensitivity analysis"),
("F3","Rolling cash-flow forecast tracks receivables aging and cash variance"),
("R1","Continuity plan and risk register tested controls during incident response"),
("R2","Access review and backup restore test recorded by security owner"),
("R3","Safety audit tracks energy bills, waste generation and resource intensity"),
(None,"A telescope observes a distant nebula and galactic photons"),
(None,"Poetry about clouds and a mountain landscape"),
(None,"A cookbook describes cinnamon icing on cupcakes"),
(None,"Football striker scores a penalty during a tournament"),
]
def main():
    rows=[];positives=negatives=top1=top3=abstain=0
    for expected,text in CASES:
        out=match(text);ids=[r["id"] for r in out]
        if expected is None:negatives+=1;abstain+=not bool(ids)
        else:positives+=1;top1+=bool(ids and ids[0]==expected);top3+=expected in ids
        rows.append(dict(expected=expected,text=text,retrieved=ids))
    result={"dataset":"Authored synthetic examples, not external or empirical data","positive_cases":positives,"negative_cases":negatives,"top1_hits":top1,"top3_hits":top3,"negative_abstentions":abstain,"top1_rate":top1/positives,"top3_rate":top3/positives,"negative_abstention_rate":abstain/negatives,"details":rows}
    print(json.dumps(result,indent=2))
if __name__=="__main__":main()
