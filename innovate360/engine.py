"""Deterministic measurement and transparent prioritisation, independent of NLP."""
from pydantic import BaseModel, Field, ConfigDict, model_validator
from typing import Literal
from .framework import DOMAINS, ITEMS, ITEM_BY_ID, SCENARIOS, VERSION
from hashlib import sha256
import json

class Answer(BaseModel):
    model_config=ConfigDict(extra="forbid",str_strip_whitespace=True)
    id:str=Field(max_length=3)
    score:int|None=Field(default=None,ge=0,le=4,strict=True)
    evidence_status:Literal["not_reviewed","self_reported","reviewer_confirmed"]="not_reviewed"
    evidence:str=Field(default="",max_length=2000)
    reference:str=Field(default="",max_length=200)
    @model_validator(mode="after")
    def check(self):
        if self.id not in ITEM_BY_ID: raise ValueError("Unknown criterion")
        if self.score is None and self.evidence_status!="not_reviewed": raise ValueError("Unknown rating cannot be marked reviewed")
        if self.evidence_status=="reviewer_confirmed" and (not self.evidence or not self.reference):
            raise ValueError("Reviewer-confirmed rating requires evidence note and reference")
        return self
class Assessment(BaseModel):
    model_config=ConfigDict(extra="forbid",str_strip_whitespace=True)
    enterprise:str=Field(min_length=1,max_length=100)
    sector:Literal["manufacturing","services","trade","other"]="manufacturing"
    size:Literal["micro","small","medium","unspecified"]="unspecified"
    scenario:Literal["balanced","market_growth","operational_excellence"]="balanced"
    synthetic:bool=Field(default=False,strict=True)
    answers:list[Answer]=Field(default_factory=list,max_length=24)
    @model_validator(mode="after")
    def unique(self):
        if len({a.id for a in self.answers})!=len(self.answers): raise ValueError("Duplicate criterion")
        return self

def band(n):
    if n is None:return "Insufficient information"
    return ("Initial" if n<25 else "Emerging" if n<50 else "Structured" if n<75 else "Established" if n<100 else "Optimized")
def compute(a,scenario):
    weights=SCENARIOS[scenario]; lookup={x.id:x for x in a.answers}
    rows=[]; missing=[]; actions=[]; evidence_gaps=[]
    weighted_observed=weighted_answered=verified_weight=weighted_verified=0
    for d,label in DOMAINS.items():
        entries=[i for i in ITEMS if i["domain"]==d]
        w=weights[d]/len(entries); observed=answered=verified=0
        for i in entries:
            r=lookup.get(i["id"])
            if r is None or r.score is None:
                missing.append({"id":i["id"],"title":i["title"],"evidence_expected":i["evidence"]}); continue
            answered+=1; observed+=r.score; weighted_answered+=w; weighted_observed+=w*r.score/4
            if r.evidence_status=="reviewer_confirmed":
                verified+=1;verified_weight+=w;weighted_verified+=w*r.score/4
            else:evidence_gaps.append({"id":i["id"],"title":i["title"],"status":r.evidence_status,"evidence_expected":i["evidence"]})
            if r.score<=2:
                actions.append({"id":i["id"],"dimension":label,"title":i["title"],"rating":r.score,"priority":round(100*w*(4-r.score)/4,4),"action":i["action"],"kpi":i["kpi"],"owner":i["owner"],"effort":i["effort"],"evidence_status":r.evidence_status,"requires_verification":r.evidence_status!="reviewer_confirmed"})
        score=round(100*observed/(4*answered),1) if answered>=2 else None
        rows.append({"id":d,"label":label,"score":score,"band":band(score),"answered":answered,"reviewed":verified,"total":len(entries),"weight":weights[d]})
    # On incomplete data, estimate is a weighted observed-item mean; bounds include all unknowns.
    eligible=all(r["answered"]>=2 for r in rows) and len(missing)<=6
    est=round(100*weighted_observed/weighted_answered,1) if eligible and weighted_answered else None
    # Monotonic conservative bounds use missing as worst/best, not a statistical CI.
    bounds=[round(100*weighted_observed,1),round(100*min(1,weighted_observed+max(0,1-weighted_answered)),1)]
    evidence_bounds=[round(100*weighted_verified,1),round(100*min(1,weighted_verified+max(0,1-verified_weight)),1)]
    actions.sort(key=lambda x:(-x["priority"],x["id"]))
    return {"score":est,"band":band(est),"coverage":round(100*weighted_answered,1),"reviewer_confirmed_coverage":round(100*verified_weight,1),
            "missing_rating_bounds":bounds,"unverified_or_missing_bounds":evidence_bounds,"dimensions":rows,"priorities":actions,"missing":missing,"evidence_gaps":evidence_gaps}
def assess(a:Assessment):
    main=compute(a,a.scenario)
    comparison={name:{"score":r["score"],"top_priorities":[x["id"] for x in r["priorities"][:5]]} for name in SCENARIOS if (r:=compute(a,name))}
    serial=a.model_dump(mode="json")
    serial["answers"]=sorted(serial["answers"],key=lambda x:x["id"])
    canonical=json.dumps(serial,sort_keys=True,separators=(",",":"))
    return {"framework_version":VERSION,"input_digest":sha256(canonical.encode()).hexdigest(),"enterprise":a.enterprise,"synthetic":a.synthetic,"scenario":a.scenario,
            "assessment":main,"scenario_comparison":comparison,
            "limitations":["Not a validated psychometric instrument or industry benchmark.","Score reflects submitted ratings, not audited performance or financial return.","Reviewer-confirmed is an assessor assertion, not automated verification.","Missing-data bounds are logical extremes, not confidence intervals."]}
