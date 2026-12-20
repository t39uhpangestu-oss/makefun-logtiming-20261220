#sum took=ms
import os,re
g=os.getenv;i=g('MAKEFUN_INPUT_DIR','/input');f=os.listdir(i)[0]
open(g('MAKEFUN_OUTPUT_DIR','/output')+'/'+f[:-3]+'.out','w').write(str(sum(map(int,re.findall(rb'took=(\d{1,30})ms',open(i+'/'+f,'rb').read())))))
