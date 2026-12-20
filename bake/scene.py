# loads the unit named by the UNIT environment variable (d1, d3f, d2f, c4s, c2p or c1)
import os
UNIT=os.environ.get('UNIT','d1')
if UNIT=='d1': from scene_d1 import *
elif UNIT=='d3f': from scene_d3f import *
elif UNIT=='c4s': from scene_c4s import *
elif UNIT=='c2p': from scene_c2p import *
elif UNIT=='d2f': from scene_d2f import *
elif UNIT=='c1': from scene_c1 import *
else:
    import importlib; _m=importlib.import_module('scene_'+UNIT); globals().update({k:v for k,v in vars(_m).items() if not k.startswith('__')})
OUT=f'../viewer/pub/{UNIT}/'; os.makedirs(OUT,exist_ok=True)
if __name__=='__main__':
    print(len(PATCH),sum((p['P'].shape[0]-1)*(p['P'].shape[1]-1)*2 for p in PATCH),'tris'); A=0
    from collections import Counter; c_=Counter(); a_=Counter()
    for p in PATCH:
        t=(p['P'].shape[0]-1)*(p['P'].shape[1]-1)*2; c_[p['mat']]+=t
        if p['mat'] not in NOLM: q=p['lm'].reshape(-1,2).max(0); a_[p['mat']]+=q[0]*q[1]
    print(c_.most_common(14)); print(sum(a_.values()),a_.most_common(14)); print(len({(p['mat'],p['room']) for p in PATCH}),'batches')
    print(sum(p['mat'] not in M for p in PATCH))

