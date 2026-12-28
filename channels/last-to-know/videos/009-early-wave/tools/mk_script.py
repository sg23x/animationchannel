import json
L=[];n=0
def p(part,*rows,count=None,dir=None):
    global n
    for k,(say,see,gap) in enumerate(rows):
        n+=1; d=dict(id=str(n),part=part,speaker='',say=say)
        if k==0 and dir: d['dir']=dir
        d['see']=see; d['gap']=gap
        if k==0 and count is not None: d['count']=count
        L.append(d)
p('hook',
 ("What if you could control the weather from your bedroom? This morning, you do.","THE THUMBNAIL: a hand as big as a church, green hoodie sleeve, comes from the top edge out of the blue sky and takes the only cloud. Then: it grips; below, the whole town in sunshine",.05),
 ('"Sunny! All WEEK!" says the man on TV, live from the pool.',"live from the pool: the weatherman in the orange jacket, card with a sun, behind him the big number 1,826 DAYS RIGHT",.12),
 ("A giant hand squeezes a cloud over his head.","the hand squeezes the cloud like a sponge, the waterfall hits his head and splashes to both sides",.15),
 ('"SUNNY?!" shouts everybody.',"the crowd, mouths open; his face, jaw down, water runs off the card",.55),
 ("They all look at the wet man. Only he looks up.","the crowd looks at him; he alone looks up, at the green sleeve",.2),
 dir="bright, quick, with a smile")
p('rule',
 ("That hand is yours.","cut on the same movement: your small wet hand squeezes a tiny cloud. Your face: oops",.25),
 ("This morning, you found a suitcase under your bed. Inside: a map of your town. And the SKY.","the suitcase half under the bed, lid open a crack, blue light; then open: tiny clouds, tiny sun over the map",.15),
 ("You blow on it a little. Outside, all the washing flies away.","you blow; outside the washing flies off the lines",.15),
 ("And the wet weatherman? That's your DAD.","the TV in your room: Dad, dripping",.4),
 dir="warm, letting you in on something")
p('promise',
 ("On Wednesday, your town is a swimming pool. On Friday, your dad has to win against a GOAT.","only water in a street, a bathtub in it. Then Dad and the goat face each other, same tie, the goat chews",.3),
 ("But today is only Monday. And you need RAIN.","you in bed with the tiny cloud in your hand, quite innocent",.25))
p('want',
 ('"Four days to the BIG JUMP!" says Dad, and drips.',"Dad on TV, behind him people swim",.35),
 ("On Friday, every nine-year-old jumps from the tower at the pool. From floor five.","your view from below: the ladder goes up into the clouds",.15),
 ("You are nine.","your view from up there, silent, wind: the pool as small as a stamp, a bird flies past, BELOW you",2.0),
 ("And SCARED. And nobody knows.","you, very small, on your bed",.25),
 ("But if it rains: no jump. And you own the rain.","you look at the cloud in your hand; a slow grin",.25),
 count="MONDAY",dir="quicker, lively")
p('monday',
 ("There goes the coach of the pool. You push a little cloud over him.","you at the window, the open suitcase on the chair, finger on the cloud; outside the cloud comes over the coach",.35),
 ("He goes left. The rain goes left. He hides under a tree. The rain waits.","the coach walks, the cloud above him; then under the tree, he looks out; the cloud waits beside it",.12),
 ("Now he closes the pool. Right?","you, chin on the window, very sure",.25),
 ('"Rain is only water that comes EARLY!" shouts the coach. "The pool is OPEN!"',"the coach, soaked and happy, at the pool",.15),
 ('"Every day, one floor higher! On Friday, the whole town will watch!"',"he points up; the whole class looks up",.12),
 ('"Oh, good," you say. "I was worried somebody might miss it."',"you in the line, wet hair, flat face",.25),
 ("Your friend Nina has jumped eleven times. Once by accident.","Nina comes out of the water, thumb up; then she slips off the board",.2),
 ("You stand on floor one. Your knees play the drums.","only board, feet and water: your knees knock",.2),
 ('"I forgot something," you say. "What?" asks Nina.',"you next to the board again",.2),
 ('"Everything."',"you walk away",.3),
 count="MONDAY · FLOOR 1",dir="playful, dry")
p('practice',
 ("You need more weather. So you practice.","you on the bed, sleeves up, the suitcase open",.4),
 ("You stir a cloud with a spoon. Outside, a tornado takes the coach's hat.","outside a tiny tornado in the street, the coach's hat turns on top of it. The dog sits there from the first frame",.12),
 ('"Oh," you say.',"SOUND: the wind dies, plop, one bark. The hat rides down on the tornado until it lies on the dog; then the tornado is gone",2.3),
 ("You drop the sun. For one second, it is night.","outside it gets dark, softly; people stop, both feet on the ground, look up. Your scared face in the dark",.2),
 ('"Sorry!"',"light again; they walk on",1.2),
 ("You draw a rainbow, with crayons. A little crooked. You try to rub it out. You can't.","inside the suitcase the crayon; outside the crooked rainbow over the whole town. It stays in every outside picture until the storm",.25),
 ("For the night, you leave three fat clouds over the pool.","three clouds parked on the map, you turn off the lamp",.25),
 dir="light, amused")
p('goat',
 ("For five years, Dad was right every day. Today, he was wrong.","the big number falls to 0",.4),
 ("So the TV station buys a second weatherman. A GOAT. It never blinks. It always chews.","the goat in the TV studio, chewing",.3),
 ('It eats the card with the sun. "Tomorrow: SUN!" says the TV lady. "A great day for SCIENCE!"',"close: the goat eats the card; the lady, very serious; scientists nod",.25),
 ("The goat sleeps at your house. Clack, clack, clack.","Dad in the door with the goat on a rope; it walks into the kitchen. SOUND: clack, clack, clack, after the words, never over them, loud and clear, so that the ear knows it from now on",.25),
 ("It eats a loose thread from your hoodie. Like spaghetti.","the goat pulls the thread out of the green hoodie on the chair",.2),
 ('Your hoodie is dry. Only one sleeve is dripping. "You\'ll catch a cold," says Dad.',"the sleeve drips on the floor. Dad, in wooden slippers, looks at it, squeezes it out and hangs it up",.25),
 dir="dry, amused")
p('tuesday',
 ('"Three days!" says Dad. And SUN.',"Dad on TV, tired, pours his coffee over his card. Blue sky, crooked rainbow",.45),
 ("Your three clouds are squeezed out. Somebody was here.","three empty clouds in a corner of the suitcase; Nina comes in with a sandwich in her hand",.2),
 ("You show Nina the suitcase. She drops her sandwich.","Nina, blue light on her face, mouth open; the sandwich falls out of her hand onto the bed",.25),
 ("She reaches in. And the side pocket growls.","her hand; the pocket bulges. SOUND: a deep growl",.6),
 ('"What\'s in THERE?" You both pull your hands back. "Better a cloud, then," says Nina.',"both pull their hands back; Nina, slowly, takes a cloud",.5),
 ('On TV, the goat eats the card with the snowflake. "Snow? In SUMMER?" says the TV lady. "Good idea," says Nina.',"TV in the kitchen; the goat; Nina looks at the freezer",.2),
 ("She puts the cloud into the freezer, between the peas and the ice cream.","the freezer door closes",.15),
 ('"Only over the pool," you say. "Dad won\'t even notice."',"the hard little cloud goes back over the map",.2),
 ("Ten minutes later, the town is white. Every tenth flake is a pea.","wide: the town in snow, people in swimsuits, crooked rainbow; then a child catches one with the tongue; it is green",.35),
 ('The coach scrapes the pool with an ice cream spoon. "Floor two opens SOON!"',"the coach kneels at the edge of the pool and scrapes the ice; nobody on the ice",.2),
 count="TUESDAY · FLOOR 2",dir="curious, a little naughty")
p('night',
 ("At night, the growl is back. Right under you.","dark bedroom, you in bed, eyes open. SOUND: growl",.55),
 ("Somebody has sewn that pocket shut.","under the bed: the pocket, thick stitches",.25),
 ("Two things scare you. Floor five. And thunder.","you pull the blanket over your head",.25),
 ('"That\'s only the neighbors," says Dad. "They\'re moving the piano. Again."',"Dad in the door, light behind him, his smile a bit too quick",.35),
 ("You have no neighbors.","the house from outside: the last house of the street, an empty field left and right, the town farther back, the rainbow in the moonlight",.45),
 ("Something walks through the hall. It stops right next to your bed.","SOUND before the line: clack, clack, clack. The dark hall, only a shadow, nobody to recognise. Then only your face, eyes pressed shut",2.0),
 dir="lower, calm, a bedside story")
p('wednesday',
 ('"Two days!" says Dad. A corner of your map is gone. Bitten off.',"the map, an empty edge missing, tooth marks",.5),
 ("Somebody hung the little sun much too low.","the tiny sun almost touches the map",.2),
 ("The snow melts. Your town is one warm swimming pool. And the goat's card last night? The WAVE.","wide from your window: the street under water; then TV: the goat, the wave card",.2),
 ('The coach rows past. "The pool is EVERYWHERE! So practice is EVERYWHERE!"',"the coach in a rowing boat; the mailman, water up to his thighs, pulls the mail in a bathtub",.2),
 ("The water is as high as floor three. You jump.","only board, feet and water",.2),
 ("You fall one centimeter.","your feet: plip",.5),
 ('"That doesn\'t count," says Nina.',"Nina in flippers",.3),
 count="WEDNESDAY · FLOOR 3",dir="bright, amused")
p('raft',
 ("The whole town sits on one long raft and has lunch.","the biggest picture: the raft through the whole street, music, tables, everybody in swimsuits",.4),
 ('"Who needs a pool on Friday?" says the TV lady. "The Big Jump is CANCELLED!"',"the lady live on the raft",.2),
 ("You WON. You are the first to clap.","you: both arms up; you clap, everybody claps",.3),
 ('"Instead, on Friday: our weatherman against the GOAT! It was right three times!"',"the goat, exactly the same tie as Dad; it has already eaten two microphones and takes the third out of her hand",1.6),
 ('"The winner keeps the job! Your cards, please!"',"the lady points up to a roof",.15),
 ("You stop clapping.","your hands in the air",.3),
 ("Up on a roof, one man sits alone. Dad. He holds up a card with a sun.","Dad, far away, wipes the card dry with his sleeve and holds it up",.35),
 ("And the goat eats the LIGHTNING.","close: the card with the lightning disappears",.35),
 ("Everybody laughs. This town has had no thunder for five years.","the raft lies still in the street, its end at your house; everybody laughs, you do not; from your open window the growl",.25),
 dir="big and happy")
p('trap',
 ("Who comes to your suitcase at night? The bite. The clack. It must be the GOAT.","you draw it on paper: goat = thief",.5),
 ("So you tie a bell to its neck, and wait in the dark.","the goat with the bell, chewing; you behind the blanket",.2),
 ("Your door opens. Somebody pulls out the suitcase.","dark hall; a big shadow at your bed. SOUND before the line: clack, clack, clack, closer and closer",2.0),
 ("And the bell rings. In the KITCHEN.","the kitchen: the goat, chewing, ding",.6),
 ("It is DAD.","light on: Dad on his knees",1.0),
 ("In pajamas, wooden slippers and oven gloves. And in the gloves, he holds the sun.","Dad from top to toe; the clock says four, outside it is bright day, a rooster looks at the clock",.7),
 ('"It was YOU?" you say. "It was YOU," says Dad. "I saw a green sleeve. In the sky."',"you; Dad; flash back to his look up on Monday",.4),
 ("So he does not KNOW the weather. He MAKES it.","the number 1,826; Dad at the suitcase, morning after morning",.35),
 dir="calm, tense, full voice")
p('fight',
 ('"I made sunshine all week!" says Dad. "For your JUMP!"',"Dad lifts the sun: day outside. The mailman in his own bed, far away in town, sits up",.35),
 ('"I made bad weather all week! AGAINST my jump!"',"Dad lowers the sun: night. The mailman lies down",.12),
 ('"You could have said that you\'re SCARED!" says Dad.',"day. The mailman sits up",.12),
 ('"You could have said that you have a SKY! Why is it under MY bed?!"',"night. The mailman pulls the blanket over his head",.12),
 ('"Last week, your mother made me clean out the garage," says Dad.',"silence; Dad looks at the sun in his hands",.8),
 ('"And who bit the map?" In the kitchen, a bell rings.',"both look at the kitchen; ding",.3),
 dir="quick, lively, same voice")
p('pocket',
 ("The pocket growls. Dad opens it, only a little.","two stitches; blue light on both faces; tiny lightning bolts crawl like fireflies",.6),
 ('"What\'s THAT?" you ask. "Thunder," says Dad.',"you and the pocket; Dad",.3),
 ('"How much?" "About five years." "FIVE YEARS?!"',"Dad; you. A short pause between the two voices",.3),
 ('"You were four," says Dad.',"his slippers; then the old night, warm and small",.5),
 ('"What was that?" asks little you.',"SOUND before the line: BOOM. Little you in Dad's arm, the whole hand around his thumb",1.3),
 ('"Only the neighbors. They\'ve dropped the piano."',"Dad, very calm",.35),
 ('"AGAIN?"',"SOUND before the line: BOOM. Little you",1.2),
 ('"They are terrible at moving furniture."',"Dad; little you smiles",.35),
 ('"You held my thumb until morning," says Dad. "The next day, I caught the first storm."',"close: the thumb, the small hand. Then Dad with the gloves and a tiny black cloud",2.0),
 ('"Dad. I don\'t even remember that."',"you, today",.5),
 ('"I do."',"Dad",.8),
 ('"And if it opens all the way?"',"four seconds nobody speaks, only the room. GRRRR. Both jump. He sews it shut, very fast",4.6),
 ('"Then it all comes out at once."',"Dad; the pocket",.35),
 dir="warm, simple, never sad")
p('choice',
 ("Rain on Friday: Dad loses his job. Sun on Friday: the flood has to go, and you jump.","the goat in Dad's chair; then the dry street and the tower in the moonlight, your view",.55),
 ('You look at the tower. Then at Dad. "Sunny," you say. "We\'ll take it all back."',"the tower in the window; Dad; then you",.7),
 ('"You can move the sun," says Dad. "But you can\'t undo weather. You can only add more. Or hide it."',"Dad points at the crooked rainbow, then holds up the gloves",.25),
 ('"NOW you tell me?"',"you",.3),
 dir="calm, a little slower")
p('thursday',
 ('"One day!" says Dad. "And a flood makes CLOUDS." So you add wind. It blows the flood away. And every hat.',"steam rises from the warm street and becomes a small cloud; you blow over the map; outside the water runs off, and all the hats",.45),
 ('"The flood is gone?" shouts the coach. "Then we JUMP!"',"the coach, happy, at the full pool",.25),
 ('But the wind does not stop. "Hide it!" says Dad. Into the pocket. Quick, shut!',"two stitches open, in, sewn up",.3),
 ("Now it is freezing. You add sun. The goat sweats. Dad adds a whole WINTER.","you left, Dad right, both hands in the suitcase; the goat with its tongue out; then snow outside",.25),
 ("Too much! Into the pocket, too. Now the pocket is as fat as a pillow.","the street split in the middle, half winter, half summer; the coach with one ski boot and one flip-flop; then you both kneel on the pocket",.25),
 ('"Will it hold?" you ask. "Until tomorrow noon," says Dad.',"both tired on the floor. Behind them a thread hangs out",.35),
 count="THURSDAY · FLOOR 4",dir="quick, amused")
p('quiet',
 ("Next to your window lies one tiny cloud. You forgot it.","night, the tiny cloud on the window sill, big and alone",.8),
 ("It rains on your floor. Then it is over. Nobody has touched it.","it rains itself empty, from the window sill onto the floor; only you see it; then you sleep",.6),
 ("And in the kitchen, for the first time, the goat stops chewing. It hears the pocket.","you both asleep on the floor; the pocket growls, a stitch goes. The goat in the dark, its face",2.0),
 dir="very calm, slow")
p('friday',
 ("Friday. Blue sky. The whole town is at the pool, live on TV.","morning, the town, the rainbow; the crowd, cameras",.7),
 ("The suitcase won't close. So Dad sits on it, and holds up his card.","Dad on the suitcase, card with the sun, the needle in his jacket; his flat hand to the goat: stop",.2),
 ("The coach calls your name. You put one foot on the ladder. Everybody looks at you.","your view up into the clouds",.25),
 ("Nobody looks at the goat. A loose thread hangs out of the suitcase. And the goat LOVES loose threads.","the goat; close: the thread; ding",.3),
 ("It pulls.","the goat pulls",.5),
 count="FRIDAY · FLOOR 5",dir="bright, a little slower")
p('storm',
 ("The sky turns black. Five years of thunder, a storm and a winter. All at once.","everything comes out over the town",.6),
 ('The coach has never cancelled anything. Now he blows his whistle. "Everybody INSIDE!"',"the coach, the whistle; Dad carries the suitcase in; then the whole town in the changing room, the goat stands there",.2),
 ('In a corner, Dad puts on the gloves. "A little sun!" It gets worse. "A little wind!" MUCH worse.',"you and Dad behind the lockers; hail on the window; the lamp swings",.25),
 ('"Then quick, we hide it!" He already has the needle.',"gloves off, needle out of the jacket",.2),
 ("You think of the tiny cloud at your window. It rained. And then it was over.","the tiny empty cloud",.45),
 ('"What if we don\'t?" you say. "What if we just let it thunder?"',"you; Dad, mouth open; you",.45),
 ('Dad stops. "But you are afraid of thunder."',"Dad, the needle in the air",.5),
 ('"I know," you say.',"you. Then the same picture as in the old night, only bigger: your whole hand around his thumb",.45),
 ('"But you\'re here."',"he looks down at your hand; he lays the needle down. His free hand and your free hand go into the pockets, a clear picture of its own; the other two stay together",1.2),
 dir="firm, quick")
p('boom',
 ("Everybody screams. You shake.","SOUND before the line: BOOM. Black window, flash; the whole town ducks",2.2),
 ("Dad opens his mouth. Nothing comes out.","Dad",.35),
 ('So you say it. "That\'s only the neighbors. They\'ve dropped the piano."',"you step into the middle; the whole room looks at you",.4),
 ('"Again?" asks Dad.',"SOUND before the line: BOOM. Dad looks at you",1.6),
 ('"They are terrible at moving furniture," you say.',"you, very calm, his thumb in your hand",.35),
 ("Nina laughs first.","flash, full screen: the big black cloud really looks like a piano",.5),
 ('"That\'s the goat, sitting down!" she shouts.',"SOUND before the line: BOOM. Nina; flash, full screen: a cloud like a goat, sitting down",1.2),
 ("Now the whole town laughs. For forty minutes.","everybody, one after the other, invents one",.7),
 ("Then comes the very last one.","silence, everybody holds the breath; a tiny cloud over the town",.5),
 ("And the pocket is empty. Nobody has touched it. It was just over.","SOUND before the line: prrrt. Everybody looks at the goat. The goat, offended. Then the open suitcase, quiet; first light",3.4),
 dir="warm, getting lighter with every line")
p('live',
 ('"LIGHTNING! The goat was right," says the TV lady. "And tomorrow?"',"the wet pool, the crowd, the microphone in front of Dad; the contract is in her other hand",.55),
 ('"I have absolutely no idea," says Dad.',"Dad smiles, for the first time on TV; the card; you",.5),
 ("You are the first to clap. Then the whole town.","you; then all",.9),
 ("For five years he was right. And nobody ever clapped.","Dad, who does not know where to look",.35),
 ('"An honest weatherman? You\'re HIRED!" says the lady. "I already work here," says Dad.',"the lady with the contract",.7),
 ('"Then you are EXTREMELY hired. The goat gets Mondays."',"the goat takes the contract out of her hand and eats it",.3),
 ('"And the tower opens TOMORROW!" shouts the coach.',"the coach at the ladder",.3),
 ("You stop clapping.","you",.35),
 dir="relaxed, happy, dry")
p('saturday',
 ("Saturday. It rains a little. Nobody ordered it.","light rain, no rainbow any more",.6),
 ("You look at the tower. You really look.","your view: up into the clouds. Cut: the real one. Floor five ends at Dad's tie, the bird flies off",.25),
 ('"That\'s ALL?"',"you",1.2),
 ("You climb all the way up. Three. Two. One. You jump.","cut on the word up: you already stand on the top board, no climbing is seen; only your feet; they leave the board",.4),
 ("It takes one second.","SOUND before the line: SPLASH. Your head comes up",1.6),
 ("You moved the whole sky, a winter and a flood, to get out of one second.","very quick: snow, flood, storm",1.0),
 ('"Again!"',"you, already on the ladder",.35),
 count="SATURDAY",dir="light, honest")
p('last',
 ("On Monday, the goat is on TV. The whole town has sunshine.","the goat in a small orange jacket",.55),
 ("And one cloud rains. Only on the goat.","a waterfall, only on the goat, still chewing",.3),
 ("Your hands are in your pockets.","you",.5),
 ("You look at Dad. His sleeve is wet.","Dad looks at the ceiling; the sleeve drips",.3),
 ('"Just one," says Dad.',"Dad",.5),
 count="MONDAY",dir="dry, with a smile")
S=dict(title='What If You Could CONTROL the Weather From Your Bedroom?',rule="What you do to the little sky in the suitcase, the big one does too. You can't undo weather. You can only add more, or hide it. Left alone, it is over some time",reason='When you were four, you held his thumb through a whole night of thunder. Since then Dad has caught every thunderstorm, so that you are never afraid again',lines=L)
json.dump(S,open('/home/claude/animationchannel/channels/last-to-know/videos/009-early-wave/script.json','w'),ensure_ascii=False,indent=1)
w=sum(len(l['say'].split()) for l in L); g=sum(l['gap'] for l in L)
print(len(L),'lines',w,'words, rests',round(g),'s, about',f'{int((w/2.9+g)//60)}:{int((w/2.9+g)%60):02d}','| too long:',[(l['id'],len(l['say'].split())) for l in L if len(l['say'].split())>22])
t=0;c=None
for l in L:
    t+=l['gap']
    if l['part']!=c: c=l['part']; print(f'{int(t//60)}:{int(t%60):02d}',c,end=' · ')
    t+=len(l['say'].split())/2.9
print()
# what a listener hears: words, and sounds in brackets
snd={'practice':{}}
out=[]
for i,l in enumerate(L,1):
    s=l['see']; pre=''
    if 'SOUND before the line:' in s:
        x=s.split('SOUND before the line:')[1].split('.')[0].strip(); pre=f'(sound: {x}) '
    out.append(f"{i}. {pre}{l['say']}")
open('/root/work/st/say.txt','w').write('\n'.join(out))
