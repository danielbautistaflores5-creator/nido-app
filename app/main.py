from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field
from sqlalchemy import create_engine, text
from pathlib import Path
import json, uuid
ROOT=Path(__file__).resolve().parents[1]
engine=create_engine('sqlite:///'+str(ROOT/'nido.sqlite3'))
with engine.begin() as c:
 c.execute(text('CREATE TABLE IF NOT EXISTS records (kind TEXT, id TEXT, data TEXT, PRIMARY KEY(kind,id))'))
app=FastAPI(title='NIDŌ local')
KINDS={'tasks','projects','captures','routines','journals','ideas','scripts','plans','preferences','focus'}
class Record(BaseModel):
 data:dict=Field(default_factory=dict)
class Answers(BaseModel):
 answers:dict[str,int|None]
class Allocation(BaseModel):
 available:int=Field(ge=0,le=1440)
 reserve:int=Field(ge=0,le=1440)
 tasks:list[dict]
@app.post('/api/v1/onboarding/preview')
def preview(a:Answers):
 return {k:('enabled' if v==2 else 'optional' if v==1 else 'off') for k,v in a.answers.items() if k in ['predict','focus','read','time','input','steps','tics','ideas','sensory']}
@app.post('/api/v1/time/allocate')
def allocate(a:Allocation):
 left=max(0,a.available-a.reserve); assigned=[]; pending=[]
 for t in a.tasks:
  d=t.get('duration')
  if isinstance(d,int) and 0<d<=left: assigned.append(t);left-=d
  else: pending.append(t)
 return dict(assigned=assigned,pending=pending,remaining=left)
@app.get('/api/v1/export')
def export():
 with engine.connect() as c: return [dict(kind=k,id=i,data=json.loads(d)) for k,i,d in c.execute(text('SELECT kind,id,data FROM records'))]
@app.delete('/api/v1/account')
def erase(confirm:bool=False):
 if not confirm: raise HTTPException(400,'Confirma la eliminación')
 with engine.begin() as c:c.execute(text('DELETE FROM records'))
 return {'ok':True}
@app.get('/api/v1/{kind}')
def listing(kind:str):
 if kind not in KINDS: raise HTTPException(404,'Recurso desconocido')
 return [dict(r['data'],id=r['id']) for r in export() if r['kind']==kind]
@app.put('/api/v1/{kind}/{id}')
def save(kind:str,id:str,r:Record):
 if kind not in KINDS or len(id)>100 or len(json.dumps(r.data))>100000: raise HTTPException(400,'Datos inválidos')
 with engine.begin() as c:c.execute(text('INSERT OR REPLACE INTO records VALUES (:k,:i,:d)'),dict(k=kind,i=id,d=json.dumps(r.data,ensure_ascii=False)))
 return dict(r.data,id=id)
@app.delete('/api/v1/{kind}/{id}')
def delete(kind:str,id:str):
 if kind not in KINDS: raise HTTPException(404,'Recurso desconocido')
 with engine.begin() as c:c.execute(text('DELETE FROM records WHERE kind=:k AND id=:i'),dict(k=kind,i=id))
 return {'ok':True}
app.mount('/',StaticFiles(directory=ROOT/'frontend',html=True),name='frontend')
