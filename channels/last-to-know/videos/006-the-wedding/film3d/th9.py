import os,film as FM,traceback,sys
FM.load();q=(640,268,5)
for a in sys.argv[1:]:
    i,f=map(int,a.split(':'))
    try: FM.film([i],os.environ['OO'],q,f,None,1000)
    except Exception: print(i);traceback.print_exc()
