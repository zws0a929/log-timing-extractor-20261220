import glob,re
f=glob.glob('/input/*')[0]
open('/output/'+f[7:-3]+'.out','w').write(str(sum(map(int,re.findall(rb'took=(\d{1,30})ms',open(f,'rb').read())))))