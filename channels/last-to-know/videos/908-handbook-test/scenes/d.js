import*as K from'./kit.js';const{shot,you,gran,said,voice,moods,arms,living,yard,holds,socks,ball,basket,WORD,bush}=K;
const EVE=S=>living(S,{sofa:0});
shot('9a',(S,l,d)=>{EVE(S);const t=said(S,'socks');gran(S,800,955,{t:.3,mood:moods(l,[0,'happy'],[t,'sus']),look:l<t?[0,0]:[.8,.9],nod:l<t?0:.18,r:'hip',l_:'hip'});
 S.prop('socks',1130,975,0,c=>{c.scale(1.25,1.25);socks(c)},{lit:[130,90,130,0]});S.cam([950,720,1.5],[980,740,1.72])});
shot('10a',(S,l,d)=>{EVE(S);const k=ss(P(l,said(S,'picks')-.1,said(S,'picks')+.6)),px=lerp(930,945,k),py=lerp(800,690,k);
 gran(S,790,955,{t:.25,mood:moods(l,[0,'sus'],[said(S,'pink'),'smirk']),look:[.8,.5],l_:'hip',...holds(S,'ball','gran',790,955,'r',px,py,c=>{c.scale(1.3,1.3);ball(c)})});S.cam([870,595,1.9],[890,590,2.15])});
shot('10b',(S,l,d)=>{EVE(S);you(S,960,955,11,{mood:'laugh',r:arms(l,[0,'down'],[.05,[200,-400,-1.1,'open'],.2]),l_:arms(l,[0,'down'],[.05,[-200,-400,-2.0,'open'],.2]),up:K.hop(l,.05,.45,60)});S.cam([960,720,1.8],[960,715,1.95])});
shot('11a',(S,l,d)=>{yard(S,{shed:0,wall:0,time:'eve'});S.person('baker',960,950,{pose:'crouch',mood:moods(l,[0,'sad'],[said(S,'pray'),'cry']),look:[.1,-.9],nod:-.06,r:'pray',l_:'pray'});
S.cam([960,700,1.45],[960,740,2.0])},{fo:.3});
