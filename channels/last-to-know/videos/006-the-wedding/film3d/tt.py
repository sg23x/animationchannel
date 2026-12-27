import film as FM,traceback,sys
FM.load();q=eval(sys.argv[1])
for a in sys.argv[2:]:
    i,f=map(int,a.split(':'))
    try: FM.film([i],'ov',q,f,None,1000)
    except Exception: print(i);traceback.print_exc()
