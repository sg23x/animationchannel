import film as FM,sys
FM.load();S=FM.SHOTS[73][0]
S['cam']=dict(a=((-150,-330,FM.DK+150),(0,-150,FM.DK+10)),b=((-150,-330,FM.DK+150),(0,-150,FM.DK+10)),lens=40,f=8,focus=(0,-170,FM.DK+15))
FM.film([73],'oh0',(960,402,6),30,None,1000)
S=FM.SHOTS[72][0]
FM.film([72],'oh0',(960,402,6),30,None,1000)
