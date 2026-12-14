"""Exercise the viewer's grouping and fixed-grid checks without a data checkout."""
from pathlib import Path
import shutil
import subprocess
import unittest


@unittest.skipUnless(shutil.which("node"), "Node is needed to exercise browser JavaScript")
class ViewerGroupsTest(unittest.TestCase):
    def test_grouping_and_grid(self):
        html = (Path(__file__).resolve().parents[1] / "processed/zweig_a/viewer_json.html").read_text()
        logic = html[html.index("function templateGroups("):html.index("function renderGroup(")]
        base = html[html.index("const baseTid="):html.index("const themeOf=")]
        checks = """
const assert=require('node:assert/strict');
const ids=['98.01.A','98.01.B','98.01.C'];
assert.deepEqual([...templateGroups([...ids,'98.02.A','MR2-A','X.A','98.01.AB']).keys()],
                 ['98.01','98.02','MR2-A','X.A','98.01.AB']);
const AXIS=new Map(), CB=new Map(), dpmCode=x=>x;
const curOf=(rep,id)=>rep.cur[id]||'EUR', fxOf=()=>({rate:1}), pickUnit=x=>x;
let ambiguous=false;
const ambigAt=()=>ambiguous, bridgeAt=()=>false;
const cell=(row,col,val)=>({row,col,val});
const rep={cur:{},templates:new Map([
  [ids[0],[cell('1','1','0')]],
  [ids[1],[cell('1','1','90')]],
  [ids[2],[cell('1','1','10'),cell('2','1','20')]]
])};
const meta=(rl,cl)=>({rl,cl,dt:'monetary'});
CB.set('98.01.A|1|1',meta('010 Loans','a Gross'));
CB.set('98.01.B|1|1',meta('020 Total','a Gross'));
CB.set('98.01.C|1|1',meta('010 Loans','b Net'));
CB.set('98.01.C|2|1',meta('020 Total','b Net'));
const plan=()=>gridPlan(ids,rep);
assert.deepEqual([...plan().sources.values()],['010|a','020|a','010|b','020|b']);
assert.equal(plan().unit,90);
assert.equal(gridPlan([...ids,'98.01.D'],rep),null);
const b=CB.get('98.01.B|1|1');
for(const change of [{rl:'010 Loans'},{rl:''},{cl:''},{cl:'a Other'},{dt:'percentage'}]){
  const saved={...b};
  Object.assign(b,change);
  assert.equal(plan(),null);
  Object.assign(b,saved);
}
rep.cur[ids[0]]='USD';
assert.equal(plan(),null);
rep.cur={};
AXIS.set(ids[2],{});
assert.equal(plan(),null);
AXIS.clear();
ambiguous=true;
assert.equal(plan(),null);
ambiguous=false;
rep.templates.get(ids[1])[0].dim='country';
assert.equal(plan(),null);
"""
        result = subprocess.run(["node", "-e", base + logic + checks], capture_output=True,
                                text=True, timeout=5)
        self.assertEqual(result.returncode, 0, result.stderr)
