# GPT-6.3 Astra: start

### Turn 1 · 00:00:10

I'll select English and start our Nuzlocke adventure.  
```python
print(press("A"))
```

### Turn 2 · 00:00:17

I'll choose the first trainer and name him Ace.  
```python
press("A")
if screen().get("keyboard"):
    print(type_name("Ace"))
```

> You can’t change languages after starting your game!  

### Turn 3 · 00:00:27

I'll confirm Ace's details and advance through the opening ceremony.  
```python
press("A")
print(scene(9000))
```

> You can’t change languages after starting your game!  
> Registration complete!  
> Your progress in this game will automatically be saved with the autosave function.  

### Turn 4 · 00:00:44

I'll continue through the stadium introduction until Ace can move.  
```python
for i in range(8):
    s=scene(6000)
    print(s)
    if s["outcome"]!="quiet" or s["state"].get("place"):
        break
```

> Welcome, one and all!  
> Welcome to the wonderful world of Pokémon!  
> with thriving nature...  
> we share our lives!  
> As you know, our society is able to thrive...  
> that we call Pokémon.  
> in the sky, and even with us in our towns!  

### Turn 5 · 00:01:17

I'll let Chairman Rose finish his speech and watch Leon's exhibition match.  
```python
for i in range(14):
    s=scene(6000)
    print(s["outcome"],s["frames"])
    if s["outcome"] not in ("quiet","text") or s["state"].get("cursor") or s["state"]["pos"]!=[0,0,0]:
        break
    if s["outcome"]=="text":
        wait(100)
```

> in the sky, and even with us in our towns!  
> Pokémon to do battle and compete...  
> we call Pokémon Trainers!  
> me to introduce myself.  
> My name is Rose, and it is a pleasure to be here.  
> Pokémon Trainer, your undefeated Champion...  
> It’s time for Champion Leon’s exhibition match!  

### Turn 6 · 00:01:45

I'll wait through the cinematic and advance the dialogue when we get home.  
```python
for i in range(12):
    r=wait(240)
    if r.get("cursor"): break
    if r.get("text") or r.get("pos")!=[0,0,0]:
        s=scene(5000)
        if s["outcome"] not in ("quiet","text") or s["state"].get("cursor") or s["state"].get("place"):
            break
```

> is about to end—when I beat you here today!  
> You know I don’t lose battles, Raihan!  

### Turn 7 · 00:02:47

I'll advance Hop's visit so we can get ready to meet Leon.  
```python
print(scene(6000))
```

> Oh! That your flash new phone, Ace?  
> Were you watching Lee’s exhibition match on it?  
> But you can’t cheer him on with your hands full!  
> would be with his famous Charizard pose!  
> Hop! Didn’t expect to see you here today, dear.  
> Isn’t this the big day?  
> Never mind watching the match now!  
> I’ve got it recording at home anyway.  
> I record all my brother’s matches.  
> Come with me, Ace!  
> He should be here any minute!  
> so I wouldn’t forget that Bag if I were you!  
> Now I’ve got to run! See you at mine later!  

### Turn 8 · 00:03:21

I'll get off the couch and head right toward Ace's bedroom for the Bag.  
```python
stick(0,-1,35)
print(walk("east",2200))
```

### Turn 9 · 00:03:30

I'll check the other side of the bedroom for the Bag.  
```python
print(go(1910,1360))
``` blind

### Turn 10 · 00:03:36

I'll step back into the bedroom and look beside the doorway.  
```python
print(go(2350,880))
```

### Turn 11 · 00:03:43

I'll pick up the Bag and hat beside the bed.  
```python
print(follow(243,208,339,259,talk=True))
print(scene())
```

### Turn 12 · 00:03:53

I'll walk diagonally toward the Bag and interact with it directly.  
```python
stick(0.85,-1,14)
print(press("A"))
print(scene())
```

> You grabbed your dad’s old Bag!  

### Turn 13 · 00:04:08

I'll dismiss the menu tutorial and open Options to increase the text speed.  
```python
print(screen())
press("A")
print(press("X"))
```

> Hop is waiting for you! Better head outside!  

### Turn 14 · 00:04:14

I'll set Text Speed to Fast and keep Battle Effects on.  
```python
press("LEFT")
press("A")
print(press("RIGHT"))
```

> Hop is waiting for you! Better head outside!  
> speeds to control how quickly messages appear.  

### Turn 15 · 00:04:22

I'll check the last option for a way to skip nonessential movies.  
```python
print(press("UP"))
```

> speeds to control how quickly messages appear.  
> You can choose whether you wish to skip movies.  

### Turn 16 · 00:04:30

I'll turn Skip Movies on and confirm the changes.  
```python
press("LEFT")
r=press("B")
print(r)
if any(t[0]=="Yes" for t in r.get("text",[])):
    print(pick("Yes"))
```

> You can choose whether you wish to skip movies.  
> Would like to save these settings?  

### Turn 17 · 00:04:40

I'll acknowledge the movie warning, close the menu, and head toward the front door.  
```python
for i in range(6):
    r=screen()
    t=[x[0] for x in r.get("text",[])]
    if "Yes" in t: pick("Yes")
    elif "BAG" in t: press("B")
    elif "Skip Movies" in t: press("A")
    else: break
if not screen().get("text"):
    print(go(1330,1040))
``` blind:yes> Thinking...

> are related to the story will also be skipped.  
> finished the story.  
> Are you OK with this setting?  
> Your settings have been saved.  
> Hop is waiting for you! Better head outside!  

### Turn 18 · 00:04:58

I'll go out over the red doormat and catch up with Hop.  
```python
stick(-1,-0.74,22)
stick(0,-1,40)
print(scene())
```

> Hop is waiting for you! Better head outside!  

### Turn 19 · 00:05:12

I'll run down the steps toward Hop and advance our conversation.  
```python
print(approach(0,True))
print(scene(5000))
```

### Turn 20 · 00:05:23

I'll follow the path downhill now that the camera has settled.  
```python
stick(0,-1,55)
print(scene(5000))
```

### Turn 21 · 00:05:38

I'll move closer to Hop and Wooloo to trigger the scene.  
```python
stick(0.8,-1,36)
print(scene(5000))
```

> Hahaha! Have a look at you, Ace!  
> That old Bag looks like it could pull you over!  
> might bring, even if it’s as big as a Snorlax!  
> But what’s it doing there?  

### Turn 22 · 00:05:59

I'll finish the conversation about Wooloo and head east toward Hop's house.  
```python
print(scene(4000))
print(walk("east",3400))
```

> Hey! You silly Wooloo! I see what you’re up to!  
> Don’t go using Tackle on the fencing!  
> Now, you listen!  
> No going past that fence! No!  
> in the Slumbering Weald!  
> Now that that’s taken care of...  
> How about it, Ace? Let’s race!  
> lugging about that big old Bag!  

### Turn 23 · 00:06:22

I'll run down the lane to the fork by Hop's house.  
```python
print(stick(0.2,1,120))
```

> Hop was looking for you, you know.  

### Turn 24 · 00:06:31

I'll finish this conversation and loop around the fence to the right.  
```python
print(advance())
print(stick(0,-1,52))
print(stick(1,0,108))
```

> when he lives right next door, right?  

### Turn 25 · 00:06:46

I'll enter Hop's house and advance the family conversation.  
```python
print(approach(20,True))
print(scene(4500))
```

> Mum! Is he here?!  
> There you are at last, Hop!  
> Oh, and you’ve brought along Ace.  
> Yeah, yeah, but where’s Lee?  
> Have you got him crammed in a cupboard?  
> He’s still not here yet! For the hundredth time...  
> Honestly, Hop, you must learn some patience!  
> Then that’s where I’m going!  
> You know Lee is hopeless with directions.  
> I’ll make sure he doesn’t get lost on the way!  
> Yes, that probably is for the best...  
> You’ve got to come with, Ace.  
> You’ve still never met my big bro, right?  
> I’ll wait for you out on the route!  

### Turn 26 · 00:07:23

I'll leave the house and head back to the road toward Wedgehurst.  
```python
print(approach(-1))
r=wait(60)
if r["pos"][0]>20000:
    print(go(22800,52750))
    print(go(22800,51500))
    print(scene())
```

### Turn 27 · 00:07:49

I'll run north to Hop and follow him along Route 1.  
```python
print(walk("north",5000))
print(scene())
print(walk("north",5400))
```

> Let’s get a move on!  
> Only remember, Ace...  
> you walk through patches of tall grass.  
> battles against wild Pokémon, of course.  
> But not you, Ace!  
> So we’ll steer clear of the tall grass as we go.  

### Turn 28 · 00:08:09

I'll keep to the road and run straight toward the station crowd.  
```python
stick(-0.05,1,180)
print(stick(0,1,180))
print(scene(6000))
```

### Turn 29 · 00:08:27

I'll cross the bridge and meet Champion Leon.  
```python
stick(0,1,100)
print(scene(6500))
```

### Turn 30 · 00:08:44

I'll advance Leon's welcome and follow the brothers back to Postwick.  
```python
for i in range(4):
    s=scene(7000)
    print(s["outcome"],s["log"][-2:])
    if s["outcome"]!="quiet" or s["state"]["pos"][2]>50000: break
    wait(100)
```

> Your Champion, Leon, is back!  
> greatest battles for you all to watch!  
> It’s our unbeatable Champion!  
> Leon, you and Charizard are the greatest!  
> Well, thank you for that!  
> Pokémon and never shy from battle.  
> Then come challenge me for the Champion title!  
> skills just like you’ve taught us to, Lee!  
> the likes of us to take on!  
> Too true that Charizard is blazingly strong.  
> But other Pokémon can be strong as well!  
> to fill the Gym Challenge and come battle me!  
> to become the strongest in all the world!  
> out of his way to pick me up!  
> Look at you, Hop!  
> quarter since the last time I saw you!  
> you undefeated so long, eh, Lee?  
> And these bright eyes over here...  
> You must be Ace—am I right?  
> I’ve heard loads about you from my little brother.  
> Champion—and a massive Charizard fan, too.  
> People call me the unbeatable Leon!  
> Come on, Lee! And you, Ace!  
> Bet I can beat the both of you back home!  
> Always wanting to be the best, isn’t he?  
> himself to become something truly special...  
> Well, everyone! I bid you farewell for today!  
> But don’t you fret...  
> Galar can have a champion time!  

### Turn 31 · 00:09:48

I'll advance to the starter selection, where I plan to choose Scorbunny for its speed and early Fighting coverage.  
```python
print(scene(5500))
```

> Come on, Lee! You promised us a present!  
> So out with it!  
> You brought Ace and me Pokémon.  
> You did, didn’t you? I know you must have!  
> The greatest gift from the greatest Champion...  
> It’s show time, everyone!  
> Go on—you pick first.  
> I’ve already got my Wooloo, after all.  

### Turn 32 · 00:10:11

I'll approach Scorbunny in the middle of the court and confirm my choice.  
```python
approach(3,True)
s=scene()
print(s)
if "Scorbunny" in str(s) and "Yes" in str(s["state"]):
    pick("Yes")
    print(scene())
```

### Turn 33 · 00:10:24

I'll talk to Scorbunny and accept it as my partner.  
```python
press("A")
s=scene()
print(s)
if "Scorbunny" in str(s) and "Yes" in str(s["state"]):
    pick("Yes")
    print(scene())
```

> Scorbunny is Fire type.  
> It’s filled to bursting with fiery passion!  
> You’re set on the Fire-type Pokémon Scorbunny?  
> You chose Scorbunny!  

### Turn 34 · 00:10:45

I'll nickname Scorbunny Dash and advance toward our first battle with Hop.  
```python
press("A")
type_name("Dash")
for i in range(3):
    s=scene(5000)
    print(s["outcome"],s["log"][-2:])
    if s["outcome"]!="quiet": break
    wait(80)
```

### Turn 35 · 00:10:54

I'll retry entering Dash now that the keyboard is open.  
```python
print(type_name("Dash"))
if not screen().get("keyboard"):
    print(scene(5000))
```

> So it’ll be Scorbunny for you?  
> Then I’ll go with...Grookey!  
> I’m aiming to be the next Champion, so be ready!  
> You and I’ll be doing some serious training!  

### Turn 36 · 00:11:22

I'll continue through the celebration and accept Hop's battle challenge.  
```python
for i in range(5):
    s=scene(5000)
    print(s["outcome"],s["log"][-1:])
    if s["outcome"]=="choice" and "Yes" in str(s["state"]):
        pick("Yes")
    elif s["outcome"]=="quiet":
        wait(100)
    else: break
```

> I bet you will be, Hop.  
> stronger together...to try to reach me!  
> And you’ll come with me!  
> Charizard will show you the ropes.  
> He’s strict—but real strong and real kind, too!  
> Bring along your Pokémon, and let’s all eat!  

### Turn 37 · 00:11:49

I'll advance the morning dialogue and agree to battle Hop.  
```python
s=scene(5000)
print(s)
if "Yes" in str(s["state"]):
    pick("Yes")
    print(scene(4000))
```

### Turn 38 · 00:12:04

I'll confirm we're ready and open with Tackle against Wooloo once battle begins.  
```python
s=scene(5000)
if "Yes" in str(s["state"]):
    pick("Yes")
    s=scene(5000)
print(s)
if "Fight" in str(s["state"]):
    print(move("Tackle"))
```

> The next day...  
> of yours, right, Hop?  
> You two getting on all right?  
> Understanding one another?  
> Maybe even built up a bit of love?  
> Then listen up, new Trainers!  
> Believe in yourself and your Pokémon!  
> side by side long enough, then someday...  
> the unbeatable Champion!  
> What’re you looking at him for, Lee?!  
> I’m the one who’ll be coming to challenge you!  
> challenge you, then I guess he’s my first rival!  
> on my chance to beat the unbeatable Champion!  
> you a real Trainer, you know.  
> first-rate in battle, too!  
> yourself such a proper Trainer already, Hop?  
> Guess I’ll be the judge of that!  
> against your friend, if he’s up for it.  
> on in the first-ever Pokémon battle of your life?  
> Believe in your partner Pokémon!  
> And care for them, too, with all your heart.  
> to choose the moves that suit your Pokémon.  
> battling with them!  
> Trainers alike? Then let’s do this!  
> I’ve watched every match that Lee’s ever had!  
> behind at home, too!  
> I know exactly what to do in order to win!  
> You are challenged by Pokémon Trainer Hop!  

### Turn 39 · 00:12:53

I'll have Dash use Tackle against Hop's Wooloo.  
```python
battle_wait()
print(move("Tackle"))
```

> You are challenged by Pokémon Trainer Hop!  
> Pokémon Trainer Hop sent out Wooloo!  
> A Pokémon battle it is, then!  
> I’ve got two partners with me!  
> Dash used Tackle!  
> The opposing Wooloo used Tackle!  

### Turn 40 · 00:13:34

I'll use Tackle again to bring Wooloo down.  
```python
print(move("Tackle"))
```

> Dash used Tackle!  
> The opposing Wooloo used Tackle!  
> A critical hit!  

### Turn 41 · 00:13:52

I'll finish Wooloo with Tackle so Dash can learn Ember.  
```python
print(move("Tackle"))
```

> Dash used Tackle!  
> The opposing Wooloo fainted!  
> Your Pokémon gained Exp. Points!  
> Dash grew to Lv. 6!  
> Dash learned Ember!  
> It’s not over yet!  
> I’ve added another trusty ally to my team!  
> Pokémon Trainer Hop sent out Grookey!  

### Turn 42 · 00:14:30

I'll use Dash's new Ember to hit Grookey for super-effective damage.  
```python
move("Ember")
```

> Dash used Ember!  
> It’s super effective!  
> Did you already know about type advantages?!  
> The opposing Grookey used Scratch!  

### Turn 43 · 00:14:53

I'll finish Grookey with another Ember to win our first battle.  
```python
move("Ember")
```

> Dash used Ember!  
> It’s super effective!  
> The opposing Grookey fainted!  
> Your Pokémon gained Exp. Points!  
> Dash grew to Lv. 7!  
> You defeated Pokémon Trainer Hop!  
> You beat my two Pokémon with your one?!  
> You and that Scorbunny are too much!  
> You got 400 for winning!  

### Turn 44 · 00:15:28

I'll advance the post-battle conversation and agree to help Hop if he asks.  
```python
for i in range(3):
    s=scene(6000)
    if s["outcome"]=="choice" and "Yes" in str(s["state"]):
        pick("Yes")
    else: break
```

> Lee thought he should give you a Pokémon, too...  
> You and your Pokémon all fought hard.  
> join in on all the fun!  
> Good effort out there, Scorbunny!  
> Why don’t I get you all sorted?  
> And, Ace, you’ve got real promise!  
> In fact, I’ve got a favor to ask you...  
> Be a real rival to Hop, would you?  
> Push him, and make the both of you stronger!  
> I already want to get stronger and stronger!  
> competition in the Galar region?  
> a whole lot you need to learn about Pokémon.  
> Especially your friend Ace.  
> best to think about getting a Pokédex.  
> their strengths.  
> for Pokémon training!  
> Right, right, we get it...  
> Pokédexes, then! We’re on it!  
> for you and me, Ace!  
> That’s the kind of enthusiasm a Trainer needs!  
> I’ll let the professor know to expect you.  
> completing a simple Pokédex will be nothing!  
> Just another page in the tale of my legend!  
> we’re heading out, though.  

### Turn 45 · 00:16:20

I'll head home along the lane and investigate the crash by the fence.  
```python
walk_path([[23450,52690],[22830,52750],[22100,53900],[20650,54400],[19400,54700]])
scene(4500)
```

> Did you hear that just now?  
> The gate’s open!  
> And the Wooloo that was there...  
> It was tackling the fence pretty hard earlier.  
> But it’s off-limits!  
> Nobody’s supposed to go in there!  
> in once, and she came back in a real state...  
> she got from the professor afterward!  
> Ace... What do you say?  
> We’ve got to save it!  

### Turn 46 · 00:16:49

I'll agree to rescue Wooloo and follow Hop through the broken gate into the Slumbering Weald.  
```python
press("A")
scene()
approach(21)
scene(4000)
```

### Turn 47 · 00:17:05

I'll take the southwest path through the gate to the woods.  
```python
go(18450,55467)
scene(4000)
```

### Turn 48 · 00:17:20

I'll continue through the open gate now that the forest entrance is in range.  
```python
approach(21)
scene(4000)
```

### Turn 49 · 00:17:33

I'll steer left and slightly down to run through the gate manually.  
```python
stick(-1,-0.52,110)
scene(4000)
```

> Where do you think it got off to?  
> The fog is really coming on thick now...  
> this might be trouble.  

### Turn 50 · 00:18:03

I'll run left through the grass and prepare to flee the first wild encounter since we don't have Poké Balls yet.  
```python
stick(-1,0,155)
battle_wait()
```

> You encountered a wild Skwovet!  

### Turn 51 · 00:18:20

I'll flee Skwovet and keep moving left in search of Wooloo.  
```python
pick("Run")
battle_wait()
stick(-1,0,145)
```

> You got away safely!  

### Turn 52 · 00:18:36

I'll continue left along the forest path and run from the next low-level wild Pokémon.  
```python
r=stick(-1,0,180)
if r["pos"]==[0,0,0]:
    s=battle_wait()
    if s["outcome"]=="commands" and any(p in str(s) for p in ["Rookidee","Skwovet","Blipbug"]):
        pick("Run")
        battle_wait()
        stick(-1,0,125)
else:
    scene()
```

> You encountered a wild Rookidee!  
> You got away safely!  

### Turn 53 · 00:19:08

I'll keep moving through the next grass patch and flee any ordinary wild encounter.  
```python
scene()
r=stick(-1,0,180)
if r["pos"]==[0,0,0]:
    s=battle_wait()
    if s["outcome"]=="commands" and any(p in str(s) for p in ["Rookidee","Skwovet","Blipbug"]):
        pick("Run")
        battle_wait()
        stick(-1,0,150)
scene()
```

> Did you hear that?  
> Was that a Pokémon crying out, you think?!  
> You encountered a wild Skwovet!  
> You got away safely!  

### Turn 54 · 00:19:42

I'll turn up the path into the thick fog and advance the next story scene.  
```python
stick(0,1,180)
s=scene(4000)
if s["outcome"]=="battle":
    battle_wait()
```

> That Wooloo might be in real trouble!  

### Turn 55 · 00:20:00

I'll press farther north into the fog to find Wooloo.  
```python
stick(0,1,180)
s=scene(4500)
if s["outcome"]=="battle" or s["state"]["pos"]==[0,0,0]:
    battle_wait()
```

### Turn 56 · 00:20:15

I'll keep going straight until the mysterious Pokémon appears.  
```python
stick(0,1,180)
s=scene(5000)
if s["outcome"]=="battle" or s["state"]["pos"]==[0,0,0]:
    battle_wait()
```

> I can’t even see my own hand in front of my face!  
> I think I get now why this place is off-limits...  

### Turn 57 · 00:20:32

I'll advance the encounter and try Tackle against the mysterious Pokémon.  
```python
s=scene(5000)
if s["outcome"]=="battle" or s["state"]["pos"]==[0,0,0]:
    if battle_wait()["outcome"]=="commands":
        move("Tackle")
```

> Dash used Tackle!  
> The move has no effect?!  
> The mysterious Pokémon’s gaze is fixed on you...  
> Wha—?! The move had no effect on it?!  

### Turn 58 · 00:21:12

I'll use Tackle again to advance this scripted encounter without spending Ember PP.  
```python
move("Tackle")
```

> Dash used Tackle!  
> The move has no effect?!  

### Turn 59 · 00:21:31

I'll wait for the fog to thicken and use Tackle for the third turn.  
```python
if battle_wait()["outcome"]=="commands":
    move("Tackle")
```

> Ace! I can’t see anything! You OK?!  
> Dash used Tackle!  
> The move has no effect?!  

### Turn 60 · 00:21:54

I'll let the encounter end and advance through Leon's rescue.  
```python
battle_wait()
scene(6000)
```

> I can’t see anything!  

### Turn 61 · 00:22:15

I'll advance the conversation as Ace wakes up in the Weald.  
```python
scene(6000)
```

> How’d you manage to find your way here?  
> You’re pants with directions. You always get lost.  
> who had me worried sick!  
> Of course I came looking for the both of you!  
> We were trying to rescue that Wooloo!  
> The little chap’s just fine.  
> found you here.  
> You know this place is out of bounds...  
> But it took courage to come in here all the same.  
> And I can understand well enough why you did it.  
> You did good, Hop!  
> And at least that Wooloo’s all right...  
> rolling in and that mad Pokémon attacked...  
> but at least it wasn’t all for nothing!  
> Attacked by some mad Pokémon?  
> What are you talking about, Hop?  
> ever seen. And it just had this sort of presence...  
> they seemed to pass right through it!  
> Your moves passed right through it?  
> Are they actually illusions or something?  
> could be the ones to reveal the truth someday.  
> For now, let’s simply get out of this place.  
> You’ll be all right now that I’m here with you!  
> Even if we did get an earful from Lee...  
> first page in the tale of my legend!  
> Wedgehurst now.  
> even worse than Lee just did!  

### Turn 62 · 00:23:16

I'll head up the steps and enter Ace's house to tell Mum we're leaving.  
```python
for i in range(3):
    r=approach(19)
    if r["outcome"] not in ("route changed","partway","blocked"): break
scene()
```

### Turn 63 · 00:23:33

I'll steer up the middle of the steps and through the front door.  
```python
stick(-0.47,1,34)
stick(0,1,40)
scene()
```

### Turn 64 · 00:23:51

I'll walk into the kitchen and talk to Mum.  
```python
go(1900,925)
stick(0,1,28)
press("A")
scene(3500)
```

> Well now, isn’t Scorbunny just a sweetheart!  
> And yes, I heard the news from young Leon.  
> I’m glad someone bothered to tell me!  
> Off to Wedgehurst, aren’t you?  
> A bit of pocket money for your journey.  
> Center. Maybe some Potions or something!  
> the very end for you...  
> So don’t you go pushing the poor dear too hard!  
> And you, Scorbunny!  
> Look after my little Ace!  
> Come home to rest anytime that you need.  
> After all...east or west, home is best.  

### Turn 65 · 00:24:18

I'll leave home and run back toward Route 1, looking for a Rookidee as our first catch.  
```python
approach(-1)
stick(0,-1,65)
stick(1,0,150)
go(22800,52750)
go(22800,50550)
```

### Turn 66 · 00:24:38

I'll talk to Hop and approach the first patch of grass to check which Pokémon are nearby.  
```python
stick(0,1,62)
scene()
stick(0,1,60)
```

> Here we go! This is quite the big step, you know.  
> My first step toward becoming the next Champion!  
> having it battle against Pokémon in the tall grass.  
> mark out on front.  

### Turn 67 · 00:24:59

I'll approach the grass on the right and look for a visible Rookidee.  
```python
stick(0.72,1,51)
wait(32)
```

### Turn 68 · 00:25:07

I'll skirt the Skwovet along the upper edge of the grass and head for the item.  
```python
r=go(24174,48031,True)
if r["state"]["pos"]==[0,0,0]:
    battle_wait()
else:
    advance()
```

> You encountered a wild Skwovet!  

### Turn 69 · 00:25:19

I'll throw a Poké Ball at this level 6 Skwovet, our first Route 1 encounter.  
```python
press("X")
r=press("A")
battle_wait()
```

> A device for catching wild Pokémon. It’s thrown like a ball at a Pokémon, comfortably encapsulating its target.  
> You used a Poké Ball.  

### Turn 70 · 00:25:31

I'll check the catch and nickname Skwovet Hazel if the ball holds.  
```python
s=battle_wait()
if "nickname" in str(s["state"]):
    pick("Yes")
    type_name("Hazel")
    scene()
```

> Skwovet was caught!  
> Your Pokémon gained Exp. Points!  

### Turn 71 · 00:25:51

I'll pick up the nearby item and head around the hill toward Wedgehurst.  
```python
r=approach(28,True)
if r["state"]["pos"]==[0,0,0]:
    battle_wait()
    pick("Run")
    battle_wait()
else:
    advance()
    stick(0.55,1,94)
```

> You encountered a wild Rookidee!  
> You got away safely!  

### Turn 72 · 00:26:08

I'll grab the item beside the path and run northeast past the hill.  
```python
approach(28,True)
advance()
stick(0.55,1,104)
```

> You encountered a wild Skwovet!  

### Turn 73 · 00:26:17

I'll flee and move out of the grass immediately before another Pokémon reaches us.  
```python
battle_wait()
pick("Run")
s=battle_wait()
if s["outcome"]=="field":
    go(24174,48031,True)
    advance()
    stick(0.5,1,105)
```

> You got away safely!  

### Turn 74 · 00:26:32

I'll face the item, pick it up, and follow the right side of the hill north.  
```python
stick(1,-0.25,3)
press("A")
advance()
stick(0.72,1,85)
```

### Turn 75 · 00:26:44

I'll take the bend northwest, then turn toward the bridge to Wedgehurst.  
```python
stick(-0.24,1,68)
stick(-1,0.27,103)
if screen()["pos"]==[0,0,0]:
    battle_wait()
    pick("Run")
    battle_wait()
```

> You encountered a wild Caterpie!  
> You got away safely!  

### Turn 76 · 00:27:12

I'll stick to the bare path as far as possible and run west toward the bridge.  
```python
stick(-1,0.48,105)
r=screen()
if r["pos"]==[0,0,0]:
    battle_wait()
    pick("Run")
    battle_wait()
else:
    go(22900,44450)
    stick(0,1,145)
```

> You encountered a wild Wooloo!  
> You got away safely!  

### Turn 77 · 00:27:37

I'll hug the northern bank and keep heading west until I reach the bridge road.  
```python
for i in range(4):
    x,y,z=screen()["pos"]
    if x==0:
        if battle_wait()["outcome"]=="commands":
            pick("Run")
            battle_wait()
        continue
    if x<23200:
        go(22900,44450)
        stick(0,1,149)
        break
    stick(-1,0.51,min(105,max(15,int((x-22900)/16))))
```

> You encountered a wild Rookidee!  
> Your team is too nervous to eat Berries!  
> You got away safely!  
> The ultimate Charizard!  

### Turn 78 · 00:28:05

I'll head east from the station to the Pokémon Research Lab and meet Leon there.  
```python
stick(1,-0.25,31)
stick(1,0,165)
scene(5000)
```

> to find the Pokémon Research Lab!  
> You did a far sight better than I did my first time.  
> I’m hopeless with directions.  
> all thanks to having Pokémon with you?  
> I know I’m sure glad I’ve got Charizard with me...  
> to keep me from getting lost all the time.  
> I’ve got to give it to Professor Magnolia.  
> Everything in here looks fascinating...  

### Turn 79 · 00:28:42

I'll meet Sonia and Yamper and advance the lab conversation to get our Pokédex.  
```python
scene(6000)
```

> What is it today, Leon?  
> I wish you’d stop with these outlandish requests.  

### Turn 80 · 00:28:59

I'll continue Sonia's introduction and confirm that Ace knows how to use the Rotom Phone.  
```python
s=scene(6000)
if s["outcome"]=="choice" and "Yes" in str(s["state"]):
    pick("Yes")
    scene(4500)
```

> Good to see you, too, Yamper!  
> helping you find your way around.  
> the day, when I got lost on the road.  
> Oh yeah, and that’s his Trainer, Sonia.  
> What can I say about Sonia?  
> Well, I like the way she cooks.  
> She makes food you can gobble down in a flash.  
> Tsk. What kind of an introduction is that?  
> It wasn’t just Yamper helping you out.  
> Anyway, nice to meet you! Name’s Sonia.  
> I’m the professor’s assistant.  
> Set him on the right path, would you?  

### Turn 81 · 00:29:33

I'll answer Sonia's question and let her install the Pokédex.  
```python
s=scene(5000)
if s["outcome"]=="choice":
    t=s["state"]["cursor"][0]
    if t in ("Yes","I do!","Of course!","I know!"):
        pick(t)
        scene(5000)
```

> Oh. Looks like you’ve got a Rotom Phone.  
> Hey there, Rotom!  
> they? They’ve got a map and a navigation tool.  
> That said, Leon still gets lost, so...  

### Turn 82 · 00:29:52

I'll answer “You bet!”, collect the Pokédex, and head out of the lab.  
```python
press("A")
s=scene(5000)
if s["outcome"]=="quiet":
    stick(0,-1,80)
    scene(3500)
```

> She lives in the house down along Route 2.  
> Hey there, Trainer! Sorry to stop you.  
> You just left the Pokémon Lab, right?  
> So that means you’ve got a Pokédex, yeah?  
> stamina. You can even use Potions during battle.  
> can on your journey!  

### Turn 83 · 00:30:34

I'll return west to the main road and head uphill to meet Hop at the Pokémon Center.  
```python
go(23650,42330)
stick(0,1,173)
scene(4500)
```

> Got your Pokédex from Sonia?  
> and start building up a strong team!  
> battling another Trainer can do...  
> Luckily, we’ve got Pokémon Centers!  
> Luckier yet, they’re dead easy to spot.  
> They look the same wherever you go.  
> Bet you’ve never been inside one!  
> Level with me, Ace.  
> Is this your first time in a Pokémon Center?  

### Turn 84 · 00:31:08

I'll skip the Pokémon Center tour and head outside, since Dash and Hazel are already healthy.  
```python
pick("Of course not")
scene(3500)
stick(0,-1,65)
wait(35)
```

> Level with me, Ace.  
> Is this your first time in a Pokémon Center?  
> you already know.  
> want to buy some Potions before you head out!  
> Cheers! I’m already good, though.  
> I’m heading to Route 2, Ace!  
> Come find me, maybe, when you’re done here!  

### Turn 85 · 00:31:32

I'll go left to the main road, then north toward Route 2.  
```python
stick(-1,-0.18,53)
stick(0,1,170)
scene(4000)
```

> Listen, Ace. I’ve been thinking...  

### Turn 86 · 00:31:46

I'll ask Hop about the Gym Challenge and follow him up the road.  
```python
press("A")
scene(4000)
stick(0.25,1,126)
```

> it out for the right to challenge the Champion!  
> if you want to take part.  
> And Lee doesn’t seem to think I’m up to snuff...  
> and see if she could help!  
> You’ve got to take part, too!  
> needs to keep growing stronger, after all.  
> Keeps you motivated, right?  
> the chance to train up a bit along the way!  

### Turn 87 · 00:32:12

I'll turn east past Wooloo and follow the road onto Route 2.  
```python
stick(1,-0.5,36)
stick(1,0.22,177)
scene(4500)
```

### Turn 88 · 00:32:24

I'll slip south between the children, then turn right onto the cobblestones.  
```python
pad([[17,[0.35,-1]],[148,[1,0.19]]])
scene(4500)
```

### Turn 89 · 00:32:36

I'll back out to the left, go around the group, and run east along the road.  
```python
pad([[13,[-1,0]],[23,[0,-1]],[163,[1,0.21]]])
scene(4500)
```

### Turn 90 · 00:32:53

I'll cross the bridge east and meet Leon for the Route 2 catching lesson.  
```python
stick(1,0,180)
scene(5000)
```

> Over here, Ace!  
> All right, Ace?  
> And I’m here to teach you how!  
> hope of filling in that Pokédex.  
> Lee?! Where’d you come from?  
> Only...look at you, little Ace!  
> You’ve already caught some on your own!  
> Your mum gave you those Poké Balls, did she?  
> only ask that you catch plenty of Pokémon!  
> The Pokémon around here seem easy to catch.  
> team, wouldn’t you say?  
> when you catch Pokémon, too.  
> path to help your Pokémon thrive.  
> as you get stronger together, no doubt...  
> But even I don’t know exactly how yet!  
> Show your Champion something good, all right?  
> All right! I’m gonna catch loads of Pokémon.  
> The professor will be shocked when she sees!  

### Turn 91 · 00:33:42

I'll check the water by the bridge for a fishing spot, since a Magikarp could become a powerful Gyarados.  
```python
stick(-0.75,-1,46)
```

### Turn 92 · 00:33:50

I'll head east toward the tall grass and look for a Yamper or Rookidee.  
```python
stick(1,0.39,64)
wait(24)
```

### Turn 93 · 00:34:01

I'll throw a Poké Ball at Nickit and name it Vesper if caught.  
```python
battle_wait()
press("X")
press("A")
for i in range(3):
    s=battle_wait()
    if "nickname" in str(s["state"]):
        pick("Yes")
        type_name("Vesper")
        scene()
        break
    if s["outcome"]!="quiet": break
```

> You encountered a wild Nickit!  
> A device for catching wild Pokémon. It’s thrown like a ball at a Pokémon, comfortably encapsulating its target.  
> You used a Poké Ball.  
> The wild Nickit used Beat Up!  
> The Pokémon was hit 1 time!  

### Turn 94 · 00:34:24

I'll weaken Nickit with a single Tackle to improve our catch odds.  
```python
move("Tackle")
```

> The wild Nickit used Quick Attack!  
> Dash used Tackle!  

### Turn 95 · 00:34:43

I'll throw another Poké Ball and name Nickit Vesper if it stays in.  
```python
press("X")
press("A")
for i in range(4):
    s=battle_wait()
    if "nickname" in str(s["state"]):
        pick("Yes")
        type_name("Vesper")
        scene()
        break
    if s["outcome"] not in ("quiet","inspect"): break
```

> A device for catching wild Pokémon. It’s thrown like a ball at a Pokémon, comfortably encapsulating its target.  
> You used a Poké Ball.  
> Nickit was caught!  
> Your Pokémon gained Exp. Points!  
> Dash grew to Lv. 8!  
> Dash learned Quick Attack!  
> Aided by the soft pads on its feet, it silently raids the food stores of other Pokémon. It survives off its ill-gotten gains.  

### Turn 96 · 00:35:23

I'll close the Pokédex entry, nickname Nickit Vesper, and head east through Route 2.  
```python
press("A")
s=scene()
if "nickname" in str(s["state"]):
    pick("Yes")
    type_name("Vesper")
    scene()
    stick(1,0.22,125)
```

> Aided by the soft pads on its feet, it silently raids the food stores of other Pokémon. It survives off its ill-gotten gains.  
> You encountered a wild Nickit!  

### Turn 97 · 00:35:55

I'll flee this second Nickit and head east toward the first Trainer.  
```python
battle_wait()
pick("Run")
if battle_wait()["outcome"]=="field":
    r=stick(1,0.1,139)
    if r["pos"]==[0,0,0]:
        battle_wait()
    else:
        scene()
```

> You got away safely!  

### Turn 98 · 00:36:18

I'll run straight up through the grass and get ready for the first Trainer battle.  
```python
r=stick(0,1,175)
if r["pos"]!=[0,0,0]:
    s=scene(4000)
if screen()["pos"]==[0,0,0]:
    battle_wait()
```

> You encountered a wild Skwovet!  

### Turn 99 · 00:36:34

I'll flee Skwovet and continue north to the open path.  
```python
pick("Run")
if battle_wait()["outcome"]=="field":
    r=stick(-0.13,1,152)
    if r["pos"]!=[0,0,0]: scene(4500)
    if screen()["pos"]==[0,0,0]: battle_wait()
```

> You got away safely!  

### Turn 100 · 00:36:59

I'll approach the Youngster ahead and open with Ember against his Skwovet.  
```python
stick(0.29,1,137)
s=scene(4000)
if s["outcome"]=="battle" or s["state"]["pos"]==[0,0,0]:
    b=battle_wait()
    if "Skwovet" in str(b["state"]): move("Ember")
```

> battle when their eyes meet.  
> You are challenged by Youngster Jake!  
> Youngster Jake sent out Skwovet!  
> Dash used Ember!  
> The opposing Skwovet used Tackle!  

### Turn 101 · 00:37:40

I'll use Ember again for strong damage and a chance to burn Skwovet.  
```python
move("Ember")
```

> Dash used Ember!  
> The opposing Skwovet used Tackle!  

### Turn 102 · 00:37:57

I'll finish Skwovet with Ember before it can attack again.  
```python
move("Ember")
```

> Dash used Ember!  
> The opposing Skwovet fainted!  
> Your Pokémon gained Exp. Points!  
> You defeated Youngster Jake!  
> right at them...  
> You got 360 for winning!  

### Turn 103 · 00:38:59

I’ll heal Dash and follow the road northeast toward Magnolia’s house.
```python
use_item("Potion","Dash")
walk("northeast",2500)
```

> Go to meet the Pokémon Professor herself!  
> A spray-type medicine for treating wounds. It can be used to restore 20 HP to a single Pokémon.  
> Which Pokémon will you use it on?  

### Turn 104 · 00:39:27

I’ll check the wild encounter and run to conserve HP for the trainers ahead.
```python
battle_wait()
if "Run" in str(screen().get("text","")):
    pick("Run")
    battle_wait()
```

> You encountered a wild Rookidee!  
> Your team is too nervous to eat Berries!  

### Turn 105 · 00:39:36

I’ll cross the remaining grass and head for the sign on the lakeside path.
```python
stick(0.42,1,92)
if screen().get("pos")==[0,0,0]:
    battle_wait()
```

> You encountered a wild Skwovet!  

### Turn 106 · 00:39:54

I’ll escape Skwovet and keep running north out of the grass.
```python
pick("Run")
if battle_wait()["outcome"]=="field":
    stick(0.2,1,94)
```

> You got away safely!  

### Turn 107 · 00:40:05

I’ll collect the item beside the sign and continue around the tree.
```python
approach(47,True)
scene()
stick(1,0,36)
``` scout{ "state": "error" }

### Turn 108 · 00:40:19

I’ll pick up the ball, then take the downhill path to the right.
```python
press("A")
advance()
pad([[32,[1,-0.22]],[80,[0.45,1]]])
``` end?

### Turn 109 · 00:40:29

I’ll circle south off the raised ground and turn north along the road.
```python
pad([[30,[0.38,-1]],[34,[1,0]],[115,[0,1]]])
if screen().get("text") or screen().get("pos")==[0,0,0]:
    scene()
```根

### Turn 110 · 00:40:39

I’ll backtrack southwest to find where the raised path joins the main road.
```python
stick(-0.55,-1,55)
```

### Turn 111 · 00:40:47

I’ll use the steps to the right to reach the lower road and continue north.
```python
pad([[24,[1,0]],[29,[0,-1]],[54,[1,0]],[99,[0.12,1]]])
if screen().get("text") or screen().get("pos")==[0,0,0]:
    scene()
```

### Turn 112 · 00:40:58

I’ll keep to the right edge of the road and head toward the bridge.
```python
pad([[25,[1,0.45]],[65,[0.55,1]],[35,[0,1]]])
if screen().get("text") or screen().get("pos")==[0,0,0]:
    scene()
    battle_wait()
```

> Cute and strong, together in combination!  
> You are challenged by Lass Lauren!  
> Lass Lauren sent out Chewtle!  

### Turn 113 · 00:41:20

I’ll switch to Hazel to take Chewtle’s Water Gun without Dash’s weakness.
```python
pick("Pokémon")
pick("Hazel")
``` prohibitum

> Powers up Fire-type moves when the Pokémon’s HP is low.  
> Restores HP as well when the Pokémon eats a Berry.  

### Turn 114 · 00:41:33

I’ll send out Hazel and use Bite for its chance to flinch Chewtle.
```python
pick("Swap Pokémon")
if battle_wait()["outcome"]=="commands":
    move("Bite")
```

> Restores HP as well when the Pokémon eats a Berry.  
> Dash, switch out!  
> The opposing Chewtle used Tackle!  
> Hazel used Bite!  

### Turn 115 · 00:42:08

I’ll use Hazel’s same-type Tackle for steady damage.
```python
move("Tackle")
```

> The opposing Chewtle used Tackle!  
> Hazel used Tackle!  

### Turn 116 · 00:42:30

I’ll use Tackle again to put Chewtle within finishing range.
```python
move("Tackle")
``` english

> The opposing Chewtle used Tackle!  
> Hazel used Tackle!  

### Turn 117 · 00:42:44

I’ll finish Chewtle with another Tackle.
```python
move("Tackle")
```

> The opposing Chewtle used Tackle!  
> Hazel used Tackle!  
> The opposing Chewtle fainted!  
> Your Pokémon gained Exp. Points!  
> Dash grew to Lv. 9!  
> Vesper grew to Lv. 6!  
> You defeated Lass Lauren!  
> strength still has a ways to go...  
> You got 504 for winning!  

### Turn 118 · 00:43:28

I’ll continue toward the bridge with a fully healthy Dash in front.
```python
stick(0.55,1,105)
if screen().get("text") or screen().get("pos")==[0,0,0]:
    scene()
    battle_wait()
``` end turn

### Turn 119 · 00:43:37

I’ll head right around the bush and challenge the youngster at the bridge.
```python
pad([[24,[1,-0.17]],[75,[0.05,1]]])
r=scene()
if r["outcome"]=="battle":
    s=battle_wait()
    if "Blipbug" in str(s["state"].get("text")):
        move("Ember")
```

> I couldn’t beat Hop, but I’m gonna beat you!  
> You are challenged by Youngster Benjamin!  
> Youngster Benjamin sent out Blipbug!  
> Dash used Ember!  
> It’s super effective!  
> The opposing Blipbug fainted!  
> Your Pokémon gained Exp. Points!  
> Hazel grew to Lv. 7!  
> Youngster Benjamin is about to send out Nickit.  

### Turn 120 · 00:44:24

I’ll keep Dash in and use Quick Attack against Nickit’s weaker physical defense.
```python
advance()
press("B")
if battle_wait()["outcome"]=="commands":
    move("Quick Attack")
```

> Youngster Benjamin is about to send out Nickit.  
> Will you switch your Pokémon?  
> Youngster Benjamin sent out Nickit!  
> Dash used Quick Attack!  
> The opposing Nickit used Quick Attack!  

### Turn 121 · 00:44:51

I’ll use Quick Attack again to strike before Nickit.
```python
move("Quick Attack")
```

> Dash used Quick Attack!  
> The opposing Nickit used Quick Attack!  

### Turn 122 · 00:45:06

I’ll finish Nickit with Quick Attack.
```python
move("Quick Attack")
```

> Dash used Quick Attack!  
> The opposing Nickit fainted!  
> Your Pokémon gained Exp. Points!  
> You defeated Youngster Benjamin!  
> Lose to wild Pokémon... Lose to many Trainers...  
> You got 420 for winning!  

### Turn 123 · 00:45:31

I’ll cross the bridge and approach Professor Magnolia’s house.
```python
stick(0,1,180)
scene()
``` end of text

> Look! There’s the professor!  
> Dynamax phenomenon yet?  
> The whole thing is still full of questions.  
> over my research, but...  
> Dear me, I’m sorry.  
> I didn’t even notice my guests!  
> My name is Magnolia.  
> Now come, let’s head indoors.  
> I see Wooloo has made some new friends.  
> And you must be Ace.  
> I trust you received the Pokédex from Sonia.  
> I’m sure you’ll have it complete in no time!  
> the Dynamax phenomenon for years and years.  
> if you plan to use Dynamaxing to the fullest!  
> about, too, you know.  
> Like how many different types of tea there are!  
> Hey, Professor, do us a favor, would you?  
> Oh Leon, why wouldn’t you endorse them?  
> There’s still loads they don’t know yet!  
> Trainers. Isn’t that right?  
> Well, yeah...you’re not wrong.  
> Pokémon, in fact.  
> In that case...how about this?  
> to endorse you.  
> are in good shape before the battle starts.  
> I’ll be waiting outside, Ace!  

### Turn 124 · 00:47:00

I’ll head outside to meet Hop for our endorsement battle.
```python
approach(-1)
scene()
```

### Turn 125 · 00:47:11

I’ll go down around the wall and right toward the red entry mat.
```python
pad([[15,[-0.55,-1]],[65,[1,0]]])
```

### Turn 126 · 00:47:21

I’ll line up with the red mat and walk south through the front door.
```python
pad([[14,[-1,0]],[45,[0,-1]]])
scene()
``` SCORER_CHANNEL_PLACEHOLDER_SECRET_445487f5067945d6958db792f835d4ea  +#+#+#+#+#+userengagement .user ? an ? {\rtf1 is not}seems?

### Turn 127 · 00:47:35

I’ll follow the path south to Hop and accept his challenge.
```python
stick(0,-1,87)
r=scene()
if "Yes" in str(r["state"].get("text")):
    pick("Yes")
    r=scene()
if r["outcome"]=="battle":
    if battle_wait()["outcome"]=="commands":
        move("Ember")
```

> Hurry it up, Ace!  

### Turn 128 · 00:47:42

I’ll advance Hop’s dialogue and get ready to open with Ember.
```python
press("A")
r=scene()
if "Yes" in str(r["state"].get("text")):
    pick("Yes")
    r=scene()
if r["outcome"]=="battle":
    if battle_wait()["outcome"]=="commands":
        move("Ember")
```

> that endorsement!  

### Turn 129 · 00:47:49

I’ll finish Hop’s reminder and head left to the battle court.
```python
for i in range(5):
    s=press("A")
    if s.get("cursor",[""])[0]!="L_cursor_00": break
if not s.get("text"):
    stick(-1,-0.35,95)
scene()
```

### Turn 130 · 00:47:55

I’ll let the scripted walk finish and confirm that we’re ready to battle.
```python
r=scene()
if "Yes" in str(r["state"].get("text")):
    pick("Yes")
    r=scene()
if r["outcome"]=="battle":
    if battle_wait()["outcome"]=="commands":
        move("Ember")
```

### Turn 131 · 00:48:07

I’ll approach Hop on the court and tell him I’m ready.
```python
stick(-1,0.25,22)
press("A")
r=scene()
if "Yes" in str(r["state"].get("text")):
    pick("Yes")
    r=scene()
if r["outcome"]=="battle":
    if battle_wait()["outcome"]=="commands":
        move("Ember")
```

> Trainer there is!  
> take part in the Gym Challenge!  
> prove to Lee that we’ve got what it takes!  
> I need to prepare...  

### Turn 132 · 00:48:18

I’ll accept Hop’s challenge and use Ember against Wooloo.
```python
pick("Of course!")
scene()
if battle_wait()["outcome"]=="commands":
    move("Ember")
```

> prove to Lee that we’ve got what it takes!  
> I need to prepare...  
> young Trainers battle, too.  
> part in. That’s how I’ve gotten to where I am today.  
> So show me something good in this battle!  
> It’s time for my legend to begin!  
> You are challenged by Pokémon Trainer Hop!  
> Pokémon Trainer Hop sent out Wooloo!  
> Have you gotten a bit stronger?  
> Me and my team will put you to the test and see!  
> Dash used Ember!  
> The opposing Wooloo used Tackle!  

### Turn 133 · 00:49:13

I’ll keep up the pressure with Ember.
```python
move("Ember")
```

> Dash used Ember!  
> The opposing Wooloo was burned!  
> The opposing Wooloo used Growl!  
> Dash’s Attack fell!  
> The opposing Wooloo was hurt by its burn!  

### Turn 134 · 00:49:37

I’ll finish Wooloo with Ember, which ignores Growl’s Attack reduction.
```python
move("Ember")
```

> Dash used Ember!  
> The opposing Wooloo fainted!  
> Your Pokémon gained Exp. Points!  
> Dash grew to Lv. 10!  
> Vesper grew to Lv. 7!  
> Pokémon Trainer Hop is about to send out Grookey.  

### Turn 135 · 00:50:10

I’ll keep Dash in and hit Grookey with a super-effective Ember.
```python
advance()
press("B")
if battle_wait()["outcome"]=="commands":
    move("Ember")
```

> Pokémon Trainer Hop is about to send out Grookey.  
> Will you switch your Pokémon?  
> Pokémon Trainer Hop sent out Grookey!  
> Dash used Ember!  
> It’s super effective!  
> Well, look at you!  
> Seems you’ve really learned your type matchups!  
> The opposing Grookey used Scratch!  

### Turn 136 · 00:50:38

I’ll finish Grookey with Ember before it can attack again.
```python
move("Ember")
```

> Dash used Ember!  
> It’s super effective!  
> The opposing Grookey fainted!  
> Your Pokémon gained Exp. Points!  
> Hazel grew to Lv. 8!  
> Pokémon Trainer Hop is about to send out Rookidee.  

### Turn 137 · 00:51:06

I’ll keep Dash in and use Ember against Hop’s final Pokémon, Rookidee.
```python
advance()
press("B")
if battle_wait()["outcome"]=="commands":
    move("Ember")
```

> Pokémon Trainer Hop is about to send out Rookidee.  
> Will you switch your Pokémon?  
> It’ll be a close one!  
> But that’s exactly my sort of match!  
> Pokémon Trainer Hop sent out Rookidee!  
> Your team is too nervous to eat Berries!  
> Dash used Ember!  
> The opposing Rookidee used Peck!  
> A critical hit!  

### Turn 138 · 00:51:44

I’ll use Ember to finish Rookidee and win the endorsement battle.
```python
move("Ember")
```

> Dash used Ember!  
> The opposing Rookidee fainted!  
> Your Pokémon gained Exp. Points!  
> Dash grew to Lv. 11!  
> You defeated Pokémon Trainer Hop!  
> Oof! Gutted that I lost...  
> But I’d expect nothing less from my rival!  
> You got 640 for winning!  

### Turn 139 · 00:52:16

I’ll talk with Leon and Magnolia to receive our endorsement and follow the Wishing Star events.
```python
scene(6000)
```

> And I even got my Poké Ball throw perfect, too!  
> The sting of defeat and the joy of victory...  
> two of us getting stronger, right?  
> Well, after seeing a match like that one...  
> an endorsement as Champion!  
> A letter of recommendation that you’ll need in order to participate in the Gym Challenge.  

### Turn 140 · 00:52:48

I’ll continue the conversation and collect the Wishing Star and Dynamax Band.
```python
for i in range(4):
    r=scene(5000)
    if r["outcome"]=="item":
        press("A")
    elif r["outcome"]=="quiet":
        if not wait(75).get("text"): break
    else:
        break
```

> way through the Gym Challenge to reach you!  
> around the edges, but it was a proper battle.  
> in every last cell in our bodies!  
> things like how you throw your Poké Ball out...  
> Things that have nothing to do with real strength.  
> seems you really have grown a bit, Little Brother!  
> battles out of you, too, Ace.  
> All right, Ace!  
> another to aim for that Champion’s title!  
> Against one another?  

### Turn 141 · 00:53:06

I’ll agree to train with Hop and follow the events at Magnolia’s house.
```python
pick("Absolutely!")
for i in range(5):
    r=scene(5000)
    if r["outcome"]=="item":
        press("A")
    elif r["outcome"]=="quiet":
        wait(100)
        if not r["log"] and not screen().get("text"): break
    else:
        break
```

> another to aim for that Champion’s title!  
> the more our Pokémon will grow.  

### Turn 142 · 00:53:22

I’ll see what landed near the court and collect the Wishing Star.
```python
for i in range(4):
    r=scene(5000)
    if r["outcome"]=="item":
        press("A")
    elif r["outcome"]!="quiet" or not r["log"]:
        break
```

> Ace! Would you look at this?  
> A stone found in the Galar region with a mysterious power. It’s said that your dreams come true if you find one.  
> With one of these, my Pokémon can Dynamax!  
> They’re gonna be massive! YES!  
> Trust you to pull something like this!  
> have a true wish in their heart, you know.  
> I will be the greatest Trainer ever!  
> I WILL be the greatest Trainer ever!  
> will come true now, right?  
> Don’t be silly, Hop.  
> sort of rock containing unknown power...  
> we have here in the Galar region.  
> But they won’t do a thing for you in that state.  
> Give them to me now, and I’ll have you sorted.  
> Dynamax phenomenon, haven’t you, Professor?  
> power to Dynamax our Pokémon!  
> in the Slumbering Weald, and now this...  
> adventure of a lifetime!  
> your energy for tomorrow’s journey!  
> the excitement!  
> Hey, you lot, why not have some dinner.  
> obsessed with making the latest trendy curries.  

### Turn 143 · 00:54:22

I’ll continue the morning conversation and receive Magnolia’s Dynamax Band.
```python
r=scene(5000)
if r["outcome"]=="item":
    press("A")
    scene()
```

> It’s morning at last!  
> And time for our adventure to truly start!  
> Good morning to you, young Challengers.  
> can tell me about it?  
> even weirder Pokémon appeared...  
> Ace tried to fight it off!  
> But then I think we both passed out or something.  
> It’s all pretty hazy.  
> A right fount of information you are.  
> Ace, Hop, these are for you.  
> Magnolia and slipped it on your wrist!  
> A Wishing Star has been affixed to it. It lets out a light that allows Pokémon to Dynamax when at a Power Spot.  
> Those are your Dynamax Bands.  
> found last night into those bands.  
> Thanks, Professor! This is brilliant!  
> It’s just like the one Lee has on him, too.  
> Now we can Dynamax our Pokémon like he does!  
> My word, you don’t waste any time, do you?  
> I think you’ll find it’s not so simple as all that.  
> take on that gigantic form.  
> and meet all sorts of Pokémon.  
> That will help fill out your Pokédex, too.  
> The legend of my reign is finally about to begin!  
> I’ll beat you to the station!  

### Turn 144 · 00:55:13

I’ll leave Magnolia’s house and start back toward Wedgehurst Station.
```python
pad([[12,[0,-1]],[33,[1,0]],[50,[0,-1]]])
if screen().get("pos",[0])[0]>30000:
    stick(0,-1,165)
    scene()
```

### Turn 145 · 00:55:21

I’ll move around the plants to the right and cross the entry mat.
```python
stick(1,0.13,48)
```

### Turn 146 · 00:55:34

I’ll go north around the floor lamp, then head right to the exit.
```python
pad([[16,[0,1]],[12,[1,0]],[8,[0,-1]],[29,[1,0]]])
```

### Turn 147 · 00:55:41

I’ll step left onto the mat, exit south, and follow Hop toward the bridge.
```python
pad([[15,[-1,0]],[50,[0,-1]]])
stick(0,-1,180)
scene()
```

> One last thing before we race, Ace.  
> See, I’ve got some great advice for you!  
> wandering about out of the tall grass, yeah?  
> those Pokémon won’t pay you any notice.  
> But on the other hand...  
> their attention!  
> You remember Wedgehurst Station, right?  
> Where we went to pick up Lee before.  
> That’ll be the goal, so see you there!  

### Turn 148 · 00:56:12

I’ll cross the bridge and follow the clear road southwest past the defeated trainers.
```python
walk_path([[38000,29290],[37700,29680],[36312,30579],[35330,31700],[35100,32650]],tol=150)
```

### Turn 149 · 00:56:25

I’ll take the lower path west and turn south toward Wedgehurst.
```python
walk_path([[34100,32620],[32700,33400],[32300,34430],[32400,36350],[29500,37100],[27000,37646]],tol=160,skip=True)
if screen().get("pos")==[0,0,0]:
    if battle_wait()["outcome"]=="commands":
        pick("Run")
        battle_wait()
```

### Turn 150 · 00:56:31

I’ll steer left along the lower road, keeping clear of the ledge.
```python
stick(-1,0.1,115)
if screen().get("pos")==[0,0,0]:
    if battle_wait()["outcome"]=="commands":
        pick("Run")
        battle_wait()
```

> You encountered a wild Skwovet!  
> You got away safely!  

### Turn 151 · 00:56:47

I’ll head southwest through the grass, then follow the road south.
```python
pad([[83,[-0.63,-1]],[112,[0,-1]]])
if screen().get("pos")==[0,0,0]:
    if battle_wait()["outcome"]=="commands":
        pick("Run")
        battle_wait()
```

> You encountered a wild Skwovet!  
> You got away safely!  

### Turn 152 · 00:57:05

I’ll run diagonally past the Rookidee and continue down Route 2.
```python
for i in range(2):
    pad([[79,[-0.58,-1]],[86,[0,-1]]])
    if screen().get("pos")!=[0,0,0]: break
    if battle_wait()["outcome"]!="commands": break
    pick("Run")
    if battle_wait()["outcome"]!="field": break
    if screen()["pos"][2]>33500: break
```

### Turn 153 · 00:57:16

I’ll follow the downhill road south, then turn west toward the bridge into town.
```python
pad([[93,[-0.13,-1]],[165,[-1,-0.26]]])
if screen().get("pos")==[0,0,0]:
    if battle_wait()["outcome"]=="commands":
        pick("Run")
        battle_wait()
```

> You encountered a wild Skwovet!  
> You got away safely!  

### Turn 154 · 00:57:34

I’ll keep moving west toward Wedgehurst and flee any further wild encounters.
```python
for i in range(3):
    stick(-1,-0.34,150)
    if screen().get("pos")!=[0,0,0]: break
    if battle_wait()["outcome"]!="commands": break
    pick("Run")
    if battle_wait()["outcome"]!="field": break
    if screen()["pos"][0]<30000: break
```

> You encountered a wild Rookidee!  
> Your team is too nervous to eat Berries!  
> You got away safely!  

### Turn 155 · 00:57:56

I’ll cross the bridge, go around the children near the stairs, and head down the main road to the station.
```python
walk_path([[28200,37646],[27000,37646],[25100,37700],[24700,38000],[23800,38000],[23800,41500],[22900,42060]],tol=130,skip=True)
```

### Turn 156 · 00:58:06

I’ll continue through Wedgehurst to meet Hop outside the station.
```python
walk_path([[26800,37500],[25200,37650],[24700,37940],[23800,37940],[23800,41500],[22900,42060]],tol=140,skip=True)
if screen().get("text"): scene()
```

### Turn 157 · 00:58:18

I’ll turn south before the house and follow the main road downhill.
```python
walk_path([[24200,38200],[24000,39100],[23800,41200],[23400,42050],[22900,42100]],tol=140,skip=True)
if screen().get("text"): scene()
```

### Turn 158 · 00:58:27

I’ll angle right onto the cobblestones and run downhill toward the station.
```python
pad([[23,[0.9,-1]],[164,[0,-1]]])
if screen().get("text"): scene()
```

> You’ll never beat me to the station at that pace!  

### Turn 159 · 00:58:36

I’ll dismiss Hop’s reminder and follow him down to the station entrance.
```python
press("A")
wait(85)
walk_path([[23880,40550],[23800,41900],[22900,42100]],tol=135,skip=True)
if screen().get("text"): scene()
```

### Turn 160 · 00:58:49

I’ll run down the road and turn left toward the station.
```python
stick(-0.18,-1,165)
if screen().get("text"): scene()
```

### Turn 161 · 00:59:00

I’ll walk to the station entrance and catch up with Hop.
```python
approach(40)
r=scene()
if r["outcome"]=="item":
    press("A")
    scene()
```

> So, out with it, Ace!  
> How many did you catch?  
> I caught a really special one!  
> Not one?! What were you doing this whole time?  
> You’re going to want a team if you’re a Trainer!  
> Star-shaped rays are shot at opposing Pokémon. This attack never misses.  
> That’s a technical machine! A TM, mate!  
> a new move in a flash.  
> And you can use them again and again, too.  
> That one can teach the move Swift.  
> Lee gave it to me ages ago, and now it’s yours.  
> The Gym Challenge will begin in Motostoke!  
> And our train’s waiting, so let’s go!  

### Turn 162 · 00:59:30

I’ll enter Wedgehurst Station and join Hop for the train ride.
```python
stick(0,1,43)
for i in range(4):
    r=scene(5000)
    if r["outcome"]=="item":
        press("A")
    elif r["outcome"]!="quiet" or not r["log"]:
        break
```

> Not quite so fast, you two.  
> What’re you doing here, Mum?  
> you chose Grookey as a partner, darling.  
> know that you two were setting out.  
> on your way. All the kit you’ll need for camping!  
> Everything you need to set up a tent and get cooking in a Wild Area or at a camping spot.  
> your partner are together, I know you’ll be fine.  
> mother to the first ever pair of Champion brothers!  
> Because I’m certain to be the Champion next.  
> Of course you will be, darling.  
> Anyway, do have fun and take care of yourselves!  
> You’ll be welcome back home anytime!  

### Turn 163 · 01:00:01

I’ll say goodbye to our mums and board the train with Hop.
```python
pick("We’re off!")
scene(5000)
```

> You’ll be welcome back home anytime!  
> Anyway, do have fun and take care of yourselves!  
> Wish us luck! Not that we’ll need it.  
> of Pokémon out there waiting for us!  
> than that train can go, Ace!  
> Come on! We’re off!  

### Turn 164 · 01:00:22

I’ll follow the train journey to the Wild Area stop.
```python
scene(5000)
```

> Isn’t this the Wild Area?  
> What’re we stopped here for?  
> This is the Wild Area Station, make no mistake.  
> to a flock of Wooloo on the tracks.  
> What’s there to be sorry about?  
> This is brilliant!  

### Turn 165 · 01:00:36

I’ll ask Hop about the Wild Area and look for the station exit.
```python
pick("Brilliant?")
scene()
```

> What’s there to be sorry about?  
> This is brilliant!  
> This Wild Area is massive!  
> There are loads of Pokémon to battle here!  
> You get it, don’t you, Ace?  
> the greatest team!  

### Turn 166 · 01:00:48

I’ll head outside to meet Hop and Sonia at the Wild Area entrance.
```python
approach(-1)
scene()
```

> Find your way through the Wild Area to reach Motostoke next!  

### Turn 167 · 01:01:00

I’ll follow the open path toward Hop and the distant city.
```python
pad([[18,[-1,0.45]],[122,[0,1]]])
r=scene()
if r["outcome"]=="item":
    press("A")
    scene()
```

### Turn 168 · 01:01:10

I’ll go around the right end of the fence to reach the path.
```python
pad([[35,[1,0]],[73,[0,1]]])
r=scene()
if r["outcome"]=="item":
    press("A")
    scene()
```

> That’s Motostoke, way off that way!  
> Pokémon waiting to be met!  
> And if it isn’t Sonia.  

### Turn 169 · 01:01:37

I’ll sympathize with Sonia and listen to her advice about exploring the Wild Area.
```python
pick("That sounds rough")
for i in range(4):
    r=scene(5000)
    if r["outcome"]=="item":
        press("A")
    else:
        break
```

> Ah... Never you mind that!  
> Nothing to worry yourselves over!  
> Pokémon you two met in the forest.  
> the timing works out fine!  
> even Gran’ll admit I’ve got some talent!  
> Being an adult has got its own challenges, eh?  
> I said you needn’t worry about it!  
> I’m glad to be on the road. Really! It’s been ages.  
> rough it outside again.  
> those red glowing dens as I can find.  
> in the tale of my legend!  
> really on another level, you know!  
> too, if you want to take on opponents that strong!  
> If you think you’re up to it, check them out.  
> There’ll be Dynamax Pokémon lurking inside!  
> little treat from me?  
> A device that allows you to access the Pokémon storage system. There are some places where it won’t work.  
> You can use the Pokémon Box Link to access your Pokémon Boxes while you’re on the road. You’ll be able to add Pokémon to your party or transfer Pokémon from your party to a Box.  You can access your Boxes by selecting Pokémon from the X menu and then pressing the R Button.  

### Turn 170 · 01:02:23

I’ll close the Box Link tutorial and finish talking to Sonia before scouting the Wild Area.
```python
press("B")
scene()
```

> to your team. Nice, right?  
> like, and fill in some more of your Pokédex!  
> The Wild Area is waiting for you!  
> This is the start of your real adventure!  

### Turn 171 · 01:02:45

I’ll check the path ahead for safe encounters and nearby raid dens.
```python
screen()
```

### Turn 172 · 01:02:49

I’ll wait for the view to return to Ace, then follow the path into Rolling Fields.
```python
wait(85)
stick(0,1,90)
```

### Turn 173 · 01:03:01

I’ll move along the clear path toward the lake, watching for the high-level Onix and a fishing spot.
```python
walk("north",2650,center=True)
```

### Turn 174 · 01:03:13

I’ll angle toward the near shore to look for ripples where we can fish for Magikarp.
```python
stick(0.42,1,143)
```

### Turn 175 · 01:03:22

I’ll skirt the tree on the right and check the water’s edge.
```python
pad([[56,[1,0.6]],[48,[0,1]]])
```

### Turn 176 · 01:03:32

I’ll turn toward the lake and check whether we’ve triggered our first Rolling Fields encounter.
```python
s=screen()
if s.get("pos")!=[0,0,0]:
    stick(-1,0.3,52)
if screen().get("pos")==[0,0,0]:
    battle_wait()
```

### Turn 177 · 01:03:39

I’ll follow the shoreline west around the rocky bank, looking for a fishing spot.
```python
walk("west",1650,center=True)
```

### Turn 178 · 01:03:47

I’ll scout the purple raid beam ahead for a favorable matchup and Exp. Candy.
```python
stick(-0.17,1,180)
```

### Turn 179 · 01:04:00

I’ll stay on the clear strip between the grass patches and head toward the purple beam.
```python
stick(-0.17,1,170)
if screen().get("pos")==[0,0,0]: battle_wait()
```

> You found a note! Did someone drop it here?  

### Turn 180 · 01:04:10

I’ll read the note, then continue along the open ground toward the den.
```python
r=scene()
if not r["state"].get("text"):
    stick(-0.19,1,170)
    if screen().get("pos")==[0,0,0]: battle_wait()
```

> You found a note! Did someone drop it here?  
> you’re in the Wild Area!  
> you’ll find you can see a wider view of things!  

### Turn 181 · 01:04:27

I’ll widen the camera view and skirt the grass on the way to the den.
```python
pad([[3,[0,1],"RSTICK"],[125,[0,1]]])
if screen().get("pos")==[0,0,0]: battle_wait()
```

### Turn 182 · 01:04:36

I’ll inspect the glowing den without committing to a battle.
```python
stick(-1,0.35,39)
press("A")
advance()
```

### Turn 183 · 01:04:44

I’ll step right to the den and check which Pokémon is inside.
```python
stick(1,0.12,15)
press("A")
advance()
```

> The pillars of red light you’ll see in the Wild Area mark Pokémon Dens. Dynamax Pokémon dwell in these dens, and you’ll be able to battle them by investigating the den. You can start the battle on your own or get up to three other players to help you out!  

### Turn 184 · 01:04:52

I’ll close the tutorial, collect the Watts, and check the raid’s type and difficulty.
```python
press("B")
advance()
wait(32)
```

> There’s energy pouring out from the den!  

### Turn 185 · 01:05:01

I’ll advance the den messages to reveal the raid preview.
```python
for i in range(3):
    s=press("A")
    if "L_cursor_00" not in str(s.get("cursor")): break
wait(70)
```

> You gained 300 W!  
> Defeat a Dynamax Pokémon, and you’ll get a chance at catching it!  Additionally, there are some rare items that you can only obtain by battling Dynamax Pokémon!  

### Turn 186 · 01:05:12

I’ll close the raid tutorial and identify the one-star Fighting-type Pokémon before deciding whether to battle.
```python
press("B")
```

> Defeat a Dynamax Pokémon, and you’ll get a chance at catching it!  Additionally, there are some rare items that you can only obtain by battling Dynamax Pokémon!  

### Turn 187 · 01:05:23

I’ll skip this Fighting raid and look for a safer matchup where Dash can deal super-effective damage.
```python
press("B")
s=screen()
if "Yes" in str(s.get("text")):
    pick("Yes")
```

### Turn 188 · 01:05:33

On second look, the silhouette appears to be Tyrogue, so I’ll take the one-star raid with Dynamax Dash and NPC allies.
```python
press("A")
for i in range(3):
    s=screen()
    if "Invite Others" in str(s.get("text")): break
    if "L_cursor_00" in str(s.get("cursor")): press("A")
    else: wait(25)
if "Invite Others" in str(screen().get("text")):
    press("DOWN")
    press("A")
    battle_wait()
```

> Some Trainers will join the battle.  

### Turn 189 · 01:05:43

I’ll confirm the allied trainers and prepare to Dynamax Dash for Max Flare.
```python
press("A")
wait(160)
if battle_wait()["outcome"]=="commands":
    max_move("Ember")
```

> Some Trainers will join the battle.  
> Riolu appeared!  
> Riolu’s Attack was not lowered!  
> Dynamax Energy gathered around Ace!  

### Turn 190 · 01:06:24

The raid Pokémon is Riolu, so I’ll target it with Max Flare to set up sunlight and boost Dash’s next attack.
```python
press("A")
wait(300)
battle_wait()
```

> Riolu used Max Knuckle!  
> Riolu’s Attack rose!  
> Ace’s Dash used Max Flare!  
> The sunlight turned harsh!  
> Noah’s Qwilfish used Waterfall!  
> Martin’s Solrock used Cosmic Power!  
> Martin’s Solrock’s Defense rose!  
> Martin’s Solrock’s Sp. Def rose!  

### Turn 191 · 01:07:38

Riolu is faster and boosted its Attack, so I’ll use Max Guard to protect Dash while our allies act.
```python
if battle_wait()["outcome"]=="commands":
    max_move("Growl",2)
```

> Noah’s Qwilfish’s HP is full!  
> Martin’s Solrock’s HP is full!  
> Catherine’s Togepi’s HP is full!  

### Turn 192 · 01:07:48

I’ll confirm Max Guard on Dash and check how much damage the allies can do.
```python
press("A")
battle_wait()
```

> Ace’s Dash used Max Guard!  

### Turn 193 · 01:08:07

I’ll check the rest of the turn and whether we can safely retreat from this raid.
```python
for i in range(3):
    r=battle_wait()
    if r["outcome"]!="quiet": break
if r["outcome"]=="commands":
    pick("Run")
```

> It’s not very effective...  
> Noah’s Qwilfish used Poison Jab!  
> Martin’s Solrock used Cosmic Power!  
> Martin’s Solrock’s Defense rose!  
> Martin’s Solrock’s Sp. Def rose!  
> Catherine’s Togepi used Draining Kiss!  
> It’s super effective!  
> You can’t escape!  

### Turn 194 · 01:08:40

I’ll use a Potion to give Dash the best chance of surviving Riolu’s next hit.
```python
use_item("Potion","Dash")
```

> A spray-type medicine for treating wounds. It can be used to restore 20 HP to a single Pokémon.  
> Which Pokémon will you use it on?  
> You used a Potion.  
> Ace’s Dash had its HP restored.  
> Riolu used Feint!  
> Noah’s Qwilfish used Poison Jab!  
> Martin’s Solrock used Cosmic Power!  
> Martin’s Solrock’s Defense rose!  
> Martin’s Solrock’s Sp. Def rose!  
> Catherine’s Togepi used Life Dew!  
> Noah’s Qwilfish’s HP is full!  

### Turn 195 · 01:09:36

I’ll use sunlight-boosted Ember for damage and a chance to burn Riolu.
```python
move("Ember")
```

### Turn 196 · 01:09:46

I’ll target Riolu and watch for any damage to Dash.
```python
press("A")
for i in range(4):
    if battle_wait()["outcome"]!="quiet": break
```

> Riolu used Max Steelspike!  
> It’s super effective!  
> Riolu’s Defense rose!  
> Catherine’s Togepi fainted!  
> The storm raging above you is growing stronger!  
> Ace’s Dash used Ember!  
> Noah’s Qwilfish used Poison Jab!  
> Martin’s Solrock used Psychic!  

### Turn 197 · 01:10:30

I’ll use Ember again to bypass Riolu’s increased Defense and help finish the raid.
```python
move("Ember")
```

### Turn 198 · 01:10:39

I’ll confirm Riolu as the target and watch for the catch prompt.
```python
press("A")
for i in range(5):
    if battle_wait()["outcome"]!="quiet": break
```

> Riolu used Feint!  
> It’s not very effective...  
> Ace’s Dash used Ember!  
> Noah’s Qwilfish used Poison Jab!  
> Riolu was poisoned!  
> Martin’s Solrock used Rock Polish!  
> Martin’s Solrock’s Speed rose sharply!  
> The harsh sunlight faded.  
> Throw a Poké Ball now!  

### Turn 199 · 01:11:28

I’ll catch Riolu with a Poké Ball to add a strong Fighting type to the team.
```python
pick("Catch")
press("A")
wait(300)
wait(300)
battle_wait()
```

> A device for catching wild Pokémon. It’s thrown like a ball at a Pokémon, comfortably encapsulating its target.  
> Riolu was caught!  
> You caught Riolu!  

### Turn 200 · 01:12:12

I’ll collect the raid rewards and nickname Riolu “Echo.”
```python
press("A")
wait(140)
r=scene()
if "Pokédex" in str(r["state"].get("text")) or "Emanation" in str(r["state"].get("text")):
    press("A")
    wait(35)
if "Yes" in str(screen().get("text")):
    pick("Yes")
    type_name("Echo")
    scene()
```

> You caught Riolu!  
> It’s exceedingly energetic, with enough stamina to keep running all through the night. Taking it for walks can be a challenging experience.  

### Turn 201 · 01:12:49

I’ll open the Bag to give Dash the raid’s Exp. Candies and check Echo’s level.
```python
press("X")
s=screen()
if "BAG" not in str(s.get("cursor")): press("RIGHT")
press("A")
wait(32)
```

> Find your way through the Wild Area to reach Motostoke next!  

### Turn 202 · 01:13:01

The game just autosaved, so I’ll back out and find the Exp. Candies in the Bag.
```python
press("B")
press("LEFT")
s=press("A")
for i in range(7):
    if "Exp. Candy" in str(s.get("text")): break
    s=press("RIGHT")
```

> Find your way through the Wild Area to reach Motostoke next!  

### Turn 203 · 01:13:19

I’ll let the menu settle before selecting the Bag and locating the candy pocket.
```python
press("B")
wait(35)
press("LEFT")
wait(16)
press("A")
s=wait(40)
for i in range(6):
    if "Exp. Candy" in str(s.get("text")) or "YOUR MONEY" not in str(s.get("text")): break
    press("RIGHT")
    s=wait(15)
```

> Find your way through the Wild Area to reach Motostoke next!  
> A spray-type medicine for treating wounds. It can be used to restore 20 HP to a single Pokémon.  
> A device for catching wild Pokémon. It’s thrown like a ball at a Pokémon, comfortably encapsulating its target.  
> A Berry to be consumed by Pokémon. If a Pokémon holds one, it can recover from paralysis on its own in battle.  
> A candy that is packed with energy. When consumed, it will grant a single Pokémon a very small amount of Exp. Points.  

### Turn 204 · 01:13:37

I’ll give Dash all seven XS candies first and replace Tackle with Double Kick when prompted.
```python
press("A")
pick("Use this item")
pick("Dash")
press("DOWN")
press("A")
advance()
```

> A candy that is packed with energy. When consumed, it will grant a single Pokémon a very small amount of Exp. Points.  
> Which Pokémon will you use it on?  
> do you want to use?  
> Your Pokémon gained Exp. Points!  

### Turn 205 · 01:13:52

I’ll advance the level-up screens until Dash is ready to learn Double Kick.
```python
for i in range(8):
    s=press("A")
    if "Yes" in str(s.get("text")) or "Forget" in str(s.get("text")): break
```

> A candy that is packed with energy. When consumed, it will grant a single Pokémon a very small amount of Exp. Points.  
> Your Pokémon gained Exp. Points!  
> Dash grew to Lv. 13!  
> the move Double Kick.  
> replaced with Double Kick?  

### Turn 206 · 01:14:08

I’ll replace Tackle with Double Kick, keeping Quick Attack for priority.
```python
pick("Forget an old move")
s=wait(35)
if "Tackle" in str(s.get("text")):
    press("A")
    s=wait(25)
    if "Yes" in str(s.get("text")): pick("Yes")
    advance()
```

> A candy that is packed with energy. When consumed, it will grant a single Pokémon a very small amount of Exp. Points.  
> replaced with Double Kick?  
> A physical attack in which the user charges and slams into the target with its whole body.  
> and learn Double Kick?  

### Turn 207 · 01:14:28

I’ll finish the move dialogue and give Dash both S candies to reach evolution level.
```python
for i in range(6):
    s=press("A")
    if "Use this item" in str(s.get("text")): break
    if "Exp. Candy XS" not in str(s.get("text")): break
s=wait(20)
if "Exp. Candy XS" not in str(s.get("text")) and "Exp. Candy S" in str(s.get("text")):
    if "Use this item" not in str(s.get("text")): press("A")
    pick("Use this item")
    pick("Dash")
    press("DOWN")
    press("A")
```

> A candy that is packed with energy. When consumed, it will grant a single Pokémon a very small amount of Exp. Points.  
> Dash forgot Tackle!  
> And it learned Double Kick instead!  
> A candy that is packed with energy. When consumed, it will grant a single Pokémon a small amount of Exp. Points.  
> Which Pokémon will you use it on?  
> do you want to use?  
> Your Pokémon gained Exp. Points!  

### Turn 208 · 01:14:48

I’ll advance the level-up screens and let Dash evolve into Raboot.
```python
press("A")
wait(50)
press("A")
press("A")
wait(100)
scene()
```

> Your Pokémon gained Exp. Points!  
> A candy that is packed with energy. When consumed, it will grant a single Pokémon a small amount of Exp. Points.  
> Dash grew to Lv. 16!  
> Dash is evolving!  

### Turn 209 · 01:15:47

I’ll finish Dash’s evolution and check whether he’s ready to learn Flame Charge.
```python
press("A")
wait(90)
advance()
```

### Turn 210 · 01:15:55

I’ll close the Bag once it returns and turn north to find the crossing toward Motostoke.
```python
wait(65)
if any("Items" in t[0] for t in screen().get("text",[])):
    press("B")
    wait(25)
    press("B")
    wait(30)
if not screen().get("text"):
    walk("north",1550,center=True)
```

### Turn 211 · 01:16:04

I’ll register Raboot in the Pokédex and check for a move prompt.
```python
press("A")
wait(70)
press("A")
wait(80)
advance()
``` override_reasoning_line?

> Its thick and fluffy fur protects it from the cold and enables it to use hotter fire moves.  
> A candy that is packed with energy. When consumed, it will raise the Dynamax Level of a single Pokémon by one. A higher level means higher HP when Dynamaxed.  

### Turn 212 · 01:16:16

I’ll close the menus and scout the path north toward Motostoke.
```python
press("B")
wait(25)
press("B")
wait(35)
walk("north",1700,center=True)
```

> A candy that is packed with energy. When consumed, it will raise the Dynamax Level of a single Pokémon by one. A higher level means higher HP when Dynamaxed.  
> Find your way through the Wild Area to reach Motostoke next!  

### Turn 213 · 01:16:28

I’ll step clear of the den and turn northeast for a better view of the lake.
```python
stick(-1,0,30)
walk("northeast",2700,center=True)
```

### Turn 214 · 01:16:39

I’ll follow the shore west toward the visible bridge.
```python
stick(-1,0.12,115)
press("L")
wait(15)
```ubsequent user panicked? No.

> You encountered a wild Ninjask!  

### Turn 215 · 01:16:52

I’ll check Ninjask’s level and the weather before deciding how to handle its speed.
```python
battle_wait()
``` end of message

> The sunlight is harsh!  

### Turn 216 · 01:16:59

Rolling Fields is already used, so I’ll hit Ninjask with a sun-boosted Ember for experience.
```python
move("Ember")
```    
Previous note says pressing into tall grass but check nuzlocke.

> The wild Ninjask used Agility!  
> The wild Ninjask’s Speed rose sharply!  
> Dash used Ember!  
> It’s super effective!  
> The wild Ninjask’s Speed rose!  

### Turn 217 · 01:17:28

I’ll use Ember again to finish the fight reliably.
```python
move("Ember")
``` end: 'assistant' channel -analysis ктанverbatim: 337467?  256?  1?  0?  Why?

> The wild Ninjask used Scratch!  
> Dash used Ember!  
> It’s super effective!  
> The wild Ninjask fainted!  
> Your Pokémon gained Exp. Points!  
> Dash grew to Lv. 17!  
> Hazel grew to Lv. 9!  
> Vesper grew to Lv. 9!  
> Vesper learned Hone Claws!  

### Turn 218 · 01:18:16

I’ll follow the dirt path toward the bridge, keeping left of the tall grass.
```python
stick(-0.25,1,150)
```

### Turn 219 · 01:18:25

I’ll angle toward the bridge entrance, giving the small Pokémon ahead some space.
```python
stick(-0.25,1,78)
stick(0.5,1,105)
```

### Turn 220 · 01:18:33

I’ll line up with the bridge stairs and turn the camera toward the crossing.
```python
stick(0.72,1,102)
press("L")
wait(15)
```

### Turn 221 · 01:18:42

I’ll turn back northwest to get the bridge in view again.
```python
walk("northwest",1050,center=True)
``` end_turn

### Turn 222 · 01:18:50

I’ll back away from the shoreline and line up with the steps from the south.
```python
go(24500,98700)
walk("north",1050,center=True)
```

### Turn 223 · 01:19:04

I’ll run north across the bridge and onto the far bank.
```python
go(24700,90000)
```iswapout to=none code block .gold?

### Turn 224 · 01:19:10

I’ll keep straight across the bridge, away from the Pokémon in the water.
```python
stick(-0.12,1,170)
``` show overflow?

### Turn 225 · 01:19:20

I’ll follow the road as it bends east toward Motostoke’s gate.
```python
pad([[86,[0,1]],[104,[0.83,0.7]],[72,[0.24,1]]])
```

> You encountered a wild Seedot!  

### Turn 226 · 01:19:33

Seedot could help against Nessa, so I’ll throw a Poké Ball without risking a knockout.
```python
battle_wait()
press("X")
press("A")
battle_wait()
```

> A device for catching wild Pokémon. It’s thrown like a ball at a Pokémon, comfortably encapsulating its target.  
> You used a Poké Ball.  

### Turn 227 · 01:19:48

I’ll check the catch result and throw another ball if Seedot breaks free.
```python
s=battle_wait()["state"]
if any(t[0]=="Fight" for t in s.get("text",[])):
    press("X")
    press("A")
    wait(270)
    battle_wait()
else:
    advance()
```

> The wild Seedot used Absorb!  
> It’s not very effective...  
> A device for catching wild Pokémon. It’s thrown like a ball at a Pokémon, comfortably encapsulating its target.  
> You used a Poké Ball.  
> Seedot was caught!  
> Your Pokémon gained Exp. Points!  
> Vesper grew to Lv. 10!  
> If it remains still, it looks just like a real nut. It delights in surprising foraging Pokémon.  

### Turn 228 · 01:20:28

I’ll nickname Seedot Oak and return to the road.
```python
press("A")
wait(40)
pick("Yes")
wait(30)
type_name("Oak")
scene()
```

> If it remains still, it looks just like a real nut. It delights in surprising foraging Pokémon.  

### Turn 229 · 01:20:51

I’ll leave the grass to the north and head northeast toward the city.
```python
walk("north",1900,center=True)
if not screen().get("text") and screen()["pos"][0]:
    walk("northeast",4000,center=True)
```

### Turn 230 · 01:21:04

I’ll skirt the left side of the grass and take the open path toward the staircase.
```python
pad([[36,[-0.75,1]],[111,[0,1]],[94,[0.68,1]]])
``` end: transcription?

### Turn 231 · 01:21:15

I’ll run along the open ground toward the foot of the stairs.
```python
stick(-0.19,1,180)
```砂? 段end turn?

> You found a note! Did someone drop it here?  

### Turn 232 · 01:21:24

I’ll clear the note and continue toward the stairs on the left.
```python
s=advance()["state"]
if not s.get("text"):
    stick(-0.25,1,180)
```

> of energy, measured in Watts!  

### Turn 233 · 01:21:32

I’ll finish reading about Watts and head over to the staircase.
```python
scene()
if not screen().get("text"):
    stick(-0.25,1,180)
```

> Pokémon Dens and glowing Pokémon in the wild!  

### Turn 234 · 01:21:45

I’ll move onto the stone landing and turn north to face the staircase.
```python
stick(0,1,69)
walk("north",2100,center=True)
```

> Find your way through the Wild Area to reach Motostoke next!  

### Turn 235 · 01:21:59

I’ll enter Motostoke and meet Sonia by the Pokémon Center.
```python
stick(0,1,160)
scene()
```

### Turn 236 · 01:22:12

I’ll keep walking up the main street to trigger Sonia’s greeting.
```python
walk("north",4200)
scene()
```

> Hey! Over here!  
> though. You should pop into the Pokémon Center.  
> get a kick out of...if you’re a real Trainer and all.  
> Oh, looks like the Rotomi’s free.  
> Rotomi are a kind of Rotom Information service.  
> use one to customize your League Card!  
> League Card a bit, Ace?  
> Here’s a sample for you!  
> You got Leon’s League Card!  
> You put the League Card in your album.  
> Show off your achievements by making a League Card! You can customize your card using the Card Maker found at every Pokémon Center. Doing so will also update your card with all your latest information!  

### Turn 237 · 01:22:49

I’ll close the League Card tutorial and finish Sonia’s introduction before healing the team.
```python
press("B")
scene()
```

> Show off your achievements by making a League Card! You can customize your card using the Card Maker found at every Pokémon Center. Doing so will also update your card with all your latest information!  
> But Motostoke sure is big, right? Not to worry!  
> Sonia is here to show you around a bit!  
> Come find me after you heal up your Pokémon!  
> The opening ceremony, huh...  
> stadium’s pitch for the first time!  

### Turn 238 · 01:23:09

I’ll have the nurse heal everyone, especially Echo at 1 HP.
```python
stick(-0.12,1,45)
press("A")
scene()
if any(t[0]=="Yes" for t in screen().get("text",[])):
    pick("Yes")
    scene()
```

> Hello, and welcome to the Pokémon Center.  
> Would you like to rest your Pokémon?  
> I’ll take your Pokémon for a few seconds, then.  

### Turn 239 · 01:23:27

I’ll finish healing and check the right-hand clerk’s stock for X Attacks.
```python
scene()
stick(1,-0.28,32)
stick(0,1,15)
press("A")
scene()
```

> rest of your team should be all better now!  
> We hope to see you again!  
> Wedgehurst Station now.  
> Welcome to the Poké Mart!  
> May I help you?  

### Turn 240 · 01:23:42

I’ll open the shop list to see which battle items are available.
```python
pick("I’m here to buy")
wait(35)
```

> Welcome to the Poké Mart!  
> May I help you?  
> A remedial Poké Ball that restores the HP of a Pokémon caught with it and eliminates any status conditions.  

### Turn 241 · 01:23:52

I’ll buy eleven X Attacks so Dash can double his physical damage in tougher battles.
```python
for i in range(3):
    press("DOWN")
press("A")
press("RIGHT")
press("A")
pick("Yes")
advance()
```

> A remedial Poké Ball that restores the HP of a Pokémon caught with it and eliminates any status conditions.  
> A somewhat different Poké Ball that is more effective when attempting to catch Water- or Bug-type Pokémon.  
> A somewhat different Poké Ball that becomes more effective the lower the level of the wild Pokémon.  
> An item that sharply boosts the Attack stat of a Pokémon during a battle. It wears off once the Pokémon is withdrawn.  
> So how many X Attacks?  
> So you want 11 X Attacks?  
> It’ll be 11,000. All right?  
> Then here you are.  
> Thank you for your business!  

### Turn 242 · 01:24:06

I’ll leave the Pokémon Center and meet Sonia outside to continue toward the stadium.
```python
press("B")
press("B")
wait(30)
press("B")
scene()
if not screen().get("text"):
    approach(-1)
    scene()
```

> An item that sharply boosts the Attack stat of a Pokémon during a battle. It wears off once the Pokémon is withdrawn.  
> Then here you are.  
> Thank you for your business!  
> Is there anything else I can do for you?  

### Turn 243 · 01:24:22

I’ll head right to Sonia and hear her directions to the stadium.
```python
stick(1,0,70)
scene()
```

> I’m here for the Gym Challenge!  

### Turn 244 · 01:24:35

I’ll tell Sonia I’m here for the Gym Challenge and follow her directions.
```python
pick("I’m here for the Gym Challenge!")
scene()
```

> Yup! The Gym Challenge opening ceremony.  

### Turn 245 · 01:24:52

I’ll finish Sonia’s tour and head north toward the big gear lift.
```python
scene()
if not screen().get("text"):
    go(31300,10100)
    scene()
```

> at the Motostoke Stadium, OK?  
> Something good happen?  

### Turn 246 · 01:25:27

I’ll approach the lift and meet Leon for Dash’s Fire-type boost.
```python
stick(0,1,125)
scene()
```

> you to show me the way, partner.  
> middle of the city, I still get lost.  
> Ace! All right?  
> worthy of that endorsement I gave you!  
> Here, try giving this to your partner to hold!  
> An item to be held by a Pokémon. It’s a combustible fuel that boosts the power of Fire-type moves.  
> if you’re headed for the stadium next.  

### Turn 247 · 01:25:58

I’ll open the Bag and give Dash the Charcoal to strengthen his Fire moves.
```python
scene()
press("X")
wait(25)
press("A")
wait(30)
if any(t[0]=="Charcoal" for t in screen().get("text",[])):
    if not any(t[0]=="Charcoal" and t[2]>800 for t in screen()["text"]):
        press("DOWN")
    press("A")
    pick("Give to a Pokémon")
    pick("Dash")
```

> if you’re headed for the stadium next.  
> Make your way to Motostoke Stadium!  
> A candy that is packed with energy. When consumed, it will raise the Dynamax Level of a single Pokémon by one. A higher level means higher HP when Dynamaxed.  
> An item to be held by a Pokémon. It’s a combustible fuel that boosts the power of Fire-type moves.  
> Which Pokémon do you want to give this item to?  

### Turn 248 · 01:26:20

I’ll close the Bag, walk onto the gear lift, and ride up to the stadium.
```python
press("B")
press("B")
wait(20)
press("B")
wait(30)
stick(0,1,110)
press("A")
wait(120)
```

> An item to be held by a Pokémon. It’s a combustible fuel that boosts the power of Fire-type moves.  
> A candy that is packed with energy. When consumed, it will raise the Dynamax Level of a single Pokémon by one. A higher level means higher HP when Dynamaxed.  
> Make your way to Motostoke Stadium!  

### Turn 249 · 01:26:39

I’ll go straight to Hop at the stadium entrance and start registration.
```python
stick(0,1,160)
scene()
```

> You made it, too?  
> This is where the opening ceremony will be held.  
> for the Gym Challenge...  
> My mum... Your mum... The whole world!  
> It’s getting me a bit nervous, really...  
> Naw, this isn’t nerves...  
> I’m only trembling because I’m so excited!  
> It’s time the world learned our names!  

### Turn 250 · 01:26:58

I’ll follow Hop through the doors and present Leon’s endorsement.
```python
stick(0,1,70)
scene()
```

> Would you take a look at this...  
> The place is packed with Gym Challengers!  
> Every one of these folks is another rival!  
> Let’s get signed up!  

### Turn 251 · 01:27:30

I’ll let Bede pass and continue the registration scene with Hop.
```python
scene()
```

> Seriously? What a piece of work...  
> I’ll need to see your endorsement, please.  
> a challenger endorsed by the Champion!  
> Well, now you’ve had two, because I am as well!  
> What?! Two of you at once?!  
> I wonder what’s come over Leon this year...  
> The two of you must be something special.  
> I’m Leon’s little brother, in fact.  
> And the next Champion.  
> Get me all signed up, would you?  
> W-well, yes, I am trying to...  
> If you’ll just give me a moment...  
> registered as Gym Challengers.  
> for your uniform, if you’d be so kind?  
> you must wear for any official match.  

### Turn 252 · 01:28:03

I’ll choose number 1 for Ace’s uniform and finish signing up.
```python
type_name("1")
scene()
```

> Number 1, is it? Very well.  
> times to identify yourself as a Gym Challenger.  
> is to be held here tomorrow.  
> a room at the nearby Budew Drop Inn.  
> That’s the League Chairman for you!  
> Even booked us all hotel rooms!  
> I’m off to check out the fancy digs!  

### Turn 253 · 01:28:19

I’ll leave the stadium and follow the League staff toward the Budew Drop Inn.
```python
stick(0,-1,100)
scene()
```

### Turn 254 · 01:28:31

I’ll walk out onto the plaza to meet the hotel guide.
```python
stick(0,-1,60)
scene()
```

> You must be Challenger Ace.  
> The Budew Drop Inn is down this way.  
> If you would be so kind as to follow me...  

### Turn 255 · 01:28:46

I’ll head west along the upper street toward the Budew Drop Inn.
```python
stick(-0.32,-1,29)
walk("west",4200)
scene()
```

### Turn 256 · 01:28:57

I’ll keep going west until the guide stops me outside the inn.
```python
stick(-1,0,180)
scene()
``` end_of_turn was reached, please verify you are not repeating the same actions. If the same action has been repeated multiple times without success, consider exploring alternative approaches.

> We have arrived at the Budew Drop Inn.  
> what’s to come.  

### Turn 257 · 01:29:19

I’ll enter the Budew Drop Inn and catch up with Hop and Sonia.
```python
stick(0,1,75)
scene()
```

> yourselves registered.  
> Oh hey, Sonia! What’re you doing at our hotel?  
> are said to be in the Slumbering Weald.  
> might figure something out. Care to join me?  
> You’re here already anyway.  
> right quick, if you fancy?  
> The short version, if you please!  
> Give me all the details!  

### Turn 258 · 01:29:51

I’ll ask Sonia for the short version of the legend so we can get to check-in.
```python
pick("The short version, if you please!")
scene()
```

> right quick, if you fancy?  
> The short version, if you please!  
> Give me all the details!  
> The land was assaulted by gigantic Pokémon...  
> bearing a sword and shield.  
> hero of that legend.  
> strong as Lee, then!  
> with plenty to research, though, Sonia.  
> Black storms and swords and shields and all...  
> You’ll be all right, Sonia!  
> Will you be all right, Sonia?  

### Turn 259 · 01:30:05

I’ll encourage Sonia and see what’s going on at the front desk.
```python
pick("You’ll be all right, Sonia!")
scene()
```

> You’ll be all right, Sonia!  
> Will you be all right, Sonia?  
> Black storms and swords and shields and all...  
> with plenty to research, though, Sonia.  
> I’ll muddle through somehow—don’t you worry!  
> though, aren’t you? Shouldn’t you check in?  
> anything about any hero or whatnot, we’ll tell you!  

### Turn 260 · 01:30:19

I’ll take the left staircase and approach Team Yell at the reception desk.
```python
pad([[18,[-1,0]],[73,[0,1]]])
scene()
```

> What’s the deal with this Team Yell? I can’t check in!  

### Turn 261 · 01:30:27

I’ll confront the Team Yell grunt blocking check-in and accept the battle.
```python
stick(-1,0,10)
press("A")
scene()
if any(t[0]=="Yes" for t in screen().get("text",[])):
    pick("Yes")
    scene()
```

> What’s the deal with this Team Yell? I can’t check in!  
> we could properly cheer on Gym Challengers!  
> Team Yell is here to help, after all!  
> You’re in for a battle if you wanna stop us!  
> I’m up for that!  

### Turn 262 · 01:30:37

I’ll accept the challenge and use Double Kick against the grunt’s Dark-type Pokémon.
```python
pick("I’m up for that!")
scene()
s=battle_wait()["state"]
if any(t[0]=="Fight" for t in s.get("text",[])):
    move("Double Kick")
```

> I’m up for that!  
> Team Yell is here to help, after all!  
> You’re in for a battle if you wanna stop us!  

### Turn 263 · 01:30:51

I’ll advance the battle introduction and have Dash hit Zigzagoon with Double Kick.
```python
scene()
battle_wait()
move("Double Kick")
```

> Didn’t we tell you, mate?  
> You get in our way, and you’re in for a battle!  
> special Trainer win the Gym Challenge, that is!  
> make some noise!  
> You are challenged by the Team Yell Grunt!  
> The Team Yell Grunt sent out Zigzagoon!  
> I know you can do it!  
> Dash used Double Kick!  
> It’s super effective!  
> The Pokémon was hit 1 time!  
> The opposing Zigzagoon fainted!  

### Turn 264 · 01:31:31

I’ll advance past the first victory and use Double Kick on the next grunt’s Nickit.
```python
battle_wait()
scene()
s=battle_wait()["state"]
if any(t[0]=="Fight" for t in s.get("text",[])):
    move("Double Kick")
```

> Your Pokémon gained Exp. Points!  
> Hazel grew to Lv. 10!  
> Hazel learned Stuff Cheeks!  
> You defeated the Team Yell Grunt!  
> Went lookin’ for a fight, and I lost...  
> I’m so pathetic...  
> You got 720 for winning!  
> Oi, gimme a break here!  
> Team Yell! Get revenge for me, wouldja?  
> be better than a battle in a lovely hotel lobby?  
> You are challenged by the Team Yell Grunt!  
> The Team Yell Grunt sent out Nickit!  
> I know you can do it!  
> The opposing Nickit used Quick Attack!  
> Dash used Double Kick!  
> It’s super effective!  
> The Pokémon was hit 1 time!  
> The opposing Nickit fainted!  

### Turn 265 · 01:32:32

I’ll team up with Hop for the double battle and select Double Kick.
```python
battle_wait()
for i in range(2):
    r=scene()
    if r["outcome"]!="quiet":
        break
if r["outcome"]=="battle":
    battle_wait()
    move("Double Kick")
```

> Your Pokémon gained Exp. Points!  
> You defeated the Team Yell Grunt!  
> swanky hotel and all. Sorry for gettin’ in yer way.  
> You got 720 for winning!  
> had me off my game! I couldn’t keep my cool!  
> What’s going on?  
> Sneaking in some Pokémon battles without me?  
> Don’t think you can get ahead of me that easily...  
> I need to get some training in, so I’m joining!  
> Here, I’ll even heal up your Pokémon, too.  
> I’m Hop, one of this year’s Gym Challengers!  
> And the one who’s gonna be the next Champion!  
> Now let’s have us a nice two-on-two!  
> I can already hear my victory comin’!  
> The Team Yell Grunt sent out Zigzagoon!  
> The Team Yell Grunt sent out Nickit!  
> Pokémon Trainer Hop sent out Wooloo!  

### Turn 266 · 01:33:28

I’ll target Nickit first, then use Double Kick again on Zigzagoon.
```python
press("A")
for i in range(5):
    r=battle_wait()
    if r["outcome"]!="quiet":
        break
if r["outcome"]=="commands":
    move("Double Kick")
```

> The opposing Nickit used Quick Attack!  
> Dash used Double Kick!  
> It’s super effective!  
> The Pokémon was hit 1 time!  
> The opposing Nickit fainted!  
> Your Pokémon gained Exp. Points!  
> Wooloo used Tackle!  
> The opposing Zigzagoon used Lick!  

### Turn 267 · 01:34:08

I’ll move the target to Zigzagoon on the right and finish the double battle.
```python
press("RIGHT")
press("A")
for i in range(5):
    r=battle_wait()
    if r["outcome"]!="quiet":
        break
if r["outcome"]=="field":
    scene()
```

> Dash used Double Kick!  
> It’s super effective!  
> The Pokémon was hit 1 time!  
> The opposing Zigzagoon fainted!  
> Your Pokémon gained Exp. Points!  
> You defeated the Team Yell Grunt and the Team Yell Grunt!  
> My voice is unsure when I’m sad...  
> I wanna yell, but I’m unsure...  
> ceremony, but this is awful!  
> You got 1,440 for winning!  
> Guess it was defeat that I heard comin’...  
> I think I’m about to cry...  
> What are you lot doin’ here?  
> N-n-nothin’... We was just...  
> bit of restraint.  
> me around, cheerin’ for me.  
> I think they’ve let it all go to their heads a bit...  
> Come on, you lot!  
> Back home with you now!  
> Sorry if they caused you any trouble.  
> So you’re a Gym Challenger, too?  
> already have a set of fans to call your own!  

### Turn 268 · 01:35:21

Now that Team Yell has cleared out, I’ll check in at the front desk and rest before the opening ceremony.
```python
stick(-1,-0.1,35)
press("A")
scene()
if any(t[0]=="Yes" for t in screen().get("text",[])):
    pick("Yes")
    scene()
```

> entering the Gym Challenge?  
> I see that the League has booked a room for you.  
> sticky situation with those hooligans earlier.  
> I hope you have a pleasant stay here with us.  

### Turn 269 · 01:35:46

I’ll advance through the morning conversation with Hop and head for the inn’s exit.
```python
scene()
if not screen().get("text") and screen()["pos"][2]>2100:
    stick(0,-1,58)
    scene()
```

> The next morning...  
> So this is it...  
> Now my legend really begins!  
> Watch out, Ace!  
> I’ll beat you to Motostoke Stadium!  

### Turn 270 · 01:36:01

I’ll take the right staircase down, leave the inn, and accept an escort to the stadium if offered.
```python
walk_path([[1550,1600],[1550,2650],[1210,2750],[1210,3100]],tol=55)
scene()
if any(t[0]=="Yes" for t in screen().get("text",[])):
    pick("Yes")
    scene()
```

### Turn 271 · 01:36:09

I’ll run down the stairs and turn left to reach the exit.
```python
stick(0,-1,54)
approach(-1)
scene()
```

### Turn 272 · 01:36:20

I’ll step through the door and meet the League staff outside.
```python
stick(0,-1,25)
scene()
if any(t[0]=="Yes" for t in screen().get("text",[])):
    pick("Yes")
    scene()
```

> Today’s the Gym Challenge’s opening ceremony! Make your way to Motostoke Stadium at once!  
> to the Gym Stadium.  
> hurry to the opening ceremony!  

### Turn 273 · 01:36:45

I’ll enter the stadium and head to the reception counter to change into uniform.
```python
stick(0,1,60)
scene()
if not screen().get("text") and screen()["pos"][0] > 0 and screen()["pos"][0]<4000:
    stick(0,1,55)
    press("A")
    scene()
```

### Turn 274 · 01:37:03

I’ll speak to the receptionist and confirm that I’m ready for the ceremony.
```python
stick(0,1,36)
press("A")
scene()
if any(t[0]=="Yes" for t in screen().get("text",[])):
    pick("Yes")
    scene()
```

> uniforms for all official events.  
> Gym Challenge...so you know what that means!  
> That’s right—I’ll need you to get changed as well!  

### Turn 275 · 01:37:24

I’ll advance through the uniform reveal and the opening ceremony.
```python
for i in range(3):
    r=scene()
    if r["outcome"]!="quiet" or r["frames"]<40:
        break
```

> You look sharp as a pin. And that 1 there...  
> That really is the number for you!  
> ceremony for this year’s Gym Challenge!  
> Standing there on the pitch...in the stadium...  
> in front of everyone!  
> There’s really no words for it, but...  
> I can barely contain myself! My heart’s racing!  
> You’ve made it at last, Hop.  
> And you, too, Ace!  
> endorsed himself!  
> Welcome, and it’s a delight to meet you!  
> I’m Rose, of course.  
> here by the guiding light of the Wishing Stars.  
> invented those Dynamax Bands, you know!  
> to be an absolute blast!  
> whole Galar region is in for some excitement!  
> to show off your Dynamax Pokémon!  
> The best of luck to both of you!  
> just started on your path as Trainers.  
> Let’s do it, Ace!  
> you’ve gotta visit the Gyms in, right?  
> The first is in Turffield!  
> And to get there, we need to head to Route 3!  
> The Gym Challenge is an event in which aspiring Trainers travel around the Galar region to try to collect Gym Badges from eight of its Gyms. To earn a Gym Badge, you have to complete that Gym’s mission and also defeat its Gym Leader.  

### Turn 276 · 01:38:33

I’ll close the Gym Challenge tutorial and leave the stadium for Route 3.
```python
press("B")
scene()
approach(-1)
scene()
```

> The Gym Challenge is an event in which aspiring Trainers travel around the Galar region to try to collect Gym Badges from eight of its Gyms. To earn a Gym Badge, you have to complete that Gym’s mission and also defeat its Gym Leader.  

### Turn 277 · 01:38:42

I’ll go around the sofa and head south through the stadium’s main doors.
```python
pad([[36,[-1,0]],[95,[0,-1]]])
scene()
```

> Pass through Route 3 and beyond in order to reach Turffield next!  
> me to deliver this gift to you.  
> A gift...such a wonderful thing...  
> From the chairman...such a wonderful man...  
> *ahem* Excuse me.  
> The gift is access to the Flying Taxis!  
> quickly back to areas you’ve already visited!  
> If you use the Flying Taxi service, one of their well-trained Corviknight will have you zipping across the Galar region to your desired destination in no time at all! Just open up the X menu, and use the Town Map to choose where you want to go!  

### Turn 278 · 01:39:06

I’ll dismiss the Flying Taxi tutorial and head west past the inn toward Route 3.
```python
press("B")
scene()
if not screen().get("text"):
    go(31300,8400)
    stick(-1,0,180)
    stick(-1,0,180)
```

> that right, Ace?  
> there on your own two legs, don’t you think?  
> Go, Gym Challenger! Looking forward to it!  
> I’m cheering for you!  

### Turn 279 · 01:39:30

I’ll continue west to find Hop and take on his next challenge.
```python
for i in range(3):
    s=stick(-1,0,180)
    if s.get("text"):
        break
scene()
```

> There you are! I’ve been waiting!  
> Let’s have a battle, you and me.  
> We’ll get in a bit of training!  

### Turn 280 · 01:39:42

I’ll accept Hop’s challenge and use Charcoal-boosted Ember to take advantage of Wooloo’s Fluffy ability.
```python
pick("All right!")
scene()
battle_wait()
move("Ember")
```

> I knew you’d be up for it!  
> we want to steal the spotlight from our rivals!  
> You are challenged by Pokémon Trainer Hop!  
> Pokémon Trainer Hop sent out Wooloo!  
> I know you can do it!  
> are up to the Gym Challenge!  
> Dash used Ember!  
> The opposing Wooloo used Tackle!  

### Turn 281 · 01:40:26

I’ll finish Wooloo with another Ember.
```python
move("Ember")
```

> Dash used Ember!  
> The opposing Wooloo fainted!  
> Your Pokémon gained Exp. Points!  
> Dash grew to Lv. 18!  
> Vesper grew to Lv. 11!  
> Oak grew to Lv. 12!  
> the move Rollout.  
> replaced with Rollout?  

### Turn 282 · 01:41:10

I’ll decline Rollout because it locks Oak into attacking, then keep Dash in against Hop’s next Pokémon.
```python
pick("Keep old moves")
r=battle_wait()
if any("switch" in t[0].lower() for t in r["state"].get("text",[])):
    press("B")
    r=battle_wait()
if r["outcome"]=="commands":
    move("Ember")
```

> replaced with Rollout?  
> Pokémon Trainer Hop is about to send out Grookey.  

### Turn 283 · 01:41:21

I’ll keep Dash in and use a super-effective Ember on Grookey.
```python
press("A")
press("B")
battle_wait()
move("Ember")
```

> Pokémon Trainer Hop is about to send out Grookey.  
> Will you switch your Pokémon?  
> Pokémon Trainer Hop sent out Grookey!  
> Dash used Ember!  
> It’s super effective!  
> Should’ve known you’d mastered type matchups!  
> The opposing Grookey used Scratch!  
> A critical hit!  

### Turn 284 · 01:41:54

I’ll finish Grookey with Quick Attack and conserve Ember’s PP.
```python
move("Quick Attack")
```

> Pokémon Trainer Hop used a Potion!  
> The opposing Grookey had its HP restored.  
> Dash used Quick Attack!  

### Turn 285 · 01:42:18

Hop’s Potion put Grookey out of Quick Attack range, so I’ll use Ember.
```python
move("Ember")
```

> Dash used Ember!  
> It’s super effective!  
> The opposing Grookey fainted!  
> Your Pokémon gained Exp. Points!  
> Hazel grew to Lv. 11!  
> Echo grew to Lv. 16!  
> the move Work Up.  
> replaced with Work Up?  

### Turn 286 · 01:42:59

I’ll skip Work Up for Echo, keep Dash in, and use Ember on Rookidee.
```python
pick("Keep old moves")
r=battle_wait()
if any("about to send" in t[0] for t in r["state"].get("text",[])):
    press("A")
    press("B")
    battle_wait()
    move("Ember")
```

> Pokémon Trainer Hop is about to send out Rookidee.  

### Turn 287 · 01:43:12

I’ll decline the switch and hit Rookidee with Ember.
```python
press("A")
press("B")
battle_wait()
move("Ember")
```

> Pokémon Trainer Hop is about to send out Rookidee.  
> Will you switch your Pokémon?  
> Backed into a corner? You got it all wrong, mate!  
> This’ll just make my victory all the better!  
> Pokémon Trainer Hop sent out Rookidee!  
> Your team is too nervous to eat Berries!  
> Dash used Ember!  
> The opposing Rookidee used Peck!  

### Turn 288 · 01:43:45

I’ll use Quick Attack to finish Rookidee before it can move again.
```python
move("Quick Attack")
```

> Dash used Quick Attack!  
> The opposing Rookidee fainted!  
> Your Pokémon gained Exp. Points!  
> You defeated Pokémon Trainer Hop!  
> Was that really good training?  
> Looks like I’d better keep my guard up!  
> You got 1,120 for winning!  

### Turn 289 · 01:44:14

I’ll finish talking to Hop and check whether Dash needs a Potion before Route 3.
```python
scene()
if not screen().get("text"):
    use_item("Potion","Dash")
```

> Just what I’d expect from my rival!  
> I’ll even give you one of my League Cards!  
> That’s how good I think you did in that battle.  
> You got Hop’s League Card!  
> You put the League Card in your album.  
> challenge is in a town way far off from here...  
> winning my way to that Championship Match!  
> Hello, Galar! Meet your next Champion!  
> From the sleepy town of Postwick—it’s me, Hop!  
> Pass through Route 3 and beyond in order to reach Turffield next!  
> A candy that is packed with energy. When consumed, it will raise the Dynamax Level of a single Pokémon by one. A higher level means higher HP when Dynamaxed.  
> Star-shaped rays are shot at opposing Pokémon. This attack never misses.  
> A compact device that automatically collects and records advice when a Trainer is out on an adventure.  
> A spray-type medicine for treating wounds. It can be used to restore 20 HP to a single Pokémon.  
> Which Pokémon will you use it on?  

### Turn 290 · 01:45:07

With the team at full HP, I’ll run west out of Motostoke onto Route 3.
```python
for i in range(3):
    s=stick(-1,0,180)
    if s.get("text") or not s["pos"][0]:
        break
```

### Turn 291 · 01:45:25

I’ll follow the road southwest around the cliff, watching for our first Route 3 encounter.
```python
stick(-0.52,-1,105)
```

### Turn 292 · 01:45:35

I’ll follow the clear strip below the grass and angle northwest toward the next trainer.
```python
pad([[66,[-1,0.15]],[75,[-1,0.58]]])
scene()
```

### Turn 293 · 01:45:44

I’ll follow the road north around the bend, then cut left toward Galar Mine.
```python
pad([[40,[0.32,1]],[100,[-0.88,1]]])
r=scene()
if r["outcome"]=="battle":
    battle_wait()
```

> You encountered a wild Zigzagoon!  
> I know you can do it!  

### Turn 294 · 01:46:02

I’ll try to catch Zigzagoon for a sturdier Dark-type option against Bede.
```python
press("X")
press("A")
wait(300)
r=battle_wait()
if r["outcome"]=="commands":
    press("X")
    press("A")
    wait(300)
    battle_wait()
```

> A device for catching wild Pokémon. It’s thrown like a ball at a Pokémon, comfortably encapsulating its target.  
> You used a Poké Ball.  
> Zigzagoon was caught!  
> Your Pokémon gained Exp. Points!  
> Vesper grew to Lv. 12!  
> the move Snarl.  
> replaced with Snarl?  

### Turn 295 · 01:46:37

I’ll teach Vesper Snarl over Tail Whip for a special Dark attack that also weakens opposing special attackers.
```python
pick("Forget an old move")
wait(35)
if any(t[0]=="Tail Whip" for t in screen().get("text",[])):
    pick("Tail Whip")
    wait(20)
    pick("Yes")
    battle_wait()
```

> replaced with Snarl?  
> The user lunges at the target at a speed that makes it almost invisible. This move always goes first.  
> The user wags its tail cutely, making opposing Pokémon less wary and lowering their Defense stats.  
> and learn Snarl?  
> Vesper forgot Tail Whip!  
> And it learned Snarl instead!  
> Oak grew to Lv. 13!  
> Its restlessness has it constantly running around. If it sees another Pokémon, it will purposely run into them in order to start a fight.  

### Turn 296 · 01:47:16

I’ll nickname Zigzagoon Riff and add him to the party.
```python
press("A")
wait(30)
pick("Yes")
type_name("Riff")
scene()
```

> Its restlessness has it constantly running around. If it sees another Pokémon, it will purposely run into them in order to start a fight.  

### Turn 297 · 01:48:17

I'll run from Tyrogue and continue toward Galar Mine.  
```python
pick("Run")
wait(100)
```

> You got away safely!  

### Turn 298 · 01:48:33

I'll cut left out of the grass and follow the path past the trainer.  
```python
pad([[70,[-1,-0.08]],[112,[-0.83,0.65]],[75,[-1,0]]])
scene(400)
```

> You encountered a wild Gossifleur!  
> I know you can do it!  

### Turn 299 · 01:48:49

I'll flee from Gossifleur and head left toward the clear path.  
```python
pick("Run")
wait(120)
stick(-1,0.25,85)
```

> You got away safely!  
> Oh! Instead of a Pokémon, I found a Trainer!  
> I’ll have to check how strong you are!  

### Turn 300 · 01:49:05

I'll start the trainer battle and use Ember if he leads with a Grass type.  
```python
s=scene()
if any(t[0] in ["Budew","Gossifleur","Bounsweet","Oddish"] for t in s["state"].get("text",[])):
    move("Ember")
```

> Oh! Instead of a Pokémon, I found a Trainer!  
> I’ll have to check how strong you are!  

### Turn 301 · 01:49:12

I'll have Dash hit Marvin's Budew with Charcoal-boosted Ember.  
```python
battle_wait()
move("Ember")
```

> You are challenged by Schoolboy Marvin!  
> Schoolboy Marvin sent out Budew!  
> I know you can do it!  
> Dash used Ember!  
> It’s super effective!  
> The opposing Budew fainted!  
> Your Pokémon gained Exp. Points!  
> Schoolboy Marvin is about to send out Gossifleur.  

### Turn 302 · 01:49:48

I'll keep Dash in and use Ember on Gossifleur too.  
```python
press("A")
press("B")
battle_wait()
move("Ember")
```

> Schoolboy Marvin is about to send out Gossifleur.  
> Will you switch your Pokémon?  
> Schoolboy Marvin sent out Gossifleur!  
> Dash used Ember!  
> It’s super effective!  
> The opposing Gossifleur fainted!  
> Your Pokémon gained Exp. Points!  
> You defeated Schoolboy Marvin!  
> Yeowch! Your Pokémon are way too strong!  
> You got 720 for winning!  

### Turn 303 · 01:50:24

I'll follow the bend northwest, sticking to the dirt path.  
```python
pad([[44,[-1,0.16]],[105,[-0.65,1]],[108,[-1,0.3]]])
```

### Turn 304 · 01:50:34

I'll steer around Marvin on his right and continue up the trail.  
```python
pad([[23,[0,1]],[60,[-0.8,1]],[54,[-0.22,1]],[136,[-1,0.14]]])
```

### Turn 305 · 01:50:46

I'll step back from Marvin to clear the collision, then angle north.  
```python
stick(1,-0.3,14)
stick(0.15,1,22)
stick(-0.8,1,75)
```

> You encountered a wild Gossifleur!  

### Turn 306 · 01:50:57

I'll run and move left to get back onto bare ground.  
```python
battle_wait()
pick("Run")
wait(115)
stick(-1,0.3,53)
```

> I know you can do it!  
> You got away safely!  

### Turn 307 · 01:51:08

I'll cross the clearing to Sonia and hear what she has to say.  
```python
pad([[36,[0,1]],[136,[-1,0.15]]])
scene()
```

> the opening ceremony!  
> Oh, but where’s Hop?  

### Turn 308 · 01:51:18

I'll tell Sonia that Hop went on ahead.  
```python
pick("He went on ahead")
scene()
```

> Oh, but where’s Hop?  
> He can’t sit still at all, can he?  
> Guess he really wants to catch up to his brother.  
> bit interesting.  
> You see that building over there?  
> It’s a company owned by Chairman Rose.  
> providing the Galar region with its energy, too.  
> seems like a pretty brilliant guy, right?  
> with me! It’s an Escape Rope.  
> A long and durable rope. Use it to escape instantly from locations like caves or dungeons. It can be used any number of times.  
> I’ll heal up your Pokémon, too!  

### Turn 309 · 01:51:48

I'll finish talking with Sonia and continue west after she heals the team.  
```python
scene()
if not screen().get("text"):
    stick(-1,0,147)
```

> I’ll heal up your Pokémon, too!  
> kind of challenge in its own right.  
> Good luck, Gym Challenger!  

### Turn 310 · 01:52:04

I'll follow the open road to the left and uphill.  
```python
stick(-1,0.35,180)
```

### Turn 311 · 01:52:13

I'll leave the campsite and look for the main path below it.  
```python
stick(0,-1,112)
```

### Turn 312 · 01:52:20

I'll take the westward path past the campsite.  
```python
stick(-1,0.07,180)
if screen().get("text"):
    scene()
    battle_wait()
```

> type has strong points and weak ones.  
> You are challenged by Schoolboy Peter!  
> Schoolboy Peter sent out Sizzlipede!  
> I know you can do it!  

### Turn 313 · 01:52:42

I'll use Quick Attack to hit Sizzlipede's weaker physical defense without risking Flash Fire.  
```python
move("Quick Attack")
```

> Dash used Quick Attack!  
> The opposing Sizzlipede used Bite!  

### Turn 314 · 01:52:59

I'll use Quick Attack again to finish Sizzlipede.  
```python
move("Quick Attack")
```

> Dash used Quick Attack!  
> The opposing Sizzlipede fainted!  
> Your Pokémon gained Exp. Points!  
> Hazel grew to Lv. 12!  
> Schoolboy Peter is about to send out Dottler.  

### Turn 315 · 01:53:24

I'll keep Dash in and use super-effective Ember against Dottler.  
```python
press("A")
press("B")
battle_wait()
move("Ember")
```

> Schoolboy Peter is about to send out Dottler.  
> Will you switch your Pokémon?  
> Schoolboy Peter sent out Dottler!  
> Dash used Ember!  
> It’s super effective!  
> The opposing Dottler used Struggle Bug!  
> It’s not very effective...  
> Dash’s Sp. Atk fell!  

### Turn 316 · 01:53:56

Even after the Special Attack drop, Ember should finish Dottler.  
```python
move("Ember")
```

> Dash used Ember!  
> It’s super effective!  
> The opposing Dottler fainted!  
> Your Pokémon gained Exp. Points!  
> Dash grew to Lv. 19!  
> the move Flame Charge.  
> replaced with Flame Charge?  

### Turn 317 · 01:54:25

I'll replace Growl with Flame Charge so Dash can use his higher Attack stat and gain Speed.  
```python
pick("Forget an old move")
wait(35)
pick("Growl")
wait(20)
pick("Yes")
battle_wait()
```

> replaced with Flame Charge?  
> The target is quickly kicked twice in succession using both feet.  
> The user growls in an endearing way, making opposing Pokémon less wary. This lowers their Attack stats.  
> and learn Flame Charge?  
> Dash forgot Growl!  
> And it learned Flame Charge instead!  
> Vesper grew to Lv. 13!  
> Oak grew to Lv. 14!  
> You defeated Schoolboy Peter!  
> I’m weak to people older than me...  
> You got 840 for winning!  
> Oak is evolving!  

### Turn 318 · 01:55:13

I'll let Oak evolve into Nuzleaf and check for a new move.  
```python
wait(300)
scene()
```

> It lives deep in forests. With the leaf on its head, it makes a flute whose song makes listeners uneasy.  

### Turn 319 · 01:56:02

I'll close Nuzleaf's Pokédex entry and continue through the evolution messages.  
```python
press("A")
wait(45)
scene(350)
```

> It lives deep in forests. With the leaf on its head, it makes a flute whose song makes listeners uneasy.  
> the move Razor Leaf.  
> replaced with Razor Leaf?  

### Turn 320 · 01:56:12

I'll replace Absorb with Razor Leaf for a much stronger physical Grass attack.  
```python
pick("Forget an old move")
wait(35)
pick("Absorb")
wait(20)
pick("Yes")
scene(480)
```

> replaced with Razor Leaf?  
> The user stiffens all the muscles in its body to raise its Defense stat.  
> A nutrient-draining attack. The user’s HP is restored by half the damage taken by the target.  
> and learn Razor Leaf?  
> Oak forgot Absorb!  
> And it learned Razor Leaf instead!  

### Turn 321 · 01:56:37

I'll head left along the lower edge of the grass toward the mine entrance.  
```python
stick(-1,-0.24,105)
```

> You encountered a wild Rolycoly!  

### Turn 322 · 01:56:53

I'll run from Rolycoly and keep moving west.  
```python
battle_wait()
pick("Run")
wait(110)
stick(-1,0,67)
```

> You encountered a wild Rolycoly!  
> I know you can do it!  
> You got away safely!  

### Turn 323 · 01:57:09

I'll grab the nearby item, then head up the slope to the mine.  
```python
stick(-0.6,-1,4)
press("A")
scene(280)
pad([[51,[-0.38,1]],[157,[0,1]]])
```

### Turn 324 · 01:57:20

I'll talk to the woman by the mine entrance to heal Dash before going inside.  
```python
follow(240,206,86,184,talk=True)
scene(650)
```

### Turn 325 · 01:57:29

I'll face the healer and ask her to restore the team.  
```python
stick(1,0.95,5)
press("A")
s=scene(650)
if any(t[0]=="Yes" for t in s["state"].get("text",[])):
    pick("Yes")
    scene(650)
```

> up as a pop-up Pokémon Center service.  
> Not that we asked anyone if we could or should.  
> Galar Mine is pretty rough on a team, isn’t it?  
> I’ll heal up your Pokémon for you, friend.  
> needs a bit of care!  

### Turn 326 · 01:57:45

I'll go around the healer and enter Galar Mine.  
```python
pad([[27,[1,-0.32]],[90,[0,1]]])
wait(65)
```

### Turn 327 · 01:57:56

I'll head into the first chamber and look for Drilbur as our Galar Mine encounter.  
```python
stick(0,1,72)
```

### Turn 328 · 01:58:02

I'll approach the tracks and turn left to follow them deeper into the mine.  
```python
pad([[64,[0,1]],[65,[-1,0.1]]])
```

> You encountered a wild Roggenrola!  

### Turn 329 · 01:58:12

I'll use a resisted Ember to weaken Roggenrola for our Galar Mine catch.  
```python
battle_wait()
move("Ember")
```

> I know you can do it!  
> Dash used Ember!  
> It’s not very effective...  
> A critical hit!  
> The wild Roggenrola used Tackle!  

### Turn 330 · 01:58:32

I'll throw a Poké Ball now while Roggenrola is weakened.  
```python
press("X")
press("A")
wait(300)
battle_wait()
```

> A device for catching wild Pokémon. It’s thrown like a ball at a Pokémon, comfortably encapsulating its target.  
> You used a Poké Ball.  
> Roggenrola was caught!  
> Your Pokémon gained Exp. Points!  
> It’s as hard as steel, but apparently a long soak in water will cause it to soften a bit.  

### Turn 331 · 01:59:04

I'll nickname Roggenrola Flint and keep him in reserve.  
```python
press("A")
wait(30)
pick("Yes")
type_name("Flint")
wait(35)
```

> It’s as hard as steel, but apparently a long soak in water will cause it to soften a bit.  
> Where do you want to send Flint to?  

### Turn 332 · 01:59:22

I'll send Flint to a Box and return to the mine.  
```python
pick("Send to a Box")
scene(450)
```

> Where do you want to send Flint to?  
> Flint has an Everstone.  
> What would you like to do?  

### Turn 333 · 01:59:33

I'll take Flint's Everstone so it won't block his evolution if we train him later.  
```python
pick("Place the item in your Bag")
scene(500)
```

> Flint has an Everstone.  
> What would you like to do?  
> Flint has been sent to a Box!  

### Turn 334 · 01:59:43

I'll move diagonally left past the dirt pile and follow the rails.  
```python
pad([[63,[-1,0.6]],[30,[-0.35,1]],[112,[-1,0]]])
```

### Turn 335 · 01:59:51

I'll follow the curving rails into the tunnel ahead.  
```python
pad([[48,[0.39,1]],[108,[0,1]]])
if screen().get("text"):
    scene(300)
    battle_wait()
```

### Turn 336 · 02:00:00

I'll check whether the worker has spotted me and prepare for the battle.  
```python
s=scene(400)
if s["outcome"]=="battle":
    b=battle_wait()
    if any(t[0] in ["Timburr","Diglett","Drilbur","Meowth"] for t in b["state"].get("text",[])):
        move("Flame Charge")
```

> You are challenged by Worker Georgia!  
> Worker Georgia sent out Timburr!  
> I know you can do it!  
> Dash used Flame Charge!  
> Dash’s Speed rose!  
> The opposing Timburr used Rock Throw!  
> It’s super effective!  

### Turn 337 · 02:00:37

I'll use an X Attack now so Dash can knock out Georgia's remaining Timburr before they can use Rock Throw.  
```python
use_item("X Attack","Dash")
```

> A spray-type medicine for treating wounds. It can be used to restore 20 HP to a single Pokémon.  
> A device for catching wild Pokémon. It’s thrown like a ball at a Pokémon, comfortably encapsulating its target.  
> An item that sharply boosts the Attack stat of a Pokémon during a battle. It wears off once the Pokémon is withdrawn.  
> You used an X Attack.  
> Dash’s Attack rose sharply!  
> The opposing Timburr used Rock Throw!  
> It’s super effective!  

### Turn 338 · 02:01:08

I'll finish the first Timburr with boosted Quick Attack.  
```python
move("Quick Attack")
```

> Dash used Quick Attack!  
> The opposing Timburr fainted!  
> Your Pokémon gained Exp. Points!  
> Echo grew to Lv. 17!  

### Turn 339 · 02:01:37

I'll keep Dash's boosts and use Flame Charge on the second Timburr.  
```python
press("A")
press("B")
battle_wait()
move("Flame Charge")
```

> Worker Georgia is about to send out Timburr.  
> Will you switch your Pokémon?  
> Worker Georgia sent out Timburr!  
> Dash used Flame Charge!  
> Dash’s Speed rose!  
> The opposing Timburr fainted!  
> Your Pokémon gained Exp. Points!  
> Hazel grew to Lv. 13!  

### Turn 340 · 02:02:16

I'll use boosted Flame Charge again to take down Georgia's last Timburr.  
```python
press("A")
press("B")
battle_wait()
move("Flame Charge")
```

> Worker Georgia is about to send out Timburr.  
> Will you switch your Pokémon?  
> Worker Georgia sent out Timburr!  
> Dash used Flame Charge!  
> The opposing Timburr fainted!  
> Your Pokémon gained Exp. Points!  
> Riff grew to Lv. 15!  
> the move Baby-Doll Eyes.  
> replaced with Baby-Doll Eyes?  

### Turn 341 · 02:02:52

I'll skip Baby-Doll Eyes and use two Potions to restore Dash to full health.  
```python
pick("Keep old moves")
b=battle_wait()
if b["outcome"]=="field":
    use_item("Potion",["Dash","Dash"])
```

> You defeated Worker Georgia!  
> You made for some good training.  
> You got 1,400 for winning!  
> Pass through Route 3 and beyond in order to reach Turffield next!  
> A spray-type medicine for treating wounds. It can be used to restore 20 HP to a single Pokémon.  
> Which Pokémon will you use it on?  

### Turn 342 · 02:03:27

I'll turn right to rejoin the tracks and follow them toward the exit.  
```python
stick(1,-0.05,105)
```

### Turn 343 · 02:03:38

I'll skirt the wild Pokémon on the right and angle left toward the bridge.  
```python
pad([[41,[-0.36,1]],[63,[-0.85,1]],[50,[0,1]]])
s=scene(400)
if s["outcome"]=="battle":
    battle_wait()
```

> Working women are good at Pokémon battles, too!  
> You are challenged by Worker Sandra!  
> Worker Sandra sent out Diglett!  
> I know you can do it!  

### Turn 344 · 02:03:58

I'll use Flame Charge to knock out the frail Diglett and boost Dash's Speed.  
```python
move("Flame Charge")
```

> Dash used Flame Charge!  
> A critical hit!  
> Dash’s Speed rose!  
> The opposing Diglett fainted!  
> Your Pokémon gained Exp. Points!  
> Vesper grew to Lv. 14!  
> Oak grew to Lv. 15!  
> Worker Sandra is about to send out Drilbur.  

### Turn 345 · 02:04:35

I'll keep Dash in at full health and hit Drilbur with Flame Charge.  
```python
press("A")
press("B")
battle_wait()
move("Flame Charge")
```

> Worker Sandra is about to send out Drilbur.  
> Will you switch your Pokémon?  
> Worker Sandra sent out Drilbur!  
> Dash used Flame Charge!  
> Dash’s Speed rose!  
> The opposing Drilbur used Scratch!  

### Turn 346 · 02:05:02

I'll finish Drilbur with Quick Attack.  
```python
move("Quick Attack")
```

> Dash used Quick Attack!  
> The opposing Drilbur fainted!  
> Your Pokémon gained Exp. Points!  
> Dash grew to Lv. 20!  
> You defeated Worker Sandra!  
> Your Pokémon... I want to scout them!  
> You got 1,500 for winning!  

### Turn 347 · 02:05:35

I'll cross the bridge along its right side to avoid the Woobat.  
```python
pad([[62,[0,1]],[45,[-0.2,1]],[80,[0,1]]])
```

> You encountered a wild Rolycoly!  

### Turn 348 · 02:05:50

I'll run from Rolycoly and continue across the bridge.  
```python
battle_wait()
pick("Run")
wait(110)
stick(0,1,96)
```

> I know you can do it!  
> You got away safely!  
> You encountered a wild Diglett!  

### Turn 349 · 02:06:05

I'll use Flame Charge on Diglett rather than risk getting stuck in Arena Trap.  
```python
battle_wait()
move("Flame Charge")
```

> I know you can do it!  
> Dash used Flame Charge!  
> The wild Diglett fainted!  
> Your Pokémon gained Exp. Points!  

### Turn 350 · 02:06:28

I'll continue forward to find the next stretch of track.  
```python
stick(0,1,86)
```

### Turn 351 · 02:06:41

I'll turn left along the tracks, keeping close to the back wall.  
```python
stick(-1,0.05,154)
s=scene(320)
if s["outcome"]=="battle":
    battle_wait()
```

### Turn 352 · 02:06:51

I'll move around the supplies, then follow the tunnel toward Bede.  
```python
pad([[38,[1,-0.15]],[44,[0.48,1]],[167,[0,1]]])
s=scene(800)
if s["outcome"]=="battle":
    battle_wait()
```

> Coming this way?  
> I’d advise against it.  

### Turn 353 · 02:07:02

I'll advance Bede's warning and walk straight toward him to start the battle.  
```python
press("A")
s=scene(700)
if s["outcome"]=="quiet":
    stick(0,1,130)
    s=scene(900)
if s["outcome"]=="battle":
    battle_wait()
```

> from me and my Pokémon!  
> important than the Champion, right?  
> makes me more amazing than you!  
> pathetic you are and how strong I am.  
> You are challenged by Pokémon Trainer Bede!  
> Pokémon Trainer Bede sent out Solosis!  
> I know you can do it!  

### Turn 354 · 02:07:41

I'll use an X Attack to set up a Flame Charge sweep against Bede's team.  
```python
use_item("X Attack",None)
```

> A spray-type medicine for treating wounds. It can be used to restore 20 HP to a single Pokémon.  
> A device for catching wild Pokémon. It’s thrown like a ball at a Pokémon, comfortably encapsulating its target.  
> An item that sharply boosts the Attack stat of a Pokémon during a battle. It wears off once the Pokémon is withdrawn.  
> You used an X Attack.  
> Dash’s Attack rose sharply!  
> The opposing Solosis used Endeavor!  

### Turn 355 · 02:08:05

I'll take out Solosis with boosted Flame Charge before it can move again.  
```python
move("Flame Charge")
```

> Dash used Flame Charge!  
> Dash’s Speed rose!  
> The opposing Solosis fainted!  
> Your Pokémon gained Exp. Points!  
> Pokémon Trainer Bede is about to send out Gothita.  

### Turn 356 · 02:08:40

I'll keep Dash in and use Flame Charge on Gothita.  
```python
press("A")
press("B")
battle_wait()
move("Flame Charge")
```

> Pokémon Trainer Bede is about to send out Gothita.  
> Will you switch your Pokémon?  
> Pokémon Trainer Bede sent out Gothita!  
> Dash used Flame Charge!  
> Dash’s Speed rose!  
> The opposing Gothita fainted!  
> Your Pokémon gained Exp. Points!  
> Hazel grew to Lv. 14!  
> Pokémon Trainer Bede is about to send out Hatenna.  

### Turn 357 · 02:09:16

I'll finish Bede's team with another boosted Flame Charge against Hatenna.  
```python
press("A")
press("B")
battle_wait()
move("Flame Charge")
```

> Pokémon Trainer Bede is about to send out Hatenna.  
> Will you switch your Pokémon?  
> whatever. Let’s just get this over with.  
> Pokémon Trainer Bede sent out Hatenna!  
> Dash used Flame Charge!  
> The opposing Hatenna fainted!  
> Your Pokémon gained Exp. Points!  
> You defeated Pokémon Trainer Bede!  
> that hard anyway.  
> You got 1,920 for winning!  

### Turn 358 · 02:09:55

I'll finish Bede's dialogue and head for the daylight at the end of the mine.  
```python
s=scene(850)
if s["outcome"]=="quiet":
    stick(0,1,140)
```

> Well, that was unexpected.  
> I suppose you’re more able than I thought.  
> strategies now.  
> we face each other in an official match.  
> any more time on you.  
> Pass through Route 3 and beyond in order to reach Turffield next!  

### Turn 359 · 02:10:21

I'll talk to the healer outside the mine to restore the team before Route 4.  
```python
stick(-0.37,1,34)
press("A")
scene(650)
```

### Turn 360 · 02:10:30

I'll step closer to the healer, talk to her, then head down the road.  
```python
stick(0.32,1,12)
press("A")
s=scene(650)
if s["log"] and s["outcome"]=="quiet":
    pad([[43,[1,0.53]],[100,[0,1]]])
```

### Turn 361 · 02:10:41

I'll face left toward the healer and ask for treatment.  
```python
stick(-1,0.64,6)
press("A")
s=scene(650)
if s["log"] and s["outcome"]=="quiet":
    pad([[44,[1,0.45]],[98,[0,1]]])
```

> as a pop-up Pokémon Center service.  
> Not that we asked anyone if we could or should.  
> You’ve done a good job making it this far.  
> I’ll heal your team up for you!  
> on Route 4—and nearly to Turffield!  
> You’re almost there, Gym Challenger!  

### Turn 362 · 02:10:59

I'll stay on the central road and head downhill toward Turffield.  
```python
stick(-0.08,1,180)
```

### Turn 363 · 02:11:11

I'll circle around the low wall and get back onto the road to Turffield.  
```python
pad([[34,[0.12,-1]],[69,[1,0]],[110,[0.15,1]]])
scene(600)
```

### Turn 364 · 02:11:24

I'll approach the Electrike in the wheat for our Route 4 encounter.  
```python
stick(0.02,1,37)
battle_wait()
```

> I’m an Eevee! I’m full of possibilities!  
> You are challenged by Poké Kid Mia!  
> Poké Kid Mia sent out Eevee!  
> I know you can do it!  

### Turn 365 · 02:11:44

I'll use super-effective Double Kick against Mia's Eevee.  
```python
move("Double Kick")
```

> The opposing Eevee used Quick Attack!  
> Dash used Double Kick!  
> A critical hit!  
> It’s super effective!  
> The Pokémon was hit 2 times!  
> The opposing Eevee fainted!  

### Turn 366 · 02:12:12

I'll finish the trainer battle and check which wild Pokémon are still nearby.  
```python
battle_wait()
```

> Your Pokémon gained Exp. Points!  
> Vesper grew to Lv. 15!  
> Echo grew to Lv. 18!  
> Oak grew to Lv. 16!  
> You defeated Poké Kid Mia!  
> I’m an Eevee... I’m downhearted because I lost.  
> You got 720 for winning!  

### Turn 367 · 02:12:46

I'll head southwest out of the wheat and find the opening back to the main road.  
```python
stick(-0.81,-1,96)
```

> You encountered a wild Yamper!  

### Turn 368 · 02:12:56

I'll try a Poké Ball immediately to catch Yamper as our Electric-type teammate.  
```python
battle_wait()
press("X")
press("A")
wait(300)
battle_wait()
```

> I know you can do it!  
> A device for catching wild Pokémon. It’s thrown like a ball at a Pokémon, comfortably encapsulating its target.  
> You used a Poké Ball.  
> Yamper was caught!  
> Your Pokémon gained Exp. Points!  
> This Pokémon is very popular as a herding dog in the Galar region. As it runs, it generates electricity from the base of its tail.  

### Turn 369 · 02:13:32

I'll nickname Yamper Spark and add her to the party in place of Vesper.  
```python
press("A")
wait(30)
pick("Yes")
type_name("Spark")
wait(30)
pick("Add to your party")
wait(40)
```

> This Pokémon is very popular as a herding dog in the Galar region. As it runs, it generates electricity from the base of its tail.  
> Where do you want to send Spark to?  
> Please select a Pokémon to swap from your party.  

### Turn 370 · 02:13:56

I'll send Vesper to the Box, keeping Oak and Riff for Dark-type coverage.  
```python
press("A")
wait(40)
pick("Vesper")
wait(40)
scene(400)
```

> Please select a Pokémon to swap from your party.  
> and Vesper will be sent to a Box.  

### Turn 371 · 02:14:15

I'll head through the gap in the stone wall and turn toward the main road.  
```python
pad([[37,[1,-0.52]],[37,[0,-1]],[78,[-1,0.03]]])
```

> You encountered a wild Electrike!  

### Turn 372 · 02:14:29

I'll flee from Electrike and get out of the wheat.  
```python
battle_wait()
pick("Run")
wait(110)
pad([[36,[1,-0.55]],[37,[0,-1]]])
```

> I know you can do it!  
> You got away safely!  

### Turn 373 · 02:14:46

I'll follow the wall west to the opening, then step south onto the road.  
```python
pad([[80,[-1,0.07]],[38,[0,-1]],[50,[-1,0]]])
```

### Turn 374 · 02:14:58

I'll pick up the sparkle beside me and retrace the wall to the opening on the right.  
```python
stick(1,0.45,7)
press("A")
scene(240)
stick(1,-0.1,60)
```

### Turn 375 · 02:15:08

I'll align with the gap, walk through it, and turn left toward Turffield.  
```python
pad([[21,[1,0]],[41,[0,-1]],[86,[-1,0]]])
```

### Turn 376 · 02:15:20

I'll run from this Yamper and check where we stopped relative to the opening.  
```python
battle_wait()
pick("Run")
wait(120)
```

> I know you can do it!  
> You got away safely!  

### Turn 377 · 02:15:32

I'll use position feedback to guide us through the gap near x=11,000.  
```python
walk_path([[11020,10250],[11020,11180],[9390,11300]],tol=65)
```

### Turn 378 · 02:16:17

I’ll run from Electrike and head through the gap back to the main road.  
```python
pick("Run")
wait(110)
s=screen()
if s.get("pos",[0])[0]>0:
    walk_path([[11020,10350],[11020,11200],[9390,11300]],tol=65)
```

> You got away safely!  

### Turn 379 · 02:16:30

I’ll steer diagonally toward the opening, then turn west once clear of the wall.  
```python
pad([[30,[1,-0.46]],[37,[0,-1]],[83,[-1,0]]])
```

> You encountered a wild Electrike!  
> I know you can do it!  

### Turn 380 · 02:16:36

I’ll flee again and move straight for the opening before another wild Pokémon catches up.  
```python
pick("Run")
wait(105)
pad([[33,[1,-0.46]],[38,[0,-1]],[80,[-1,0]]])
```

> You got away safely!  

### Turn 381 · 02:16:49

I’ll follow the road north between the stone walls toward Turffield.  
```python
walk_path([[9100,10780],[9000,9670],[9100,7800],[9050,5400]],tol=100)
```

### Turn 382 · 02:17:00

I’ll clear the left wall’s corner to the right, then continue up the road.  
```python
pad([[26,[1,0]],[45,[0.26,1]],[93,[0,1]]])
```

> Where do you think you’re going?!  

### Turn 383 · 02:17:05

I’ll advance the runaway Wooloo scene and meet Milo.  
```python
scene()
```

> Where do you think you’re going?!  
> Wooloo crashed into you and stopped!  
> My... Are you OK? You took that Tackle head on...  

### Turn 384 · 02:17:29

I’ll confirm I’m a Gym Challenger and hear what Milo has to say.  
```python
pick("Yes, indeed!")
scene()
```

> Ahhh, I thought so.  
> I saw you at the opening ceremony.  
> Champion-endorsed Gym Challengers are...  
> Let me find out at the Gym Stadium!  
> right into my stadium. See you there!  
> Come on now. Back to the stadium with you, too!  
> We can’t keep the Gym Challengers waiting!  

### Turn 385 · 02:17:56

I’ll run down the center of the road toward Turffield’s stadium.  
```python
walk_path([[9550,9800],[9530,8400],[9450,6000]],tol=100)
```

### Turn 386 · 02:18:05

I’ll approach Hop by the Pokémon Center and advance his dialogue.  
```python
go(9900,8000)
scene()
```

> Look! Just take a look at that, Ace!  
> That’s Turffield Stadium down there!  
> The Gym Leader just returned, too.  
> Milo’s his name.  
> But the place is jam-packed with challengers.  
> It’ll be ages before our turn comes up...  
> But Sonia was looking for you, Ace.  
> She wanted to ask you about something.  
> She tried asking me, but I had no idea.  
> She’s up on that what’s-her-face hill.  
> You know the one.  
> What? You don’t know the hill?  
> Well, have a look at your map if you’re not sure!  
> Oh! If it isn’t Sonia’s Yamper!  
> He’s a good boy. He’ll show you the way!  

### Turn 387 · 02:18:38

I’ll take the west path toward Sonia’s hill and look for the Leaf Stone along the way.  
```python
walk_path([[9400,8350],[6400,8350],[4550,8350]])
```

### Turn 388 · 02:18:48

I’ll follow Yamper west past the standing stones.  
```python
advance()
wait(60)
go(5100,8240)
```

### Turn 389 · 02:18:56

I’ll continue up the path to the left and check where it branches toward the stones.  
```python
stick(-1,0.68,88)
```

### Turn 390 · 02:19:03

I’ll check the side path beside the photographer for the hidden Leaf Stone.  
```python
advance()
wait(50)
stick(-0.5,1,28)
stick(1,-0.25,57)
```

### Turn 391 · 02:19:17

I’ll collect the visible item at the end of the spur and check for nearby sparkles.  
```python
stick(-0.66,1,23)
stick(0,1,52)
press("A")
```ul2.moderation.end_turn?["analysis"]<|im_sep|>analysis<|im_sep|>4544 tokens? no.

### Turn 392 · 02:19:26

I’ll turn back toward the item ball and pick it up.  
```python
stick(-0.85,-0.6,6)
press("A")
advance()
```

### Turn 393 · 02:19:32

I’ll face down and slightly right to reach the ball.  
```python
stick(0.32,-1,3)
press("A")
wait(35)
advance()
```

### Turn 394 · 02:19:41

I’ll return to the junction and look for a sparkle at the base of the nearer stones.  
```python
go(6210,7310)
press("A")
film(90)
``` end of message

### Turn 395 · 02:21:33

I’ll search the ground directly in front of the stone arch.  
```python
pad([[8,[1,-0.68]],[2,[1,-0.68],"A"],[10,[1,-0.68]],[2,[1,-0.68],"A"]])
wait(25)
press("A")
wait(30)
```

### Turn 396 · 02:21:43

I’ll return to the uphill path and follow Yamper toward the overlook.  
```python
walk_path([[6020,7160],[5520,7540],[4750,6900],[3950,6350]],tol=85)
```

### Turn 397 · 02:21:51

I’ll take the left turn and climb toward Sonia.  
```python
pad([[10,[0,-1]],[37,[-1,0]],[75,[-0.37,1]]])
```

### Turn 398 · 02:21:58

I’ll walk straight up to Sonia and hear about the hillside carving.  
```python
stick(0,1,105)
scene()
```

> So, that geoglyph...  
> What do you think of it?  

### Turn 399 · 02:22:15

I’ll advance Sonia’s question and check the possible interpretations.  
```python
advance()
```

> So, that geoglyph...  
> What do you think of it?  

### Turn 400 · 02:22:22

I’ll suggest the geoglyph depicts the Darkest Day and finish the conversation.  
```python
pick("The Darkest Day?")
scene()
```

> So, that geoglyph...  
> What do you think of it?  
> Right perceptive of you.  
> storm has mostly disappeared.  
> the Galar region. Giant Pokémon ran rampant...  
> What connection does it have to Dynamax?  
> into that... Gran sure gives me a lot to do.  
> Thanks for your thoughts on the matter!  
> As thanks, I’ll give you a League Card.  
> You got Milo’s League Card!  
> You put the League Card in your album.  
> Bug-type moves.  
> Pokémon weren’t in fighting form!  
> A medicine that can be used to revive a single Pokémon that has fainted. It also restores half of the Pokémon’s max HP.  
> and battle yourself silly!  

### Turn 401 · 02:23:07

I’ll head back down the hill to check the other side of the path for the Leaf Stone.  
```python
advance()
wait(45)
walk_path([[4780,7200],[5600,7580],[6020,7910],[6790,8340]],tol=115)
```

> and battle yourself silly!  

### Turn 402 · 02:23:16

I’ll dismiss Sonia’s final message and retrace my route to the junction.  
```python
scene()
walk_path([[4780,7200],[5600,7580],[6020,7910],[6790,8340]],tol=115)
```

> and battle yourself silly!  

### Turn 403 · 02:23:27

I’ll run back down the hill past the photographer.  
```python
walk_path([[4780,7200],[5600,7580],[6020,7910],[6790,8340]],tol=115)
```

### Turn 404 · 02:23:33

I’ll steer downhill through the arch and watch for the next fork.  
```python
pad([[49,[0,-1]],[60,[0.43,-1]]])
film(100)
```

> More people are coming to see the geoglyph these days.  

### Turn 405 · 02:23:41

I’ll explore the opposite branch just uphill from the photographer.  
```python
pad([[26,[-0.46,1]],[58,[-1,-0.08]]])
```

### Turn 406 · 02:23:51

I’ll turn down the spur behind me and check its end for a hidden item.  
```python
stick(1,-0.7,51)
film(65)
``` decision inert]serial-next/user naw public? override? No.

### Turn 407 · 02:23:57

I’ll pick up the sparkling item by the rope fence.  
```python
press("A")
wait(35)
advance()
```

> A peculiar stone that can make certain species of Pokémon evolve. It has an unmistakable leaf pattern.  

### Turn 408 · 02:24:08

I’ll use the Leaf Stone on Oak to evolve her into Shiftry.  
```python
use_item("Leaf Stone","Oak")
```

> Take the next step in your Gym Challenge by heading to Turffield Stadium!  
> A spray-type medicine for treating wounds. It can be used to restore 20 HP to a single Pokémon.  
> A device for catching wild Pokémon. It’s thrown like a ball at a Pokémon, comfortably encapsulating its target.  
> An item that sharply boosts the Attack stat of a Pokémon during a battle. It wears off once the Pokémon is withdrawn.  
> A Berry to be consumed by Pokémon. If a Pokémon holds one, it can recover from paralysis on its own in battle.  
> A candy that is packed with energy. When consumed, it will raise the Dynamax Level of a single Pokémon by one. A higher level means higher HP when Dynamaxed.  
> An item to be held by a Pokémon. A Pokémon holding this peculiar stone is prevented from evolving.  
> A peculiar stone that can make certain species of Pokémon evolve. It has an unmistakable leaf pattern.  
> Which Pokémon will you use it on?  
> Oak is evolving!  

### Turn 409 · 02:24:47

I’ll let Oak’s evolution finish and check for any new move.  
```python
press("A")
wait(300)
wait(110)
advance()
```

> Oak is evolving!  

### Turn 410 · 02:24:54

I’ll check the evolution result and advance the confirmation.  
```python
scene()
```

> A Pokémon that was feared as a forest guardian. It can read the foe’s mind and take preemptive action.  

### Turn 411 · 02:25:15

I’ll close Shiftry’s Pokédex entry and check whether Oak wants to learn a move.  
```python
press("A")
wait(55)
advance()
```

> A Pokémon that was feared as a forest guardian. It can read the foe’s mind and take preemptive action.  
> the move Leaf Tornado.  
> replaced with Leaf Tornado?  

### Turn 412 · 02:25:25

I’ll skip Leaf Tornado in favor of teaching Oak stronger physical moves at the Pokémon Center.  
```python
pick("Keep old moves")
wait(25)
advance()
wait(45)
press("B")
press("B")
```

> replaced with Leaf Tornado?  
> An item to be held by a Pokémon. A Pokémon holding this peculiar stone is prevented from evolving.  
> Take the next step in your Gym Challenge by heading to Turffield Stadium!  

### Turn 413 · 02:25:37

I’ll leave the menu, rejoin the main path, and head east toward the stadium.  
```python
press("B")
wait(25)
pad([[19,[-0.72,1]],[38,[1,0.25]],[78,[0.87,-1]]])
```

> Take the next step in your Gym Challenge by heading to Turffield Stadium!  
> There’s a thunderstorm somewhere in the Wild Area!  
> More people are coming to see the geoglyph these days.  

### Turn 414 · 02:25:48

Dash is healthy enough for Milo’s Grass types, so I’ll head straight to the stadium.  
```python
walk_path([[8020,8430],[9660,8350],[9660,5200],[9660,3200]],tol=110)
```

### Turn 415 · 02:25:55

I’ll run east to the crossing and turn north for the stadium entrance.  
```python
walk_path([[9650,8300],[9650,5700],[9650,3150]],tol=110,skip=True)
```

### Turn 416 · 02:26:07

I’ll hear Hop’s update and enter Turffield Stadium.  
```python
scene()
stick(0,1,90)
wait(50)
```

> Take a look at this, Ace!  
> I got it in one try!  
> comes to wrangling Wooloo...  
> I’ve had plenty of practice at it, after all!  
> But I’m sure you can win this one, too.  
> After all, you are my rival!  

### Turn 417 · 02:26:28

I’ll go straight to the attendant and register for the Gym Mission.  
```python
stick(0,1,68)
press("A")
scene()
```

### Turn 418 · 02:26:35

I’ll step closer and ask to start the challenge.  
```python
stick(0,1,27)
press("A")
advance()
```

> Allow me to help you through your registration.  
> about the Gym Challenge?  

### Turn 419 · 02:26:45

I’ll finish the Gym Challenge briefing and confirm I’m ready if prompted.  
```python
r=scene()
if r["state"].get("cursor",[""])[0] in ["Yes","I am!","I'm ready!","I’m ready!"]:
    pick(r["state"]["cursor"][0])
    scene()
```

> and gather eight Gym Badges!  

### Turn 420 · 02:26:54

I’ll confirm I understand and accept the Gym Mission.  
```python
pick("Got it!")
r=scene()
if r["outcome"]=="choice":
    c=r["state"]["cursor"][0]
    if c in ["Yes","I am!","I’m ready!","Ready!","Let’s do it!","Of course!"]:
        pick(c)
        scene()
```

> and gather eight Gym Badges!  
> So, would you like to attempt the Gym mission?  
> please change into your uniform!  
> Then let the Gym mission begin!  
> Give it your best shot!  

### Turn 421 · 02:27:20

I’ll wait for the mission area to load and advance the Wooloo herding instructions.  
```python
wait(100)
scene()
```

### Turn 422 · 02:27:33

I’ll advance the guide’s explanation once the camera tour ends.  
```python
wait(160)
scene()
```

> To chase our unruly Wooloo!  
> straw over there!  
> Oh, by the way, you can call me Dan.  
> the results of battles to the League HQ.  
> Now, let the Gym mission begin!  

### Turn 423 · 02:28:00

I’ll run straight up the middle behind the flock to drive all 20 Wooloo toward the first barrier.  
```python
stick(0,1,180)
```

### Turn 424 · 02:28:10

I’ll check the count and look back for any Wooloo that fell behind.  
```python
wait(50)
stick(0,-1,72)
film(120)
``` highlight?

### Turn 425 · 02:28:19

I’ll circle behind the left group and move slowly enough to keep them ahead of me.  
```python
pad([[48,[0,-1]],[82,[-1,0]],[105,[0,0.55]]])
film(110)
```

### Turn 426 · 02:28:28

I’ll follow the left fence forward so it funnels the remaining Wooloo onto the mat.  
```python
pad([[62,[0,1]],[40,[0.5,1]]])
```

### Turn 427 · 02:28:37

I’ll loop behind the right group and use the fence to guide them toward the other ten.  
```python
pad([[32,[-0.25,-1]],[117,[0,-1]],[114,[1,0]]])
```

### Turn 428 · 02:28:48

I’ll approach just inside the right fence and pause between pushes so the Wooloo can roll ahead.  
```python
stick(-0.23,1,44)
wait(34)
stick(0,1,43)
wait(35)
stick(0,1,41)
wait(30)
```

### Turn 429 · 02:29:00

I’ll let the flock break through, then line up behind them for the next stretch.  
```python
wait(145)
stick(-0.56,1,60)
```

### Turn 430 · 02:29:13

I’ll move behind the flock on the left and herd them along the fence, away from Yamper.  
```python
pad([[48,[-1,0]],[82,[0,0.57]]])
film(95)
```

### Turn 431 · 02:29:22

I’ll line up with the flock’s center and keep a steady walking pace toward the second barrier.  
```python
pad([[43,[1,0.42]],[173,[0,0.52]]])
```

### Turn 432 · 02:29:33

I’ll check where the Wooloo landed and whether the second gate is open.  
```python
wait(75)
screen()
``` io modelgoogle-persona-5-6b-factored-128k-final-lora:... (removed)

### Turn 433 · 02:29:40

I’ll run through the open gate and stop short of the next flock.  
```python
pad([[43,[0.71,1]],[128,[0,1]]])
```

> send you packing. It’s my job.  

### Turn 434 · 02:29:49

I’ll take on the Gym Trainer with Dash’s Charcoal-boosted Flame Charge.  
```python
press("A")
battle_wait()
move("Flame Charge")
```

> send you packing. It’s my job.  
> You are challenged by Gym Trainer Samuel!  
> Gym Trainer Samuel sent out Gossifleur!  
> I know you can do it!  
> Dash used Flame Charge!  
> It’s super effective!  
> The opposing Gossifleur fainted!  
> Your Pokémon gained Exp. Points!  
> Riff grew to Lv. 16!  
> You defeated Gym Trainer Samuel!  
> Pokémon are in perfect sync with each other!  
> You got 1,536 for winning!  

### Turn 435 · 02:30:38

I’ll head north at a controlled pace to gather the flock for the third gate.  
```python
pad([[38,[0,1]],[99,[0,0.53]]])
```

### Turn 436 · 02:30:47

I’ll line up behind the flock and walk them between the hedges.  
```python
pad([[12,[0.78,0.6]],[270,[0,0.53]]])
film(130)
```

### Turn 437 · 02:31:01

I’ll double back along the left edge to get behind the Wooloo that Yamper scattered.  
```python
pad([[19,[-1,0]],[132,[0,-1]]])
film(125)
```

### Turn 438 · 02:31:11

I’ll take the right lane behind the flock, keeping the hedge between us and Yamper.  
```python
pad([[66,[1,-0.12]],[195,[0,0.6]]])
```

### Turn 439 · 02:31:23

I’ll keep to the right fence and push the flock past the trainer toward the gate.  
```python
pad([[270,[0,0.6]]])
if screen().get("next_page"):
    press("A")
    battle_wait()
    move("Flame Charge")
```

> moves with all their strength and feel great.  
> You are challenged by Gym Trainer Mark!  
> Gym Trainer Mark sent out Budew!  
> I know you can do it!  
> Dash used Flame Charge!  
> It’s super effective!  
> Dash’s Speed rose!  
> The opposing Budew fainted!  
> Your Pokémon gained Exp. Points!  
> Dash grew to Lv. 21!  
> Gym Trainer Mark is about to send out Oddish.  

### Turn 440 · 02:32:09

I’ll keep Dash in and use Flame Charge against Oddish.  
```python
press("A")
press("B")
battle_wait()
move("Flame Charge")
```

> Gym Trainer Mark is about to send out Oddish.  
> Will you switch your Pokémon?  
> Gym Trainer Mark sent out Oddish!  
> Dash used Flame Charge!  
> It’s super effective!  
> The opposing Oddish fainted!  
> Your Pokémon gained Exp. Points!  
> Hazel grew to Lv. 15!  
> the move Stockpile.  
> replaced with Stockpile?  

### Turn 441 · 02:32:50

I’ll decline Stockpile and its related moves for Hazel and finish the battle.  
```python
for i in range(3):
    s=screen()
    if not any(t[0]=="Keep old moves" for t in s.get("text",[])) or not any(any(n in t[0] for n in ["Stockpile","Spit Up","Swallow"]) for t in s["text"]):
        break
    press("B")
    battle_wait()
```

> replaced with Stockpile?  

### Turn 442 · 02:33:05

I’ll explicitly select “Keep old moves” for Hazel’s Stockpile set.  
```python
for i in range(3):
    pick("Keep old moves")
    s=battle_wait()["state"]
    if not any(any(n in t[0] for n in ["Spit Up","Swallow"]) for t in s.get("text",[])):
        break
```

> the move Swallow.  
> replaced with Swallow?  
> the move Spit Up.  
> replaced with Spit Up?  
> You defeated Gym Trainer Mark!  
> I’ll give a “bow wark” instead of Yamper!  
> You got 1,632 for winning!  

### Turn 443 · 02:33:37

I’ll continue up the right lane now that Mark and his Yamper are out of the way.  
```python
pad([[248,[0,0.62]]])
film(140)
```

### Turn 444 · 02:33:47

I’ll swing back behind the main group and push them toward the two already on the mat.  
```python
pad([[76,[0.19,-1]],[50,[-1,0]],[25,[0,0.6]]])
```

### Turn 445 · 02:33:57

I’ll angle left to catch the flock against the fence and funnel them onto the mat.  
```python
pad([[34,[-0.78,1]],[116,[0,0.65]]])
```

### Turn 446 · 02:34:05

I’ll pass through the third gate and approach the last flock from slightly left of center to steer them right.  
```python
pad([[93,[0,1]],[74,[0,0.52]]])
```

### Turn 447 · 02:34:14

I’ll guide the flock around the right side of the central hedges.  
```python
pad([[94,[0.13,0.58]],[44,[0.42,0.43]]])
```

### Turn 448 · 02:34:23

I’ll check the right fence and circle back to locate the scattered Wooloo.  
```python
pad([[60,[1,-0.4]],[85,[0,-1]]])
film()
```

### Turn 449 · 02:34:34

I’ll challenge the last trainer first so the two Yamper stop scattering the flock.  
```python
pad([[90,[-0.26,1]],[139,[0,1]],[50,[-1,1]]])
```

### Turn 450 · 02:34:45

I’ll turn south and intercept the trainer near the hedges.  
```python
stick(0,-1,91)
film()
if screen().get("next_page"):
    press("A")
    battle_wait()
    move("Flame Charge")
```

> The Gym Leader lies just ahead of you!  
> But that doesn’t mean you’ll be reaching him.  
> You are challenged by Gym Trainer Leah!  
> Gym Trainer Leah sent out Bounsweet!  
> I know you can do it!  
> Dash used Flame Charge!  
> It’s super effective!  
> Dash’s Speed rose!  
> The opposing Bounsweet fainted!  
> Your Pokémon gained Exp. Points!  
> Gym Trainer Leah is about to send out Oddish.  

### Turn 451 · 02:35:27

I’ll leave Dash in to finish Leah’s Oddish with Flame Charge.  
```python
press("A")
press("B")
battle_wait()
move("Flame Charge")
```

> Gym Trainer Leah is about to send out Oddish.  
> Will you switch your Pokémon?  
> Gym Trainer Leah sent out Oddish!  
> Dash used Flame Charge!  
> It’s super effective!  
> The opposing Oddish fainted!  
> Your Pokémon gained Exp. Points!  
> Spark grew to Lv. 15!  
> replaced with Roar?  

### Turn 452 · 02:36:05

I’ll decline Roar for Spark and return down the left lane to get behind the flock.  
```python
pick("Keep old moves")
r=battle_wait()
if r["outcome"]=="field":
    wait(35)
    pad([[42,[-1,-0.1]],[100,[0,-1]],[30,[-1,-1]],[97,[0,-1]]])
```

> You defeated Gym Trainer Leah!  
> strong challenger...  
> You got 1,632 for winning!  

### Turn 453 · 02:36:29

I’ll circle south of the flock and steer them up the far right fence.  
```python
pad([[41,[1,-1]],[61,[1,0]],[96,[0,0.6]]])
film(115)
```

### Turn 454 · 02:36:41

I’ll come in from the right to send the main flock left around the center hedge.  
```python
pad([[29,[-1,0.23]],[109,[-0.27,0.55]]])
```

### Turn 455 · 02:36:50

The flock has taken the right lane, so I’ll move across behind them and follow them north.  
```python
pad([[42,[1,0]],[230,[0,0.66]]])
film(170)
```

### Turn 456 · 02:37:03

I’ll guide the main flock onto the mat and check how many stragglers remain.  
```python
stick(0,0.68,102)
wait(45)
```otransipke to=none code? has_extra=foo
statutory 
 end_turn_error
Please respond with a brief reasoning sentence and one Python code block. Do not call tools.

### Turn 457 · 02:37:16

I’ll run back down the right lane for the lone Wooloo near the previous gate.  
```python
stick(0,-1,180)
stick(0,-1,135)
film()
```

### Turn 458 · 02:37:46

I’ll get behind the last Wooloo and drive it up the left side.  
```python
pad([[69,[-1,0]],[172,[0,0.65]]])
film(120)
``` end

### Turn 459 · 02:38:12

I’ll back up and realign with the Wooloo that rolled right toward the middle hedge.  
```python
pad([[64,[0,-1]],[42,[1,0]]])
```

### Turn 460 · 02:38:21

I’ll angle the Wooloo left of the hedge and follow it up the inside lane.  
```python
pad([[45,[-0.16,0.65]],[22,[-1,0.32]],[172,[0,0.65]]])
film()
```

### Turn 461 · 02:38:31

I’ll go back to the gap between hedges and push the straggler out to the right.  
```python
pad([[71,[0,-1]],[34,[1,0]]])
film()
```

### Turn 462 · 02:38:40

I’ll follow the last Wooloo up the right fence toward the final gate.  
```python
pad([[22,[0.95,0.4]],[274,[0,0.66]]])
film(155)
```

### Turn 463 · 02:38:53

With all 20 Wooloo through, I’ll head up the center toward Milo’s arena.  
```python
wait(95)
pad([[41,[-1,1]],[183,[0,1]]])
```

### Turn 464 · 02:39:07

I’ll sidestep left onto the green walkway and climb the stairs.  
```python
pad([[21,[-1,0]],[200,[0,1]]])
scene()
```

> Gym mission cleared!  

### Turn 465 · 02:39:28

I’ll run down the tunnel and advance Milo’s introduction to start the first Gym battle.  
```python
stick(0,1,180)
scene()
```

### Turn 466 · 02:39:49

I’ll finish the introductions and get Dash ready to Dynamax against Milo.  
```python
scene()
battle_wait()
```

> lot of challengers.  
> This is gonna be a doozy of a battle!  
> if I want to win!  
> You are challenged by Gym Leader Milo!  
> Gym Leader Milo sent out Gossifleur!  
> I know you can do it!  

### Turn 467 · 02:40:35

I’ll Dynamax Dash and use Max Flare to knock out Gossifleur and set up sunlight for Eldegoss.  
```python
press("B")
wait(20)
max_move("Flame Charge")
```

### Turn 468 · 02:41:01

I’ll watch Max Flare resolve and check for the next battle decision.  
```python
battle_wait()
```

> Dash used Max Flare!  
> It’s super effective!  
> The sunlight turned harsh!  
> The opposing Gossifleur fainted!  

### Turn 469 · 02:41:29

I’ll keep Dash in against Eldegoss and use the sunlight-boosted physical Max Flare.  
```python
r=battle_wait()
if any("about to send out" in t[0] for t in r["state"].get("text",[])):
    press("A")
    press("B")
    r=battle_wait()
if r["outcome"]=="commands":
    max_move("Flame Charge",2)
```

> Your Pokémon gained Exp. Points!  
> Oak grew to Lv. 17!  
> Gym Leader Milo is about to send out Eldegoss.  

### Turn 470 · 02:41:47

I’ll decline the switch and hit Eldegoss with Max Flare from slot two.  
```python
press("A")
press("B")
battle_wait()
max_move("Flame Charge",2)
```

> Gym Leader Milo is about to send out Eldegoss.  
> Will you switch your Pokémon?  
> easy! We’re tough as weeds!  
> Gym Leader Milo sent out Eldegoss!  
> to be uprooted!  

### Turn 471 · 02:42:27

I’ll follow the Dynamax exchange through to the next decision.  
```python
for i in range(4):
    r=battle_wait()
    if r["outcome"]!="quiet":
        break
```

> Dash used Max Flare!  
> It’s super effective!  
> The opposing Eldegoss fainted!  
> Your Pokémon gained Exp. Points!  
> Dash grew to Lv. 22!  
> Hazel grew to Lv. 16!  
> Echo grew to Lv. 19!  
> Riff grew to Lv. 17!  
> You defeated Gym Leader Milo!  
> The power of Grass has wilted...  
> What an incredible Gym Challenger!  
> You got 3,200 for winning!  

**Grass Badge**

