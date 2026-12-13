from pathlib import Path as P
import sys
def read(path):return P(path).read_text(encoding='utf-8')
def maps(k):
 return ['2143','1234']
def pack(k,z):
 p=P(k)
 s=read('rules')+'\n'+read(p/'check')
 for ch,i in zip('UVWXYZ',maps(k)[z]):
  s+=f'\nDialogue {ch}\n'
  for t,txt in enumerate(read(p/'turns').splitlines()[:-1],1):
   s+=f'User {t} {txt}\nReply '+read(p/i/f'a{t}')+'\n'
 return s
if __name__=='__main__':
 for k in sys.argv[1:]:
  for z in (0,1): (P(k)/f'packet{z}').write_text(pack(k,z),encoding='utf-8')
