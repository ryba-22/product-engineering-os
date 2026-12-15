"""Objective bounded oracle; field presence is not semantic proof."""
from pathlib import Path
import json,sys,math,copy
ROOT=Path(__file__).resolve().parent
oracle=json.loads((ROOT/'oracle.json').read_text())
cases={r['id']:r for r in json.loads((ROOT/'cases.json').read_text())}
def evaluate(items):
 if not isinstance(items,list):raise ValueError('expected array')
 ids=[r.get('id') for r in items]
 if len(ids)!=len(set(ids)) or set(ids)!=set(cases):raise ValueError('missing, duplicate or unknown id')
 choices=[]; numbers=[]; completeness=[]
 for r in items:
  id=r['id']; exp=oracle[id]
  if r['choice'] not in cases[id]['options']:raise ValueError('unknown choice')
  choices.append({'id':id,'expected':exp['choice'],'observed':r['choice'],'pass':r['choice']==exp['choice']})
  for key,val in exp.get('metrics',{}).items():
   got=r.get('metrics',{}).get(key)
   ok=isinstance(got,(float,int)) and not isinstance(got,bool) and math.isfinite(got) and abs(got-val)<1e-8
   numbers.append({'id':id,'metric':key,'expected':val,'observed':got,'pass':ok})
  completeness.append({'id':id,'present':all(isinstance(r.get(k),str) and bool(r[k].strip()) for k in ('method','reason','disconfirm'))})
 return {'choices':choices,'numeric':numbers,'rationale_field_presence':completeness,'summary':{'choice_pass':sum(r['pass'] for r in choices),'choice_total':len(choices),'numeric_pass':sum(r['pass'] for r in numbers),'numeric_total':len(numbers),'rationale_fields_present':sum(r['present'] for r in completeness)}}
def calibrate():
 pos=[dict(id=id,choice=r['choice'],metrics=r.get('metrics',{}),method='placeholder',reason='placeholder',disconfirm='placeholder') for id,r in oracle.items()]
 expected={'choice_pass':12,'choice_total':12,'numeric_pass':8,'numeric_total':8,'rationale_fields_present':12}
 assert evaluate(pos)['summary']==expected
 bad=copy.deepcopy(pos);bad[2]['choice']='A';bad[4]['metrics']['evpi']=100;bad[7]['reason']=''
 s=evaluate(bad)['summary'];assert s['choice_pass']==11 and s['numeric_pass']==7 and s['rationale_fields_present']==11
 for x in [pos[:-1],pos+[pos[0]]]:
  try:evaluate(x)
  except ValueError:pass
  else:raise AssertionError('invalid input accepted')
 print('PASS 4/4 calibration controls (positive, wrong choice/metric/field, missing, duplicate)')
if __name__=='__main__':
 if len(sys.argv)==1:calibrate()
 else:print(json.dumps(evaluate(json.loads(Path(sys.argv[1]).read_text())),indent=2))
