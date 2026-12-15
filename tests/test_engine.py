import unittest,random
from pydantic import ValidationError
from innovate360.framework import ITEMS,SCENARIOS,DOMAINS
from innovate360.engine import Assessment,assess,compute
from innovate360.retrieval import match

def inp(ratings=None,scenario="balanced",reviewed=False):
    if ratings is None: ratings=[2]*24
    return Assessment(enterprise="TEST - synthetic",synthetic=True,scenario=scenario,answers=[dict(id=i["id"],score=s,evidence_status=("reviewer_confirmed" if reviewed else "self_reported") if s is not None else "not_reviewed",evidence="Mock note" if reviewed else "",reference="MOCK" if reviewed else "") for i,s in zip(ITEMS,ratings)])

class Framework(unittest.TestCase):
    def test_unique_items(self):self.assertEqual(len(set(i["id"] for i in ITEMS)),24)
    def test_eight_domains(self):self.assertEqual(len(DOMAINS),8)
    def test_three_per_domain(self):
        for d in DOMAINS:self.assertEqual(sum(i["domain"]==d for i in ITEMS),3)
    def test_weight_sums(self):
        for w in SCENARIOS.values():self.assertAlmostEqual(sum(w.values()),1)
    def test_anchors(self):
        for i in ITEMS:self.assertEqual(len(i["anchors"]),5)
class Engine(unittest.TestCase):
    def test_zero(self):self.assertEqual(assess(inp([0]*24))["assessment"]["score"],0)
    def test_max(self):self.assertEqual(assess(inp([4]*24))["assessment"]["score"],100)
    def test_midpoint(self):self.assertEqual(assess(inp())["assessment"]["score"],50)
    def test_full_bounds(self):self.assertEqual(assess(inp())["assessment"]["missing_rating_bounds"],[50,50])
    def test_no_evidence(self):self.assertEqual(assess(inp())["assessment"]["unverified_or_missing_bounds"],[0,100])
    def test_reviewed(self):self.assertEqual(assess(inp(reviewed=True))["assessment"]["unverified_or_missing_bounds"],[50,50])
    def test_missing_no_guess(self):self.assertIsNone(assess(inp([None]*24))["assessment"]["score"])
    def test_missing_bounds(self):
        r=assess(inp([None]+[4]*23))["assessment"];self.assertEqual(r["missing_rating_bounds"],[95.8,100]);self.assertEqual(r["score"],100)
    def test_dimension_minimum(self):self.assertIsNone(assess(inp([None,None]+[4]*22))["assessment"]["score"])
    def test_coverage_minimum(self):self.assertIsNone(assess(inp(([None,4,4]*7)+[4,4,4]))["assessment"]["score"])
    def test_no_action_from_unknown(self):self.assertFalse(assess(inp([None]*24))["assessment"]["priorities"])
    def test_high_level_no_action(self):self.assertFalse(assess(inp([3]*24))["assessment"]["priorities"])
    def test_zero_action(self):self.assertEqual(len(assess(inp([0]*24))["assessment"]["priorities"]),24)
    def test_confirmed_priority(self):self.assertFalse(assess(inp(reviewed=True))["assessment"]["priorities"][0]["requires_verification"])
    def test_unconfirmed_priority(self):self.assertTrue(assess(inp())["assessment"]["priorities"][0]["requires_verification"])
    def test_manual_calculation(self):
        a=inp([4,4,4]+[0]*21,"market_growth");self.assertEqual(assess(a)["assessment"]["score"],15)
    def test_monotonic(self):
        rng=random.Random(42)
        for _ in range(120):
            v=[rng.randrange(5) for i in ITEMS];w=v.copy();j=rng.randrange(24);w[j]=min(4,w[j]+1)
            for scenario in SCENARIOS:self.assertGreaterEqual(compute(inp(w),scenario)["score"],compute(inp(v),scenario)["score"])
    def test_digest_order_invariance(self):
        a=inp();b=a.model_copy(update={"answers":list(reversed(a.answers))});self.assertEqual(assess(a)["input_digest"],assess(b)["input_digest"])
    def test_bounds_contain_score(self):
        rng=random.Random(8)
        for _ in range(100):
            a=inp([rng.choice([None,0,1,2,3,4]) for i in ITEMS])
            for scenario in SCENARIOS:
                r=compute(a,scenario)
                if r["score"] is not None:self.assertLessEqual(r["missing_rating_bounds"][0],r["score"]);self.assertGreaterEqual(r["missing_rating_bounds"][1],r["score"])
    def test_invalid_score(self):
        for x in [True,-1,5,"2",2.5]:
            with self.assertRaises(ValidationError):Assessment(enterprise="Test",answers=[{"id":"L1","score":x}])
    def test_duplicate(self):
        with self.assertRaises(ValidationError):Assessment(enterprise="Test",answers=[{"id":"L1","score":1}]*2)
    def test_unknown_criterion(self):
        with self.assertRaises(ValidationError):Assessment(enterprise="Test",answers=[{"id":"XX","score":1}])
    def test_review_without_reference(self):
        with self.assertRaises(ValidationError):Assessment(enterprise="Test",answers=[{"id":"L1","score":1,"evidence_status":"reviewer_confirmed","evidence":"note"}])
    def test_unknown_cannot_review(self):
        with self.assertRaises(ValidationError):Assessment(enterprise="Test",answers=[{"id":"L1","score":None,"evidence_status":"self_reported"}])
    def test_unexpected_field(self):
        with self.assertRaises(ValidationError):Assessment(enterprise="Test",foobar=True)
class Retrieval(unittest.TestCase):
    def test_customer(self):self.assertEqual(match("customer interviews and unmet needs") [0]["id"],"C1")
    def test_unrelated(self):self.assertEqual(match("astronomical nebula supernova galactic photons"),[])
    def test_no_score(self):self.assertNotIn("score",match("customer interviews")[0])
