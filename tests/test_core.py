from app.main import preview, allocate, Answers, Allocation

def test_adaptation():
 assert preview(Answers(answers={'focus':2,'read':1,'time':None}))=={'focus':'enabled','read':'optional','time':'off'}

def test_allocation():
 r=allocate(Allocation(available=30,reserve=10,tasks=[{'duration':15},{'duration':10},{'duration':None}]))
 assert r['remaining']==5 and len(r['pending'])==2
