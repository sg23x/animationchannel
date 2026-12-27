import film as FM,set3 as S3,sys
from look import *
FM.load();R=FM.world('full',q=(900,377,8),skip=(S3.MAYA,));R['cr'].pose(lambda g:(.05,.0,0,0));DK=S3.DK
cam((-120,-250,DK+128),(-140,-470,DK+112),52,2.6,200);shoot('/tmp/wed/x.png')
