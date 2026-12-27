import film as FM,traceback,sys
FM.load();q=(640,268,6)
for a in sys.argv[1:]:
    i,f=map(int,a.split(':'))
    try: FM.film([i],'o',q,f,None,1000)
    except Exception: print(i);traceback.print_exc()
