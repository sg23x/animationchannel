"""The simple story (29 December 2026): the school test. Writes script.json. Lines with keep= use a recording of the first story."""
import json,os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));L=[]
def p(part,*rows,count=None,dir=None):
    for k,r in enumerate(rows):
        say,see,gap=r[:3]; d=dict(id=str(len(L)+1),part=part,speaker='',say=say)
        if k==0 and dir: d['dir']=dir
        d['see']=see; d['gap']=gap
        if len(r)>3: d['keep']=r[3]
        if k==0 and count is not None: d['count']=count
        L.append(d)
p('hook',
 ("What if you could control the weather from your bedroom? This morning, you can. Tomorrow, the weatherman is a GOAT.","THE THUMBNAIL: the hand as big as a church takes the cloud; you in bed, the same cloud tiny in your hand; then the goat on TV where the weatherman stands",.05,"1"),
 ("But today, it is still a man. \"Sunny! All WEEK!\"","live from the park: the weatherman, orange jacket, big card with a sun",.72,"2"),
 ("He is never wrong.","proud smile",.12,"3"),
 ("Until a giant hand squeezes a cloud over his head.","the hand comes down behind his back and squeezes",.12,"4"),
 ("\"SUNNY?!\"","his face",.5,"5"),
 ("Everybody looks at the wet man. Only the wet man looks up.","the crowd looks at him, he looks up at the green sleeve",.2,"6"),
 ("That hand is yours.","your small wet hand, the tiny cloud. Oops",.25,"7"),
 ("And the wet weatherman? That's your DAD.","you next to the TV",.3,"10"),dir="warm, playful storyteller, bright and quick")
p('why',
 ("You found a suitcase under your bed. With the whole SKY in it.","the suitcase, open: the town, tiny clouds, a tiny sun",.35,"8"),
 ("A little key is in it. And as long as it is open, YOU make the weather.","the little key in the lock; your finger pushes a tiny cloud, outside a big one moves",.2),
 ("So why do you make it rain? Because of FRIDAY.","a calendar on your wall, Friday with a big red circle",.45),
 ("On Friday, there is a big test at school. And you know NOTHING.","the classroom; you, empty face",.25),
 ("Your teacher said what the test is about. But you were looking out of the window.","the teacher in front of the board, her back hides the word; you look out of the window. THE CLUE",.3),
 ("So here is your plan. Bad weather: no school. No school: no test.","your drawing: cloud, school with a cross, test with a cross",.4),dir="warm, letting you in on something")
p('monday',
 ("Today is Monday. You squeeze EVERY cloud. Your sleeve is all wet.","your arm in the suitcase up to the elbow; outside it pours over the whole town",.6),
 ("Now they close the school. Right?","you at the window, very sure",.3),
 ("\"Rain is only WATER,\" says your teacher. \"Open your books.\"","the class: umbrellas, rubber boots, a paper boat floats past",.35),
 ("At home, Dad looks at your wet sleeve. A little too long. He says nothing.","Dad, the sleeve drips, you",.6),dir="playful, dry",count="4 DAYS")
p('tuesday',
 ("Tuesday. You need something bigger.","you look at the freezer",.6),
 ("You put a cloud into the freezer. Between the peas and the ice cream.","the little sad cloud",.25),
 ("Ten minutes later, the town is white. In SUMMER. Every tenth flake is a pea.","your window; a kid with a green pea on the nose",.35),
 ("And on the door of the school, there is a sign: CLOSED.","the school in the snow, the teacher pulls at the frozen door",.4),
 ("\"NO SCHOOL!\" shouts every kid in town. One day done. Three to go.","all the kids, arms up",.3),
 ("They go down the hill on their school bags. The snowman wears sunglasses.","kids in swimming trunks on school bags; the snowman",.25),
 ("But then you turn on the TV.","your smile stops",.6),
 ("\"Sunny?\" says Dad. He stands in snow up to his tie.","Dad, the card with the sun, snow up to the tie",.35),
 ("The whole town laughs at him.","the town, laughing",.3),
 ("So the TV station gets a second weatherman. A GOAT.","the goat stands next to Dad",.4),
 ("\"And tomorrow?\" they ask the goat. \"MEH,\" says the goat. Everybody claps.","microphone, meh, applause; Dad next to it",.35),
 ("Dad comes home. There is snow in his shoes. He is very quiet.","the kitchen, he pours the snow out of a shoe",.6),dir="curious, a little naughty",count="3 DAYS")
p('wednesday',
 ("Wednesday. You wanted no test. You didn't want THIS.","you look at Dad through the door",.6),
 ("Forget the test. First, Dad. He said SUN? He gets sun.","your hand takes the little sun",.3),
 ("You take the little sun, and you hang it lower. And lower. And much too low.","the sun over the map, lower three times",.3),
 ("All the snow melts. In ten minutes.","the snowman melts, water rises",.35),
 ("Your town is one warm swimming pool.","the flooded town",.3,"57"),
 ("The mailman comes in a bathtub. And in school, a duck sits on your chair.","the bathtub; the classroom under water, the duck",.25),
 ("Your teacher comes past in a boat. \"Two days to the test!\"","the teacher rows, with a bell",.4),
 ("Everybody is angry at the weatherman. \"You said SUN! Not a SEA!\"","the town on roofs, all shout at Dad",.4),
 ("Now the goat has Dad's job. It sits in his chair, and eats the weather map.","the goat at the desk, Dad's jacket over the chair",.35),
 ("Up on a roof, all alone: Dad. He holds up a card with a sun.","Dad on the roof in the flood",.5,"68"),
 ("He was never wrong. YOU made him wrong.","you at the window",.6),dir="bright, amused",count="2 DAYS")
p('thursday',
 ("That night, you can't sleep. So you show Dad the suitcase.","dark kitchen, blue light on both faces",.8),
 ("\"It was me,\" you say. \"All of it.\"","very close: you",.4),
 ("Dad doesn't shout. \"I know,\" he says.","very close: Dad",.6),
 ("\"You KNOW?\"","you",.25),
 ("\"On Monday, everybody looked at me. Only I looked up. I saw a giant hand. With a green sleeve.\"","Monday again: he alone looks up",.3),
 ("\"Why didn't you SAY anything?\"","you",.3),
 ("\"I was waiting for you to say it.\"","Dad, soft",.45),
 ("He puts his hand on the old suitcase. \"It was mine. When I was nine.\"","his big hand on the lid; the same scratches",.7),
 ("Then he pushes up his sleeves. \"Come. We repair it.\"","both over the suitcase, morning",.6),dir="calm, close, full voice")
p('repair',
 ("Thursday. You add wind. It blows the water away. And every hat.","you both blow over the map; the flood runs out; hundreds of hats",.7),
 ("But now the wind won't stop. \"You can't undo weather,\" says Dad. \"You can only add more. Or SHUT it.\"","curtains, papers, hair; he points at the lid and the key",.35),
 ("\"But then the school opens! And there is the TEST!\"","you, hair to the side",.3),
 ("Dad looks at you. He says nothing.","Dad",.4),
 ("So you add more. A little rain against the wind. A little snow against the rain. A little sun against the snow.","your hands, faster and faster",.5),
 ("That was a mistake.","both look out of the window. Dark",.7),dir="quick, amused",count="1 DAY")
p('friday',
 ("Friday. Five in the morning. The biggest storm in the world.","the whole town under it",.7),
 ("Rain, snow, sun and wind. All at once.","the snowman flies past the sun",.3),
 ("\"MEH,\" says the goat on TV. Then it flies away.","the goat live in the storm, blown out of the picture",.4),
 ("The whole town holds on to one tree.","everybody in a row at one tree, like flags",.4),
 ("Your teacher flies past your window. \"See you at NINE!\"","the teacher with umbrella and bell",.4),
 ("You and Dad hold on to your bed. And the suitcase is still open.","you two at the bed, the storm comes out of the suitcase",.5),
 ("As long as it is open, it never stops.","very close: the open suitcase",.4),
 ("You know what to do. Shut it. Then the sun comes back. The school opens. And there is the test.","three quick pictures",.45),
 ("You look at Dad. He says nothing. He waits.","Dad, as on Monday",.5),
 ("You take one last look at your little sky.","tiny clouds, tiny sun, light on your face",.5),
 ("Click.","your hands shut the lid",1.0),
 ("You turn the little key. And you give it to Dad.","the key goes from your hand into his",.6),
 ("The wind stops. The sun comes out. And this time, nobody made it.","the town, clear and quiet",1.0),dir="firm, quick",count="FRIDAY")
p('test',
 ("Nine o'clock. You sit in school. Your head is empty.","the classroom, sun",.7),
 ("Your teacher puts the test on your table. Slowly, you turn it over.","the paper",.3),
 ("On top, it says: THE WEATHER.","the paper: THE WEATHER",.9),
 ("Question one. What happens when hot sun shines on snow?","the question",.9),
 ("\"A flood,\" you write. \"And a goat gets your dad's job.\"","you write",.3),
 ("Question two. What can a strong wind take away?","the question",.4),
 ("\"Every hat. One teacher. And one goat.\"","you write faster",.25),
 ("Question three. How do you stop bad weather?","the question; you stop",.45),
 ("You think about that one. \"You can't,\" you write. \"You can only stop making more.\"","you, quiet, then the pen",.7),
 ("You are finished first. For the first time in your life.","you put the pen down, all look",.5),
 ("Your teacher reads it twice. \"How do you know all this?\"","the teacher, a hat in a tree behind her",.45),
 ("\"I practiced,\" you say.","you, flat face",.4),dir="light, a little slower",count="THE TEST")
p('dad',
 ("In the evening, the TV station calls Dad. The goat is gone.","an empty chair in the studio; the telephone",.7),
 ("\"And tomorrow?\" they ask him.","Dad live, microphone",.35),
 ("Dad looks at the sky. Then he looks at you. \"I have absolutely NO idea.\"","his card is empty on both sides",.4),
 ("And now the whole town claps for DAD.","applause; Dad does not know where to look",.55),
 ("Then the goat comes back. By bus. It gets the Mondays.","the bus, the door opens, the goat",.6),dir="warm, dry",count="")
p('end',
 ("On Monday, the goat is on TV. The whole town has sunshine.","the goat in the orange jacket",.8,"151"),
 ("And one cloud rains. Only on the goat.","one cloud, only over it",.3,"152"),
 ("Your hands are in your pockets.","you in the kitchen, both hands in the pockets",.5,"153"),
 ("You look at Dad. His sleeve is wet.","Dad; his orange sleeve drips, the key on the table",.35,"154"),
 ("\"Just one,\" says Dad.","Dad, one finger",.5,"155"),dir="dry, with a smile",count="MONDAY")
s=dict(title="What If You Could CONTROL the Weather From Your Bedroom?",rule="You can't undo weather. You can only add more.",reason="You are scared of a school test, and it is about the weather.",lines=L)
json.dump(s,open(R+'/script.json','w'),ensure_ascii=False,indent=1)
w=sum(len(l['say'].split()) for l in L);print(len(L),'lines',w,'words, about',round((w/3.05+sum(l['gap'] for l in L))/60,2),'minutes; kept',len([l for l in L if 'keep' in l]))
