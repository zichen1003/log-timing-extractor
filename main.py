import re,glob
print(sum(map(int,re.findall(r'took=(\d{1,30})ms',open(p:=glob.glob('/input/*')[0]).read()))),file=open(p.replace('in','out'),'w'))