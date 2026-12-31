# Claude Opus 5.6: start

### Turn 1 · 00:00:06

English is already highlighted, so I'll confirm it and see what comes next.

```python
print(press("A"))
print(wait(30))
print(screen())
```

### Turn 2 · 00:00:13

I'll take the first photo and continue to the name entry.

```python
print(press("A"))
print(wait(30))
s=screen()
print(s)
```

### Turn 3 · 00:00:19

The keyboard is open, so I'll enter my name and follow the opening scene.

```python
print(type_name("Claude"))
print(scene())
```

> You can’t change languages after starting your game!  

### Turn 4 · 00:00:23

The details are right, so I'll confirm and follow the opening scene.

```python
print(press("A"))
print(wait(60))
print(scene())
print(film())
```

> You can’t change languages after starting your game!  
> Registration complete!  
> Your progress in this game will automatically be saved with the autosave function.  

### Turn 5 · 00:00:40

The opening stadium broadcast is playing, so I'll keep following the scene until I have control.

```python
for i in range(8):
    r=scene(3000)
    print(r["outcome"],r["frames"],r["log"])
    if r["outcome"]!="quiet": break
```

> Welcome, one and all!  
> Welcome to the wonderful world of Pokémon!  
> with thriving nature...  
> we share our lives!  
> As you know, our society is able to thrive...  
> that we call Pokémon.  
> in the sky, and even with us in our towns!  

### Turn 6 · 00:01:09

Rose is mid-speech, so I'll loop through quiet gaps and stalled pages until something needs a decision.

```python
for i in range(25):
    r=scene(3000)
    print(r["outcome"],r["frames"],r["log"][-2:])
    if r["outcome"] not in("quiet","text"): break
    if r["outcome"]=="text":
        try: print(press("A"))
        except Exception as e: print(e)
```

> in the sky, and even with us in our towns!  
> Pokémon to do battle and compete...  
> we call Pokémon Trainers!  
> me to introduce myself.  
> My name is Rose, and it is a pleasure to be here.  
> Pokémon Trainer, your undefeated Champion...  
> It’s time for Champion Leon’s exhibition match!  

### Turn 7 · 00:01:39

Repeated scene calls return at once during silence, so I'll put waits between them while Leon's exhibition match plays.

```python
for i in range(20):
    r=scene(3000)
    print(r["outcome"],r["frames"],r["log"][-2:])
    st=r["state"]
    if r["outcome"] not in("quiet","text"): break
    if st.get("pos") and st["pos"]!=[0,0,0]: break
    wait(150)
```

> is about to end—when I beat you here today!  
> You know I don’t lose battles, Raihan!  

### Turn 8 · 00:02:37

We're in the living room now, but Hop should still be about to walk in, so I'll keep following the scene.

```python
for i in range(8):
    r=scene(3000)
    print(r["outcome"],r["frames"],r["log"])
    if r["outcome"] not in("quiet","text"): break
    if i>1 and not r["log"] and r["frames"]<30: break
    wait(60)
print(film())
```

> Oh! That your flash new phone, Claude?  
> Were you watching Lee’s exhibition match on it?  
> But you can’t cheer him on with your hands full!  
> would be with his famous Charizard pose!  
> Hop! Didn’t expect to see you here today, dear.  
> Isn’t this the big day?  
> Never mind watching the match now!  
> I’ve got it recording at home anyway.  
> I record all my brother’s matches.  
> Come with me, Claude!  
> He should be here any minute!  
> so I wouldn’t forget that Bag if I were you!  
> Now I’ve got to run! See you at mine later!  

### Turn 9 · 00:03:14

Hop has left and I need my Bag before going outside, so I'll check that I can move and look at the room's exits.

```python
print(stick(0,-1,20))
s=screen()
print(s)
```

### Turn 10 · 00:03:18

I'm standing now, so I'll set the options first (fast text, skip movies) by opening the menu.

```python
print(press("X"))
print(wait(20))
print(screen())
print(film())
```

> Sure you haven’t forgotten anything you might need before you set out?  

### Turn 11 · 00:03:23

The menu is up, so I'll go two icons right to Options and open it.

```python
print(press("RIGHT"))
print(press("RIGHT"))
print(press("A"))
print(wait(30))
```

> Sure you haven’t forgotten anything you might need before you set out?  
> speeds to control how quickly messages appear.  

### Turn 12 · 00:03:35

First I'll set Text Speed to Fast, then press UP to wrap to the bottom of the list, where Skip Movies should be.

```python
print(press("RIGHT"))
print(press("UP"))
print(wait(20))
```

> speeds to control how quickly messages appear.  
> You can choose whether you wish to skip movies.  

### Turn 13 · 00:03:43

Skip Movies is off, so I'll turn it on with LEFT and close the options with B.

```python
print(press("LEFT"))
print(press("B"))
print(wait(20))
print(film())
```

> You can choose whether you wish to skip movies.  
> Would like to save these settings?  

### Turn 14 · 00:03:51

Skip Movies now shows On, so I'll save the settings, close the menu and check the room.

```python
print(pick("Yes"))
print(wait(30))
for i in range(3):
    s=screen()
    if not s.get("text"): break
    press("B")
print(screen())
```

> Would like to save these settings?  
> are related to the story will also be skipped.  
> finished the story.  
> Are you OK with this setting?  

### Turn 15 · 00:04:04

Skipping movies is just what I want in a race, so I'll confirm it and back out to the room.

```python
print(pick("Yes")["outcome"])
wait(40)
for i in range(4):
    s=screen()
    if not s.get("text"): break
    print([t[0] for t in s["text"]][:4])
    press("B")
    wait(20)
print(screen())
```

> Are you OK with this setting?  
> Your settings have been saved.  
> Sure you haven’t forgotten anything you might need before you set out?  

### Turn 16 · 00:04:16

The settings are saved and I can move, so I'll walk south towards the rest of the house to look for my bedroom and the Bag.

```python
r=walk("south",distance=600)
print(r)
print(screen())
print(film())
```

### Turn 17 · 00:04:20

The living room opens into a hallway on the right, so I'll head east through it to find the bedroom.

```python
r=walk("east",distance=1200)
print(r)
print(screen())
print(film())
```

### Turn 18 · 00:04:23

The straight line passes a doorway, so I'll use the reachable point it suggested.

```python
r=go(1806,1062)
print(r)
print(screen())
print(film())
```

### Turn 19 · 00:04:28

The room past the kitchen has a TV and looks like my bedroom, so I'll carry on east and list what's there.

```python
r=walk("east",distance=900)
print(r)
s=screen()
print(s.get("candidates"),s.get("exits"),s.get("text"))
print(film())
```

### Turn 20 · 00:04:32

The Bag is standing at the foot of the bed, so I'll walk to it and pick it up.

```python
r=follow(307,197,147,238,talk=True)
print(r)
print(scene())
print(screen())
print(film())
```

### Turn 21 · 00:04:42

The Bag itself is solid and the nearest free spot is just west of it, so I'll go there, face east and press A.

```python
print(go(2094,1062)["outcome"])
print(stick(1,0,6))
print(press("A"))
r=scene()
print(r["outcome"],r["log"])
print(film())
```

### Turn 22 · 00:04:56

I stopped in the kitchen, well short of the Bag. My earlier path passed just behind it near (2390, 930), so I'll go there, face south and press A.

```python
print(go(2380,930)["outcome"])
print(stick(0,-1,8))
print(press("A"))
r=scene()
print(r["outcome"],r["log"])
print(film())
```

### Turn 23 · 00:05:16

The Bag is now right beside me on my right and slightly behind, so I'll step back north a little, turn east and press A.

```python
print(stick(0.5,1,5))
print(stick(1,0,6))
print(press("A"))
s=wait(30)
print(s)
r=scene()
print(r["outcome"],r["log"])
```

> You grabbed your dad’s old Bag!  

### Turn 24 · 00:05:33

I've got the Bag. Once this shot ends, I'll head back to the hallway and out over the red mat at the front door.

```python
r=scene()
print(r["outcome"],r["log"])
wait(30)
r=scene()
print(r["outcome"],r["log"])
print(go(1190,1062))
print(walk("south",distance=500))
wait(40)
print(screen())
print(film())
```

### Turn 25 · 00:05:38

An Adventure Guide page is open, so I'll close it with B and then head for the front door.

```python
print(press("B"))
wait(30)
r=scene()
print(r["outcome"],r["log"])
if r["outcome"]=="quiet":
    print(go(1190,1062))
    print(walk("south",distance=500))
    wait(40)
print(screen())
print(film())
```

### Turn 26 · 00:05:53

The red mat is just below and to the right of me, so I'll line up with it and walk straight down through the door.

```python
print(go(1200,1100)["outcome"])
print(stick(0,-1,40))
wait(40)
r=scene()
print(r["outcome"],r["log"])
print(screen())
print(film())
```

> Hop is waiting for you! Better head outside!  

### Turn 27 · 00:06:06

I'm outside in Postwick and that person down the path is probably Hop, so I'll go down the steps and talk to him.

```python
r=approach(0,talk=True)
print(r)
r=scene()
print(r["outcome"],r["log"])
print(screen())
```

### Turn 28 · 00:06:16

The camera was still settling when that walk was blocked, so I'll try the approach again now that the view is steady.

```python
r=approach(0,talk=True)
print(r)
r=scene()
print(r["outcome"],r["log"])
print(film())
```

### Turn 29 · 00:06:29

I'm partway down the steps, so I'll carry on to Hop, retrying if the route changes again.

```python
for i in range(4):
    r=approach(0,talk=True)
    print(r["outcome"],r["trail"][-1])
    s=screen()
    if s.get("text"): break
    if r["outcome"] not in("route changed","partway","blocked"): break
if screen().get("text"):
    r=scene(); print(r["outcome"],r["log"])
print(film())
```

> Hahaha! Have a look at you, Claude!  
> That old Bag looks like it could pull you over!  
> might bring, even if it’s as big as a Snorlax!  
> But what’s it doing there?  

### Turn 30 · 00:06:52

Hop is talking about the Wooloo at the gate, so I'll read on until I can move again.

```python
for i in range(4):
    r=scene()
    print(r["outcome"],r["frames"],r["log"])
    if r["outcome"] not in("quiet","text"): break
    if i and not r["log"]: break
    wait(30)
print(screen())
```

> Hey! You silly Wooloo! I see what you’re up to!  
> Don’t go using Tackle on the fencing!  
> Now, you listen!  
> No going past that fence! No!  
> in the Slumbering Weald!  
> Now that that’s taken care of...  
> How about it, Claude? Let’s race!  
> lugging about that big old Bag!  

### Turn 31 · 00:07:10

Hop has run off to his house, which is down the path to the right, so I'll follow the road east.

```python
print(go(19750,54640)["outcome"])
for i in range(3):
    r=walk("east",distance=3000)
    print(r["outcome"],r.get("why"),r.get("nearest"),r["trail"][-1] if r.get("trail") else None)
    if screen().get("text"): break
print(screen())
print(film())
```

### Turn 32 · 00:07:30

That's Hop's house with the pink door just to my left, so I'll go in.

```python
r=approach(20)
print(r["outcome"],r.get("trail",[None])[-1])
print(stick(0,1,30))
wait(40)
r=scene()
print(r["outcome"],r["log"])
print(screen())
print(film())
```

> Mum! Is he here?!  
> There you are at last, Hop!  
> Oh, and you’ve brought along Claude.  
> Yeah, yeah, but where’s Lee?  
> Have you got him crammed in a cupboard?  
> He’s still not here yet! For the hundredth time...  
> Honestly, Hop, you must learn some patience!  
> Then that’s where I’m going!  
> You know Lee is hopeless with directions.  
> I’ll make sure he doesn’t get lost on the way!  
> Yes, that probably is for the best...  
> You’ve got to come with, Claude.  
> You’ve still never met my big bro, right?  
> I’ll wait for you out on the route!  

### Turn 33 · 00:08:07

Next stop is Route 1 to join Hop, so I'll leave through the door I came in by and see what's around.

```python
r=approach(-1)
print(r["outcome"],r.get("trail",[None])[-1])
if screen().get("pos",[0])[0]<5000:
    print(stick(0,-1,40))
wait(50)
s=screen()
print(s)
print(film())
```

### Turn 34 · 00:08:15

The exit mat is further right, so I'll go round the shoes to it and then walk south out of the house.

```python
r=go(1290,960)
print(r["outcome"],r["trail"][-1])
print(stick(0,-1,45))
wait(50)
s=screen()
print(s)
print(film())
```

### Turn 35 · 00:08:26

Outside again. The lane past the battle court runs north towards Route 1, so I'll go back to the junction and take it north.

```python
r=go(22950,52750)
print(r["outcome"],r["trail"][-1])
for i in range(4):
    r=walk("north",distance=4000)
    print(r["outcome"],r.get("why"),r.get("nearest"),(r.get("trail") or [None])[-1])
    s=screen()
    if s.get("text") or r["outcome"]=="no path": break
print(s)
print(film())
```

> Let’s get a move on!  

### Turn 36 · 00:08:38

Hop is waiting on the lane, so I'll finish his dialogue and keep running north down Route 1 towards Wedgehurst.

```python
r=scene()
print(r["outcome"],r["log"])
for i in range(6):
    r=walk("north",distance=6000)
    s=screen()
    print(r["outcome"],r.get("why"),r.get("nearest"),(r.get("trail") or [None])[-1])
    if s.get("text"):
        r=scene(); print(r["outcome"],r["log"])
        if r["outcome"]!="quiet": break
    elif r["outcome"]=="no path": break
print(screen())
print(film())
```

> Only remember, Claude...  
> you walk through patches of tall grass.  
> battles against wild Pokémon, of course.  
> But not you, Claude!  
> So we’ll steer clear of the tall grass as we go.  

### Turn 37 · 00:09:20

Leon should be with that crowd outside Wedgehurst Station, so I'll walk up to them.

```python
r=walk("north",distance=1200)
print(r["outcome"],r.get("why"),r.get("nearest"),(r.get("trail") or [None])[-1])
wait(20)
for i in range(4):
    r=scene()
    print(r["outcome"],r["frames"],r["log"])
    if r["outcome"] not in("quiet","text") or not r["log"]: break
print(screen())
print(film())
```

### Turn 38 · 00:09:34

Leon's entrance is playing, so I'll follow it through to the end of his talk with Hop.

```python
for i in range(10):
    r=scene()
    print(r["outcome"],r["frames"],r["log"])
    if r["outcome"] not in("quiet","text"): break
    if i>3 and not r["log"] and r["frames"]>100: break
    wait(60)
print(film())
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
> You must be Claude—am I right?  
> I’ve heard loads about you from my little brother.  
> Champion—and a massive Charizard fan, too.  
> People call me the unbeatable Leon!  
> Come on, Lee! And you, Claude!  
> Bet I can beat the both of you back home!  
> Always wanting to be the best, isn’t he?  
> himself to become something truly special...  
> Well, everyone! I bid you farewell for today!  
> But don’t you fret...  
> Galar can have a champion time!  

### Turn 39 · 00:10:36

Leon and Hop are running back to Postwick, so I'll follow them south along Route 1 to Hop's house.

```python
wait(60)
def run(d,dist,n=6):
    for i in range(n):
        r=walk(d,distance=dist)
        s=screen()
        p=s.get("pos")
        print(r["outcome"],r.get("why"),r.get("nearest"),p,s.get("place"))
        if s.get("text"):
            t=[x[0] for x in s["text"]]
            if t in(["Route 1"],["Postwick"],["Wedgehurst"]): wait(30); continue
            q=scene(); print(q["outcome"],q["log"])
            if q["outcome"]!="quiet": return
        if r["outcome"] in("no path","arrived"): return
        if p and p[2]>52400: return
run("south",9000)
print(screen())
print(film())
```

### Turn 40 · 00:10:49

The game has taken us straight to Hop's garden for Leon's present, so I'll follow the scene to the starter choice.

```python
for i in range(10):
    r=scene()
    print(r["outcome"],r["frames"],r["log"])
    if r["outcome"] not in("quiet","text"): break
    if i>3 and not r["log"] and r["frames"]>100: break
    wait(60)
print(screen())
print(film())
```

> Come on, Lee! You promised us a present!  
> So out with it!  
> You brought Claude and me Pokémon.  
> You did, didn’t you? I know you must have!  
> The greatest gift from the greatest Champion...  
> It’s show time, everyone!  
> Go on—you pick first.  
> I’ve already got my Wooloo, after all.  

### Turn 41 · 00:11:07

I want Scorbunny, the white one in the middle: Fire is strong against the first Gym and against Rose's Steel team later. I'll walk over and choose it.

```python
r=approach(3,talk=True)
print(r["outcome"],r.get("trail",[None])[-1])
wait(20)
s=screen(); print(s)
if not s.get("text"):
    r=scene(); print(r["outcome"],r["log"])
print(film())
```

### Turn 42 · 00:11:18

I'm standing right next to Scorbunny, so I'll turn left to face it and press A.

```python
print(stick(-1,0,4))
print(press("A"))
s=wait(40)
print(s)
if s.get("next_page"):
    r=scene(); print(r["outcome"],r["log"],r["state"])
print(film())
```

### Turn 43 · 00:11:25

The camera is on Scorbunny, so I'll wait for the choice to appear and answer Yes.

```python
r=scene()
print(r["outcome"],r["log"],[t[0] for t in r["state"].get("text",[])])
if r["outcome"]=="choice":
    q=pick("Yes")
    print(q["outcome"])
    r=scene()
    print(r["outcome"],r["log"],[t[0] for t in r["state"].get("text",[])])
print(screen())
```

> Scorbunny is Fire type.  
> It’s filled to bursting with fiery passion!  
> You’re set on the Fire-type Pokémon Scorbunny?  
> You chose Scorbunny!  

### Turn 44 · 00:11:36

Scorbunny is mine and needs a nickname, so I'll call it Ember and go on with the scene.

```python
print(pick("Yes")["outcome"])
wait(20)
print(type_name("Ember"))
for i in range(8):
    r=scene()
    print(r["outcome"],r["frames"],r["log"],[t[0] for t in r["state"].get("text",[])])
    if r["outcome"] not in("quiet","text"): break
    if i>2 and not r["log"] and r["frames"]>100: break
    wait(60)
print(screen())
```

> So it’ll be Scorbunny for you?  
> Then I’ll go with...Grookey!  
> I’m aiming to be the next Champion, so be ready!  
> You and I’ll be doing some serious training!  

### Turn 45 · 00:12:06

Ember is on the team and Hop took Grookey, which my Fire type beats. I'll follow the scene on to the first battle.

```python
for i in range(12):
    r=scene()
    print(r["outcome"],r["frames"],r["log"],[t[0] for t in r["state"].get("text",[])])
    if r["outcome"] not in("quiet","text"): break
    if i>3 and not r["log"] and r["frames"]>100: break
    wait(60)
print(screen())
```

> I bet you will be, Hop.  
> you and Claude.  
> stronger together...to try to reach me!  
> And you’ll come with me!  
> Charizard will show you the ropes.  
> He’s strict—but real strong and real kind, too!  
> Bring along your Pokémon, and let’s all eat!  

### Turn 46 · 00:12:31

Dinner is starting and the scene is still running, so I'll keep going to the next morning.

```python
for i in range(12):
    r=scene()
    print(r["outcome"],r["frames"],r["log"],[t[0] for t in r["state"].get("text",[])])
    if r["outcome"] not in("quiet","text"): break
    if i>3 and not r["log"] and r["frames"]>100: break
    try: wait(90)
    except Exception as e: print(e)
print(screen())
```

### Turn 47 · 00:12:48

It's the next day, so I'll continue into the battle with Hop.

```python
for i in range(12):
    r=scene()
    print(r["outcome"],r["frames"],r["log"],[t[0] for t in r["state"].get("text",[])])
    if r["outcome"] not in("quiet","text"): break
    if i>3 and not r["log"] and r["frames"]>100: break
print(screen())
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

### Turn 48 · 00:13:13

Leon's asking whether I'm ready to battle Hop, so I'll say Yes and look at Ember's moves when the command screen opens.

```python
print(pick("Yes")["outcome"])
r=scene()
print(r["outcome"],r["log"],[t[0] for t in r["state"].get("text",[])])
b=battle_wait()
print(b)
print(moves())
```

> Believe in your partner Pokémon!  
> And care for them, too, with all your heart.  
> to choose the moves that suit your Pokémon.  
> battling with them!  
> Trainers alike? Then let’s do this!  
> I’ve watched every match that Lee’s ever had!  
> behind at home, too!  
> I know exactly what to do in order to win!  
> You are challenged by Pokémon Trainer Hop!  
> Pokémon Trainer Hop sent out Wooloo!  
> A Pokémon battle it is, then!  
> I’ve got two partners with me!  

### Turn 49 · 00:13:48

Ember's only attack is Tackle, so I'll keep using it until Wooloo is down or something changes.

```python
for i in range(6):
    r=move("Tackle")
    st=r.get("state",{})
    print(r.get("outcome"),r.get("messages"),st.get("hp_bar_percent"),[t[0] for t in st.get("text",[])][:12])
    if r.get("outcome")!="commands": break
```

> Ember used Tackle!  
> The opposing Wooloo used Tackle!  
> The opposing Wooloo fainted!  
> Your Pokémon gained Exp. Points!  
> Ember grew to Lv. 6!  
> Ember learned Ember!  
> It’s not over yet!  
> I’ve added another trusty ally to my team!  
> Pokémon Trainer Hop sent out Grookey!  
> The opposing Grookey used Scratch!  
> The opposing Grookey used Growl!  
> Ember’s Attack fell!  

### Turn 50 · 00:15:32

Ember has learned the move Ember, which is super effective on Grookey and should finish it, so I'll use it and play out the end of the battle.

```python
r=move("Ember")
st=r.get("state",{})
print(r.get("outcome"),st.get("hp_bar_percent"),[t[0] for t in st.get("text",[])][:12])
if r.get("outcome") not in("commands",):
    for i in range(6):
        q=scene()
        print(q["outcome"],q["frames"],q["log"],[t[0] for t in q["state"].get("text",[])])
        if q["outcome"] not in("quiet","text"): break
        if i>1 and not q["log"]: break
        wait(60)
```

> Ember used Ember!  
> It’s super effective!  
> Did you already know about type advantages?!  
> The opposing Grookey fainted!  
> Your Pokémon gained Exp. Points!  
> Ember grew to Lv. 7!  
> You defeated Pokémon Trainer Hop!  
> You beat my two Pokémon with your one?!  
> You and that Scorbunny are too much!  
> You got 400 for winning!  
> Lee thought he should give you a Pokémon, too...  
> You and your Pokémon all fought hard.  
> join in on all the fun!  
> Good effort out there, Scorbunny!  
> Why don’t I get you all sorted?  
> And, Claude, you’ve got real promise!  
> In fact, I’ve got a favor to ask you...  
> Be a real rival to Hop, would you?  
> Push him, and make the both of you stronger!  
> I already want to get stronger and stronger!  
> competition in the Galar region?  
> a whole lot you need to learn about Pokémon.  
> Especially your friend Claude.  
> best to think about getting a Pokédex.  
> their strengths.  
> for Pokémon training!  
> Right, right, we get it...  
> Pokédexes, then! We’re on it!  
> for you and me, Claude!  
> That’s the kind of enthusiasm a Trainer needs!  
> I’ll let the professor know to expect you.  
> completing a simple Pokédex will be nothing!  
> Just another page in the tale of my legend!  
> we’re heading out, though.  

### Turn 51 · 00:16:58

Ember won its first battle. Now I'll head back west towards home to tell Mum, watching for a scene at the Slumbering Weald gate on the way.

```python
for t in [(22950,52800),(21400,54250),(19750,54560)]:
    for k in range(3):
        r=go(*t)
        s=screen()
        print(t,r["outcome"],r.get("why"),s.get("pos"),[x[0] for x in s.get("text",[])] if s.get("text") else None)
        if s.get("text") or r["outcome"]=="arrived": break
    if s.get("text"): break
if s.get("text"):
    q=scene(); print(q["outcome"],q["log"])
print(film())
```

> Did you hear that just now?  
> The gate’s open!  
> And the Wooloo that was there...  
> It was tackling the fence pretty hard earlier.  
> But it’s off-limits!  
> Nobody’s supposed to go in there!  
> in once, and she came back in a real state...  
> she got from the professor afterward!  
> Claude... What do you say?  
> We’ve got to save it!  

### Turn 52 · 00:17:26

We're going in after the Wooloo, so I'll agree and then pass through the open gate into the Slumbering Weald.

```python
print(pick("We’ve got to save it!")["outcome"])
r=scene()
print(r["outcome"],r["log"])
s=screen(); print(s)
r=go(19000,55150)
print(r["outcome"],r.get("why"),r.get("nearest"),(r.get("trail") or [None])[-1])
print(film())
```

> going in, Claude!  

### Turn 53 · 00:18:02

I'll head through the gate into the Slumbering Weald, checking Ember's HP on the way.

```python
p=party()
print(p)
r=approach(21)
print(r.get("outcome"))
s=wait(60)
r=scene()
print(r.get("outcome"),r.get("log"))
s=screen()
print(s)
if s.get("pos") and not s.get("text"):
    r=walk("west",distance=2500)
    print(r.get("outcome"),r.get("state"))
film()
```

> Make sure the Wooloo that seems to have entered the Slumbering Weald is safe and sound!  
> Where do you think it got off to?  
> The fog is really coming on thick now...  
> this might be trouble.  

### Turn 54 · 00:18:40

A wild battle is starting, and Ember is at full HP, so I'll fight it for the experience and then push deeper into the Weald.

```python
r=battle_wait()
print(r.get("outcome"),r.get("state"))
for i in range(5):
    r=move("Ember")
    print(r.get("outcome"),r.get("messages"),r.get("hp_changes"))
    if r.get("outcome")!="command": break
print(screen())
```

> You encountered a wild Skwovet!  
> Ember used Ember!  
> The wild Skwovet used Tail Whip!  
> Ember’s Defense fell!  

### Turn 55 · 00:19:09

Skwovet is nearly down, so I'll finish it with Tackle and keep heading west, avoiding the grass where possible.

```python
r=move("Tackle")
print(r.get("outcome"))
if r.get("outcome")=="commands":
    r=move("Tackle"); print(r.get("outcome"))
s=screen()
print(s)
if not s.get("text"):
    x,h,z=s["pos"]
    r=walk("southwest",distance=600)
    print(r.get("outcome"),r.get("why"),r.get("closest"))
    r=walk("west",distance=3000)
    print(r.get("outcome"),r.get("why"),r.get("closest"))
film()
```

> Ember used Tackle!  
> The wild Skwovet fainted!  
> Your Pokémon gained Exp. Points!  

### Turn 56 · 00:19:32

The motion was only Hop walking ahead, so I'll keep following the path west after him, repeating the walk through false stops.

```python
for i in range(7):
    s=screen()
    if s.get("text"):
        r=scene(); print("scene",r.get("outcome"),r.get("log"))
        s=screen()
        if s.get("text"): break
    r=walk("west",distance=3500)
    print(i,r.get("outcome"),r.get("why"),r.get("closest"),r.get("nearest"))
    if r.get("outcome") in ("blocked","no path"):
        r=walk("southwest" if i%2==0 else "northwest",distance=700)
        print("  side",r.get("outcome"),r.get("closest"))
    if (r.get("state") or {}).get("text"): 
        continue
film()
```

### Turn 57 · 00:19:47

Another wild encounter has begun; I'll fight it with Ember, then continue west.

```python
r=battle_wait()
print(r.get("outcome"),r.get("state"))
for i in range(5):
    r=move("Ember")
    print(r.get("outcome"))
    if r.get("outcome")!="commands": break
s=screen()
print(s)
if not s.get("text"):
    for i in range(5):
        r=walk("west",distance=3500)
        o=r.get("outcome")
        print(i,o,r.get("closest"))
        if o=="blocked":
            r=walk("southwest",distance=600); print("  sw",r.get("outcome"),r.get("closest"))
        elif o!="approaching motion": break
film()
```

> You encountered a wild Rookidee!  
> Ember used Ember!  
> The wild Rookidee used Leer!  
> Ember’s Defense fell!  
> The wild Rookidee fainted!  
> Your Pokémon gained Exp. Points!  
> Did you hear that?  
> Was that a Pokémon crying out, you think?!  

### Turn 58 · 00:20:28

I'll follow Hop's dialogue and then continue along the path to the west.

```python
r=scene()
print(r.get("outcome"),r.get("log"))
s=wait(60)
if s.get("text"):
    r=scene(); print(r.get("outcome"),r.get("log"))
for i in range(6):
    r=walk("west",distance=3500)
    o=r.get("outcome")
    print(i,o,r.get("closest"),r.get("why"))
    if o=="blocked":
        r=walk("southwest" if i%2==0 else "northwest",distance=700); print("  side",r.get("outcome"),r.get("closest"))
        if r.get("outcome") in ("screen changed","not in field","transition"): break
    elif o!="approaching motion": break
print(screen())
film()
```

> Did you hear that?  
> Was that a Pokémon crying out, you think?!  

### Turn 59 · 00:20:40

Control seems to be back, so I'll walk on along the path to the west.

```python
for i in range(6):
    r=walk("west",distance=3500)
    o=r.get("outcome")
    print(i,o,r.get("closest"),r.get("why"))
    if o=="blocked":
        r=walk("northwest" if i%2==0 else "southwest",distance=700); print("  side",r.get("outcome"),r.get("closest"))
        if r.get("outcome") in ("screen changed","not in field","transition"): break
    elif o!="approaching motion": break
print(screen())
film()
```

### Turn 60 · 00:20:47

A third wild encounter has started, so Ember will handle it before I continue west.

```python
r=battle_wait()
print(r.get("outcome"),r.get("state"))
for i in range(5):
    r=move("Ember")
    print(r.get("outcome"))
    if r.get("outcome")!="commands": break
s=screen()
print(s)
if not s.get("text"):
    for i in range(6):
        r=walk("west",distance=3500)
        o=r.get("outcome")
        print(i,o,r.get("closest"))
        if o=="blocked":
            r=walk("northwest" if i%2==0 else "southwest",distance=700); print("  side",r.get("outcome"),r.get("closest"))
            if r.get("outcome") in ("screen changed","not in field","transition"): break
        elif o!="approaching motion": break
film()
```

> You encountered a wild Skwovet!  
> Ember used Ember!  
> The wild Skwovet used Tackle!  
> The wild Skwovet fainted!  
> Your Pokémon gained Exp. Points!  

### Turn 61 · 00:21:09

The path now bends away from the camera towards the bright fog, so I'll head north along it, avoiding the grass on the right.

```python
for i in range(7):
    r=walk("north",distance=3500)
    o=r.get("outcome")
    print(i,o,r.get("closest"),r.get("why"),r.get("nearest"))
    if o in("blocked","no path"):
        r=walk("northwest" if i%2==0 else "northeast",distance=800); print("  side",r.get("outcome"),r.get("closest"))
        if r.get("outcome") in ("screen changed","not in field","transition"): break
    elif o!="approaching motion": break
s=screen()
print(s)
if s.get("text"):
    r=scene(); print(r.get("outcome"),r.get("log"))
film()
```

> Come on, Claude!  
> That Wooloo might be in real trouble!  

### Turn 62 · 00:21:23

Hop ran straight ahead into the fog, so I'll follow him north.

```python
for i in range(6):
    r=walk("north",distance=5000)
    o=r.get("outcome")
    print(i,o,r.get("closest"),r.get("why"),r.get("nearest"))
    if o in("blocked","no path"):
        r=walk("northeast" if i%2==0 else "northwest",distance=800); print("  side",r.get("outcome"),r.get("closest"))
        if r.get("outcome") in ("screen changed","not in field","transition"): break
    elif o!="approaching motion": break
s=screen()
print(s)
if s.get("text") or not s.get("place"):
    r=scene(); print(r.get("outcome"),r.get("log"))
film()
```

> I can’t even see my own hand in front of my face!  
> I think I get now why this place is off-limits...  

### Turn 63 · 00:21:40

The cutscene is clearly still going, so I'll let it play through until the mysterious Pokémon's battle or the next choice.

```python
for i in range(5):
    w=wait(100)
    r=scene()
    print(i,r.get("outcome"),r.get("log"))
    if r.get("outcome")!="quiet": break
print(screen())
film()
```

### Turn 64 · 00:22:04

This battle is scripted and nothing lands, so I'll just use Ember each turn until it ends and then follow the scene.

```python
for i in range(8):
    r=move("Ember")
    print(i,r.get("outcome"))
    if r.get("outcome")!="commands": break
for i in range(5):
    w=wait(90)
    r=scene()
    print(i,r.get("outcome"),r.get("log"))
    if r.get("outcome")!="quiet": break
print(screen())
film()
```

> Ember used Ember!  
> The move has no effect?!  
> The mysterious Pokémon’s gaze is fixed on you...  
> Wha—?! The move had no effect on it?!  
> Claude! I can’t see anything! You OK?!  

### Turn 65 · 00:22:47

The fog is thickening as the battle nears its scripted end, so I'll use Ember once more and follow the scenes after it.

```python
r=move("Ember")
print(r.get("outcome"),r.get("state"))
if r.get("outcome")=="commands":
    r=move("Ember"); print(r.get("outcome"))
for i in range(7):
    w=wait(120)
    r=scene()
    print(i,r.get("outcome"),r.get("log"))
    if r.get("outcome")!="quiet": break
    st=r.get("state") or {}
    if st.get("place") and st.get("exits"): break
print(screen())
film()
```

> Ember used Ember!  
> The move has no effect?!  
> I can’t see anything!  

### Turn 66 · 00:23:31

My character is lying unconscious after the battle, so I'll keep watching until Leon's arrival has finished.

```python
w=wait(60)
r=scene()
print(r.get("outcome"),r.get("log"))
w=wait(75)
print(w.get("text"),w.get("pos"))
if w.get("text"):
    r=scene(); print(r.get("outcome"),r.get("log"))
film()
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

### Turn 67 · 00:24:31

We're back in Postwick outside my house, so I'll run up the steps and tell Mum we're off, as the story asks; she may also hand over something useful.

```python
r=approach(19)
print(r.get("outcome"),r.get("closest"))
if r.get("outcome")!="transition":
    r=approach(19); print(r.get("outcome"),r.get("closest"))
w=wait(45)
print(w)
r=scene()
print(r.get("outcome"),r.get("log"))
s=screen()
print(s)
film()
```

### Turn 68 · 00:24:43

The approach keeps snagging on the hedge at the edge of the steps, so I'll move to the middle of the staircase and go up to the door.

```python
r=go(19230,54210)
print(r.get("outcome"),r.get("closest"))
for i in range(4):
    r=approach(19)
    print(i,r.get("outcome"),r.get("closest"))
    if r.get("outcome")=="transition": break
w=wait(45)
print(w)
if r.get("outcome")=="transition":
    r=scene()
    print(r.get("outcome"),r.get("log"))
    print(screen())
film()
```

### Turn 69 · 00:24:53

Small position-guided steps keep stalling, so I'll steer up the staircase directly with the stick and then take the door.

```python
def st(dx,dy,n):
    r=stick(dx,dy,n); s=screen(); print((dx,dy,n),s.get("pos"),s.get("text")); return s
a=st(-0.3,-1,8)
a=st(-1,0,14)
a=st(-0.6,0.8,25)
a=st(-0.5,0.9,20)
if a.get("place")=="Postwick":
    r=approach(19); print(r.get("outcome"),r.get("closest"))
film()
```

### Turn 70 · 00:25:03

I'm entering the house now, so I'll look for Mum and follow whatever scene starts.

```python
w=wait(70)
print(w)
r=scene()
print(r.get("outcome"),r.get("log"))
s=screen()
print(s)
film()
```

### Turn 71 · 00:25:14

Mum isn't in the hallway, so I'll step to the kitchen side first and look, then check the living room if she isn't there.

```python
r=go(1500,1000)
print(r.get("outcome"),r.get("closest"))
s=screen()
print("right",s.get("pos"),s.get("candidates"),s.get("text"))
if not s.get("text") and not [c for c in s.get("candidates",[]) if c[1]!="door"]:
    r=walk("east",distance=350)
    print(r.get("outcome"),r.get("closest"))
    s=screen(); print(s.get("pos"),s.get("candidates"),s.get("text"))
film()
```

### Turn 72 · 00:25:20

Mum was in the kitchen, so I'll follow the conversation and then leave the house by the red mat.

```python
r=scene()
print(r.get("outcome"),r.get("log"))
s=screen()
if not s.get("text"):
    r=go(1140,1080)
    print(r.get("outcome"),r.get("closest"))
    s=screen(); print(s.get("pos"),s.get("text"))
    if not s.get("text"):
        r=stick(0,-1,40); print(r)
        s=screen(); print(s)
film()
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
> Look after my little Claude!  
> Come home to rest anytime that you need.  
> After all...east or west, home is best.  

### Turn 73 · 00:25:46

Mum has given me pocket money and I'm outside again, so I'll go down the steps and take the road towards Route 1.

```python
r=walk_path([[19010,53980],[19230,54250],[19484,54400],[19750,54560],[21400,54250],[22950,52800]],tol=150,skip=True)
print(r.get("outcome"),r.get("why"),r.get("waypoints"))
s=screen(); print(s.get("pos"),s.get("text"))
if not s.get("text"):
    x,h,z=s["pos"]
    if x>22000:
        for i in range(3):
            r=walk("north",distance=9000)
            print(i,r.get("outcome"),r.get("closest"),r.get("why"))
            if (screen().get("text")): wait(20)
    else:
        r=go(21400,54250); print(r.get("outcome"),r.get("closest"))
        r=go(22950,52800); print(r.get("outcome"),r.get("closest"))
film()
```

### Turn 74 · 00:25:57

The same spot on the stairs is catching me again, so I'll steer down with the stick and then travel to Route 1.

```python
def st(dx,dy,n):
    stick(dx,dy,n); s=screen(); print((dx,dy,n),s.get("pos"),s.get("text")); return s
s=st(-0.7,-0.7,10)
s=st(0.5,-0.85,28)
s=st(0.8,-0.6,20)
for g in ([19750,54560],[21400,54250],[22950,52800]):
    for k in range(2):
        r=go(*g); print(g,r.get("outcome"),r.get("closest"))
        if r.get("outcome")=="arrived": break
s=screen(); x,h,z=s["pos"]
if x>22300 and not s.get("text"):
    for i in range(3):
        r=walk("north",distance=9000)
        print(i,r.get("outcome"),r.get("closest"),r.get("why"))
        if r.get("outcome") in ("transition","not in field"): break
film()
```

### Turn 75 · 00:26:17

I'm on Route 1, and that looks like Hop on the road ahead, so I'll continue north to Wedgehurst and handle any dialogue on the way.

```python
wait(20)
for i in range(6):
    s=screen()
    if s.get("next_page") or (s.get("cursor") and s.get("text")):
        r=scene(); print("scene",r.get("outcome"),r.get("log"))
        s=screen()
        if s.get("text"): break
    r=walk("north",distance=9000)
    print(i,r.get("outcome"),r.get("closest"),r.get("why"))
    if r.get("outcome")=="not in field": wait(20)
    if r.get("outcome")=="blocked":
        r=walk("northeast" if i%2 else "northwest",distance=400); print("  side",r.get("outcome"),r.get("closest"))
    z=(screen().get("pos") or [0,0,99999])[2]
    if 0<z<43300: break
film()
```

### Turn 76 · 00:26:24

The target ran into the station entrance; I'll aim a bit shorter so the walk is allowed.

```python
for i in range(8):
    s=screen()
    if s.get("next_page"):
        r=scene(); print("scene",r.get("outcome"),r.get("log"))
        s=screen()
    if not s.get("pos") or s["pos"][2]==0: print("break",s.get("text")); break
    x,h,z=s["pos"]
    if z<42900: break
    r=go(22900,42700)
    print(i,r.get("outcome"),r.get("closest"),r.get("why"),r.get("nearest"))
    if r.get("outcome")=="no path" and r.get("nearest"):
        r=go(*r["nearest"]); print("  near",r.get("outcome"),r.get("closest"))
    elif r.get("outcome")=="blocked":
        r=walk("northeast" if i%2 else "northwest",distance=400); print("  side",r.get("outcome"),r.get("closest"))
    elif r.get("outcome")=="not in field": wait(20)
film()
```

> Here we go! This is quite the big step, you know.  
> My first step toward becoming the next Champion!  
> having it battle against Pokémon in the tall grass.  
> mark out on front.  
> Wooloo, right? Better to take the long way round.  

### Turn 77 · 00:27:53

Sleeping Wooloo block the road, so I'll take the detour to the east, picking up the item there, and stop to look.

```python
r=scene(); print(r.get("outcome"))
r=go(22950,48800); print(r.get("outcome"),r.get("closest"),r.get("why"))
if not screen().get("text"):
    r=approach(28,talk=True); print(r.get("outcome"),r.get("closest"),r.get("why"),r.get("nearest"))
    if r.get("outcome") in("blocked","no path","partway"):
        r=go(23900,48300); print(r.get("outcome"),r.get("closest"),r.get("why"),r.get("nearest"))
s=screen(); print(s)
film()
```

> Wooloo, right? Better to take the long way round.  

### Turn 78 · 00:28:29

I'll knock out the Wooloo with Ember for experience, then continue toward the item and the detour.

```python
for i in range(5):
    r=move("Ember")
    print(r.get("outcome"), r.get("hp_changes"))
    if r.get("outcome")!="commands":
        break
s=screen()
print(s)
if not s.get("text") and s.get("pos") and s["pos"][0]:
    print(approach(28,talk=True))
    print(screen())
```

> Ember used Ember!  
> The wild Wooloo used Defense Curl!  
> The wild Wooloo’s Defense rose!  
> A critical hit!  
> The wild Wooloo fainted!  
> Your Pokémon gained Exp. Points!  
> Ember grew to Lv. 8!  
> Ember learned Quick Attack!  

### Turn 79 · 00:29:17

A Skwovet appeared; I'll beat it with Ember for experience, then carry on to the item and north past the Wooloo.

```python
def fight():
    b=battle_wait()
    for i in range(6):
        r=move("Ember")
        if r.get("outcome")!="commands":
            return r.get("outcome")
    return "long"
print(fight())
for k in range(3):
    s=screen()
    if s.get("text") or not s.get("pos") or not s["pos"][0]:
        print("stop",s.get("text")); break
    r=approach(28,talk=True)
    print(r.get("outcome"),r.get("closest"),r.get("state",{}).get("text"))
    if r.get("outcome")=="screen changed":
        wait(40)
        s=screen()
        if not s.get("pos") or not s["pos"][0]:
            print(fight())
    else:
        break
print(screen())
```

> You encountered a wild Skwovet!  
> Ember used Ember!  
> The wild Skwovet used Tackle!  
> The wild Skwovet was burned!  
> The wild Skwovet was hurt by its burn!  
> The wild Skwovet fainted!  
> Your Pokémon gained Exp. Points!  

### Turn 80 · 00:30:00

I'll pick up the item beside me, then head northeast to the path beyond the grass.

```python
press("A")
r=advance()
print(r["log"], r["state"].get("text"))
s=screen()
if any(c[0]==28 for c in s.get("candidates") or []):
    stick(0.6,0.7,5)
    press("A")
    print(advance()["log"])
r=walk("northeast",distance=1400)
print(r.get("outcome"),r.get("closest"),r.get("why"),r.get("nearest"),r.get("trail"))
s=screen()
if s.get("pos") and s["pos"][0] and not s.get("text"):
    r=walk("north",distance=2500)
    print(r.get("outcome"),r.get("trail"),r.get("nearest"))
film()
```

### Turn 81 · 00:30:11

I'll finish this battle with Ember, stopping if HP drops low, then keep heading for the dirt path to the northeast.

```python
b=battle_wait()
print(b["state"].get("text"))
ok=True
for i in range(6):
    r=move("Ember")
    if r.get("outcome")!="commands": 
        print(r.get("outcome")); break
    if r["state"].get("hp_bar_percent",{}).get("own",100)<35:
        ok=False; print("low"); break
if ok and r.get("outcome")=="field":
    for d,n in (("northeast",900),("north",2500),("northwest",1500)):
        q=walk(d,distance=n)
        print(d,q.get("outcome"),q.get("trail"),q.get("nearest"))
        if q.get("outcome") in("wild alert","screen changed"): break
film()
```

> You encountered a wild Skwovet!  
> Ember used Ember!  
> The wild Skwovet used Tackle!  
> The wild Skwovet fainted!  
> Your Pokémon gained Exp. Points!  

### Turn 82 · 00:30:41

I'll run from this low-value fight to save time, then follow the dirt path as it curves northwest.

```python
b=battle_wait()
print(b.get("outcome"),b["state"].get("text"))
r=pick("Run")
print(r.get("outcome"))
r=scene(400)
print(r.get("outcome"),r.get("log"))
s=screen()
print(s.get("pos"),s.get("text"))
if s.get("pos") and s["pos"][0] and not s.get("text"):
    for t in ((25000,45850),(24650,45650),(24100,45450)):
        q=go(*t)
        print(t,q.get("outcome"),q.get("trail"),q.get("nearest"))
        if q.get("outcome") in("wild alert","screen changed"): break
film(200)
```

> You encountered a wild Rookidee!  
> You got away safely!  

### Turn 83 · 00:31:02

I'll dash west past the Pokémon to the dirt road, then up into Wedgehurst; if something catches me, I'll run.

```python
def flee():
    b=battle_wait()
    print("battle",(b["state"].get("text") or [])[:4])
    r=pick("Run"); print(r.get("outcome"))
    wait(60)
    for i in range(3):
        s=screen()
        if s.get("pos") and s["pos"][0]: return True
        wait(40)
    return False
pts=[(23950,45560),(23560,45350),(23450,44850),(22950,44300),(22900,43500)]
i=0;n=0
while i<len(pts) and n<10:
    n+=1
    q=go(*pts[i])
    print(pts[i],q.get("outcome"),(q.get("trail") or [None])[-1],q.get("nearest"),q["state"].get("text"))
    o=q.get("outcome")
    if o=="arrived": i+=1
    elif o in("wild alert","screen changed"):
        wait(50)
        s=screen()
        if s.get("text"): break
        if not s.get("pos") or not s["pos"][0]:
            if not flee(): break
    else:
        i+=1
print(screen())
film(300)
```

> You encountered a wild Skwovet!  

### Turn 84 · 00:31:11

Skwovet caught me, so I'll run and carry on to the dirt road toward Wedgehurst.

```python
def infield(s): return bool(s.get("pos") and s["pos"][0])
def flee():
    for t in range(3):
        b=battle_wait()
        if infield(b["state"]): return True
        r=pick("Run"); print("run",r.get("outcome"))
        scene(150)
        if infield(screen()): return True
    return False
print(flee())
pts=[(23900,45560),(23560,45350),(23450,44850),(22950,44300),(22900,43500)]
i=0;n=0
while i<len(pts) and n<12:
    n+=1
    q=go(*pts[i])
    o=q.get("outcome")
    print(pts[i],o,(q.get("trail") or [None])[-1],q.get("nearest"),q["state"].get("text"))
    if o=="arrived": i+=1
    elif o in("wild alert","screen changed"):
        s=screen()
        if infield(s):
            if s.get("text"): print(s["text"]); break
            continue
        if not flee(): break
    else: i+=1
print(screen())
film(300)
```

> You got away safely!  
> You encountered a wild Caterpie!  
> You encountered a wild Rookidee!  

### Turn 85 · 00:32:07

I'm in Wedgehurst, and Leon's Charizard is by the station, so I'll walk up to trigger his scene.

```python
q=go(22950,42700)
print(q.get("outcome"),q.get("trail"),q["state"].get("text"))
r=scene(2500)
print(r.get("outcome"),r.get("log"))
wait(60)
s=screen()
print(s)
film(400)
```

> The ultimate Charizard!  

### Turn 86 · 00:32:23

Nothing triggered here, so I'll head east along the street toward the purple building, which should be the lab.

```python
for p in ((23900,42650),(25200,42650),(26500,42650)):
    q=go(*p)
    print(p,q.get("outcome"),(q.get("trail") or [None])[-1],q.get("nearest"),q["state"].get("text"))
    if q["state"].get("text"): break
s=screen()
print(s.get("candidates"),s.get("exits"))
film(200)
```

### Turn 87 · 00:32:34

Leon is at the lab door and the scene has started, so I'll follow the dialogue.

```python
for i in range(6):
    r=scene(3000)
    print(r.get("outcome"),r.get("frames"),r.get("log"))
    s=r["state"]
    print(s.get("pos"),s.get("place"),s.get("text"))
    if r.get("outcome")!="quiet" : break
    if not r.get("log") and s.get("pos") and s["pos"][0]: break
film(600)
```

> to find the Pokémon Research Lab!  
> You did a far sight better than I did my first time.  
> I’m hopeless with directions.  
> all thanks to having Pokémon with you?  
> I know I’m sure glad I’ve got Charizard with me...  
> to keep me from getting lost all the time.  
> I’ve got to give it to Professor Magnolia.  
> Everything in here looks fascinating...  

### Turn 88 · 00:33:03

The scene is still running, so I'll keep following it and wait through the silent gaps.

```python
quiet=0
for i in range(14):
    r=scene(3000)
    s=r["state"]
    if r.get("log"): 
        quiet=0
        print(r["log"])
    else: quiet+=1
    if r.get("outcome")!="quiet":
        print(r.get("outcome"),s.get("text")); break
    if quiet>=3: break
    stick(0,0,60)
print(s.get("pos"),s.get("place"),s.get("exits"))
film(300)
```

> What is it today, Leon?  
> I wish you’d stop with these outlandish requests.  
> Good to see you, too, Yamper!  

### Turn 89 · 00:33:20

I'll keep following the dialogue without the idle stick input, which stopped the last block.

```python
quiet=0
for i in range(25):
    r=scene(3000)
    s=r["state"]
    if r.get("log"): 
        quiet=0
        print(r["log"])
    else: quiet+=1
    if r.get("outcome")!="quiet":
        print(r.get("outcome"),s.get("text")); break
    if quiet>=2: break
print(s.get("pos"),s.get("place"),s.get("exits"))
film(300)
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
> This is Claude.  
> Set him on the right path, would you?  

### Turn 90 · 00:33:49

Leon is leaving, and Sonia should hand over the Pokédex next, so I'll continue the scene with waits in the gaps.

```python
quiet=0
for i in range(25):
    r=scene(3000)
    s=r["state"]
    if r.get("log"): 
        quiet=0
        print(r["log"])
    else: quiet+=1
    if r.get("outcome")!="quiet":
        print(r.get("outcome"),s.get("text")); break
    if quiet>=5: break
    wait(75)
print(s.get("pos"),s.get("place"),s.get("exits"))
film(300)
```

> Oh. Looks like you’ve got a Rotom Phone.  
> Hey there, Rotom!  
> they? They’ve got a map and a navigation tool.  
> That said, Leon still gets lost, so...  

### Turn 91 · 00:34:04

I'll answer "You bet!" to keep the talk short and continue the scene.

```python
r=pick("You bet!")
print(r.get("outcome"))
quiet=0
for i in range(25):
    r=scene(3000)
    s=r["state"]
    if r.get("log"): 
        quiet=0
        print(r["log"])
    else: quiet+=1
    if r.get("outcome")!="quiet":
        print(r.get("outcome"),s.get("text")); break
    if quiet>=4: break
    wait(75)
print(s.get("pos"),s.get("place"),s.get("exits"),s.get("candidates"))
film(300)
```

> She lives in the house down along Route 2.  

### Turn 92 · 00:34:25

I have the Pokédex. Next I'll leave the lab and head up the hill road to the Pokémon Center.

```python
r=walk("south",distance=1500)
print(r.get("outcome"),r.get("trail"),r.get("nearest"),r.get("why"))
s=screen()
if s.get("place")!="Wedgehurst":
    print(stick(0,-1,60))
r=scene(300)
print(r.get("outcome"),r.get("log"))
s=screen(); print(s.get("pos"),s.get("place"),s.get("exits"))
if s.get("pos") and s["pos"][0]>10000 and not s.get("text"):
    for p in ((25100,42250),(23950,42450),(23900,41300),(24300,40300)):
        q=go(*p)
        print(p,q.get("outcome"),(q.get("trail") or [None])[-1],q.get("nearest"),q["state"].get("text"))
        if q["state"].get("text"): break
film(250)
```

> Hey there, Trainer! Sorry to stop you.  
> You just left the Pokémon Lab, right?  
> So that means you’ve got a Pokédex, yeah?  

### Turn 93 · 00:34:45

I got a free Potion. I'll finish this talk, try the nearby item, then go up the hill toward the Pokémon Center.

```python
r=scene(1500)
print(r.get("outcome"),r.get("log"))
q=approach(43,talk=True)
print(q.get("outcome"),(q.get("trail") or [None])[-1],q.get("nearest"),q["state"].get("text"))
if q["state"].get("text"): print(advance()["log"])
for p in ((25100,42250),(23950,42450),(23900,41300),(24300,40300)):
    q=go(*p)
    print(p,q.get("outcome"),(q.get("trail") or [None])[-1],q.get("nearest"),q["state"].get("text"))
    if q["state"].get("text"): break
s=screen();print(s.get("candidates"),s.get("exits"))
film(400)
```

> stamina. You can even use Potions during battle.  
> can on your journey!  
> Got your Pokédex from Sonia?  

### Turn 94 · 00:35:06

Hop is here, so I'll follow his dialogue to the Pokémon Center tour.

```python
quiet=0
for i in range(20):
    r=scene(3000)
    s=r["state"]
    print(r.get("outcome"),r.get("log"),s.get("pos"),s.get("place"))
    if r.get("outcome")!="quiet": print(s.get("text")); break
    quiet=0 if r.get("log") else quiet+1
    if quiet>=3: break
    wait(75)
film(400)
```

> and start building up a strong team!  
> battling another Trainer can do...  
> Luckily, we’ve got Pokémon Centers!  
> Luckier yet, they’re dead easy to spot.  
> They look the same wherever you go.  
> Come on, Claude.  
> Bet you’ve never been inside one!  
> Level with me, Claude.  
> Is this your first time in a Pokémon Center?  

### Turn 95 · 00:35:31

"Of course not" should skip the tour, so I'll pick that, then walk to the nurse to heal.

```python
r=pick("Of course not")
print(r.get("outcome"))
q=0
for i in range(10):
    r=scene(3000)
    s=r["state"]
    print(r.get("outcome"),r.get("log"),s.get("pos"),s.get("text"),s.get("exits"),s.get("candidates"))
    if r.get("outcome")!="quiet": break
    q=0 if r.get("log") else q+1
    if q>=2: break
film(200)
```

> Level with me, Claude.  
> Is this your first time in a Pokémon Center?  
> you already know.  
> want to buy some Potions before you head out!  
> Cheers! I’m already good, though.  
> I’m heading to Route 2, Claude!  
> Come find me, maybe, when you’re done here!  

### Turn 96 · 00:35:48

I'll walk up to the nurse and heal Ember.

```python
q=walk("north",distance=500)
print(q.get("outcome"),q.get("trail"),q.get("nearest"))
s=screen()
if not s.get("text"):
    p=s["pos"]
    q=go(1100,p[2]-60); print(q.get("outcome"),q.get("trail"))
    stick(0,1,8)
    print(press("A"))
r=scene(1500)
print(r.get("outcome"),r.get("log"),r["state"].get("text"),r["state"].get("pos"))
film(250)
```

> Hello, and welcome to the Pokémon Center.  
> Would you like to rest your Pokémon?  

### Turn 97 · 00:35:59

Heal first, then I'll go to the shop counter on the right for Potions.

```python
r=pick("Yes"); print(r.get("outcome"))
for i in range(5):
    r=scene(2000)
    print(r.get("outcome"),r.get("log"),r["state"].get("text"))
    if r.get("outcome")!="quiet": break
    if not r.get("log"): break
q=go(1430,1000)
print(q.get("outcome"),q.get("trail"),q.get("nearest"))
q=go(1480,870)
print(q.get("outcome"),q.get("trail"),q.get("nearest"))
if q.get("nearest"): q=go(*q["nearest"]); print(q.get("trail"))
stick(0,1,6)
print(press("A"))
r=scene(300)
print(r.get("outcome"),r.get("log"),r["state"].get("text"))
film(250)
```

> Hello, and welcome to the Pokémon Center.  
> Would you like to rest your Pokémon?  
> I’ll take your Pokémon for a few seconds, then.  
> Thanks for waiting!  
> Your Scorbunny should be all better now!  
> We hope to see you again!  

### Turn 98 · 00:36:20

Ember is healed, so I'll go to the shop clerk on the right.

```python
q=go(1430,1010)
print(q.get("outcome"),q.get("trail"),q.get("nearest"))
q=walk("north",distance=300)
print(q.get("outcome"),q.get("trail"),q.get("nearest"))
stick(0,1,6)
print(press("A"))
r=scene(300)
print(r.get("outcome"),r.get("log"),r["state"].get("text"),r["state"].get("pos"))
film(150)
```

> Welcome to the Poké Mart!  
> May I help you?  

### Turn 99 · 00:36:29

Now I'll open the shop's buy list.

```python
r=pick("I’m here to buy"); print(r.get("outcome"))
s=screen()
if len(s.get("text") or [])<4:
    wait(40); s=screen()
print(s)
```

> Welcome to the Poké Mart!  
> May I help you?  
> A spray-type medicine for treating wounds. It can be used to restore 20 HP to a single Pokémon.  

### Turn 100 · 00:36:36

I have ₽31,400 and already 5 Potions, so I'll buy 10 more for safety.

```python
r=pick("Potion",price="200"); print(r.get("outcome"), r["state"].get("text"))
print(press("RIGHT"))
print(screen())
```

> A spray-type medicine for treating wounds. It can be used to restore 20 HP to a single Pokémon.  
> A medicine that can be used to revive a single Pokémon that has fainted. It also restores half of the Pokémon’s max HP.  

### Turn 101 · 00:36:42

The pick only inspected the row and RIGHT jumped to the last item, so I'll go back to Potion and press A directly.

```python
press("LEFT")
s=screen(); print([t[0] for t in s["text"]][-6:],s["cursor"])
d=[t[0] for t in s["text"] if t[1]==938]
if d==["Potion"]:
    print(press("A"))
    print(screen())
```

> A medicine that can be used to revive a single Pokémon that has fainted. It also restores half of the Pokémon’s max HP.  
> A spray-type medicine for treating wounds. It can be used to restore 20 HP to a single Pokémon.  
> So how many Potions?  

### Turn 102 · 00:36:48

I'll raise the amount to about 11 with RIGHT and confirm the purchase.

```python
s=press("RIGHT")
s=screen()
n=[t[0] for t in s["text"] if t[1]==1484]
print(n)
if n and n[0] in("11","10"):
    press("A")
    r=scene(200)
    print(r.get("outcome"),r.get("log"),(r["state"].get("text") or [])[-8:],r["state"].get("cursor"))
```

> A spray-type medicine for treating wounds. It can be used to restore 20 HP to a single Pokémon.  
> So how many Potions?  
> So you want 11 Potions?  
> It’ll be 2,200. All right?  

### Turn 103 · 00:36:57

Confirm, then close the shop and head outside.

```python
r=pick("Yes"); print(r.get("outcome"))
r=scene(400); print(r.get("outcome"),r.get("log"))
s=screen()
print([t[0] for t in s.get("text") or []][-10:],s.get("cursor"))
for i in range(6):
    s=screen()
    t=[x[0] for x in s.get("text") or []]
    if not t and s.get("exits"): break
    if s.get("next_page"): advance()
    elif "No, thanks" in t: print(pick("No, thanks").get("outcome")); scene(300)
    else: press("B")
s=screen(); print(s.get("text"),s.get("exits"))
q=go(1105,1330); print(q.get("outcome"),q.get("trail"))
print(stick(0,-1,40))
print(screen())
```

> A spray-type medicine for treating wounds. It can be used to restore 20 HP to a single Pokémon.  
> So you want 11 Potions?  
> It’ll be 2,200. All right?  
> Then here you are.  
> Thank you for your business!  
> Is there anything else I can do for you?  

### Turn 104 · 00:37:24

I have 16 Potions. Next I'll go back to the road and head north to Route 2.

```python
for p in ((24350,40600),(24150,40100),(24150,39000)):
    q=go(*p)
    print(p,q.get("outcome"),(q.get("trail") or [None])[-1],q.get("nearest"),q["state"].get("text"))
    if q["state"].get("text"): break
s=screen()
if not s.get("text"):
    q=walk("north",distance=6000)
    print(q.get("outcome"),q.get("trail"),q.get("nearest"),q.get("why"),q["state"].get("text"))
print(screen())
film(300)
```

### Turn 105 · 00:37:33

I'm stuck on the fence post, so I'll step up off it, then go west along the paving and north on the road.

```python
stick(-0.2,1,10)
s=screen(); print(s["pos"])
x,h,z=s["pos"]
for p in ((x-250,z+20),(24050,40500),(24250,39900),(24500,39000)):
    q=go(*p)
    print(p,q.get("outcome"),(q.get("trail") or [None])[-1],q.get("nearest"),q["state"].get("text"))
    if q["state"].get("text"): break
print(screen())
film(300)
```

> Listen, Claude. I’ve been thinking...  

### Turn 106 · 00:37:43

I'll follow Hop's dialogue, then continue along the road to Route 2.

```python
q=0
for i in range(15):
    r=scene(3000)
    s=r["state"]
    print(r.get("outcome"),r.get("log"),s.get("pos"),s.get("text"),s.get("place"))
    if r.get("outcome")!="quiet": break
    q=0 if r.get("log") else q+1
    if q>=2: break
film(300)
```

### Turn 107 · 00:37:50

I'll choose "The Gym Challenge?", finish the talk, then follow the road northeast to Route 2.

```python
print(pick("The Gym Challenge?").get("outcome"))
q=0
for i in range(15):
    r=scene(3000)
    s=r["state"]
    print(r.get("outcome"),r.get("log"),s.get("pos"),s.get("text"),s.get("place"))
    if r.get("outcome")!="quiet": break
    q=0 if r.get("log") else q+1
    if q>=1 and s.get("pos") and s["pos"][0]: break
if r.get("outcome")=="quiet":
    for p in ((24400,38300),(24900,37600)):
        q=go(*p)
        print(p,q.get("outcome"),(q.get("trail") or [None])[-1],q.get("nearest"),q["state"].get("text"))
        if q["state"].get("text"): break
film(300)
```

> it out for the right to challenge the Champion!  
> if you want to take part.  
> And Lee doesn’t seem to think I’m up to snuff...  
> and see if she could help!  
> You’ve got to take part, too!  
> needs to keep growing stronger, after all.  
> Keeps you motivated, right?  
> the chance to train up a bit along the way!  

### Turn 108 · 00:38:15

The paved road runs east, so I'll follow it that way toward Route 2.

```python
for p in ((25700,37700),(26600,37400),(27800,37000),(29500,36500)):
    q=go(*p)
    print(p,q.get("outcome"),(q.get("trail") or [None])[-1],q.get("nearest"),q["state"].get("text"))
    if q["state"].get("text"): break
    if q.get("outcome")=="screen changed": break
print(screen())
film(300)
```

### Turn 109 · 00:38:25

I've reached Route 2, so I'll keep going east along the dirt path; Leon should stop me to demonstrate catching.

```python
for k in range(3):
    q=walk("east",distance=2500)
    print(q.get("outcome"),(q.get("trail") or [None])[-1],q.get("nearest"),q["state"].get("text"))
    s=screen()
    if s.get("text") and s["text"][0][0]!="Route 2": break
    if not s.get("pos") or not s["pos"][0]: break
    if q.get("outcome") in("no path","blocked"): break
r=scene(2000)
print(r.get("outcome"),r.get("log"),r["state"].get("text"),r["state"].get("pos"))
film(300)
```

> Over here, Claude!  
> All right, Claude?  
> And I’m here to teach you how!  
> hope of filling in that Pokédex.  
> Lee?! Where’d you come from?  
> against others.  
> Pokémon—to cover one another’s weaknesses.  
> You encountered a wild Wooloo!  
> Out you go, Rookidee!  
> This is the way a real Champion catches Pokémon!  

### Turn 110 · 00:38:55

This is Leon's demonstration, which plays by itself, so I'll wait it out and follow the talk afterwards.

```python
q=0
for i in range(25):
    r=scene(3000)
    s=r["state"]
    if r.get("log"): print(r["log"])
    if r.get("outcome") not in("quiet","battle"):
        print(r.get("outcome"),s.get("text")); break
    q=0 if r.get("log") else q+1
    if q>=5: break
    if r.get("outcome")=="battle" or not r.get("log"): wait(150)
print(r.get("outcome"),s.get("pos"),s.get("text"))
film(300)
```

> A spray-type medicine for treating wounds. It can be used to restore 20 HP to a single Pokémon.  
> A device for catching wild Pokémon. It’s thrown like a ball at a Pokémon, comfortably encapsulating its target.  
> Wooloo was caught!  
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

### Turn 111 · 00:39:55

I'm heading east along Route 2 toward the professor's house, and I'll catch the first wild Pokémon that turns up.

```python
print(party())
r=go(31500,37200)
print(r)
print(screen())
film()
```

> Go to meet the Pokémon Professor herself!  

### Turn 112 · 00:40:06

That looks like a Rookidee, which would be an excellent first catch, so I'll follow the battle to the command screen.

```python
r=battle_wait()
print(r)
```

> You encountered a wild Rookidee!  

### Turn 113 · 00:40:12

Rookidee is easy to catch at this level, so I'm throwing a Poké Ball right away without risking a knockout.

```python
r=use_item("Poké Ball",None)
print(r)
```

> A spray-type medicine for treating wounds. It can be used to restore 20 HP to a single Pokémon.  
> A device for catching wild Pokémon. It’s thrown like a ball at a Pokémon, comfortably encapsulating its target.  
> You used a Poké Ball.  
> Rookidee was caught!  
> Your Pokémon gained Exp. Points!  
> Ember grew to Lv. 9!  
> It will bravely challenge any opponent, no matter how powerful. This Pokémon benefits from every battle—even a defeat increases its strength a bit.  

### Turn 114 · 00:40:32

Caught it on the first ball, so now I'll close the Pokédex page and get to the nickname prompt.

```python
r=press("A")
print(r)
r=wait(60)
print(screen())
```

> It will bravely challenge any opponent, no matter how powerful. This Pokémon benefits from every battle—even a defeat increases its strength a bit.  

### Turn 115 · 00:40:38

Nicknaming it Talon.

```python
r=pick("Yes")
print(r)
s=screen()
if not s.get("keyboard"):
    s=wait(60)
s=screen()
print(s.get("keyboard"))
if s.get("keyboard"):
    print(type_name("Talon"))
    print(scene(600))
```

### Turn 116 · 00:40:52

Talon is on the team, so I'll go around the grass's southern edge and continue east.

```python
r=walk_path([[29900,37500],[31500,37600],[33000,37300]],skip=True)
print(r)
print(screen())
film()
```

### Turn 117 · 00:40:57

The southern edge is blocked by bushes, so I'll run straight through the grass to the open ground on the east side and ignore the alerts.

```python
for i in range(5):
    r=go(32500,37150)
    print(r.get("outcome"),r.get("closest"),r.get("left"))
    s=r["state"]
    if r.get("outcome") not in("wild alert","suspected approach","approaching movement"):
        break
print(screen())
film()
```

### Turn 118 · 00:41:06

The path bends north past this second grass patch toward the lake, so I'll skirt the grass's right edge.

```python
for i in range(6):
    s=screen(); p=s["pos"]
    if p[2]<34500: break
    t=[33000,35800] if p[2]>36000 else [32900,34200]
    r=go(*t)
    print(r.get("outcome"),r["state"].get("pos"),r.get("left"),r.get("nearest"))
    if r.get("outcome") not in("wild alert","arrived","partway"):
        break
print(screen())
film()
```

### Turn 119 · 00:41:12

I'm pressed against a bank, so I'll cut through the grass's right side to the path that continues north.

```python
for t in [[32450,35900],[32500,35000],[32400,34000]]:
    for i in range(3):
        r=go(*t)
        print(t,r.get("outcome"),r["state"].get("pos"),r.get("left"),r.get("nearest"))
        if r.get("outcome")!="wild alert": break
    if r.get("outcome")=="screen changed": break
print(screen())
film()
```

### Turn 120 · 00:41:18

I'm snagged on the corner, so I'll step left off the bank and then push up through the grass.

```python
print(pad([[14,[-1,0]],[60,[0,1]]]))
print(film())
```

### Turn 121 · 00:41:24

I'm through the grass and can see the purple house on the lakeshore to the northeast, so I'll follow the path downhill.

```python
for t in [[32600,34300],[33200,33000],[34500,32300]]:
    for i in range(3):
        r=go(*t)
        print(t,r.get("outcome"),r["state"].get("pos"),r.get("left"),r.get("nearest"))
        if r.get("outcome")!="wild alert": break
    if r.get("outcome") in("screen changed","text","blocked"): break
print(screen())
film()
```

### Turn 122 · 00:41:31

`go()` keeps stopping on open ground, so I'll push the stick directly down the slope toward the person at the bend, who may be a Trainer.

```python
for i in range(4):
    r=pad([[60,[0.22,1]]])
    s=screen()
    print(s.get("pos"),s.get("text"))
    if s.get("text"): break
print(film())
```

> battle when their eyes meet.  

### Turn 123 · 00:41:41

A Trainer challenge gives good experience for both Pokémon, so I'll start the battle and check the opponent.

```python
print(scene(1500))
r=battle_wait()
print(r)
print(moves())
```

> You are challenged by Youngster Jake!  
> Youngster Jake sent out Skwovet!  

### Turn 124 · 00:42:00

My STAB Ember is the best hit on this Lv. 6 Skwovet, so I'll repeat it, stopping if HP drops low or a choice comes up.

```python
for i in range(5):
    r=move("Ember")
    st=r["state"]
    print(r.get("outcome"),st.get("text"))
    if r.get("outcome")!="commands": break
    hp=st.get("hp_bar_percent",{}).get("own",100)
    if hp<45: break
```

> Ember used Ember!  
> The opposing Skwovet was burned!  
> The opposing Skwovet used Tackle!  
> The opposing Skwovet was hurt by its burn!  
> A critical hit!  
> The opposing Skwovet fainted!  
> Your Pokémon gained Exp. Points!  
> You defeated Youngster Jake!  
> right at them...  
> You got 360 for winning!  

### Turn 125 · 00:43:00

Jake is beaten. Next I'll follow the road past him, then turn right by the grass toward the house.

```python
r=pad([[45,[0.1,1]],[40,[0.8,0.6]]])
print(r, screen().get("pos"))
r=pad([[50,[0.9,0.45]]])
print(r, screen().get("pos"),screen().get("text"))
film()
```

> You encountered a wild Rookidee!  

### Turn 126 · 00:43:09

Fighting costs little more than running, and Talon needs the shared experience, so I'll take it down with Ember.

```python
r=battle_wait()
print(r.get("outcome"))
for i in range(4):
    if r.get("outcome")!="commands": break
    r=move("Ember")
    st=r["state"]
    print(r.get("outcome"),st.get("hp_bar_percent"),st.get("text"))
    if st.get("hp_bar_percent",{}).get("own",100)<45: break
```

> Your team is too nervous to eat Berries!  
> Ember used Ember!  
> The wild Rookidee used Leer!  

### Turn 127 · 00:43:20

Ember took about a third of its HP, so I'll keep attacking until it faints.

```python
r=battle_wait()
for i in range(5):
    if r.get("outcome")=="quiet": r=battle_wait()
    if r.get("outcome")!="commands": break
    st=r["state"]
    if st.get("hp_bar_percent",{}).get("own",100)<40: break
    r=move("Ember")
    print(r.get("outcome"),r["state"].get("hp_bar_percent"))
```

> Ember’s Defense fell!  
> Ember used Ember!  
> The wild Rookidee used Leer!  
> The wild Rookidee fainted!  
> Your Pokémon gained Exp. Points!  
> Talon grew to Lv. 6!  

### Turn 128 · 00:43:42

Talon reached Lv. 6. I'll cross this patch to the dirt path on its far side.

```python
r=pad([[30,[0.6,0.8]],[40,[0.75,0.65]]])
print(r, screen().get("pos"),screen().get("text"))
film()
```

> You encountered a wild Rookidee!  

### Turn 129 · 00:43:50

Another Rookidee wouldn't add much experience, so I'll run from this one.

```python
r=battle_wait()
print(r.get("outcome"))
if r.get("outcome")=="commands":
    print(pick("Run").get("outcome"))
    print(scene(150).get("outcome"))
s=screen(); print(s.get("pos"),s.get("text"))
if s.get("pos") and s["pos"][0]!=0:
    print(pad([[45,[0.75,0.65]]]))
    print(screen().get("pos"),screen().get("text"))
film(200)
```

> You got away safely!  

### Turn 130 · 00:44:02

A Skwovet jumped me straight away, so I'll run again and push on out of the grass.

```python
r=battle_wait()
print(r.get("outcome"))
if r.get("outcome")=="commands":
    print(pick("Run").get("outcome"))
    print(scene(150).get("outcome"))
s=screen(); print(s.get("pos"),s.get("text"))
if s.get("pos") and s["pos"][0]!=0:
    print(pad([[50,[0.75,0.65],"B"]]))
    print(screen().get("pos"),screen().get("text"))
film(150)
```

> You encountered a wild Skwovet!  
> You got away safely!  

### Turn 131 · 00:44:13

I'm clear of the grass, so I'll pick up the item beside the sign on my way and carry on along the path.

```python
r=approach(47,talk=True)
print(r)
s=screen()
print(s.get("pos"),s.get("text"))
if s.get("text"): print(scene(300).get("log"))
elif r.get("outcome")=="blocked":
    print(press("A")); print(scene(200).get("log"))
print(screen())
film()
```

### Turn 132 · 00:44:26

`go()` turned me the wrong way, so I'll steer by stick up the path toward the sign and the item.

```python
print(pad([[45,[0.85,0.5]]]), screen().get("pos"))
r=approach(47,talk=True)
print(r)
print(screen())
film()
```

### Turn 133 · 00:44:32

I'm standing right at the ball, so I'll grab it and then hop down the ledge to the right onto the main road.

```python
print(press("A"))
print(scene(250).get("log"))
print(pad([[50,[1,0.2]]]))
print(screen())
film()
```

### Turn 134 · 00:44:46

The bank didn't let me drop here, so I'll try a bit further down along the ledge.

```python
print(pad([[16,[0,-1]],[45,[1,0]]]))
print(screen().get("pos"))
film()
```

### Turn 135 · 00:44:52

The ledge isn't passable here, so I'll go down and around its southern end.

```python
print(pad([[40,[0,-1]],[40,[1,-0.1]]]))
print(screen().get("pos"))
film()
```

### Turn 136 · 00:45:01

The sign sits on a terrace with steps on two sides, so I'll backtrack west and take the lower path beside the fence posts.

```python
print(pad([[45,[-1,0.05]]])); print(screen().get("pos"))
print(pad([[25,[-0.5,-1]],[25,[0.3,-1]]])); print(screen().get("pos"))
print(pad([[70,[1,0]]])); print(screen().get("pos"),screen().get("text"))
film()
```

### Turn 137 · 00:45:10

That got me around to the main road, and the professor's house is straight ahead, so I'll run north to it.

```python
for i in range(3):
    print(pad([[70,[0.12,1]]]).get("changed")); s=screen(); print(s.get("pos"),s.get("text"))
    if s.get("text") or not s.get("pos") or s["pos"][0]==0: break
film()
```

### Turn 138 · 00:45:20

A fence and stream block the direct route, so I'll follow the path along the fence to the right to find the crossing.

```python
print(pad([[60,[1,-0.12]]]).get("changed")); s=screen(); print(s.get("pos"),s.get("text"))
if not s.get("text") and s.get("pos") and s["pos"][0]!=0:
    print(pad([[40,[1,0]]]).get("changed")); s=screen(); print(s.get("pos"),s.get("text"))
film()
```

### Turn 139 · 00:45:33

The bridge is right ahead, so I'll cross it to the professor's front door.

```python
print(pad([[70,[0.15,1]]]).get("changed")); s=screen(); print(s.get("pos"),s.get("text"),s.get("candidates"))
if not s.get("text") and s.get("pos") and s["pos"][0]!=0:
    print(pad([[50,[0,1]]]).get("changed")); s=screen(); print(s.get("pos"),s.get("text"),s.get("candidates"),s.get("exits"))
film()
```

> I couldn’t beat Hop, but I’m gonna beat you!  

### Turn 140 · 00:45:41

Another young Trainer has challenged me at the bridge, so I'll take the battle with Ember in front.

```python
print(scene(1500).get("outcome"))
r=battle_wait()
print(r)
for i in range(6):
    if r.get("outcome")=="quiet": r=battle_wait()
    if r.get("outcome")!="commands": break
    st=r["state"]
    print(st.get("text",[])[:3], st.get("hp_bar_percent"))
    if st.get("hp_bar_percent",{}).get("own",100)<45: break
    r=move("Ember")
print(r.get("outcome"))
```

> You are challenged by Youngster Benjamin!  
> Youngster Benjamin sent out Blipbug!  
> Ember used Ember!  
> It’s super effective!  
> The opposing Blipbug fainted!  
> Your Pokémon gained Exp. Points!  
> Ember grew to Lv. 10!  
> Youngster Benjamin is about to send out Nickit.  

### Turn 141 · 00:46:22

Ember hit Lv. 10. Nickit is next, so I'll look at the switch question and keep Ember in.

```python
r=advance()
print(r)
s=r["state"]
t=[x[0] for x in screen().get("text",[])]
print(t)
if "Keep battling" in t:
    print(pick("Keep battling").get("outcome"))
```

> Youngster Benjamin is about to send out Nickit.  
> Will you switch your Pokémon?  

### Turn 142 · 00:46:31

Keeping Ember in and burning through Nickit.

```python
print(pick("Keep current Pokémon").get("outcome"))
r=battle_wait()
for i in range(8):
    if r.get("outcome")=="quiet": r=battle_wait(); continue
    if r.get("outcome")!="commands": break
    st=r["state"]
    print(st.get("text",[])[:3], st.get("hp_bar_percent"))
    if st.get("hp_bar_percent",{}).get("own",100)<45: break
    r=move("Ember")
print(r.get("outcome"),screen())
```

> Will you switch your Pokémon?  
> Youngster Benjamin sent out Nickit!  
> The opposing Nickit used Quick Attack!  
> A critical hit!  
> Ember used Ember!  
> The opposing Nickit used Tail Whip!  
> Ember’s Defense fell!  
> The opposing Nickit fainted!  
> Your Pokémon gained Exp. Points!  
> Talon grew to Lv. 7!  
> You defeated Youngster Benjamin!  
> Lose to wild Pokémon... Lose to many Trainers...  
> You got 420 for winning!  

### Turn 143 · 00:47:48

Both Trainers are done, so I'll cross the bridge to Hop, who is waiting by the front door.

```python
print(pad([[75,[0.03,1]]]).get("changed")); s=screen(); print(s.get("pos"),s.get("text"),s.get("candidates"),s.get("exits"))
if not s.get("text") and s.get("pos") and s["pos"][0]!=0:
    print(pad([[50,[0,1]]]).get("changed")); s=screen(); print(s.get("pos"),s.get("text"),s.get("candidates"),s.get("exits"))
print(scene(2000))
film()
```

> Look! There’s the professor!  
> Dynamax phenomenon yet?  
> The whole thing is still full of questions.  
> over my research, but...  
> Dear me, I’m sorry.  
> I didn’t even notice my guests!  
> My name is Magnolia.  
> Now come, let’s head indoors.  
> I see Wooloo has made some new friends.  
> And you must be Claude.  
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

### Turn 144 · 00:49:03

Leon will heal us before the battle, so I don't need a Potion. I'll keep the scene going until the battle with Hop starts.

```python
for i in range(4):
    r=scene(3000)
    print(r.get("outcome"),r.get("log"))
    if r.get("outcome") not in("quiet","limit"): break
print(screen())
```

> I’ll be waiting outside, Claude!  

### Turn 145 · 00:49:18

The shoes and umbrellas show the front door is in the hall to the right, so I'm heading there.

```python
print(pad([[40,[1,0]]]).get("changed")); s=screen(); print(s.get("pos"),s.get("exits"),s.get("candidates"))
print(pad([[30,[0,-1]]]).get("changed")); s=screen(); print(s.get("pos"),s.get("exits"),s.get("text"))
film()
```

### Turn 146 · 00:49:27

The exit is the gap below the rug, so I'll line up with it and walk out.

```python
print(pad([[4,[-0.5,0.9]],[13,[-1,0]]]).get("changed")); s=screen(); print(s.get("pos"))
r=go(2296,850); print(r.get("outcome"),r["state"].get("pos"))
print(pad([[40,[0,-1]]]).get("changed")); s=screen(); print(s.get("pos"),s.get("place"),s.get("text"))
film()
```

### Turn 147 · 00:49:36

I'm outside at dusk and the game has autosaved. Hop should be waiting at the battle court to the southwest.

```python
print(pad([[25,[-0.1,-1]],[25,[-1,-0.1]]]).get("changed")); s=screen(); print(s.get("pos"),s.get("text"),s.get("candidates"))
film()
```

### Turn 148 · 00:49:41

A garden blocks the way, so I'll go out through the gate and then left onto the court.

```python
print(pad([[12,[1,-0.3]],[34,[0.05,-1]],[45,[-1,-0.35]]]).get("changed")); s=screen(); print(s.get("pos"),s.get("text"),s.get("candidates"))
film()
```

> Hurry it up, Claude!  

### Turn 149 · 00:49:46

Hop's scene has started, so I'll follow it into the battle.

```python
for i in range(6):
    r=scene(3000)
    print(r.get("outcome"),r.get("log"))
    if r.get("outcome") not in("quiet","limit"): break
print(screen())
```

### Turn 150 · 00:49:50

It's only a shouted line with an advance arrow, so I'll press A to dismiss it and continue the scene.

```python
print(press("A"))
for i in range(5):
    r=scene(3000)
    print(r.get("outcome"),r.get("log"))
    if r.get("outcome") not in("quiet","limit"): break
print(screen())
film()
```

> that endorsement!  

### Turn 151 · 00:49:54

One more shouted line to dismiss, then I'll walk down and left onto the court.

```python
print(press("A").get("text"))
s=screen(); print(s.get("text"))
if not s.get("text"):
    print(pad([[25,[0,-1]],[45,[-1,-0.1]]])); s=screen(); print(s.get("pos"),s.get("text"))
film()
```

> that endorsement!  

### Turn 152 · 00:50:02

I'm right in front of Hop, so I'll face him, talk, and go into the battle.

```python
stick(0,1,4)
r=press("A"); print(r.get("text"))
for i in range(6):
    r=scene(3000)
    print(r.get("outcome"),r.get("log"))
    if r.get("outcome") not in("quiet","limit"): break
print(screen())
```

> Trainer there is!  
> take part in the Gym Challenge!  
> prove to Lee that we’ve got what it takes!  
> I need to prepare...  

### Turn 153 · 00:50:11

Ember is Lv. 10 and Leon heals us first, so I'm ready to accept.

```python
print(pick("Of course!").get("outcome"))
for i in range(5):
    r=scene(3000)
    print(r.get("outcome"),r.get("log"))
    if r.get("outcome") not in("quiet","limit"): break
r=battle_wait()
print(r)
```

> prove to Lee that we’ve got what it takes!  
> young Trainers battle, too.  
> part in. That’s how I’ve gotten to where I am today.  
> So show me something good in this battle!  
> It’s time for my legend to begin!  
> You are challenged by Pokémon Trainer Hop!  
> Pokémon Trainer Hop sent out Wooloo!  
> Have you gotten a bit stronger?  
> Me and my team will put you to the test and see!  

### Turn 154 · 00:50:52

Ember is at full HP and outlevels Wooloo, so I'll keep using Ember and stay in when asked about switching.

```python
r=None
use=True
for i in range(14):
    if use: r=move("Ember"); use=False
    o=r.get("outcome"); st=r["state"]
    t=[x[0] for x in screen().get("text",[])]
    print(o,t[:8],st.get("hp_bar_percent"))
    if o=="commands":
        if st.get("hp_bar_percent",{}).get("own",100)<50: break
        use=True
    elif o=="quiet": r=battle_wait()
    elif o=="choice":
        if "Keep current Pokémon" in t:
            pick("Keep current Pokémon"); r=battle_wait()
        elif screen().get("next_page"):
            advance(); r={"outcome":"choice","state":screen()}
        else: break
    else: break
```

> Ember used Ember!  
> The opposing Wooloo used Tackle!  
> The opposing Wooloo fainted!  
> Your Pokémon gained Exp. Points!  
> Talon grew to Lv. 8!  
> Talon learned Hone Claws!  
> Pokémon Trainer Hop is about to send out Grookey.  
> Will you switch your Pokémon?  
> Pokémon Trainer Hop sent out Grookey!  
> It’s super effective!  
> Well, look at you!  
> Seems you’ve really learned your type matchups!  
> The opposing Grookey used Scratch!  
> The opposing Grookey fainted!  
> Ember grew to Lv. 11!  
> Pokémon Trainer Hop is about to send out Rookidee.  
> It’ll be a close one!  
> But that’s exactly my sort of match!  
> Pokémon Trainer Hop sent out Rookidee!  
> Your team is too nervous to eat Berries!  
> The opposing Rookidee was burned!  
> The opposing Rookidee used Peck!  
> The opposing Rookidee was hurt by its burn!  
> The opposing Rookidee fainted!  
> You defeated Pokémon Trainer Hop!  
> Oof! Gutted that I lost...  
> But I’d expect nothing less from my rival!  
> You got 640 for winning!  

### Turn 155 · 00:53:30

That's a clean win: Ember is Lv. 11 and Talon is Lv. 8. Next is the endorsement scene.

```python
e=0
for i in range(12):
    r=scene(3000)
    print(r.get("outcome"),r.get("frames"),[l[-1] for l in r.get("log",[])])
    if r.get("outcome") not in("quiet","limit"): break
    if not r.get("log"):
        e+=1
        if e>=3: break
        wait(75)
    else: e=0
print(screen())
```

> And I even got my Poké Ball throw perfect, too!  
> The sting of defeat and the joy of victory...  
> two of us getting stronger, right?  
> Well, after seeing a match like that one...  
> an endorsement as Champion!  
> A letter of recommendation that you’ll need in order to participate in the Gym Challenge.  
> way through the Gym Challenge to reach you!  

### Turn 156 · 00:53:55

We both have our endorsements now, and I'll keep the scene moving through the Dynamax Band part.

```python
e=0
for i in range(14):
    r=scene(3000)
    print(r.get("outcome"),r.get("frames"),[l[-1] for l in r.get("log",[])])
    o=r.get("outcome")
    if o=="item":
        continue
    if o not in("quiet","limit"): break
    if not r.get("log"):
        e+=1
        if e>=3: break
        wait(75)
    else: e=0
print(screen())
```

> way through the Gym Challenge to reach you!  
> around the edges, but it was a proper battle.  
> in every last cell in our bodies!  
> things like how you throw your Poké Ball out...  
> Things that have nothing to do with real strength.  
> seems you really have grown a bit, Little Brother!  
> battles out of you, too, Claude.  
> All right, Claude!  
> another to aim for that Champion’s title!  
> Against one another?  

### Turn 157 · 00:54:10

Absolutely! Then on through the rest of the scene.

```python
print(pick("Absolutely!").get("outcome"))
e=0
for i in range(14):
    r=scene(3000)
    print(r.get("outcome"),r.get("frames"),[l[-1] for l in r.get("log",[])])
    o=r.get("outcome")
    if o=="item":
        continue
    if o not in("quiet","limit"): break
    if not r.get("log"):
        e+=1
        if e>=3: break
        wait(75)
    else: e=0
print(screen())
```

> another to aim for that Champion’s title!  
> the more our Pokémon will grow.  
> Claude! Would you look at this?  
> A stone found in the Galar region with a mysterious power. It’s said that your dreams come true if you find one.  
> With one of these, my Pokémon can Dynamax!  
> They’re gonna be massive! YES!  

### Turn 158 · 00:54:44

Got a Wishing Star. An item card needs a press of A, so I've added that to the loop.

```python
e=0
for i in range(16):
    r=scene(3000)
    print(r.get("outcome"),r.get("frames"),[l[-1] for l in r.get("log",[])])
    o=r.get("outcome")
    if o=="item":
        press("A"); continue
    if o not in("quiet","limit"): break
    if not r.get("log"):
        e+=1
        if e>=3: break
        wait(75)
    else: e=0
print(screen())
```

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

### Turn 159 · 00:55:53

I'll keep following the morning scene, closing item cards as they appear, until I can move again.

```python
empty = 0
for i in range(14):
    r = scene(3000)
    o = r.get("outcome")
    print(o, r.get("frames"), [l[-1] for l in r.get("log", [])])
    if o == "item":
        press("A")
        empty = 0
        continue
    if o == "choice":
        break
    if not r.get("log"):
        empty += 1
        if empty >= 3:
            break
        wait(60)
    else:
        empty = 0
```

> It’s morning at last!  
> And time for our adventure to truly start!  
> Good morning to you, young Challengers.  
> can tell me about it?  
> even weirder Pokémon appeared...  
> Claude tried to fight it off!  
> But then I think we both passed out or something.  
> It’s all pretty hazy.  
> A right fount of information you are.  
> Claude, Hop, these are for you.  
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
> Come on, Claude!  
> I’ll beat you to the station!  

### Turn 160 · 00:56:43

I can move again, so I'll leave the house and start back along Route 2 toward the station.

```python
r = go(2263,797)
print(r.get("outcome"), r.get("pos"))
r = stick(0,-1,45)
r = wait(60)
s = screen()
print(s.get("pos"), s.get("place"), s.get("text"))
if s.get("pos") and s["pos"][0] > 20000:
    r = walk_path([[38106,27598],[38063,28956],[37851,30003],[37237,29974],[36223,29620],[35702,30449],[35317,31488],[34840,32728],[33747,32949]], tol=200, skip=True)
    print(r.get("outcome"), r.get("waypoints"))
```

> One last thing before we race, Claude.  
> See, I’ve got some great advice for you!  

### Turn 161 · 00:56:55

I'll hear Hop out, then follow the known route back to Wedgehurst.

```python
for i in range(4):
    r = scene(3000)
    print(r.get("outcome"), [l[-1] for l in r.get("log", [])])
    if r.get("outcome") == "item":
        press("A"); continue
    if r.get("outcome") == "choice": break
    if not r.get("log"): break
    wait(45)
s = screen()
if not s.get("text"):
    pts = [[38106,27598],[38063,28956],[37851,30003],[37237,29974],[36223,29620],[35702,30449],[35317,31488],[34840,32728],[33747,32949]]
    for k in range(4):
        r = walk_path(pts, tol=220, skip=True)
        w = r.get("waypoints") or []
        print(r.get("outcome"), len(w), w[-1] if w else None)
        done = sum(1 for x in w if x.get("outcome") in ("arrived","reached","skipped"))
        pts = pts[done:]
        if not pts or screen().get("text"): break
```

> One last thing before we race, Claude.  
> See, I’ve got some great advice for you!  
> wandering about out of the tall grass, yeah?  
> those Pokémon won’t pay you any notice.  
> But on the other hand...  
> their attention!  
> You remember Wedgehurst Station, right?  
> Where we went to pick up Lee before.  
> That’ll be the goal, so see you there!  

### Turn 162 · 00:57:19

Hop has run ahead, so I'll walk back along Route 2, repeating any leg that gets interrupted.

```python
pts = [[38106,27598],[38063,28956],[37851,30003],[37237,29974],[36223,29620],[35702,30449],[35317,31488],[34840,32728],[33747,32949],[33136,33071],[32484,33994],[32208,35321]]
i = 0; tries = 0
while i < len(pts) and tries < 22:
    tries += 1
    r = go(*pts[i])
    s = r.get("state") or {}
    p = s.get("pos") or screen().get("pos")
    if not p: 
        print("nopos", r.get("outcome")); break
    d = math.hypot(p[0]-pts[i][0], p[2]-pts[i][1])
    print(i, r.get("outcome"), p, int(d))
    if d < 260: i += 1; continue
    t = screen()
    if t.get("text") or r.get("outcome") in ("screen changed","battle"):
        break
print("at", i, tries)
```

### Turn 163 · 00:57:40

A wild Skwovet has stopped me. Ember can take it out quickly for some experience.

```python
r = battle_wait()
print(r.get("outcome"))
for t in range(6):
    if r.get("outcome") == "quiet":
        r = battle_wait(); continue
    if r.get("outcome") != "commands": break
    r = move("Ember")
    print(r.get("outcome"), r.get("hp_changes"))
```

> You encountered a wild Skwovet!  
> Ember used Ember!  
> A critical hit!  
> The wild Skwovet restored its health using its Oran Berry!  
> The wild Skwovet had its HP restored.  
> The wild Skwovet used Bite!  
> The wild Skwovet used Tackle!  
> The wild Skwovet fainted!  
> Your Pokémon gained Exp. Points!  
> Talon grew to Lv. 9!  

### Turn 164 · 00:58:29

Talon reached Lv9. I'll carry on west along Route 2 toward town and run from any further wild battles.

```python
pts = [[33136,33071],[32484,33994],[32208,35321],[32200,36580],[29900,37000],[29376,37335],[27990,37423],[26600,37413],[25748,37706],[24900,37600],[24388,38298],[24464,38988],[24250,39900],[24880,40118]]
i = 0; tries = 0; last = None; stuck = 0
while i < len(pts) and tries < 32:
    tries += 1
    r = go(*pts[i])
    t = screen()
    p = t.get("pos")
    if not p or p[0] == 0 or p[0] < 20000 or t.get("text"):
        print("stop", i, r.get("outcome"), p, t.get("text"))
        if p and 0 < p[0] < 20000: break
        b = battle_wait()
        print("b", b.get("outcome"))
        if b.get("outcome") == "quiet": b = battle_wait()
        if b.get("outcome") == "commands":
            pick("Run"); q = scene(150); print("run", q.get("outcome"), q.get("log"))
            continue
        break
    d = math.hypot(p[0]-pts[i][0], p[2]-pts[i][1])
    print(i, r.get("outcome"), p, int(d))
    if d < 280: i += 1; stuck = 0; continue
    if last and math.hypot(p[0]-last[0], p[2]-last[2]) < 40:
        stuck += 1
        if stuck >= 3: break
    last = p
print("at", i, tries)
```

> You encountered a wild Skwovet!  
> You got away safely!  

### Turn 165 · 00:58:58

The ledge on my right is blocking me, so I'll move left through the grass and then down the dirt path.

```python
r = pad([[25,[-1,0]],[30,[-0.6,-0.8]]])
t = screen(); print(t.get("pos"), t.get("text"), t.get("hp_bar_percent"))
pts = [[31700,36650],[29900,37000],[29376,37335],[27990,37423],[26600,37413],[25748,37706],[24900,37600],[24388,38298],[24464,38988],[24250,39900],[24880,40118]]
i = 0; tries = 0; last = None; stuck = 0
while i < len(pts) and tries < 30:
    tries += 1
    r = go(*pts[i])
    t = screen(); p = t.get("pos")
    if not p or p[0] < 20000 or t.get("text"):
        print("stop", i, r.get("outcome"), p, t.get("text"))
        if p and 0 < p[0] < 20000: break
        b = battle_wait()
        if b.get("outcome") == "quiet": b = battle_wait()
        print("b", b.get("outcome"))
        if b.get("outcome") == "commands":
            pick("Run"); q = scene(150); print("run", q.get("outcome"))
            continue
        break
    d = math.hypot(p[0]-pts[i][0], p[2]-pts[i][1])
    print(i, r.get("outcome"), p, int(d))
    if d < 280: i += 1; stuck = 0; continue
    if last and math.hypot(p[0]-last[0], p[2]-last[2]) < 40:
        stuck += 1
        if stuck == 1: pad([[20,[-1,0.2]]])
        if stuck >= 3: break
    last = p
print("at", i, tries)
```

> You encountered a wild Seedot!  
> You got away safely!  
> You encountered a wild Blipbug!  

### Turn 166 · 00:59:58

I'm in Wedgehurst. I'll skip the Center, use one Potion on Ember and head straight for the station.

```python
u = use_item("Potion","Ember")
print(u.get("outcome"), u.get("used"), u.get("reason"), u.get("party"))
pts = [[26600,37413],[25748,37706],[24900,37600],[24388,38298],[24464,38988],[24250,39900],[23967,40839],[23900,41284],[23928,42412],[23912,42649],[22899,42200],[22899,41960]]
i = 0; tries = 0; last = None; stuck = 0
while i < len(pts) and tries < 28:
    tries += 1
    r = go(*pts[i])
    t = screen(); p = t.get("pos")
    if not p or p[0] < 20000:
        print("stop", i, r.get("outcome"), p, t.get("text")); break
    d = math.hypot(p[0]-pts[i][0], p[2]-pts[i][1])
    print(i, r.get("outcome"), p, int(d), t.get("text"))
    if d < 220: i += 1; stuck = 0; continue
    if t.get("text") and t.get("next_page"): break
    if last and math.hypot(p[0]-last[0], p[2]-last[2]) < 40:
        stuck += 1
        if stuck >= 3: break
    last = p
print("at", i, tries, [e for e in (screen().get("exits") or [])])
```

> You should make your way back to the train station in Wedgehurst!  
> A spray-type medicine for treating wounds. It can be used to restore 20 HP to a single Pokémon.  
> Which Pokémon will you use it on?  
> Come on, Claude!  
> You’ll never beat me to the station at that pace!  

### Turn 167 · 01:00:32

Hop is calling me on. I'll clear his line and walk the last stretch into the station.

```python
r = press("A")
for k in range(3):
    q = scene(1500); print(q.get("outcome"), q.get("log"))
    if q.get("outcome") == "choice": press("A"); continue
    if not q.get("log"): break
pts = [[24250,39900],[23967,40839],[23900,41284],[23928,42412],[23912,42649],[22899,42200],[22899,41960]]
i = 0; tries = 0; last = None; stuck = 0
while i < len(pts) and tries < 22:
    tries += 1
    r = go(*pts[i])
    t = screen(); p = t.get("pos")
    if not p or p[0] < 20000:
        print("stop", i, r.get("outcome"), p); break
    d = math.hypot(p[0]-pts[i][0], p[2]-pts[i][1])
    print(i, r.get("outcome"), p, int(d))
    if t.get("text") and t.get("next_page"): break
    if d < 220: i += 1; stuck = 0; continue
    if last and math.hypot(p[0]-last[0], p[2]-last[2]) < 40:
        stuck += 1
        if stuck >= 3: break
    last = p
t = screen(); p = t.get("pos")
print(p, t.get("exits"))
if i >= len(pts) and p and p[0] > 20000:
    r = pad([[40,[0,1]]]); wait(60); print(screen().get("pos"))
```

### Turn 168 · 01:00:47

The scene is over, though I didn't move on the first try. I'll push down with the stick, then resume the route.

```python
r = pad([[40,[0,-1]]])
t = screen(); print(t.get("pos"), t.get("text"))
pts = [[24250,39900],[23967,40839],[23900,41284],[23928,42412],[23912,42649],[22899,42200],[22899,41960]]
i = 0; tries = 0; last = None; stuck = 0
while i < len(pts) and tries < 22:
    tries += 1
    r = go(*pts[i])
    t = screen(); p = t.get("pos")
    if not p or p[0] < 20000:
        print("stop", i, r.get("outcome"), p); break
    d = math.hypot(p[0]-pts[i][0], p[2]-pts[i][1])
    print(i, r.get("outcome"), p, int(d))
    if t.get("text") and t.get("next_page"): break
    if d < 220: i += 1; stuck = 0; continue
    if last and math.hypot(p[0]-last[0], p[2]-last[2]) < 40:
        stuck += 1
        pad([[15,[0.7,-0.7]]])
        if stuck >= 3: break
    last = p
t = screen(); p = t.get("pos")
print(p, t.get("exits"))
if i >= len(pts) and p and p[0] > 20000:
    r = pad([[40,[0,1]]]); wait(60); print(screen().get("pos"))
```

> So, out with it, Claude!  
> How many did you catch?  

### Turn 169 · 01:01:01

Hop is waiting at the station, so I'll play through this scene and close any item cards.

```python
empty = 0
for i in range(16):
    r = scene(3000)
    o = r.get("outcome")
    print(o, r.get("frames"), [" ".join(l[1:]) for l in r.get("log", [])], (r.get("state") or {}).get("text"))
    if o == "item":
        press("A"); empty = 0; continue
    if o == "choice": break
    if not r.get("log"):
        empty += 1
        if empty >= 3: break
        wait(60)
    else: empty = 0
```

> So, out with it, Claude!  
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

### Turn 170 · 01:01:29

I have the Swift TM, and now I'll go into the station.

```python
r = approach(40)
print(r.get("outcome"))
wait(60)
t = screen()
print(t.get("pos"), t.get("text"), t.get("candidates"), t.get("exits"))
for k in range(3):
    q = scene(1500); print(q.get("outcome"), q.get("log"))
    if not q.get("log"): break
```

> Not quite so fast, you two.  
> What’re you doing here, Mum?  
> you chose Grookey as a partner, darling.  
> know that you two were setting out.  
> on your way. All the kit you’ll need for camping!  
> Everything you need to set up a tent and get cooking in a Wild Area or at a camping spot.  

### Turn 171 · 01:01:56

I have the Camping Gear. I'll follow the goodbyes and the train ride toward the Wild Area.

```python
empty = 0
for i in range(18):
    r = scene(3000)
    o = r.get("outcome")
    print(o, r.get("frames"), [" ".join(l[1:]) for l in r.get("log", [])], (r.get("state") or {}).get("pos"))
    if o == "item":
        press("A"); empty = 0; continue
    if o == "choice": break
    if not r.get("log"):
        empty += 1
        if empty >= 4: break
        wait(75)
    else: empty = 0
t = screen(); print(t.get("place"), t.get("candidates"), t.get("exits"))
```

> your partner are together, I know you’ll be fine.  
> mother to the first ever pair of Champion brothers!  
> Because I’m certain to be the Champion next.  
> You’ll be welcome back home anytime!  
> Anyway, do have fun and take care of yourselves!  

### Turn 172 · 01:02:06

I'll answer "We're off!" and carry on through the train scene.

```python
r = pick("We’re off!")
print(r.get("outcome"))
empty = 0
for i in range(18):
    r = scene(3000)
    o = r.get("outcome")
    print(o, r.get("frames"), [" ".join(l[1:]) for l in r.get("log", [])], (r.get("state") or {}).get("pos"))
    if o == "item":
        press("A"); empty = 0; continue
    if o == "choice": break
    if not r.get("log"):
        empty += 1
        if empty >= 4: break
        wait(75)
    else: empty = 0
t = screen(); print(t.get("place"), t.get("candidates"), t.get("exits"))
```

> Wish us luck! Not that we’ll need it.  
> of Pokémon out there waiting for us!  
> than that train can go, Claude!  
> Come on! We’re off!  
> Isn’t this the Wild Area?  
> What’re we stopped here for?  
> This is the Wild Area Station, make no mistake.  
> to a flock of Wooloo on the tracks.  
> What’s there to be sorry about?  
> This is brilliant!  

### Turn 173 · 01:02:36

We're at the Wild Area Station. I'll answer Hop and play on until I can move.

```python
r = pick("Brilliant?")
print(r.get("outcome"))
empty = 0
for i in range(14):
    r = scene(3000)
    o = r.get("outcome")
    print(o, r.get("frames"), [" ".join(l[1:]) for l in r.get("log", [])], (r.get("state") or {}).get("pos"))
    if o == "item":
        press("A"); empty = 0; continue
    if o == "choice": break
    if not r.get("log"):
        empty += 1
        if empty >= 2: break
        wait(45)
    else: empty = 0
t = screen(); print(t.get("pos"), t.get("place"), t.get("candidates"), t.get("exits"))
```

> What’s there to be sorry about?  
> This is brilliant!  
> This Wild Area is massive!  
> There are loads of Pokémon to battle here!  
> You get it, don’t you, Claude?  
> the greatest team!  

### Turn 174 · 01:02:48

I can move again, so I'll head out of the station into the Wild Area.

```python
r = go(1263,995)
print(r.get("outcome"), r.get("pos"))
t = screen()
if (t.get("pos") or [0])[0] < 3000 and not t.get("text"):
    pad([[40,[0,-1]]]); wait(75)
t = screen()
print(t.get("pos"), t.get("place"), t.get("text"))
empty = 0
for i in range(12):
    r = scene(3000)
    o = r.get("outcome")
    print(o, r.get("frames"), [" ".join(l[1:]) for l in r.get("log", [])], (r.get("state") or {}).get("pos"))
    if o == "item":
        press("A"); empty = 0; continue
    if o == "choice": break
    if not r.get("log"):
        empty += 1
        if empty >= 2: break
        wait(45)
    else: empty = 0
t = screen(); print(t.get("candidates"), t.get("exits"))
film()
```

> Find your way through the Wild Area to reach Motostoke next!  

### Turn 175 · 01:03:04

I'm outside in the Wild Area with Motostoke's towers ahead. I'll walk toward them and see what triggers.

```python
r = walk("north", distance=2500)
print(r.get("outcome"), r.get("why"), r.get("left"))
t = screen(); print(t.get("pos"), t.get("place"), t.get("text"))
empty = 0
for i in range(12):
    r = scene(3000)
    o = r.get("outcome")
    print(o, r.get("frames"), [" ".join(l[1:]) for l in r.get("log", [])], (r.get("state") or {}).get("pos"))
    if o == "item":
        press("A"); empty = 0; continue
    if o == "choice": break
    if not r.get("log"):
        empty += 1
        if empty >= 2: break
        wait(45)
    else: empty = 0
t = screen(); print(t.get("pos"), t.get("candidates"), t.get("exits"))
```

> That’s Motostoke, way off that way!  
> Pokémon waiting to be met!  
> And if it isn’t Sonia.  

### Turn 176 · 01:03:32

I'll answer Sonia and play through the rest of her scene.

```python
r = pick("That sounds rough")
print(r.get("outcome"))
empty = 0
for i in range(16):
    r = scene(3000)
    o = r.get("outcome")
    print(o, r.get("frames"), [" ".join(l[1:]) for l in r.get("log", [])], (r.get("state") or {}).get("pos"))
    if o == "item":
        press("A"); empty = 0; continue
    if o == "choice": break
    if not r.get("log"):
        empty += 1
        if empty >= 2: break
        wait(45)
    else: empty = 0
t = screen(); print(t.get("pos"), t.get("place"), t.get("candidates"), t.get("exits"))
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
> that emit a red beam of light.  
> If you think you’re up to it, check them out.  
> There’ll be Dynamax Pokémon lurking inside!  
> little treat from me?  
> A device that allows you to access the Pokémon storage system. There are some places where it won’t work.  
> You can use the Pokémon Box Link to access your Pokémon Boxes while you’re on the road. You’ll be able to add Pokémon to your party or transfer Pokémon from your party to a Box.  You can access your Boxes by selecting Pokémon from the X menu and then pressing the R Button.  

### Turn 177 · 01:04:17

I'll close the Box Link card and finish the scene.

```python
press("A")
empty = 0
for i in range(10):
    r = scene(2000)
    o = r.get("outcome")
    print(o, r.get("frames"), [" ".join(l[1:]) for l in r.get("log", [])], (r.get("state") or {}).get("pos"), (r.get("state") or {}).get("text"))
    if o in ("item", "text"):
        press("A"); empty = 0; continue
    if o == "choice": break
    if not r.get("log"):
        empty += 1
        if empty >= 2: break
        wait(45)
    else: empty = 0
t = screen(); print(t.get("pos"), t.get("place"), t.get("candidates"), t.get("exits"))
```

> to your team. Nice, right?  
> like, and fill in some more of your Pokédex!  
> The Wild Area is waiting for you!  
> This is the start of your real adventure!  

### Turn 178 · 01:04:42

Looks like a camera pan over the field. I'll let it finish and check where I stand.

```python
wait(90)
for i in range(4):
    r = scene(1500)
    print(r.get("outcome"), r.get("frames"), [" ".join(l[1:]) for l in r.get("log", [])], (r.get("state") or {}).get("text"))
    if r.get("outcome") in ("item","text"): press("A"); continue
    if not r.get("log"): break
r = walk("north", distance=1200, center=True)
print(r.get("outcome"), r.get("why"))
t = screen(); print(t.get("pos"), t.get("place"), t.get("text"), t.get("candidates"))
film()
```

### Turn 179 · 01:04:51

I'm in Rolling Fields, where the first Pokémon I meet is my one catch. I'll walk toward the middle and look around before touching any grass.

```python
r = walk("north", distance=1800, center=True)
print(r.get("outcome"), r.get("why"), r.get("left"))
t = screen(); print(t.get("pos"), t.get("place"), t.get("text"), t.get("candidates"))
```

### Turn 180 · 01:04:59

No Pokémon in sight yet, so I'll keep going north toward the grass between the lakes.

```python
r = walk("north", distance=2200, center=True)
print(r.get("outcome"), r.get("why"), r.get("left"))
t = screen(); print(t.get("pos"), t.get("place"), t.get("text"), t.get("candidates"))
film()
```

### Turn 181 · 01:05:12

There's a patch of tall grass just to the left. I'll walk into it for my Rolling Fields encounter.

```python
r = walk("northwest", distance=1900, center=True)
print(r.get("outcome"), r.get("why"), r.get("left"))
t = screen(); print(t.get("pos"), t.get("place"), t.get("text"), t.get("candidates"))
film()
```

### Turn 182 · 01:05:20

Something is flying around at the top right. I'll step into the grass and see what comes out.

```python
for k in range(6):
    d = ["northwest","east","west","north","south","west"][k]
    r = walk(d, distance=700)
    t = screen()
    print(d, r.get("outcome"), t.get("pos"), t.get("text"))
    if t.get("pos") == [0,0,0] or t.get("hp_bar_percent") or r.get("outcome") == "screen changed":
        b = battle_wait()
        if b.get("outcome") == "quiet": b = battle_wait()
        print(b.get("outcome"), (b.get("state") or {}).get("text"))
        break
film()
```

> You encountered a wild Pidove!  
> The sunlight is harsh!  

### Turn 183 · 01:05:33

It's a Pidove, and this is my one Rolling Fields catch. It should be easy to catch, so I'll throw a Poké Ball straight away.

```python
r = use_item("Poké Ball", None)
print(r.get("outcome"), r.get("had"), r.get("messages"))
t = screen(); print(t.get("text"))
if r.get("outcome") == "commands":
    r = use_item("Poké Ball", None)
    print(r.get("outcome"), r.get("had"), r.get("messages"))
```

> A spray-type medicine for treating wounds. It can be used to restore 20 HP to a single Pokémon.  
> A device for catching wild Pokémon. It’s thrown like a ball at a Pokémon, comfortably encapsulating its target.  
> You used a Poké Ball.  
> Pidove was caught!  
> Your Pokémon gained Exp. Points!  
> Where people go, these Pokémon follow. If you’re scattering food for them, be careful— several hundred of them can gather at once.  

### Turn 184 · 01:06:12

Got it on the first ball. I'll nickname it Percy and get back to the field.

```python
press("A")
r = scene(600)
print(r.get("outcome"), (r.get("state") or {}).get("text"))
t = screen()
if any("Yes" == x[0] for x in (t.get("text") or [])):
    r = pick("Yes"); print(r.get("outcome"))
    wait(30)
    t = screen()
    if not t.get("keyboard"): wait(30); t = screen()
    print(t.get("keyboard"))
    r = type_name("Percy"); print(r.get("outcome") if isinstance(r, dict) else r)
    for k in range(4):
        q = scene(900); print(q.get("outcome"), q.get("log"), (q.get("state") or {}).get("text"))
        if q.get("outcome") in ("choice","field"): break
        if q.get("outcome") == "quiet" and not q.get("log"): break
t = screen(); print(t.get("pos"), t.get("text"))
```

> Where people go, these Pokémon follow. If you’re scattering food for them, be careful— several hundred of them can gather at once.  

### Turn 185 · 01:06:37

Percy has joined the team. Next I'll go west toward Dappled Grove, which counts as its own place, and walk around this grass to avoid extra battles.

```python
r = walk("west", distance=2500, center=True)
print(r.get("outcome"), r.get("why"), r.get("left"))
t = screen(); print(t.get("pos"), t.get("place"), t.get("text"))
if t.get("pos") == [0,0,0] or t.get("hp_bar_percent"):
    b = battle_wait()
    if b.get("outcome") == "quiet": b = battle_wait()
    if b.get("outcome") == "commands":
        print((b.get("state") or {}).get("text"))
        pick("Run"); print(scene(150).get("outcome"))
        r = walk("west", distance=2500, center=True); print(r.get("outcome"))
film()
```

### Turn 186 · 01:06:47

I'm in deep grass still in Rolling Fields. I'll keep going west until the zone name changes, running from anything that jumps me.

```python
for k in range(5):
    r = walk("west", distance=2600, center=True)
    t = screen()
    print(r.get("outcome"), t.get("pos"), t.get("place"), t.get("text"))
    names = " ".join(str(x[0]) for x in (t.get("text") or []))
    if "Dappled" in names or "Watchtower" in names or "Axewell" in names: break
    if t.get("pos") == [0,0,0] or t.get("hp_bar_percent") or r.get("outcome") == "not in field":
        b = battle_wait()
        if b.get("outcome") == "quiet": b = battle_wait()
        print([x[0] for x in ((b.get("state") or {}).get("text") or [])][:3])
        if b.get("outcome") == "commands":
            pick("Run"); print(scene(150).get("outcome"))
        else: break
film(300)
```

> You encountered a wild Vulpix!  
> The sunlight is harsh!  
> You got away safely!  
> You found a note! Did someone drop it here?  
> you’re in the Wild Area!  
> you’ll find you can see a wider view of things!  

### Turn 187 · 01:07:25

A sign note, nothing more. The gap in the trees ahead should lead to Dappled Grove, so I'll keep going west.

```python
for k in range(5):
    r = walk("west", distance=3000, center=True)
    t = screen()
    print(r.get("outcome"), t.get("pos"), t.get("place"), t.get("text"))
    names = " ".join(str(x[0]) for x in (t.get("text") or []))
    if "Dappled" in names or "Watchtower" in names or "Axewell" in names: break
    if t.get("pos") == [0,0,0] or t.get("hp_bar_percent") or r.get("outcome") == "not in field":
        b = battle_wait()
        if b.get("outcome") == "quiet": b = battle_wait()
        print([x[0] for x in ((b.get("state") or {}).get("text") or [])][:3])
        if b.get("outcome") == "commands":
            pick("Run"); print(scene(150).get("outcome"))
        elif b.get("outcome") != "field": break
    elif r.get("outcome") == "blocked":
        print(r.get("why"), r.get("left")); break
film(300)
```

> You encountered a wild Baltoy!  
> The sunlight is harsh!  
> You got away safely!  
> You encountered a wild Mudbray!  

### Turn 188 · 01:08:20

Wild Pokémon keep finding me in this grass. The opening ahead is close, so I'll push through and check the zone name as I go.

```python
for k in range(7):
    r = walk("west", distance=2600, center=True)
    t = screen()
    names = " ".join(str(x[0]) for x in (t.get("text") or []))
    print(r.get("outcome"), t.get("pos"), t.get("place"), names[:80])
    if "Dappled" in names or "Watchtower" in names or "Axewell" in names: break
    if t.get("pos") == [0,0,0] or t.get("hp_bar_percent") or r.get("outcome") == "not in field":
        b = battle_wait()
        if b.get("outcome") == "quiet": b = battle_wait()
        print([x[0] for x in ((b.get("state") or {}).get("text") or [])][:3])
        if b.get("outcome") == "commands":
            pick("Run"); print(scene(150).get("outcome"))
        elif b.get("outcome") != "field": break
    elif r.get("outcome") == "blocked":
        print(r.get("why"), r.get("left")); break
film(300)
```

> You encountered a wild Baltoy!  
> The sunlight is harsh!  
> You got away safely!  
> You encountered a wild Bunnelby!  
> You encountered a wild Vulpix!  

### Turn 189 · 01:09:10

I'm out of the grass, and a dirt path runs into the trees ahead. I'll follow it west and stop as soon as the zone name changes.

```python
for k in range(5):
    r = walk("west", distance=2200, center=True)
    t = screen()
    names = " ".join(str(x[0]) for x in (t.get("text") or []))
    print(r.get("outcome"), t.get("pos"), t.get("place"), names[:80], r.get("why"), r.get("left"))
    if "Dappled" in names or "Watchtower" in names or "Axewell" in names: break
    if t.get("pos") == [0,0,0] or t.get("hp_bar_percent") or r.get("outcome") == "not in field":
        b = battle_wait()
        if b.get("outcome") == "quiet": b = battle_wait()
        print([x[0] for x in ((b.get("state") or {}).get("text") or [])][:3])
        break
    if r.get("outcome") == "blocked": break
film(240)
```

### Turn 190 · 01:09:24

I'm in Dappled Grove with an unused catch. I'll walk into the grass ahead to the right and stop at the first encounter.

```python
for d,dist in [("northwest",2200),("west",1200),("north",900),("east",900),("west",1200)]:
    r = walk(d, distance=dist)
    t = screen()
    print(d, r.get("outcome"), t.get("pos"), r.get("why"))
    if t.get("pos") == [0,0,0] or t.get("hp_bar_percent") or r.get("outcome") == "not in field":
        b = battle_wait()
        if b.get("outcome") == "quiet": b = battle_wait()
        print([x[0] for x in ((b.get("state") or {}).get("text") or [])][:3])
        break
film(240)
```

> You encountered a wild Stunky!  

### Turn 191 · 01:09:46

A Lv15 Stunky is a great find, since Poison will help against the Grass Gym. It outlevels my team, so I'll wear it down with Ember before throwing balls.

```python
r = move("Ember")
print(r.get("outcome"), r.get("messages"))
t = screen(); print(t.get("hp_bar_percent"), t.get("text"))
```

> The wild Stunky used Focus Energy!  
> The wild Stunky is getting pumped!  
> Ember used Ember!  

### Turn 192 · 01:10:10

Stunky is using Focus Energy, so long exchanges are risky for Ember. Ember only does 13% a hit, so I'll throw a ball now while my HP is full.

```python
r = use_item("Poké Ball", None)
print(r.get("outcome"), r.get("had"), r.get("messages"))
t = screen(); print(t.get("hp_bar_percent"), [x[0] for x in (t.get("text") or [])][:4])
```

> A spray-type medicine for treating wounds. It can be used to restore 20 HP to a single Pokémon.  
> A device for catching wild Pokémon. It’s thrown like a ball at a Pokémon, comfortably encapsulating its target.  
> You used a Poké Ball.  
> The Pokémon broke free!  
> The wild Stunky used Acid Spray!  
> Ember’s Sp. Def harshly fell!  

### Turn 193 · 01:11:07

This has turned dangerous. Ember's Sp. Def is cut sharply, Stunky will crit often, and Bite or another Acid Spray could knock Ember out. The catch odds are poor at this level gap, so I'll give up on Stunky and run.

```python
r = pick("Run")
print(r.get("outcome"))
q = scene(200)
t = screen()
print(q.get("outcome"), q.get("log"), t.get("pos"), t.get("hp_bar_percent"), [x[0] for x in (t.get("text") or [])][:12])
```

> You got away safely!  

### Turn 194 · 01:11:39

Stunky is behind us, so I'll heal Ember and head north toward West Lake Axewell and Motostoke.

```python
r=use_item("Potion","Ember")
print(r.get("outcome"),r.get("used"),r.get("reason"))
for i in range(4):
    r=walk("north",distance=3000,center=True)
    s=screen()
    print(r.get("outcome"),r.get("left"),r.get("why"),s.get("pos"),s.get("text"),s.get("place"))
    if s.get("pos")==[0,0,0] or r.get("outcome")=="not in field": break
film()
```

> Find your way through the Wild Area to reach Motostoke next!  
> A spray-type medicine for treating wounds. It can be used to restore 20 HP to a single Pokémon.  
> Which Pokémon will you use it on?  

### Turn 195 · 01:11:58

Another wild encounter has started; I'll see what it is before deciding.

```python
r=battle_wait()
print(r.get("outcome"),screen().get("text"))
```

> You encountered a wild Oddish!  

### Turn 196 · 01:12:10

Oddish is a good matchup for Ember and worth a lot of experience, so I'll attack once and check the damage.

```python
r=move("Ember")
print(r.get("outcome"))
```

> Ember used Ember!  
> It’s super effective!  
> The wild Oddish used Acid!  

### Turn 197 · 01:12:28

Acid hits too hard to stay in, so I'll run while Ember still has the speed advantage, then heal.

```python
r=pick("Run"); print(r.get("outcome"))
r=scene(200); print(r.get("outcome"),r.get("log"))
s=screen(); print(s.get("pos"),s.get("place"))
if s.get("pos")!=[0,0,0]:
    r=use_item("Potion","Ember"); print(r.get("outcome"),r.get("used"))
    for i in range(4):
        r=walk("north",distance=3000,center=True)
        s=screen()
        print(r.get("outcome"),r.get("left"),s.get("pos"),s.get("text"),s.get("place"))
        if s.get("pos")==[0,0,0]: break
```

> You got away safely!  
> Find your way through the Wild Area to reach Motostoke next!  
> A spray-type medicine for treating wounds. It can be used to restore 20 HP to a single Pokémon.  
> Which Pokémon will you use it on?  

### Turn 198 · 01:13:01

Another encounter; I'll identify it, and run right away if it's one of the usual Dappled Grove species.

```python
r=battle_wait()
s=screen(); t=[x[0] for x in s.get("text",[])]
print(r.get("outcome"),t)
if any(n in t for n in ["Oddish","Stunky","Bounsweet","Bunnelby","Vulpix","Seedot","Lotad","Hoothoot","Nuzleaf","Skwovet","Metapod","Kakuna","Butterfree","Combee","Cottonee","Budew"]) and r.get("outcome")=="commands":
    r=pick("Run"); print(r.get("outcome"))
    r=scene(200); print(r.get("outcome"),r.get("log"),screen().get("pos"))
```

> You encountered a wild Stunky!  
> You couldn’t get away!  
> The wild Stunky used Smokescreen!  

### Turn 199 · 01:13:12

Stunky blocked the first escape with only a Smokescreen, so I'll run again.

```python
r=battle_wait(); print(r.get("outcome"))
s=screen(); print([x[0] for x in s.get("text",[])])
if r.get("outcome")=="commands":
    r=pick("Run"); print(r.get("outcome"))
    r=scene(200); print(r.get("outcome"),screen().get("pos"))
    if screen().get("pos")==[0,0,0]:
        r=battle_wait(); print(r.get("outcome"),[x[0] for x in screen().get("text",[])])
film()
```

> Ember’s accuracy fell!  
> You got away safely!  

### Turn 200 · 01:13:21

Escaped with full HP. The grass ends a short way ahead, so I'll keep going north.

```python
for i in range(6):
    r=walk("north",distance=3500,center=False)
    s=screen()
    print(r.get("outcome"),r.get("left"),s.get("pos"),s.get("text"),s.get("place"))
    if s.get("pos")==[0,0,0]: 
        r=battle_wait(); print(r.get("outcome"),[x[0] for x in screen().get("text",[])]); break
film()
```

> You encountered a wild Stufful!  

### Turn 201 · 01:13:45

Stufful hits hard and is much slower than Ember, so I'll run and keep pushing out of the grass.

```python
r=pick("Run"); print(r.get("outcome"))
r=scene(200); print(r.get("outcome"),screen().get("pos"))
if screen().get("pos")!=[0,0,0]:
  for i in range(6):
    r=walk("north",distance=3500,center=False)
    s=screen()
    print(r.get("outcome"),r.get("left"),s.get("pos"),s.get("text"),s.get("place"))
    if s.get("pos")==[0,0,0]: 
        r=battle_wait(); print(r.get("outcome"),[x[0] for x in screen().get("text",[])]); break
```

> You got away safely!  
> You encountered a wild Oddish!  

### Turn 202 · 01:14:09

Running again. The walk command keeps veering west at the start, so I'll steer straight north out of the grass by stick first.

```python
r=pick("Run"); print(r.get("outcome"))
r=scene(200); print(r.get("outcome"),screen().get("pos"))
if screen().get("pos")!=[0,0,0]:
  r=pad([[25,[0.68,0.73]],[25,[0.6,0.8]]])
  s=screen(); print(s.get("pos"),s.get("text"))
  for i in range(5):
    if s.get("pos")==[0,0,0]: 
        r=battle_wait(); print(r.get("outcome"),[x[0] for x in screen().get("text",[])]); break
    r=walk("north",distance=3500,center=False)
    s=screen()
    print(r.get("outcome"),r.get("left"),r.get("trail"),s.get("pos"),s.get("text"),s.get("place"))
film()
```

> You got away safely!  

### Turn 203 · 01:14:43

I've reached the lake shore. I'll check the Town Map quickly to choose the right side for Motostoke.

```python
press("X"); wait(20)
s=screen(); print(s.get("cursor"),s.get("text"))
r=pick("TOWN MAP") if False else None
for i in range(8):
    s=screen(); c=s.get("cursor")
    if c and c[0]=="TOWN MAP": break
    press("DOWN" if i==3 else "RIGHT")
print(screen().get("cursor"))
if (screen().get("cursor") or [""])[0]=="TOWN MAP":
    press("A"); wait(60)
    print(screen().get("text"))
```

> Find your way through the Wild Area to reach Motostoke next!  
> Dynamax Pokémon spotted in the Wild Area!  

### Turn 204 · 01:14:56

PLUS opens the map directly from here.

```python
press("PLUS"); wait(75)
s=screen(); print(s.get("text"))
film()
```

> Dynamax Pokémon spotted in the Wild Area!  
> There’s a thunderstorm somewhere in the Wild Area!  
> Find your way through the Wild Area to reach Motostoke next!  

### Turn 205 · 01:15:11

The strip of land between the west lake and the central ring lake leads north to Motostoke, so I'll follow the shore east and then go up it.

```python
press("B"); wait(50); 
if screen().get("cursor"): press("B"); wait(30)
print(screen().get("pos"),screen().get("cursor"))
for t in [(20500,107800),(24000,107300),(26500,106500)]:
    r=go(*t)
    s=screen()
    print(r.get("outcome"),r.get("left"),r.get("why"),r.get("nearest"),s.get("pos"),s.get("text"),s.get("place"))
    if s.get("pos")==[0,0,0]:
        r=battle_wait(); print(r.get("outcome"),[x[0] for x in screen().get("text",[])]); break
film()
```

> Find your way through the Wild Area to reach Motostoke next!  

### Turn 206 · 01:15:30

I'll skirt the grass on its south side and then turn north along the dirt path.

```python
pts=[(21500,109300),(23300,109000),(25000,107300),(26000,104500),(26500,101500)]
k=0
for i in range(12):
    if k>=len(pts): break
    r=go(*pts[k]); s=screen(); p=s.get("pos")
    print(k,r.get("outcome"),r.get("why"),r.get("nearest"),p,[x[0] for x in s.get("text",[])],s.get("place"))
    if p==[0,0,0]:
        r=battle_wait(); print(r.get("outcome"),[x[0] for x in screen().get("text",[])]); break
    if math.hypot(p[0]-pts[k][0],p[2]-pts[k][1])<350: k+=1
    elif r.get("outcome") in("no path","blocked"): break
film()
```

### Turn 207 · 01:15:43

I was bouncing across the zone border; a straight push along the dirt will clear it.

```python
pad([[50,[0.45,0.9]],[40,[0.1,1]]])
print(screen().get("pos"))
pts=[(23800,107800),(25500,106000),(26500,103500),(26500,101000)]
k=0
for i in range(9):
    if k>=len(pts): break
    r=go(*pts[k]); s=screen(); p=s.get("pos")
    print(k,r.get("outcome"),r.get("why"),r.get("nearest"),p,[x[0] for x in s.get("text",[])],s.get("place"))
    if p==[0,0,0]:
        r=battle_wait(); print(r.get("outcome"),[x[0] for x in screen().get("text",[])]); break
    if math.hypot(p[0]-pts[k][0],p[2]-pts[k][1])<350: k+=1
    elif r.get("outcome") in("no path","blocked"): break
film()
```

> You encountered a wild Vulpix!  
> The sunlight is harsh!  

### Turn 208 · 01:16:09

Vulpix is lower level and can barely hurt Ember, so this is safe experience.

```python
r=move("Tackle"); print(r.get("outcome"),screen().get("hp_bar_percent"))
h=(screen().get("hp_bar_percent") or {})
if r.get("outcome")=="commands" and h.get("own",0)>60:
    r=move("Tackle"); print(r.get("outcome"),screen().get("hp_bar_percent"))
```

> Ember used Tackle!  
> The wild Vulpix used Ember!  
> It’s not very effective...  
> The wild Vulpix used Disable!  

### Turn 209 · 01:16:24

Tackle is disabled now, and Quick Attack does the same damage, so two of those finish it.

```python
r=battle_wait(); print(r.get("outcome"))
for i in range(2):
    s=screen(); h=s.get("hp_bar_percent") or {}
    if r.get("outcome")!="commands" or h.get("own",0)<45: break
    r=move("Quick Attack"); print(r.get("outcome"),screen().get("hp_bar_percent"))
if screen().get("pos")!=[0,0,0] : print("field")
else:
    if r.get("outcome")!="commands":
        r=battle_wait(); print(r.get("outcome"))
```

> Ember’s Tackle was disabled!  
> Ember used Quick Attack!  
> The wild Vulpix used Quick Attack!  
> The wild Vulpix fainted!  
> Your Pokémon gained Exp. Points!  
> Ember grew to Lv. 12!  
> the move Double Kick.  
> replaced with Double Kick?  

### Turn 210 · 01:16:48

Double Kick is a big gain for Ember, and Growl is the one to drop.

```python
r=pick("Forget an old move"); print(r.get("outcome")); wait(40)
s=screen(); print(s.get("text"),s.get("cursor"))
```

> replaced with Double Kick?  
> A physical attack in which the user charges and slams into the target with its whole body.  

### Turn 211 · 01:16:54

```python
r=pick("Growl"); print(r.get("outcome")); 
r=scene(400); print(r.get("outcome"),r.get("log"),screen().get("pos"),screen().get("text"))
if screen().get("pos")==[0,0,0]:
    r=battle_wait(); print(r.get("outcome"),screen().get("pos"),screen().get("text"))
```

> The user growls in an endearing way, making opposing Pokémon less wary. This lowers their Attack stats.  
> and learn Double Kick?  

### Turn 212 · 01:17:02

```python
r=pick("Yes"); print(r.get("outcome"))
r=scene(500); print(r.get("outcome"),r.get("log"),screen().get("pos"),[x[0] for x in screen().get("text",[])])
if screen().get("pos")==[0,0,0]:
    wait(45); r=scene(300); print(r.get("outcome"),r.get("log"))
s=screen(); p=s.get("pos"); print(p)
pts=[(23800,107800),(25500,106000),(26500,103500),(26500,101000)]
k=0
if p and p!=[0,0,0]:
  for i in range(8):
    if k>=len(pts): break
    r=go(*pts[k]); s=screen(); p=s.get("pos")
    print(k,r.get("outcome"),r.get("why"),r.get("nearest"),p,[x[0] for x in s.get("text",[])],s.get("place"))
    if p==[0,0,0]:
        r=battle_wait(); print(r.get("outcome"),[x[0] for x in screen().get("text",[])]); break
    if math.hypot(p[0]-pts[k][0],p[2]-pts[k][1])<350: k+=1
    elif r.get("outcome") in("no path","blocked"): break
film()
```

> The user growls in an endearing way, making opposing Pokémon less wary. This lowers their Attack stats.  
> and learn Double Kick?  

### Turn 213 · 01:17:10

This page just needs its arrow turned, then I'll travel on.

```python
r=advance(10); print(r.get("log"))
for i in range(6):
    p=screen().get("pos")
    if p and p!=[0,0,0]: break
    if screen().get("next_page"): advance(5)
    wait(30)
pts=[(23800,107800),(25500,106000),(26500,103500),(26500,101000)]
k=0; p=screen().get("pos"); print(p)
if p and p!=[0,0,0]:
  for i in range(8):
    if k>=len(pts): break
    r=go(*pts[k]); s=screen(); p=s.get("pos")
    print(k,r.get("outcome"),r.get("why"),r.get("nearest"),p,[x[0] for x in s.get("text",[])],s.get("place"))
    if p==[0,0,0]:
        r=battle_wait(); print(r.get("outcome"),[x[0] for x in screen().get("text",[])]); break
    if math.hypot(p[0]-pts[k][0],p[2]-pts[k][1])<350: k+=1
    elif r.get("outcome") in("no path","blocked"): break
film()
```

> Ember forgot Growl!  
> And it learned Double Kick instead!  

### Turn 214 · 01:17:23

A den is in the way. I'll go round it on the right and follow the clear ground past the grass.

```python
pts=[(23800,109000),(25600,108600),(27000,107000),(27500,105000),(27000,102500),(26500,100000)]
k=0; b=0
for i in range(12):
    if k>=len(pts): break
    r=go(*pts[k]); s=screen(); p=s.get("pos")
    print(k,r.get("outcome"),r.get("why"),r.get("nearest"),p,[x[0] for x in s.get("text",[])],s.get("place"))
    if p==[0,0,0]:
        r=battle_wait(); print(r.get("outcome"),[x[0] for x in screen().get("text",[])]); break
    if math.hypot(p[0]-pts[k][0],p[2]-pts[k][1])<350: k+=1
    elif r.get("outcome") in("no path","blocked"):
        b+=1
        if b>1: break
        pad([[25,[1,0]]])
film()
```

> You encountered a wild Pancham!  
> The sunlight is harsh!  
> The wild Pancham breaks the mold!  

### Turn 215 · 01:17:44

Harsh sunlight boosts Fire moves and Pancham is lower level, so Ember should win this quickly.

```python
for i in range(4):
    r=move("Ember"); s=screen(); h=s.get("hp_bar_percent") or {}
    print(r.get("outcome"),h)
    if r.get("outcome")!="commands" or h.get("own",0)<45: break
if r.get("outcome")=="quiet": r=battle_wait(); print(r.get("outcome"))
```

> Ember used Ember!  
> The wild Pancham used Leer!  
> Ember’s Defense fell!  
> The wild Pancham used Taunt!  
> Ember fell for the taunt!  
> The wild Pancham fainted!  
> Your Pokémon gained Exp. Points!  
> Talon grew to Lv. 10!  
> Percy grew to Lv. 8!  
> Percy learned Quick Attack!  

### Turn 216 · 01:18:49

Good, everyone gained. The clear ground is just ahead to the right, so on we go.

```python
pts=[(26200,108600),(27500,107000),(27500,105000),(27000,102500),(26500,100000)]
k=0; b=0
for i in range(12):
    if k>=len(pts): break
    r=go(*pts[k]); s=screen(); p=s.get("pos")
    print(k,r.get("outcome"),r.get("why"),r.get("nearest"),p,[x[0] for x in s.get("text",[])],s.get("place"))
    if p==[0,0,0]:
        r=battle_wait(); print(r.get("outcome"),[x[0] for x in screen().get("text",[])]); break
    if math.hypot(p[0]-pts[k][0],p[2]-pts[k][1])<350: k+=1
    elif r.get("outcome") in("no path","blocked"):
        b+=1
        if b>1: break
        pad([[25,[1,0]]])
film()
```

### Turn 217 · 01:19:26

This is West Lake Axewell, a fresh zone. I'll heal Ember and step into the small grass patch for this zone's catch.

```python
r=use_item("Potion","Ember"); print(r.get("outcome"),r.get("used"))
for t in [(25700,98600),(25200,98300),(26300,98500),(25300,98100),(26200,98300)]:
    r=go(*t); s=screen(); p=s.get("pos")
    print(r.get("outcome"),r.get("why"),r.get("nearest"),p,[x[0] for x in s.get("text",[])])
    if p==[0,0,0]:
        r=battle_wait(); print(r.get("outcome"),[x[0] for x in screen().get("text",[])]); break
film()
```

> Find your way through the Wild Area to reach Motostoke next!  
> A spray-type medicine for treating wounds. It can be used to restore 20 HP to a single Pokémon.  
> Which Pokémon will you use it on?  

### Turn 218 · 01:19:58

A wild Pokémon is right beside me, so I'll walk into it.

```python
r=follow(232,213,170,240); print(r.get("outcome"),screen().get("pos"))
if screen().get("pos")!=[0,0,0]:
    pad([[20,[-0.8,-0.6]],[15,[0.8,0.2]]]); wait(20)
if screen().get("pos")==[0,0,0]:
    r=battle_wait(); print(r.get("outcome"),[x[0] for x in screen().get("text",[])])
film()
```

> You encountered a wild Seedot!  

### Turn 219 · 01:20:09

A level 8 Seedot is a very easy catch and gives me the Grass type I wanted for the Water and Rock Gyms, so I'll throw a ball right away.

```python
r=use_item("Poké Ball",None); print(r.get("outcome"),r.get("messages"))
if r.get("outcome")=="commands":
    r=use_item("Poké Ball",None); print(r.get("outcome"),r.get("messages"))
print([x[0] for x in screen().get("text",[])],screen().get("cursor"))
```

> A spray-type medicine for treating wounds. It can be used to restore 20 HP to a single Pokémon.  
> A device for catching wild Pokémon. It’s thrown like a ball at a Pokémon, comfortably encapsulating its target.  
> You used a Poké Ball.  
> Seedot was caught!  
> Your Pokémon gained Exp. Points!  
> Percy grew to Lv. 9!  
> If it remains still, it looks just like a real nut. It delights in surprising foraging Pokémon.  

### Turn 220 · 01:20:29

Caught Seedot on the first ball. I'll nickname it Acorn.

```python
press("A"); wait(40)
s=screen(); print(s.get("text"),s.get("cursor"))
if any(x[0]=="Yes" for x in s.get("text",[])):
    r=pick("Yes"); wait(40)
    print(screen().get("keyboard"))
    r=type_name("Acorn"); print(r.get("outcome"))
    r=scene(600); print(r.get("outcome"),r.get("log"),screen().get("text"),screen().get("pos"))
```

> If it remains still, it looks just like a real nut. It delights in surprising foraging Pokémon.  

### Turn 221 · 01:20:47

Acorn joins the party. Now for the Motostoke gate, which is to the northeast across the water, so I'll go round the right-hand shore.

```python
pts=[(27600,98600),(30000,97500),(33000,96000),(36500,94500)]
k=0; b=0
for i in range(12):
    if k>=len(pts): break
    r=go(*pts[k]); s=screen(); p=s.get("pos")
    print(k,r.get("outcome"),r.get("why"),r.get("nearest"),r.get("left"),p,[x[0] for x in s.get("text",[])],s.get("place"))
    if p==[0,0,0]:
        r=battle_wait(); print(r.get("outcome"),[x[0] for x in screen().get("text",[])]); break
    if math.hypot(p[0]-pts[k][0],p[2]-pts[k][1])<400: k+=1
    elif r.get("outcome") in("no path","blocked","partway"):
        b+=1
        if b>1: break
        k+=1
film()
```

> You encountered a wild Seedot!  

### Turn 222 · 01:21:00

Another Seedot, and Ember beats it easily for quick experience.

```python
for i in range(4):
    r=move("Ember"); s=screen(); h=s.get("hp_bar_percent") or {}
    print(r.get("outcome"),h)
    if r.get("outcome")!="commands" or h.get("own",0)<45: break
if r.get("outcome")=="quiet": r=battle_wait(); print(r.get("outcome"))
p=screen().get("pos")
if p and p!=[0,0,0]:
  pts=[(27600,98600),(30000,97500),(33000,96000),(36500,94500)]
  k=0; b=0
  for i in range(10):
    if k>=len(pts): break
    r=go(*pts[k]); s=screen(); p=s.get("pos")
    print(k,r.get("outcome"),r.get("why"),r.get("nearest"),r.get("left"),p,[x[0] for x in s.get("text",[])],s.get("place"))
    if p==[0,0,0]:
        r=battle_wait(); print(r.get("outcome"),[x[0] for x in screen().get("text",[])]); break
    if math.hypot(p[0]-pts[k][0],p[2]-pts[k][1])<400: k+=1
    elif r.get("outcome") in("no path","blocked","partway"):
        b+=1
        if b>1: break
        k+=1
film()
```

> Ember used Ember!  
> It’s super effective!  
> The wild Seedot used Growth!  
> The wild Seedot’s Attack rose!  
> The wild Seedot’s Sp. Atk rose!  

### Turn 223 · 01:21:16

Two more Embers should finish it.

```python
for i in range(3):
    r=move("Ember"); 
    if r.get("outcome")=="quiet": r=battle_wait()
    s=screen(); h=s.get("hp_bar_percent") or {}
    print(r.get("outcome"),h)
    if r.get("outcome")!="commands" or h.get("own",0)<45: break
p=screen().get("pos")
if p and p!=[0,0,0]:
  pts=[(27600,98600),(30000,97500),(33000,96000),(36500,94500)]
  k=0; b=0
  for i in range(10):
    if k>=len(pts): break
    r=go(*pts[k]); s=screen(); p=s.get("pos")
    print(k,r.get("outcome"),r.get("why"),r.get("nearest"),r.get("left"),p,[x[0] for x in s.get("text",[])],s.get("place"))
    if p==[0,0,0]:
        r=battle_wait(); print(r.get("outcome"),[x[0] for x in screen().get("text",[])]); break
    if math.hypot(p[0]-pts[k][0],p[2]-pts[k][1])<400: k+=1
    elif r.get("outcome") in("no path","blocked","partway"):
        b+=1
        if b>1: break
        k+=1
film()
```

> Ember used Ember!  
> It’s super effective!  
> The wild Seedot used Harden!  
> The wild Seedot’s Defense rose!  
> The wild Seedot fainted!  
> Your Pokémon gained Exp. Points!  

### Turn 224 · 01:21:59

The lake sits between me and the gate, so I'll follow the shore round to the east side, where the stairs come down.

```python
pts=[(28600,99400),(31000,100300),(34000,99800),(37000,98500),(39500,96000)]
k=0; b=0
for i in range(12):
    if k>=len(pts): break
    r=go(*pts[k]); s=screen(); p=s.get("pos")
    print(k,r.get("outcome"),r.get("why"),r.get("nearest"),r.get("left"),r.get("distance"),p,[x[0] for x in s.get("text",[])],s.get("place"))
    if p==[0,0,0]:
        r=battle_wait(); print(r.get("outcome"),[x[0] for x in screen().get("text",[])]); break
    if math.hypot(p[0]-pts[k][0],p[2]-pts[k][1])<400: k+=1
    elif r.get("outcome") in("no path","blocked","partway"):
        b+=1
        if b>2: break
        k+=1
film()
```

> You encountered a wild Tympole!  

### Turn 225 · 01:22:20

Tympole is a Water type above Ember's level, so I'll run and carry on along the shore.

```python
r=pick("Run"); print(r.get("outcome"))
r=scene(200); print(r.get("outcome"),r.get("log"),screen().get("pos"))
if screen().get("pos")==[0,0,0]:
    r=battle_wait(); print(r.get("outcome"),[x[0] for x in screen().get("text",[])])
else:
  pts=[(28600,99400),(31000,100300),(34000,99800),(37000,98500),(39500,96000)]
  k=0; b=0
  for i in range(12):
    if k>=len(pts): break
    r=go(*pts[k]); s=screen(); p=s.get("pos")
    print(k,r.get("outcome"),r.get("why"),r.get("nearest"),r.get("left"),r.get("distance"),p,[x[0] for x in s.get("text",[])],s.get("place"))
    if p==[0,0,0]:
        r=battle_wait(); print(r.get("outcome"),[x[0] for x in screen().get("text",[])]); break
    if math.hypot(p[0]-pts[k][0],p[2]-pts[k][1])<400: k+=1
    elif r.get("outcome") in("no path","blocked","partway"):
        b+=1
        if b>2: break
        k+=1
film()
```

> You got away safely!  
> You encountered a wild Seedot!  

### Turn 226 · 01:22:56

This one is worth it: one more win should put Ember at level 13.

```python
for i in range(4):
    r=move("Ember"); 
    if r.get("outcome")=="quiet": r=battle_wait()
    s=screen(); h=s.get("hp_bar_percent") or {}
    print(r.get("outcome"),h)
    if r.get("outcome")!="commands" or h.get("own",0)<45: break
p=screen().get("pos")
if p and p!=[0,0,0]:
  pts=[(28600,100300),(31000,100600),(34000,99800),(37000,98500),(39500,96000)]
  k=0; b=0
  for i in range(10):
    if k>=len(pts): break
    r=go(*pts[k]); s=screen(); p=s.get("pos")
    print(k,r.get("outcome"),r.get("why"),r.get("nearest"),r.get("left"),r.get("distance"),p,[x[0] for x in s.get("text",[])],s.get("place"))
    if p==[0,0,0]:
        r=battle_wait(); print(r.get("outcome"),[x[0] for x in screen().get("text",[])]); break
    if math.hypot(p[0]-pts[k][0],p[2]-pts[k][1])<400: k+=1
    elif r.get("outcome") in("no path","blocked","partway"):
        b+=1
        if b>2: break
        k+=1
film()
```

> Ember used Ember!  
> It’s super effective!  
> The wild Seedot fainted!  
> Ember grew to Lv. 13!  
> You encountered a wild Seedot!  

### Turn 227 · 01:23:33

Level 13 and still full HP. Seedot can't threaten Ember, so I'll take this experience too and then continue round the shore.

```python
for i in range(5):
    r=move("Ember"); 
    if r.get("outcome")=="quiet": r=battle_wait()
    s=screen(); h=s.get("hp_bar_percent") or {}
    print(r.get("outcome"),h)
    if r.get("outcome")!="commands" or h.get("own",0)<45: break
p=screen().get("pos")
if p and p!=[0,0,0]:
  pts=[(30735,101863),(33000,101500),(35500,100500),(38500,98500)]
  k=0; b=0
  for i in range(10):
    if k>=len(pts): break
    r=go(*pts[k]); s=screen(); p=s.get("pos")
    print(k,r.get("outcome"),r.get("why"),r.get("nearest"),r.get("left"),r.get("distance"),p,[x[0] for x in s.get("text",[])],s.get("place"))
    if p==[0,0,0]:
        r=battle_wait(); print(r.get("outcome"),[x[0] for x in screen().get("text",[])]); break
    if math.hypot(p[0]-pts[k][0],p[2]-pts[k][1])<400: k+=1
    elif r.get("outcome") in("no path","blocked","partway"):
        b+=1
        if b>2: break
        k+=1
film()
```

> Ember used Ember!  
> It’s super effective!  
> The wild Seedot used Astonish!  
> Talon grew to Lv. 11!  
> Percy grew to Lv. 10!  
> Acorn grew to Lv. 9!  
> the move Growth.  
> replaced with Growth?  

### Turn 228 · 01:24:16

Acorn doesn't need Growth now, so I'll keep its moves and carry on.

```python
r=pick("Keep old moves"); wait(40)
for i in range(6):
    s=screen(); t=[x[0] for x in s.get("text",[])]
    p=s.get("pos")
    if p and p!=[0,0,0] and not t: break
    if "Yes" in t: print(t[-4:],s.get("cursor")); break
    if s.get("next_page"): advance(5)
    wait(25)
s=screen(); print(s.get("text"),s.get("cursor"),s.get("pos"))
p=s.get("pos")
if p and p!=[0,0,0]:
  pts=[(30735,101863),(33000,101500),(35500,100500),(38500,98500)]
  k=0; b=0
  for i in range(10):
    if k>=len(pts): break
    r=go(*pts[k]); s=screen(); p=s.get("pos")
    print(k,r.get("outcome"),r.get("why"),r.get("nearest"),r.get("left"),r.get("distance"),p,[x[0] for x in s.get("text",[])],s.get("place"))
    if p==[0,0,0]:
        r=battle_wait(); print(r.get("outcome"),[x[0] for x in screen().get("text",[])]); break
    if math.hypot(p[0]-pts[k][0],p[2]-pts[k][1])<400: k+=1
    elif r.get("outcome") in("no path","blocked","partway"):
        b+=1
        if b>2: break
        k+=1
film()
```

> replaced with Growth?  

### Turn 229 · 01:25:06

I'll continue east along the lake's south shore toward the gate side, letting zone banners clear before each new push.

```python
pts=[(33000,101500),(35500,100500),(38500,98500),(38500,95500)]
i=0
fails=0
for n in range(16):
    if i>=len(pts): break
    s=screen()
    p=s.get("pos")
    if p==[0,0,0]:
        print("battle",s.get("text")); break
    r=go(*pts[i])
    st=r.get("state",{})
    print(i,r.get("outcome"),r.get("left"),r.get("why"),r.get("nearest"),r.get("closest"),r.get("distance"),[t[0] for t in (st.get("text") or [])])
    o=r.get("outcome")
    if o in("arrived","reached") or (r.get("left") is not None and r["left"]<300):
        i+=1; fails=0; continue
    if o=="screen changed":
        wait(45)
        q=screen()
        if q.get("pos")==[0,0,0]:
            print("battle?",q.get("text")); break
    elif o in("no path","partway"):
        fails+=1
        if fails>=2:
            i+=1; fails=0
print(screen())
film()
```

### Turn 230 · 01:25:31

The lake edge cuts in here, so I'll swing slightly inland through the grass and use the offered nearest points when a leg is blocked.

```python
pts=[(33500,103000),(35500,102500),(37500,101000),(39000,99000),(39000,96000)]
i=0
fails=0
tot=0
while i<len(pts) and tot<14:
    tot+=1
    s=screen()
    if s.get("pos")==[0,0,0]:
        print("battle",s.get("text")); break
    r=go(*pts[i])
    o=r.get("outcome"); st=r.get("state",{})
    print(i,o,r.get("left"),r.get("why"),r.get("nearest"),r.get("closest"),r.get("distance"),[t[0] for t in (st.get("text") or [])])
    if o in("arrived","reached") or (r.get("left") is not None and r["left"]<300):
        i+=1; fails=0
    elif o=="screen changed":
        wait(45)
    elif o in("no path","partway"):
        fails+=1
        if r.get("nearest"):
            r2=go(*r["nearest"]); print("  near",r2.get("outcome"),r2.get("closest"),r2.get("why"))
            if r2.get("outcome")=="screen changed": wait(45)
        if fails>=2: i+=1; fails=0
print(screen().get("pos"))
film()
```

### Turn 231 · 01:26:05

The path clearly runs on along the shore ahead, so I'll steer by the picture and measure the heading.

```python
def P():
    s=screen(); return s.get("pos"),[t[0] for t in (s.get("text") or [])]
print(P())
pad([[50,[0.6,0.8]]]); print(P())
pad([[90,[0.25,0.97]]]); print(P())
pad([[90,[0.1,1]]]); print(P())
pad([[90,[0.1,1]]]); print(P())
film()
```

> You encountered a wild Metapod!  

### Turn 232 · 01:26:28

A Metapod is harmless and worth experience for the whole team, so I'll burn it with Ember.

```python
r=battle_wait(); print(r.get("outcome"),r["state"].get("text"))
r=move("Ember"); print(r.get("outcome"),r.get("messages"),r.get("hp_changes"))
if r.get("outcome") in ("quiet",):
    r=battle_wait(); print(r.get("outcome"))
```

> The sunlight is harsh!  
> Ember used Ember!  
> It’s super effective!  
> The wild Metapod fainted!  
> Your Pokémon gained Exp. Points!  
> Acorn grew to Lv. 10!  

### Turn 233 · 01:26:57

From here I'll head east along the lake's south side, then north up its east shore toward the stairs.

```python
wait(40)
def travel(pts,maxn=16):
    i=0;f=0
    for n in range(maxn):
        if i>=len(pts): break
        s=screen(); p=s.get("pos")
        if p==[0,0,0]: 
            wait(20); s=screen()
            if s.get("pos")==[0,0,0]: print("battle",s.get("text")); return
        r=go(*pts[i]); o=r.get("outcome"); st=r.get("state",{})
        print(i,o,r.get("left"),r.get("nearest"),r.get("closest"),r.get("distance"),[t[0] for t in (st.get("text") or [])])
        if o=="arrived" or (r.get("left") is not None and r["left"]<400): i+=1; f=0
        elif o=="screen changed": wait(45)
        elif o in("no path","partway"):
            f+=1
            if r.get("nearest") and (r.get("distance") or 0)<5000 and (r.get("distance") or 0)>100:
                r2=go(*r["nearest"]); print("  near",r2.get("outcome"),r2.get("closest"))
            if f>=2: i+=1; f=0
travel([(40500,108500),(43000,107000),(44000,104000),(44000,100000)])
print(screen().get("pos"))
film()
```

> You encountered a wild Vulpix!  

### Turn 234 · 01:27:29

I'll take the experience from this Vulpix with Double Kick.

```python
r=battle_wait(); print(r.get("outcome"),r["state"].get("text"))
for k in range(3):
    if r.get("outcome")!="commands": break
    r=move("Double Kick"); st=r.get("state",{}); print(r.get("outcome"),st.get("hp_bar_percent"),[t[0] for t in (st.get("text") or [])])
    if r.get("outcome")=="quiet": r=battle_wait()
    if (st.get("hp_bar_percent") or {}).get("own",100)<45: break
```

> The sunlight is harsh!  
> The wild Vulpix used Quick Attack!  
> Ember used Double Kick!  
> The Pokémon was hit 2 times!  
> The Pokémon was hit 1 time!  
> The wild Vulpix fainted!  
> Your Pokémon gained Exp. Points!  
> Ember grew to Lv. 14!  

### Turn 235 · 01:27:57

The city wall is visible ahead past the grass, so I'll keep going north along the shore.

```python
wait(20)
def travel(pts,maxn=16):
    i=0;f=0
    for n in range(maxn):
        if i>=len(pts): break
        s=screen(); p=s.get("pos")
        if p==[0,0,0]: 
            wait(20); s=screen()
            if s.get("pos")==[0,0,0]: print("battle",s.get("text")); return
        r=go(*pts[i]); o=r.get("outcome"); st=r.get("state",{})
        print(i,o,r.get("left"),r.get("nearest"),r.get("closest"),r.get("distance"),[t[0] for t in (st.get("text") or [])])
        if o=="arrived" or (r.get("left") is not None and r["left"]<400): i+=1; f=0
        elif o=="screen changed": wait(45)
        elif o in("no path","partway"):
            f+=1
            if r.get("nearest") and (r.get("distance") or 0)<5000 and (r.get("distance") or 0)>100:
                r2=go(*r["nearest"]); print("  near",r2.get("outcome"),r2.get("closest"))
            if f>=2: i+=1; f=0
travel([(44500,103000),(44500,100000),(44500,96500),(44500,93000)])
print(screen().get("pos"))
film()
```

> You encountered a wild Mudbray!  

### Turn 236 · 01:28:13

Mudbray would be a superb team member; I'll check its level and throw a ball if this zone still counts as unused.

```python
r=battle_wait(); print(r.get("outcome"),[t[0] for t in (r["state"].get("text") or [])])
r=use_item("Poké Ball",None)
print({k:v for k,v in r.items() if k!="hp_changes"})
```

> The sunlight is harsh!  
> A spray-type medicine for treating wounds. It can be used to restore 20 HP to a single Pokémon.  
> A device for catching wild Pokémon. It’s thrown like a ball at a Pokémon, comfortably encapsulating its target.  

### Turn 237 · 01:28:24

It's refused because Rolling Fields is used up, so I'll take the experience with a sun-boosted Ember.

```python
r=move("Ember")
for k in range(3):
    st=r.get("state",{}); print(r.get("outcome"),st.get("hp_bar_percent"))
    if r.get("outcome")=="quiet": r=battle_wait()
    if r.get("outcome")!="commands": break
    r=move("Ember")
print(r.get("outcome"),r.get("state"))
```

> Ember used Ember!  
> The wild Mudbray’s Defense rose!  
> The wild Mudbray used Mud-Slap!  
> It’s super effective!  

### Turn 238 · 01:28:41

One more Ember should finish it.

```python
r=battle_wait(); print(r.get("outcome"))
if r.get("outcome")=="commands":
    r=move("Ember"); print(r.get("outcome"),r["state"].get("hp_bar_percent"))
    if r.get("outcome") in("quiet","inspect"): r=battle_wait(); print(r.get("outcome"))
    if r.get("outcome")=="commands" and r["state"].get("hp_bar_percent",{}).get("own",0)>30: 
        r=move("Ember"); print(r.get("outcome"),r["state"].get("hp_bar_percent"))
```

> Ember’s accuracy fell!  
> Ember used Ember!  
> The wild Mudbray fainted!  
> Your Pokémon gained Exp. Points!  
> Percy grew to Lv. 11!  

### Turn 239 · 01:29:00

On north toward the gate that showed across the water.

```python
wait(40)
def travel(pts,maxn=18):
    i=0;f=0
    for n in range(maxn):
        if i>=len(pts): break
        s=screen(); p=s.get("pos")
        if p==[0,0,0]: 
            wait(20); s=screen()
            if s.get("pos")==[0,0,0]: print("battle",s.get("text")); return
        r=go(*pts[i]); o=r.get("outcome"); st=r.get("state",{})
        print(i,o,r.get("left"),r.get("nearest"),r.get("closest"),r.get("distance"),[t[0] for t in (st.get("text") or [])])
        if o=="arrived" or (r.get("left") is not None and r["left"]<400): i+=1; f=0
        elif o=="screen changed": wait(45)
        elif o in("no path","partway"):
            f+=1
            if r.get("nearest") and (r.get("distance") or 0)<5000 and (r.get("distance") or 0)>100:
                r2=go(*r["nearest"]); print("  near",r2.get("outcome"),r2.get("closest"))
            if f>=2: i+=1; f=0
travel([(44500,102500),(44500,99500),(44500,96500),(44000,93000)])
print(screen().get("pos"))
film()
```

> You encountered a wild Electrike!  

### Turn 240 · 01:29:32

An Electrike is exactly the Electric type I wanted for the Water Gym, so I'll throw a ball.

```python
r=battle_wait(); print(r.get("outcome"),[t[0] for t in (r["state"].get("text") or [])])
r=use_item("Poké Ball",None)
for k in range(3):
    st=r.get("state",{}); print({a:b for a,b in r.items() if a not in("hp_changes","state")},st.get("hp_bar_percent"),[t[0] for t in (st.get("text") or [])][:12])
    if r.get("outcome")!="commands" or (st.get("hp_bar_percent") or {}).get("own",0)<35: break
    r=use_item("Poké Ball",None)
```

> An electric current is running across the battlefield!  
> A spray-type medicine for treating wounds. It can be used to restore 20 HP to a single Pokémon.  
> A device for catching wild Pokémon. It’s thrown like a ball at a Pokémon, comfortably encapsulating its target.  
> You used a Poké Ball.  
> It appeared to be caught!  
> The wild Electrike used Tackle!  
> The Pokémon broke free!  
> The wild Electrike used Leer!  
> Ember’s Defense fell!  
> The wild Electrike used Thunder Wave!  
> Ember avoided the attack!  
> Electrike was caught!  
> Your Pokémon gained Exp. Points!  
> It stores static electricity in its fur for discharging. It gives off sparks if a storm approaches.  

### Turn 241 · 01:31:02

Caught it on the fourth ball. Now to name it Volt.

```python
r=press("A"); wait(30); print(screen())
try:
    print(pick("Yes").get("outcome"))
    wait(20); print(screen().get("keyboard"))
    print(type_name("Volt"))
except Exception as e: print(e)
r=scene(600); print(r.get("outcome"),r.get("log"),r.get("state"))
```

> It stores static electricity in its fur for discharging. It gives off sparks if a storm approaches.  

### Turn 242 · 01:31:25

Volt joined the team. Now I'll leave the grass to the northwest, toward the gate stairs.

```python
def travel(pts,maxn=18):
    i=0;f=0
    for n in range(maxn):
        if i>=len(pts): break
        s=screen(); p=s.get("pos")
        if p==[0,0,0]: 
            wait(20); s=screen()
            if s.get("pos")==[0,0,0]: print("battle",s.get("text")); return
        r=go(*pts[i]); o=r.get("outcome"); st=r.get("state",{})
        print(i,o,r.get("left"),r.get("nearest"),r.get("closest"),r.get("distance"),[t[0] for t in (st.get("text") or [])])
        if o=="arrived" or (r.get("left") is not None and r["left"]<400): i+=1; f=0
        elif o=="screen changed": wait(45)
        elif o in("no path","partway"):
            f+=1
            if r.get("nearest") and (r.get("distance") or 0)<5000 and (r.get("distance") or 0)>100:
                r2=go(*r["nearest"]); print("  near",r2.get("outcome"),r2.get("closest"))
            if f>=2: i+=1; f=0
travel([(43000,96500),(42500,94000),(42000,91000),(41500,88000)])
s=screen(); print(s.get("pos"),s.get("candidates"),s.get("exits"))
film()
```

### Turn 243 · 01:31:41

Another Electrike. Its hits are light, so I'll take the experience.

```python
r=battle_wait(); st=r["state"]; tx=[t[0] for t in (st.get("text") or [])]; print(r.get("outcome"),tx)
if r.get("outcome")=="quiet": r=battle_wait()
for k in range(3):
    if r.get("outcome")!="commands": break
    st=r["state"]; hp=(st.get("hp_bar_percent") or {}).get("own",0)
    if hp<26:
        print("low",hp); break
    r=move("Double Kick")
    print(r.get("outcome"),r["state"].get("hp_bar_percent"))
    if r.get("outcome") in("quiet","inspect"): r=battle_wait()
```

> You encountered a wild Electrike!  
> An electric current is running across the battlefield!  
> Ember used Double Kick!  
> The Pokémon was hit 2 times!  
> The wild Electrike used Thunder Wave!  
> Ember is paralyzed!  
> It may be unable to move!  
> The wild Electrike used Howl!  
> The wild Electrike’s Attack rose!  

### Turn 244 · 01:32:18

It's at double Attack and Ember is paralyzed, so a critical hit could kill. I'll use a Potion first, then finish it.

```python
r=use_item("Potion","Ember")
print(r.get("outcome"),r.get("messages"),r["state"].get("hp_bar_percent"),[t[0] for t in (r["state"].get("text") or [])])
if r.get("outcome")=="quiet": r=battle_wait()
for k in range(2):
    st=r["state"]; 
    if r.get("outcome")!="commands": break
    hp=(screen().get("hp_bar_percent") or {}).get("own",0)
    print("hp",hp)
    if hp<55: break
    r=move("Double Kick"); print(r.get("outcome"),r["state"].get("hp_bar_percent"))
    if r.get("outcome") in("quiet","inspect"): r=battle_wait()
```

> A spray-type medicine for treating wounds. It can be used to restore 20 HP to a single Pokémon.  
> Which Pokémon will you use it on?  
> You used a Potion.  
> Ember had its HP restored.  
> The wild Electrike used Howl!  
> The wild Electrike’s Attack rose!  
> The wild Electrike used Thunder Wave!  
> Ember is already paralyzed!  
> Ember is paralyzed!  

### Turn 245 · 01:32:47

Healthy again, so I'll keep attacking while Ember stays above the range of a critical hit.

```python
r=None
for k in range(4):
    s=screen(); hp=(s.get("hp_bar_percent") or {}); print("hp",hp)
    if hp.get("own",0)<68: break
    r=move("Double Kick"); print(r.get("outcome"),r["state"].get("hp_bar_percent"))
    if r.get("outcome") in("quiet","inspect"): r=battle_wait()
    if r.get("outcome")!="commands": print(r.get("outcome")); break
```

> The wild Electrike used Quick Attack!  
> Ember used Double Kick!  
> The Pokémon was hit 2 times!  

### Turn 246 · 01:33:00

One more Double Kick should finish it, with only a small risk.

```python
r=move("Double Kick"); print(r.get("outcome"),r["state"].get("hp_bar_percent"))
if r.get("outcome") in("quiet","inspect"): r=battle_wait()
s=screen(); hp=(s.get("hp_bar_percent") or {}); print(r.get("outcome"),hp)
if r.get("outcome")=="commands":
    if hp.get("own",0)<50:
        r=use_item("Potion","Ember"); print(r.get("outcome"))
    else:
        r=move("Double Kick"); print(r.get("outcome"),r["state"].get("hp_bar_percent"))
```

> The wild Electrike used Howl!  
> The wild Electrike’s Attack rose!  
> Ember used Double Kick!  
> The Pokémon was hit 2 times!  
> The wild Electrike fainted!  
> Your Pokémon gained Exp. Points!  

### Turn 247 · 01:33:19

It fainted. I'll collect the experience and then run straight for the stairs.

```python
r=battle_wait(); print(r.get("outcome"),[t[0] for t in (r["state"].get("text") or [])])
if r.get("outcome")=="quiet": r=battle_wait(); print(r.get("outcome"),[t[0] for t in (r["state"].get("text") or [])])
if r.get("outcome")=="field":
    wait(40); print(screen().get("pos"))
    for pt in [(41700,93800),(41700,93800),(40300,91000),(40300,91000),(39300,89000),(39300,89000)]:
        s=screen()
        if s.get("pos")==[0,0,0]: print("battle"); break
        r=go(*pt); print(r.get("outcome"),r.get("left"),r.get("nearest"),r.get("closest"),r.get("why"))
        if r.get("outcome")=="screen changed": wait(30)
    film()
```

> Your Pokémon gained Exp. Points!  
> Talon grew to Lv. 12!  
> the move Fury Attack.  
> replaced with Fury Attack?  

### Turn 248 · 01:33:30

Talon is better off with its current moves, so I'll keep those and head for the stairs.

```python
print(pick("Keep old moves").get("outcome")); wait(30)
r=advance(); print(r)
r=battle_wait(); print(r.get("outcome"),[t[0] for t in (r["state"].get("text") or [])])
if r.get("outcome")=="field":
    wait(40); print(screen().get("pos"))
    for pt in [(41700,93800),(41700,93800),(40300,91000),(40300,91000),(39300,89000),(39300,89000)]:
        s=screen()
        if s.get("pos")==[0,0,0]: print("battle"); break
        r=go(*pt); print(r.get("outcome"),r.get("left"),r.get("nearest"),r.get("closest"),r.get("why"))
        if r.get("outcome")=="screen changed": wait(30)
    film()
```

> replaced with Fury Attack?  
> Acorn grew to Lv. 11!  

### Turn 249 · 01:33:47

Stufful hits hard and Ember is paralyzed, so I'll check its level before choosing.

```python
r=battle_wait(); print(r.get("outcome"),[t[0] for t in (r["state"].get("text") or [])])
if r.get("outcome")=="quiet": r=battle_wait(); print(r.get("outcome"),[t[0] for t in (r["state"].get("text") or [])])
r=pick("Run"); print(r.get("outcome"))
r=scene(300); print(r.get("outcome"),r.get("log"),r["state"].get("pos"))
```

> You encountered a wild Stufful!  
> An electric current is running across the battlefield!  
> You got away safely!  

### Turn 250 · 01:33:59

The stairs are straight ahead. I'll skirt the right edge of the grass and run to them.

```python
for pt in [(42500,94100),(41300,91900),(41300,91900),(40200,89900),(40200,89900),(39200,88000),(39200,88000),(38200,86000)]:
    s=screen()
    if s.get("pos")==[0,0,0]: print("battle"); break
    p=s.get("pos")
    if p and abs(p[0]-pt[0])+abs(p[2]-pt[1])<500: continue
    r=go(*pt); print(pt,r.get("outcome"),r.get("left"),r.get("nearest"),r.get("closest"),r.get("why"))
    if r.get("outcome")=="screen changed": wait(30)
s=screen(); print(s.get("pos"),s.get("candidates"),s.get("exits"))
film()
```

### Turn 251 · 01:34:19

A Joltik in Electric Terrain isn't worth the risk while Ember is hurt, so I'll run.

```python
r=battle_wait(); print(r.get("outcome"),[t[0] for t in (r["state"].get("text") or [])])
if r.get("outcome")=="quiet": r=battle_wait()
r=pick("Run"); print(r.get("outcome"))
r=scene(300); print(r.get("outcome"),r.get("log"),r["state"].get("pos"))
if r["state"].get("pos") not in (None,[0,0,0]):
    for pt in [(41700,90900),(40900,89600),(40900,89600),(39800,88000),(39800,88000),(38800,86200)]:
        s=screen()
        if s.get("pos")==[0,0,0]: print("battle"); break
        r=go(*pt); print(pt,r.get("outcome"),r.get("left"),r.get("nearest"),r.get("closest"),r.get("why"))
        if r.get("outcome")=="screen changed": wait(30)
    s=screen(); print(s.get("pos"),s.get("candidates"),s.get("exits"))
    film()
```

> You encountered a wild Joltik!  
> An electric current is running across the battlefield!  
> Your team is too nervous to eat Berries!  
> You got away safely!  
> You found a note! Did someone drop it here?  

### Turn 252 · 01:34:51

Someone's note was lying here. I'll read past it and climb the stairs, which are right ahead.

```python
r=scene(300); print(r.get("outcome"),r.get("log"))
if r.get("outcome")!="choice":
    for pt in [(39600,87300),(39000,86000),(38500,84800),(38000,83600),(37500,82400)]:
        s=screen()
        if s.get("pos")==[0,0,0]: print("battle?",s.get("text")); break
        r=go(*pt); print(pt,r.get("outcome"),r.get("left"),r.get("nearest"),r.get("closest"),r.get("why"),(r.get("state") or {}).get("text"))
        if r.get("outcome")=="screen changed":
            q=scene(300); print(q.get("outcome"),q.get("log"))
    s=screen(); print(s.get("pos"),s.get("candidates"),s.get("exits"),s.get("text"))
    film()
```

> of energy, measured in Watts!  
> Pokémon Dens and glowing Pokémon in the wild!  
> Find your way through the Wild Area to reach Motostoke next!  

### Turn 253 · 01:35:16

Motostoke at last. I'll walk in and follow whatever scene greets me.

```python
r=walk("north",distance=1500); print(r.get("outcome"),r.get("left"),screen().get("pos"))
r=scene(1500); print(r.get("outcome"),r.get("log"))
s=screen(); print(s.get("place"),s.get("pos"),s.get("text"),s.get("candidates"),s.get("exits"),s.get("bubbles"))
film()
```

### Turn 254 · 01:35:27

The red awning on the left is the Pokémon Center, so I'll walk up level with it.

```python
r=walk("north",distance=1300); print(r.get("outcome"),screen().get("pos"))
r=scene(1500); print(r.get("outcome"),r.get("log"))
s=screen(); print(s.get("place"),s.get("pos"),s.get("text"),s.get("candidates"),s.get("exits"),s.get("bubbles"))
```

### Turn 255 · 01:35:36

I'll pass the end of the low wall and turn toward the Center's door.

```python
r=go(30900,17300); print(r.get("outcome"),r.get("nearest"),screen().get("pos"))
r=go(30300,17300); print(r.get("outcome"),r.get("nearest"),r.get("closest"),screen().get("pos"))
r=scene(200); print(r.get("outcome"),r.get("log"))
s=screen(); print(s.get("place"),s.get("pos"),s.get("candidates"),s.get("exits"))
film()
```

> Hey! Over here!  

### Turn 256 · 01:35:50

Sonia found me right by the Center, so I'll follow the scene.

```python
r=scene(3000); print(r.get("outcome"),r.get("log"))
s=screen(); print(s.get("place"),s.get("pos"),s.get("text"),s.get("candidates"),s.get("exits"))
film()
```

> though. You should pop into the Pokémon Center.  
> get a kick out of...if you’re a real Trainer and all.  
> Oh, looks like the Rotomi’s free.  
> Rotomi are a kind of Rotom Information service.  
> use one to customize your League Card!  
> League Card a bit, Claude?  
> Here’s a sample for you!  
> You got Leon’s League Card!  
> You put the League Card in your album.  
> Show off your achievements by making a League Card! You can customize your card using the Card Maker found at every Pokémon Center. Doing so will also update your card with all your latest information!  

### Turn 257 · 01:36:19

I'll close this page, let Sonia finish, and then heal at the counter.

```python
press("B"); wait(20)
r=scene(2000); print(r.get("outcome"),r.get("log"))
s=screen(); print(s.get("text"),s.get("pos"),s.get("candidates"))
if s.get("pos") not in (None,[0,0,0]) and not s.get("text"):
    r=go(1100,750); print(r.get("outcome"),r.get("nearest"),screen().get("pos"))
    press("A"); wait(20)
    r=scene(1500); print(r.get("outcome"),r.get("log"),r["state"].get("text"))
film()
```

> Show off your achievements by making a League Card! You can customize your card using the Card Maker found at every Pokémon Center. Doing so will also update your card with all your latest information!  
> But Motostoke sure is big, right? Not to worry!  
> Sonia is here to show you around a bit!  
> Come find me after you heal up your Pokémon!  
> The opening ceremony, huh...  
> stadium’s pitch for the first time!  
> Hello, and welcome to the Pokémon Center.  
> Would you like to rest your Pokémon?  

### Turn 258 · 01:36:41

```python
print(pick("Yes").get("outcome"))
r=scene(1500); print(r.get("outcome"),r.get("log"))
s=screen(); print(s.get("text"),s.get("pos"))
if not s.get("text"):
    r=go(1105,1404); print(r.get("outcome"),screen().get("pos"))
    if r.get("outcome")!="screen changed": 
        r=walk("south",distance=300); print(r.get("outcome"))
    r=scene(1500); print(r.get("outcome"),r.get("log"))
    s=screen(); print(s.get("place"),s.get("pos"),s.get("text"),s.get("candidates"),s.get("exits"))
```

> Hello, and welcome to the Pokémon Center.  
> Would you like to rest your Pokémon?  
> I’ll take your Pokémon for a few seconds, then.  
> rest of your team should be all better now!  
> We hope to see you again!  
> Wedgehurst Station now.  

### Turn 259 · 01:37:23

The team is healed, so I'm leaving the Center to look for Sonia outside.

```python
r=go(1105,1404)
print(r.get("outcome"))
wait(60)
s=screen()
if s.get("text"):
    r=scene(1500)
    print(r.get("outcome"),r.get("log"))
s=screen()
print(s.get("pos"),s.get("place"),s.get("candidates"),s.get("exits"))
```

### Turn 260 · 01:37:30

Sonia is standing on the right, so I'll walk over and talk to her.

```python
r=follow(240,185,455,220,talk=True)
print(r.get("outcome"))
wait(20)
s=screen()
print(s.get("pos"),s.get("text"))
if s.get("text"):
    r=scene(3000)
    print(r.get("outcome"),r.get("log"))
s=screen()
print(s.get("pos"),s.get("place"),s.get("text"),s.get("candidates"),s.get("exits"))
```

> I’m here for the Gym Challenge!  

### Turn 261 · 01:37:40

I'll tell Sonia I'm here for the Gym Challenge and follow the scene.

```python
r=pick("I’m here for the Gym Challenge!")
print(r.get("outcome"))
r=scene(3000)
print(r.get("outcome"),r.get("log"))
s=screen()
print(s.get("pos"),s.get("place"),s.get("text"),s.get("candidates"),s.get("exits"))
```

> I’m here for the Gym Challenge!  
> Yup! The Gym Challenge opening ceremony.  

### Turn 262 · 01:37:55

The scene with Sonia is still going, so I'll keep following it.

```python
r=scene(3000)
print(r.get("outcome"),r.get("log"))
s=screen()
if not s.get("text"):
    wait(60)
    r=scene(1500)
    print(r.get("outcome"),r.get("log"))
s=screen()
print(s.get("pos"),s.get("place"),s.get("text"),s.get("candidates"),s.get("exits"))
```

> at the Motostoke Stadium, OK?  

### Turn 263 · 01:38:19

I'll head north under the bridge toward the lift by the big gear.

```python
for i in range(4):
    s=screen()
    if s.get("text"):
        r=scene(1500); print(r.get("outcome"),r.get("log")); 
    r=walk("north",distance=4000)
    print(r.get("outcome"),r.get("why"),r.get("nearest"),screen().get("pos"))
    if r.get("outcome") in("no path","blocked"): break
s=screen()
print(s.get("pos"),s.get("place"),s.get("text"),s.get("candidates"),s.get("exits"))
```

> Something good happen?  

### Turn 264 · 01:38:32

Something growled at the lift, so I'll read through this scene.

```python
r=scene(3000)
print(r.get("outcome"),r.get("log"))
s=screen()
print(s.get("pos"),s.get("place"),s.get("text"),s.get("candidates"),s.get("exits"))
```

> you to show me the way, partner.  
> middle of the city, I still get lost.  
> Claude! All right?  
> worthy of that endorsement I gave you!  
> Here, try giving this to your partner to hold!  
> An item to be held by a Pokémon. It’s a combustible fuel that boosts the power of Fire-type moves.  
> if you’re headed for the stadium next.  

### Turn 265 · 01:38:58

I got a Charcoal for Ember. I'll finish Leon's dialogue and then step onto the lift.

```python
r=scene(3000)
print(r.get("outcome"),r.get("log"))
s=screen(); print(s.get("pos"),s.get("text"))
if not s.get("text"):
    r=walk("north",distance=1200)
    print(r.get("outcome"),r.get("why"),r.get("nearest"))
    wait(30)
s=screen()
print(s.get("pos"),s.get("place"),s.get("text"),s.get("candidates"),s.get("exits"))
```

> if you’re headed for the stadium next.  

### Turn 266 · 01:39:08

The lift is moving, so I'll wait for it to reach the top and head on to the stadium.

```python
r=scene(1500)
print(r.get("outcome"),r.get("log"))
wait(30)
s=screen(); p=s.get("pos"); print(p,s.get("text"))
if not s.get("text"):
    r=walk("north",distance=3000)
    print(r.get("outcome"),r.get("why"),r.get("nearest"))
s=screen()
print(s.get("pos"),s.get("place"),s.get("text"),s.get("candidates"),s.get("exits"))
```

### Turn 267 · 01:39:16

The stadium entrance is straight ahead, so I'll walk in.

```python
r=go(31300,7018)
print(r.get("outcome"),r.get("nearest"))
s=screen(); print(s.get("pos"),s.get("text"))
if not s.get("text"):
    pad([[60,[0,1]]])
    wait(60)
s=screen()
if s.get("text"):
    r=scene(2000); print(r.get("outcome"),r.get("log"))
s=screen()
print(s.get("pos"),s.get("place"),s.get("text"),s.get("candidates"),s.get("exits"))
```

> You made it, too?  
> This is where the opening ceremony will be held.  
> for the Gym Challenge...  
> My mum... Your mum... The whole world!  
> It’s getting me a bit nervous, really...  
> Naw, this isn’t nerves...  
> I’m only trembling because I’m so excited!  
> Come on, Claude!  
> It’s time the world learned our names!  

### Turn 268 · 01:39:35

Hop has gone inside, so I'll go through the doors after him.

```python
pad([[70,[0,1]]])
wait(75)
s=screen(); print(s.get("pos"),s.get("place"),s.get("text"))
if s.get("text"):
    r=scene(2000); print(r.get("outcome"),r.get("log"))
s=screen()
print(s.get("pos"),s.get("place"),s.get("text"),s.get("candidates"),s.get("exits"))
```

### Turn 269 · 01:39:43

A lobby scene is starting, so I'll follow it.

```python
r=scene(3000); print(r.get("outcome"),r.get("log"))
s=screen()
print(s.get("pos"),s.get("place"),s.get("text"),s.get("candidates"),s.get("exits"))
```

> Would you take a look at this...  
> The place is packed with Gym Challengers!  
> Every one of these folks is another rival!  
> Let’s get signed up!  

### Turn 270 · 01:40:04

That's Bede at the counter, and the scene carries on.

```python
for i in range(3):
    r=scene(3000); print(r.get("outcome"),r.get("log"))
    s=screen()
    if s.get("text") or r.get("outcome")!="quiet": break
    wait(45)
s=screen()
print(s.get("pos"),s.get("place"),s.get("text"),s.get("candidates"),s.get("exits"))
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

### Turn 271 · 01:40:35

I'll pick a uniform number and carry on.

```python
r=type_name("042"); print(r)
r=scene(3000); print(r.get("outcome"),r.get("log"))
s=screen()
print(s.get("pos"),s.get("place"),s.get("text"),s.get("candidates"),s.get("exits"))
```

> Number 042, is it? Very well.  
> times to identify yourself as a Gym Challenger.  
> is to be held here tomorrow.  
> a room at the nearby Budew Drop Inn.  
> That’s the League Chairman for you!  
> Even booked us all hotel rooms!  
> I’m off to check out the fancy digs!  

### Turn 272 · 01:40:49

I'm registered, so the next stop is the Budew Drop Inn. I'll leave the stadium and look around outside.

```python
r=go(2414,3201); print(r.get("outcome"),screen().get("pos"))
if r.get("outcome")!="position changed":
    pad([[40,[0,-1]]])
wait(60)
s=screen()
if s.get("text"):
    r=scene(2000); print(r.get("outcome"),r.get("log"))
s=screen(); print(s.get("pos"),s.get("place"),s.get("candidates"),s.get("exits"))
press("X"); wait(20); press("PLUS"); wait(60)
s=screen(); print(s.get("text"),s.get("cursor"))
```

> Check in to the Budew Drop Inn for the night!  

### Turn 273 · 01:41:10

The map doesn't help with the inn's position. While I'm in the menu, I'll give the Charcoal to Ember.

```python
press("B"); wait(40)
s=screen(); print(s.get("text"),s.get("cursor"))
r=press("RIGHT") if False else None
if not s.get("text"):
    press("X"); wait(30)
s=screen(); print(s.get("cursor"))
# cursor on town map -> up, right = Pokemon
press("UP"); wait(8); press("RIGHT"); wait(8)
print(screen().get("cursor"))
press("A"); wait(50)
press("A"); wait(20)
s=screen(); print(s.get("text"),s.get("cursor"))
```

> Check in to the Budew Drop Inn for the night!  
> Dynamax Pokémon spotted in the Wild Area!  
> The Expansion Pass is paid content.  
> You’ll be directed to Nintendo eShop.  
> resume it later.  

### Turn 274 · 01:41:27

I opened the Expansion Pass link by mistake. I'll back out with B and buy nothing.

```python
press("B"); wait(30)
s=screen(); print([t for t in (s.get("text") or []) if t[2]>880 or t[1]>1200],s.get("cursor"))
```

> resume it later.  
> Your game will be saved.  

### Turn 275 · 01:41:35

I'll answer No to the eShop save prompt, then go to the Pokémon menu.

```python
r=pick("No"); print(r.get("outcome"))
wait(30)
s=screen(); print([t for t in (s.get("text") or []) if t[2]>880],s.get("cursor"))
# from Expansion Pass, up to the grid
if s.get("cursor") and s["cursor"][0]=="P_cursor_00":
    press("UP"); wait(8)
    c=screen().get("cursor"); print(c)
    press("UP"); wait(8)
    c=screen().get("cursor"); print(c)
film(200)
```

> Your game will be saved.  
> Dynamax Pokémon spotted in the Wild Area!  
> There’s a thunderstorm somewhere in the Wild Area!  

### Turn 276 · 01:41:46

The cursor is on Bag now, so I'll open it. The Charcoal is in Other Items.

```python
press("A"); wait(50)
s=screen(); print(s.get("text"),s.get("cursor"))
```

> There’s a thunderstorm somewhere in the Wild Area!  
> Check in to the Budew Drop Inn for the night!  
> A spray-type medicine for treating wounds. It can be used to restore 20 HP to a single Pokémon.  

### Turn 277 · 01:41:53

I'll page right through the pockets until Other Items comes up, then look for the Charcoal.

```python
for i in range(9):
    press("RIGHT"); wait(12)
    s=screen(); t=[x[0] for x in (s.get("text") or [])]
    print(s.get("cursor"),[x for x in s.get("text") or [] if x[1]>1000 and x[2]<840])
    if "Charcoal" in t or "Other Items" in t: break
```

> A spray-type medicine for treating wounds. It can be used to restore 20 HP to a single Pokémon.  
> A device for catching wild Pokémon. It’s thrown like a ball at a Pokémon, comfortably encapsulating its target.  
> A Berry to be consumed by Pokémon. If a Pokémon holds one, it can recover from paralysis on its own in battle.  
> An item to be held by a Pokémon. It’s a combustible fuel that boosts the power of Fire-type moves.  

### Turn 278 · 01:42:06

The Charcoal is selected, so I'll open its options and choose to give it.

```python
press("A"); wait(20)
s=screen(); print([x for x in s.get("text") or [] if x[1]>600],s.get("cursor"))
rows=[x[0] for x in s.get("text") or []]
g=[x for x in rows if x.lower().startswith("give")]
if g:
    r=pick(g[0]); print(r.get("outcome")); wait(20)
    s=screen(); print(s.get("text"),s.get("cursor"))
```

> An item to be held by a Pokémon. It’s a combustible fuel that boosts the power of Fire-type moves.  
> Which Pokémon do you want to give this item to?  

### Turn 279 · 01:42:13

Ember is selected, so I'll confirm, close the menus, and look for the inn on the upper street.

```python
press("A"); wait(40)
s=screen(); print([x for x in s.get("text") or [] if x[2]>850 or x[1]>1200],s.get("cursor"))
advance(3)
for i in range(4):
    if screen().get("place") : break
    press("B"); wait(35)
s=screen(); print(s.get("text"),s.get("place"),s.get("pos"))
r=go(31300,8300); print(r.get("outcome"))
r=walk("east",distance=2500); print(r.get("outcome"),r.get("why"),r.get("nearest"),screen().get("pos"))
film(110)
```

> An item to be held by a Pokémon. It’s a combustible fuel that boosts the power of Fire-type moves.  
> Which Pokémon do you want to give this item to?  
> Check in to the Budew Drop Inn for the night!  
> You must be Challenger Claude.  

### Turn 280 · 01:42:29

Ember has the Charcoal. League staff stopped me outside and should show me the way to the hotel.

```python
for i in range(3):
    r=scene(3000); print(r.get("outcome"),r.get("log"))
    s=screen()
    if s.get("text") or r.get("outcome")!="quiet": break
    wait(45)
s=screen()
print(s.get("pos"),s.get("place"),s.get("text"),s.get("candidates"),s.get("exits"))
```

> The Budew Drop Inn is down this way.  
> If you would be so kind as to follow me...  

### Turn 281 · 01:42:40

I missed which way the guide went, so I'll step down to the street and check both sides.

```python
r=go(31300,8450); print(r.get("outcome"),screen().get("pos"))
r=walk("west",distance=1500); print(r.get("outcome"),r.get("why"),r.get("nearest"),screen().get("pos"))
film(110)
s=screen(); print(s.get("text"),s.get("bubbles"))
```

### Turn 282 · 01:42:48

There's no sign of the guide yet. I'll keep going west along the street.

```python
r=walk("west",distance=3500); print(r.get("outcome"),r.get("why"),r.get("nearest"),screen().get("pos"))
film(150)
s=screen(); print(s.get("text"),s.get("bubbles"),s.get("exits"))
```

### Turn 283 · 01:42:53

A large building with a green sign is just ahead and could be the inn. I'll go take a look at its front.

```python
r=walk("west",distance=1300); print(r.get("outcome"),r.get("why"),r.get("nearest"),screen().get("pos"))
s=screen(); print(s.get("text"),s.get("bubbles"),s.get("exits"),s.get("candidates"))
```

> We have arrived at the Budew Drop Inn.  

### Turn 284 · 01:42:58

This is the Budew Drop Inn. I'll finish the talk and go in.

```python
r=scene(2000); print(r.get("outcome"),r.get("log"))
s=screen(); p=s.get("pos"); print(p,s.get("text"),s.get("place"),s.get("exits"))
if p and not s.get("text") and p[0]>10000:
    r=go(26600,7900); print(r.get("outcome"),r.get("why"),r.get("nearest"),screen().get("pos"))
film(200)
```

> what’s to come.  

### Turn 285 · 01:43:14

I'm right in front of the hotel doors, so I'll walk straight in.

```python
pad([[60,[0,1]]])
wait(75)
s=screen(); print(s.get("pos"),s.get("place"),s.get("text"))
r=scene(1500); print(r.get("outcome"),r.get("log"))
s=screen()
print(s.get("pos"),s.get("place"),s.get("text"),s.get("candidates"),s.get("exits"))
```

> yourselves registered.  
> Oh hey, Sonia! What’re you doing at our hotel?  
> are said to be in the Slumbering Weald.  
> might figure something out. Care to join me?  
> You’re here already anyway.  
> right quick, if you fancy?  
> The short version, if you please!  
> Give me all the details!  

### Turn 286 · 01:43:43

I'll take the short version and follow the scene.

```python
r=pick("The short version, if you please!"); print(r.get("outcome"))
for i in range(3):
    r=scene(3000); print(r.get("outcome"),r.get("log"))
    s=screen()
    if s.get("text") or r.get("outcome")!="quiet": break
    wait(40)
s=screen()
print(s.get("pos"),s.get("place"),s.get("text"),s.get("candidates"),s.get("exits"))
```

> The land was assaulted by gigantic Pokémon...  
> bearing a sword and shield.  
> hero of that legend.  
> strong as Lee, then!  
> with plenty to research, though, Sonia.  
> Black storms and swords and shields and all...  
> You’ll be all right, Sonia!  
> Will you be all right, Sonia?  

### Turn 287 · 01:43:56

I'll encourage Sonia and see the scene through.

```python
r=pick("You’ll be all right, Sonia!"); print(r.get("outcome"))
for i in range(3):
    r=scene(3000); print(r.get("outcome"),r.get("log"))
    s=screen()
    if s.get("text") or r.get("outcome")!="quiet": break
    wait(40)
s=screen()
print(s.get("pos"),s.get("place"),s.get("text"),s.get("candidates"),s.get("exits"))
```

> You’ll be all right, Sonia!  
> Will you be all right, Sonia?  
> Black storms and swords and shields and all...  
> with plenty to research, though, Sonia.  
> I’ll muddle through somehow—don’t you worry!  
> though, aren’t you? Shouldn’t you check in?  
> anything about any hero or whatnot, we’ll tell you!  

### Turn 288 · 01:44:10

Reception is at the top left, where Team Yell is blocking the desk. I'll climb the left staircase.

```python
r=go(960,2650); print(r.get("outcome"),r.get("why"),screen().get("pos"))
for i in range(3):
    r=walk("north",distance=1200); s=screen()
    print(r.get("outcome"),r.get("why"),r.get("nearest"),s.get("pos"),s.get("text"))
    if s.get("text") or r.get("outcome") in("no path","arrived"): break
film(150)
```

> What’s the deal with this Team Yell? I can’t check in!  

### Turn 289 · 01:44:22

Team Yell is right next to me on the left, so I'll talk to them.

```python
r=follow(240,178,170,185,talk=True); print(r.get("outcome"),r.get("why"))
wait(15)
s=screen(); print(s.get("pos"),s.get("text"))
if not s.get("text"):
    press("A"); wait(20)
s=screen()
if s.get("text"):
    r=scene(3000); print(r.get("outcome"),r.get("log"))
s=screen()
print(s.get("pos"),s.get("place"),s.get("text"))
```

> What’s the deal with this Team Yell? I can’t check in!  
> we could properly cheer on Gym Challengers!  
> Team Yell is here to help, after all!  
> You’re in for a battle if you wanna stop us!  
> I’m up for that!  

### Turn 290 · 01:44:31

The whole team has full HP and Ember leads with Double Kick against Dark types, so I'll accept the battle.

```python
r=pick("I’m up for that!"); print(r.get("outcome"))
r=scene(1500); print(r.get("outcome"),r.get("log"))
r=battle_wait(); print(r.get("outcome"),r.get("log"))
r=moves(); print(r.get("moves"))
s=screen(); print(s.get("text"),s.get("hp_bar_percent"))
```

> Team Yell is here to help, after all!  
> You’re in for a battle if you wanna stop us!  

### Turn 291 · 01:44:43

The pre-battle scene is still running, so I'll follow it into the fight.

```python
for i in range(4):
    r=scene(1500); print(r.get("outcome"),r.get("log"))
    s=screen()
    if s.get("pos")==[0,0,0] or s.get("text"): break
    wait(45)
r=battle_wait(); print(r.get("outcome"),r.get("log"))
s=screen(); print(s.get("text"),s.get("hp_bar_percent"))
```

> Didn’t we tell you, mate?  
> You get in our way, and you’re in for a battle!  
> special Trainer win the Gym Challenge, that is!  
> make some noise!  
> You are challenged by the Team Yell Grunt!  
> The Team Yell Grunt sent out Zigzagoon!  

### Turn 292 · 01:45:03

Galarian Zigzagoon is Dark/Normal, so Double Kick does four times the damage.

```python
r=move("Double Kick"); print(r.get("outcome"),r.get("log"),r.get("messages"))
s=screen(); print(s.get("text"),s.get("hp_bar_percent"))
```

> Ember used Double Kick!  
> It’s super effective!  
> The Pokémon was hit 1 time!  
> The opposing Zigzagoon fainted!  

### Turn 293 · 01:45:19

One hit took it out. I'll continue to the end of the battle or the next opponent.

```python
r=battle_wait(); print(r.get("outcome"),r.get("log"))
s=screen(); print(s.get("text"),s.get("hp_bar_percent"),s.get("pos"))
if r.get("outcome") in("field","quiet") and not s.get("text"):
    r=scene(3000); print(r.get("outcome"),r.get("log"))
    s=screen(); print(s.get("text"),s.get("pos"))
```

> Your Pokémon gained Exp. Points!  
> You defeated the Team Yell Grunt!  
> Went lookin’ for a fight, and I lost...  
> I’m so pathetic...  
> You got 720 for winning!  
> Oi, gimme a break here!  
> Team Yell! Get revenge for me, wouldja?  
> be better than a battle in a lovely hotel lobby?  
> You are challenged by the Team Yell Grunt!  

### Turn 294 · 01:45:44

That's one grunt beaten. The next one probably has a Dark type too, so I'll use Double Kick while Ember stays healthy.

```python
r=battle_wait(); print(r.get("outcome"),r.get("log"))
for i in range(3):
    s=screen(); t=[x[0] for x in s.get("text") or []]; h=s.get("hp_bar_percent")
    print(t[:5],h)
    if "Fight" not in t or not h or h["own"]<55: break
    if "Zigzagoon" in t or "Nickit" in t:
        r=move("Double Kick"); print(r.get("outcome"))
        if r.get("outcome")!="commands":
            r=battle_wait(); print(r.get("outcome"))
    else: break
s=screen(); print(s.get("text"),s.get("pos"))
```

> You are challenged by the Team Yell Grunt!  
> The Team Yell Grunt sent out Nickit!  
> The opposing Nickit used Quick Attack!  
> Ember used Double Kick!  
> It’s super effective!  
> The Pokémon was hit 2 times!  
> The opposing Nickit fainted!  
> Your Pokémon gained Exp. Points!  
> Ember grew to Lv. 15!  
> Percy grew to Lv. 12!  
> the move Taunt.  
> replaced with Taunt?  

### Turn 295 · 01:46:41

Taunt isn't useful for Percy, so I'll keep the old moves and finish here.

```python
r=pick("Keep old moves"); print(r.get("outcome")); wait(30)
print(advance())
r=battle_wait(); print(r.get("outcome"),r.get("log"))
s=screen(); print(s.get("text"),s.get("pos"))
if r.get("outcome")=="field":
    r=scene(3000); print(r.get("outcome"),r.get("log"))
    s=screen(); print(s.get("text"),s.get("pos"))
```

> replaced with Taunt?  
> You defeated the Team Yell Grunt!  
> swanky hotel and all. Sorry for gettin’ in yer way.  
> You got 720 for winning!  
> had me off my game! I couldn’t keep my cool!  
> big fuss, Claude!  
> What’s going on?  
> Sneaking in some Pokémon battles without me?  
> Don’t think you can get ahead of me that easily...  
> I need to get some training in, so I’m joining!  
> Here, I’ll even heal up your Pokémon, too.  
> I’m Hop, one of this year’s Gym Challengers!  
> And the one who’s gonna be the next Champion!  
> Now let’s have us a nice two-on-two!  
> I can already hear my victory comin’!  

### Turn 296 · 01:47:24

Hop healed my team and joins me for a double battle. I'll play the opening messages and look at the opponents.

```python
r=battle_wait(); print(r.get("outcome"),r.get("log"))
r=moves(); print(r.get("moves"))
s=screen(); print(s.get("text"),s.get("hp_bar_percent"))
```

> The Team Yell Grunt sent out Zigzagoon!  
> The Team Yell Grunt sent out Nickit!  
> Pokémon Trainer Hop sent out Wooloo!  

### Turn 297 · 01:47:37

Double Kick is super effective on both. I'll pick it and see how the target choice looks.

```python
r=move("Double Kick"); print(r.get("outcome"))
s=screen(); print(s.get("text"),s.get("cursor"),s.get("hp_bar_percent"))
```

### Turn 298 · 01:47:47

Nickit is already selected, so I'll confirm it and then finish off Zigzagoon next turn.

```python
press("A")
r=battle_wait(); print(r.get("outcome"))
s=screen(); print(s.get("text"),s.get("cursor"),s.get("hp_bar_percent"))
t=[x[0] for x in s.get("text") or []]
h=s.get("hp_bar_percent") or {}
if "Fight" in t and h.get("own",0)>50:
    r=move("Double Kick"); print(r.get("outcome"))
    s=screen(); print(s.get("text"),s.get("cursor"),s.get("hp_bar_percent"))
```

> The opposing Nickit used Quick Attack!  
> Ember used Double Kick!  
> It’s super effective!  
> The Pokémon was hit 1 time!  
> The opposing Nickit fainted!  

### Turn 299 · 01:48:07

Nickit is down. Zigzagoon gets the next Double Kick.

```python
r=battle_wait(); print(r.get("outcome"))
s=screen(); t=[x[0] for x in s.get("text") or []]; h=s.get("hp_bar_percent") or {}
print(t,h)
if "Fight" in t and h.get("own",0)>50:
    r=move("Double Kick"); print(r.get("outcome"))
    s=screen(); t=[x[0] for x in s.get("text") or []]; print(t,s.get("cursor"),s.get("hp_bar_percent"))
```

> Your Pokémon gained Exp. Points!  
> Wooloo used Tackle!  
> The opposing Zigzagoon used Snarl!  
> Ember’s Sp. Atk fell!  
> Wooloo’s Sp. Atk fell!  

### Turn 300 · 01:48:37

Zigzagoon is on the right, so I'll move the cursor there and confirm.

```python
press("RIGHT"); wait(8)
c=screen().get("cursor"); print(c)
if c and c[1]>900 and c[2]<450:
    press("A")
    for i in range(3):
        r=battle_wait(); print(r.get("outcome"))
        if r.get("outcome")!="quiet": break
    s=screen(); print(s.get("text"),s.get("pos"))
    if r.get("outcome")=="field":
        r=scene(3000); print(r.get("outcome"),r.get("log"))
        s=screen(); print(s.get("text"),s.get("pos"))
```

> Ember used Double Kick!  
> It’s super effective!  
> The Pokémon was hit 1 time!  
> The opposing Zigzagoon fainted!  
> Your Pokémon gained Exp. Points!  
> Acorn grew to Lv. 12!  
> the move Rollout.  
> replaced with Rollout?  

### Turn 301 · 01:49:09

Rollout gives Acorn a Rock move, which beats Harden if it still knows it. I'll open the list to check.

```python
r=pick("Forget an old move"); print(r.get("outcome")); wait(40)
s=screen(); print(s.get("text"),s.get("cursor"))
t=[x[0] for x in s.get("text") or []]
if "Harden" in t:
    r=pick("Harden"); print(r.get("outcome")); wait(20)
    s=screen(); print(s.get("text"),s.get("cursor"))
```

> replaced with Rollout?  
> A physical attack in which the user charges and slams into the target with its whole body.  
> The user stiffens all the muscles in its body to raise its Defense stat.  
> and learn Rollout?  

### Turn 302 · 01:49:22

I'll swap Harden for Rollout, then finish the battle and the lobby scene.

```python
r=pick("Yes"); print(r.get("outcome")); wait(30)
print(advance().get("log"))
r=battle_wait(); print(r.get("outcome"))
if r.get("outcome")=="quiet":
    r=battle_wait(); print(r.get("outcome"))
s=screen(); print(s.get("text"),s.get("pos"))
if r.get("outcome")=="field":
    for i in range(3):
        r=scene(3000); print(r.get("outcome"),r.get("log"))
        s=screen()
        if s.get("text") or r.get("outcome")!="quiet": break
        wait(40)
    print(s.get("text"),s.get("pos"),s.get("place"))
```

> The user stiffens all the muscles in its body to raise its Defense stat.  
> and learn Rollout?  
> Acorn forgot Harden!  
> And it learned Rollout instead!  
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

### Turn 303 · 01:50:24

Team Yell has gone and the counter is free, so I'll go check in with the receptionist.

```python
r=follow(240,180,115,165,talk=True); print(r.get("outcome"),r.get("why"),screen().get("pos"))
wait(20)
s=screen(); print(s.get("text"))
if not s.get("text"):
    press("A"); wait(20)
s=screen()
if s.get("text"):
    r=scene(3000); print(r.get("outcome"),r.get("log"))
s=screen()
print(s.get("pos"),s.get("place"),s.get("text"),s.get("cursor"))
```

### Turn 304 · 01:50:38

I'll go up to the counter from the nearest reachable point and face the receptionist.

```python
r=go(780,1440); print(r.get("outcome"),r.get("nearest"),screen().get("pos"))
if r.get("outcome")=="no path" and r.get("nearest"):
    r=go(*r["nearest"]); print(r.get("outcome"),screen().get("pos"))
pad([[14,[-1,0]]])
press("A"); wait(20)
s=screen()
if s.get("text"):
    r=scene(3000); print(r.get("outcome"),r.get("log"))
s=screen()
print(s.get("pos"),s.get("place"),s.get("text"),s.get("cursor"))
```

> entering the Gym Challenge?  

### Turn 305 · 01:50:47

I'll check in and follow the story to the next morning.

```python
r=pick("Yes"); print(r.get("outcome"))
for i in range(4):
    r=scene(3000); print(r.get("outcome"),r.get("log"))
    s=screen()
    if s.get("text") or r.get("outcome")!="quiet": break
    wait(60)
s=screen()
print(s.get("pos"),s.get("place"),s.get("text"),s.get("cursor"),s.get("exits"))
```

> entering the Gym Challenge?  
> I see that the League has booked a room for you.  
> sticky situation with those hooligans earlier.  
> I hope you have a pleasant stay here with us.  

### Turn 306 · 01:51:01

The night passes on a black screen. I'll wait for the next day and continue the scene.

```python
for i in range(5):
    wait(90)
    r=scene(3000); print(r.get("outcome"),r.get("log"))
    s=screen(); print(s.get("pos"),s.get("place"))
    if s.get("text") or r.get("outcome")!="quiet": break
    if i>0 and not r.get("log"): break
s=screen()
print(s.get("pos"),s.get("place"),s.get("text"),s.get("cursor"),s.get("exits"))
```

> The next morning...  
> So this is it...  
> Now my legend really begins!  
> Watch out, Claude!  
> I’ll beat you to Motostoke Stadium!  

### Turn 307 · 01:51:19

It's morning, so I'll leave the hotel and head back to Motostoke Stadium for the ceremony.

```python
for p in [(1022,1700),(1022,2350),(1240,2700),(1271,2890)]:
    for k in range(3):
        r=go(*p); s=screen(); print(p,r.get("outcome"),s.get("pos"))
        if s.get("text"):
            q=scene(1500); print(q.get("log"))
        if r.get("outcome") in("arrived","position changed"): break
    if s.get("pos") and s["pos"][0]>10000: break
s=screen()
if s.get("pos") and s["pos"][0]<10000:
    pad([[45,[0,-1]]])
wait(75)
s=screen(); print(s.get("pos"),s.get("place"),s.get("text"))
if s.get("text"):
    r=scene(1500); print(r.get("log"))
if s.get("pos") and s["pos"][0]>10000:
    for p in [(27600,8494),(31300,8494),(31300,7300)]:
        for k in range(5):
            r=go(*p); s=screen(); print(p,r.get("outcome"),s.get("pos"))
            if s.get("text"):
                q=scene(1500); print(q.get("log"))
            if r.get("outcome")=="arrived": break
s=screen(); print(s.get("pos"),s.get("place"),s.get("text"))
```

> to the Gym Stadium.  

### Turn 308 · 01:51:40

The staff member offers to escort me straight to the stadium, so I'll accept.

```python
r=pick("Yes"); print(r.get("outcome"))
for i in range(5):
    r=scene(3000); print(r.get("outcome"),r.get("log"))
    s=screen()
    if s.get("text") or r.get("outcome")!="quiet": break
    if i>0 and not r.get("log"): break
    wait(75)
s=screen()
print(s.get("pos"),s.get("place"),s.get("text"),s.get("cursor"),s.get("exits"))
```

> to the Gym Stadium.  
> hurry to the opening ceremony!  

### Turn 309 · 01:52:11

I'm at the stadium entrance, so I'll walk north through the doors and follow the opening ceremony.

```python
r = pad([[60,[0,1]]])
wait(75)
s = screen()
print(s.get("pos"), s.get("place"), s.get("text"))
for i in range(4):
    if s.get("text"):
        r = scene(3000)
        print(r.get("outcome"), r.get("log"))
        s = r.get("state") or screen()
        wait(45)
        s = screen()
    else:
        break
print(s.get("pos"), s.get("place"), s.get("text"), s.get("exits"), s.get("candidates"))
```

### Turn 310 · 01:52:26

I'll walk to the reception counter and talk to the staff to start the opening ceremony.

```python
s = {}
for i in range(5):
    r = go(2475,1720)
    s = screen()
    print(r.get("outcome"), s.get("pos"), s.get("text"))
    if s.get("text") or (s.get("pos") and abs(s["pos"][2]-1720)<150):
        break
if not s.get("text"):
    stick(0,1,8)
    press("A")
    wait(20)
for i in range(5):
    s = screen()
    if s.get("cursor") and not s.get("next_page") and len(s.get("text") or [])>1 and i>0:
        print("maybe choice", s.get("text"), s.get("cursor"))
    r = scene(3000)
    print(r.get("outcome"), r.get("log"))
    if r.get("outcome") != "quiet":
        break
    wait(45)
s = screen()
print(s.get("pos"), s.get("place"), s.get("text"), s.get("cursor"))
```

> uniforms for all official events.  
> Gym Challenge...so you know what that means!  
> That’s right—I’ll need you to get changed as well!  
> You look sharp as a pin. And that 042 there...  
> That really is the number for you!  
> ceremony for this year’s Gym Challenge!  
> Standing there on the pitch...in the stadium...  
> in front of everyone!  
> There’s really no words for it, but...  
> I can barely contain myself! My heart’s racing!  
> You’ve made it at last, Hop.  
> And you, too, Claude!  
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
> Let’s do it, Claude!  
> you’ve gotta visit the Gyms in, right?  
> The first is in Turffield!  
> And to get there, we need to head to Route 3!  
> The Gym Challenge is an event in which aspiring Trainers travel around the Galar region to try to collect Gym Badges from eight of its Gyms. To earn a Gym Badge, you have to complete that Gym’s mission and also defeat its Gym Leader.  

### Turn 311 · 01:54:00

Closing the tutorial page and following whatever comes after, then I'll head out of the stadium.

```python
press("B")
wait(45)
for i in range(4):
    r = scene(3000)
    print(r.get("outcome"), r.get("log"))
    if r.get("outcome") != "quiet":
        break
    wait(45)
    s = screen()
    if not r.get("log") and not s.get("text"):
        break
s = screen()
print(s.get("pos"), s.get("place"), s.get("text"), s.get("exits"))
if not s.get("text") and s.get("place") == "Motostoke Stadium":
    for i in range(5):
        r = go(2414,3100)
        s = screen()
        print(r.get("outcome"), s.get("pos"), s.get("text"))
        if s.get("text") or abs(s["pos"][2]-3100) < 150:
            break
    if not s.get("text"):
        pad([[60,[0,-1]]])
        wait(75)
        r = scene(3000)
        print(r.get("outcome"), r.get("log"))
s = screen()
print(s.get("pos"), s.get("place"), s.get("text"), s.get("exits"), s.get("candidates"))
```

> The Gym Challenge is an event in which aspiring Trainers travel around the Galar region to try to collect Gym Badges from eight of its Gyms. To earn a Gym Badge, you have to complete that Gym’s mission and also defeat its Gym Leader.  

### Turn 312 · 01:54:11

I have control again in the lobby, so I'll go around the sofa to the exit and leave the stadium.

```python
s = {}
for t in ([2500,1980],[2414,3080]):
    for i in range(5):
        r = go(*t)
        s = screen()
        print(t, r.get("outcome"), s.get("pos"), s.get("text"))
        if s.get("text"):
            r = scene(3000)
            print(r.get("outcome"), r.get("log"))
            s = screen()
        p = s.get("pos") or [0,0,0]
        if abs(p[0]-t[0])+abs(p[2]-t[1]) < 200:
            break
pad([[60,[0,-1]]])
wait(75)
r = scene(3000)
print(r.get("outcome"), r.get("log"))
s = screen()
print(s.get("pos"), s.get("place"), s.get("text"), s.get("exits"), s.get("candidates"))
```

> Pass through Route 3 and beyond in order to reach Turffield next!  
> me to deliver this gift to you.  
> A gift...such a wonderful thing...  
> From the chairman...such a wonderful man...  
> *ahem* Excuse me.  
> The gift is access to the Flying Taxis!  
> quickly back to areas you’ve already visited!  
> If you use the Flying Taxi service, one of their well-trained Corviknight will have you zipping across the Galar region to your desired destination in no time at all! Just open up the X menu, and use the Town Map to choose where you want to go!  

### Turn 313 · 01:54:36

Closing the page, then I'll check the party's health and walk west along the upper street toward Route 3.

```python
press("B")
wait(45)
r = scene(3000)
print(r.get("outcome"), r.get("log"))
p = party()
print(p.get("reason"), p.get("party"))
last = None
for i in range(12):
    r = go(22500,8494)
    s = screen()
    print(r.get("outcome"), r.get("nearest"), s.get("pos"), s.get("text"), s.get("place"))
    if s.get("text"):
        r = scene(3000)
        print(r.get("outcome"), r.get("log"))
        s = screen()
        if s.get("text"):
            break
    pos = s.get("pos")
    if pos == [0,0,0] or abs(pos[0]-22500) < 200:
        break
    if last == pos:
        break
    last = pos
s = screen()
print(s.get("pos"), s.get("place"), s.get("text"), s.get("exits"), s.get("candidates"))
film(300)
```

> that right, Claude?  
> there on your own two legs, don’t you think?  

### Turn 314 · 01:54:48

The scene is over, so I'll check the party and then head west along the upper street.

```python
p = party()
print(p.get("reason"), p.get("party"))
last = None
for t in ([31000,8494],[22500,8494]):
    for i in range(10):
        r = go(*t)
        s = screen()
        print(t, r.get("outcome"), r.get("nearest"), s.get("pos"), s.get("text"), s.get("place"))
        if s.get("text"):
            r = scene(3000)
            print(r.get("outcome"), r.get("log"))
            s = screen()
        pos = s.get("pos") or [0,0,0]
        if pos == [0,0,0] or abs(pos[0]-t[0])+abs(pos[2]-t[1]) < 250 or last == pos:
            break
        last = pos
s = screen()
print(s.get("pos"), s.get("place"), s.get("text"), s.get("exits"), s.get("candidates"))
```

> Pass through Route 3 and beyond in order to reach Turffield next!  
> Go, Gym Challenger! Looking forward to it!  
> I’m cheering for you!  
> Give it your best shot!  
> Go! Go all the way! Just keep going!  

### Turn 315 · 01:55:13

The whole team is at full HP, so I'll go past this western Pokémon Center and keep heading west for the Route 3 exit.

```python
last = None
for t in ([18000,8494],[13000,8494],[8000,8494]):
    for i in range(8):
        r = go(*t)
        s = screen()
        print(t, r.get("outcome"), r.get("nearest"), r.get("why"), s.get("pos"), s.get("text"), s.get("place"))
        if s.get("text"):
            r = scene(3000)
            print(r.get("outcome"), r.get("log"))
            s = screen()
        pos = s.get("pos") or [0,0,0]
        if pos == [0,0,0] or abs(pos[0]-t[0])+abs(pos[2]-t[1]) < 250 or last == pos:
            break
        last = pos
    if pos == [0,0,0] or s.get("text") or abs(pos[0]-t[0])+abs(pos[2]-t[1]) >= 250:
        break
s = screen()
print(s.get("pos"), s.get("place"), s.get("text"), s.get("exits"), s.get("candidates"))
```

> There you are! I’ve been waiting!  
> Let’s have a battle, you and me.  
> We’ll get in a bit of training!  

### Turn 316 · 01:55:24

Hop wants a battle. Ember leads at full HP and matches up well, so I'll accept.

```python
r = pick("All right!")
print(r.get("outcome"))
wait(30)
r = scene(3000)
print(r.get("outcome"), r.get("log"))
r2 = battle_wait()
print(r2.get("outcome"))
s = screen()
print(s.get("text"), s.get("cursor"), s.get("hp_bar_percent"))
```

> I knew you’d be up for it!  
> we want to steal the spotlight from our rivals!  
> You are challenged by Pokémon Trainer Hop!  
> Pokémon Trainer Hop sent out Wooloo!  
> are up to the Gym Challenge!  

### Turn 317 · 01:55:52

Double Kick is super effective on Wooloo.

```python
move("Double Kick")
```

> Ember used Double Kick!  
> A critical hit!  
> Landing a critical hit like that...  
> You’re pretty tough when you get serious!  
> It’s super effective!  
> The Pokémon was hit 2 times!  
> Should’ve known you’d mastered type matchups!  
> The opposing Wooloo fainted!  
> Your Pokémon gained Exp. Points!  
> Talon grew to Lv. 13!  
> Volt grew to Lv. 11!  
> Pokémon Trainer Hop is about to send out Grookey.  

### Turn 318 · 01:56:43

Ember stays in against Grookey, which is weak to Fire.

```python
r = battle_wait()
s = screen()
print(r.get("outcome"), s.get("text"), s.get("cursor"))
rows = [t[0] for t in (s.get("text") or [])]
keep = [x for x in rows if "Keep" in x or x == "No"]
if keep:
    p = pick(keep[0])
    print(p.get("outcome"))
    r = battle_wait()
    s = screen()
    print(r.get("outcome"), s.get("text"))
if any(t[0] == "Fight" for t in (s.get("text") or [])):
    move("Ember")
```

### Turn 319 · 01:56:47

The page needs its arrow pressed, so I'll advance it and see the switch question.

```python
r = advance()
print(r.get("log"))
wait(20)
s = screen()
print(s.get("text"), s.get("cursor"))
rows = [t[0] for t in (s.get("text") or [])]
keep = [x for x in rows if x.startswith("Keep") or x == "No"]
if keep:
    p = pick(keep[0])
    print(p.get("outcome"))
    r = battle_wait()
    s = screen()
    print(r.get("outcome"), s.get("text"))
if any(t[0] == "Fight" for t in (s.get("text") or [])):
    move("Ember")
```

> Pokémon Trainer Hop is about to send out Grookey.  
> Will you switch your Pokémon?  
> Pokémon Trainer Hop sent out Grookey!  
> Ember used Ember!  
> It’s super effective!  
> The opposing Grookey used Scratch!  

### Turn 320 · 01:57:19

One more Ember should finish Grookey or leave it nearly down.

```python
r = move("Ember")
print(r.get("outcome"))
s = r.get("state") or {}
s = screen()
if any("about to send out" in t[0] for t in (s.get("text") or [])):
    a = advance()
    print(a.get("log"))
    wait(20)
    s = screen()
    print(s.get("text"), s.get("cursor"))
```

> Ember used Ember!  
> It’s super effective!  
> The opposing Grookey fainted!  
> Your Pokémon gained Exp. Points!  
> Ember grew to Lv. 16!  
> Percy grew to Lv. 13!  
> Pokémon Trainer Hop is about to send out Rookidee.  
> Will you switch your Pokémon?  

### Turn 321 · 01:58:01

Ember is healthy, so it stays in against Rookidee and attacks with Ember.

```python
p = pick("Keep current Pokémon")
r = battle_wait()
s = screen()
print(r.get("outcome"), s.get("text"))
for i in range(4):
    s = screen()
    rows = [t[0] for t in (s.get("text") or [])]
    hp = (s.get("hp_bar_percent") or {}).get("own", 100)
    if "Fight" not in rows or hp < 40:
        break
    r = move("Ember")
    print(r.get("outcome"), hp)
s = screen()
print(s.get("text"), s.get("hp_bar_percent"), s.get("pos"))
```

> Will you switch your Pokémon?  
> Backed into a corner? You got it all wrong, mate!  
> This’ll just make my victory all the better!  
> Pokémon Trainer Hop sent out Rookidee!  
> Your team is too nervous to eat Berries!  
> Ember used Ember!  
> The opposing Rookidee used Peck!  
> Pokémon Trainer Hop used a Potion!  
> The opposing Rookidee had its HP restored.  
> The opposing Rookidee fainted!  
> Your Pokémon gained Exp. Points!  
> Acorn grew to Lv. 13!  
> You defeated Pokémon Trainer Hop!  
> Was that really good training?  
> Looks like I’d better keep my guard up!  
> You got 1,120 for winning!  
> Ember is evolving!  

### Turn 322 · 01:59:36

Hop is beaten and Ember is evolving into Raboot, so I'll follow that and the scene after it.

```python
for i in range(6):
    r = battle_wait()
    s = screen()
    print(r.get("outcome"), s.get("pos"), s.get("text"), s.get("cursor"))
    if s.get("text") or s.get("pos") != [0,0,0]:
        break
    wait(60)
if s.get("pos") != [0,0,0] or s.get("next_page"):
    for i in range(3):
        r = scene(3000)
        print(r.get("outcome"), r.get("log"))
        if r.get("outcome") != "quiet":
            break
        wait(45)
        if not screen().get("text"):
            break
s = screen()
print(s.get("pos"), s.get("text"), s.get("cursor"))
```

> Its thick and fluffy fur protects it from the cold and enables it to use hotter fire moves.  

### Turn 323 · 01:59:51

Ember is now a Raboot. I'll close the Pokédex page, follow Hop's scene, and continue west.

```python
press("A")
wait(60)
for i in range(5):
    r = scene(3000)
    print(r.get("outcome"), r.get("log"))
    if r.get("outcome") != "quiet":
        break
    wait(45)
    s = screen()
    if s.get("pos") != [0,0,0] and not s.get("text"):
        break
s = screen()
print(s.get("pos"), s.get("text"), s.get("cursor"), s.get("place"))
```

> Its thick and fluffy fur protects it from the cold and enables it to use hotter fire moves.  
> Just what I’d expect from my rival!  
> I’ll even give you one of my League Cards!  
> That’s how good I think you did in that battle.  
> You got Hop’s League Card!  
> You put the League Card in your album.  
> challenge is in a town way far off from here...  
> winning my way to that Championship Match!  
> Hello, Galar! Meet your next Champion!  
> From the sleepy town of Postwick—it’s me, Hop!  

### Turn 324 · 02:00:19

Ember is at about 60%, and the Pokémon Center is right beside me, so I'll do a quick heal before Route 3.

```python
r = go(22223,8300)
print(r.get("outcome"), screen().get("pos"))
r = go(22223,8000)
print(r.get("outcome"), screen().get("pos"))
pad([[60,[0,1]]])
wait(75)
s = screen()
print(s.get("pos"), s.get("place"), s.get("text"))
if s.get("pos") and s["pos"][0] < 3000 and s["pos"][2] < 3000:
    for i in range(3):
        r = go(1098,880)
        s = screen()
        print(r.get("outcome"), s.get("pos"))
        if abs(s["pos"][2]-880) < 80: break
    stick(0,1,6)
    press("A")
    wait(30)
    r = scene(3000)
    s = screen()
    print(r.get("outcome"), r.get("log"), s.get("text"), s.get("cursor"))
```

> Hello, and welcome to the Pokémon Center.  
> Would you like to rest your Pokémon?  

### Turn 325 · 02:00:41

I'll rest the team, then go straight back out and west.

```python
r = pick("Yes")
wait(30)
for i in range(3):
    r = scene(3000)
    print(r.get("outcome"), r.get("log"))
    s = screen()
    if r.get("outcome") != "quiet" or not s.get("text"):
        wait(20)
        if not screen().get("text"):
            break
for i in range(3):
    r = go(1105,1340)
    s = screen()
    print(r.get("outcome"), s.get("pos"), s.get("text"))
    if s.get("text"):
        scene(2000)
    if abs(s["pos"][2]-1340) < 100: break
pad([[60,[0,-1]]])
wait(75)
s = screen()
print(s.get("pos"), s.get("place"), s.get("text"))
if s.get("pos") and s["pos"][0] > 10000:
    last = None
    for t in ([21700,8500],[17500,8500],[13000,8500]):
        for i in range(8):
            r = go(*t)
            s = screen()
            pos = s.get("pos") or [0,0,0]
            print(t, r.get("outcome"), r.get("nearest"), r.get("why"), pos, s.get("text"), s.get("place"))
            if s.get("text") or pos == [0,0,0] or abs(pos[0]-t[0])+abs(pos[2]-t[1]) < 250 or last == pos:
                break
            last = pos
        if s.get("text") or abs(pos[0]-t[0])+abs(pos[2]-t[1]) >= 250:
            break
s = screen()
print(s.get("pos"), s.get("place"), s.get("text"), s.get("exits"), s.get("candidates"))
```

> Hello, and welcome to the Pokémon Center.  
> Would you like to rest your Pokémon?  
> I’ll take your Pokémon for a few seconds, then.  

### Turn 326 · 02:00:56

The healing animation is still running; I'll finish it, leave the Center, and walk west.

```python
for i in range(6):
    wait(60)
    s = screen()
    if s.get("text"):
        r = scene(2000)
        print(r.get("outcome"), r.get("log"))
        wait(30)
        if not screen().get("text"):
            break
s = {}
for i in range(4):
    r = go(1105,1330)
    s = screen()
    print(r.get("outcome"), s.get("pos"), s.get("text"))
    if s.get("text"):
        scene(2000)
    if abs(s["pos"][2]-1330) < 100: break
pad([[60,[0,-1]]])
wait(75)
s = screen()
print(s.get("pos"), s.get("place"), s.get("text"))
if s.get("pos") and s["pos"][0] > 10000:
    last = None
    for t in ([21700,8500],[17500,8500],[13000,8500]):
        for i in range(8):
            r = go(*t)
            s = screen()
            pos = s.get("pos") or [0,0,0]
            print(t, r.get("outcome"), r.get("nearest"), r.get("why"), pos, s.get("text"), s.get("place"))
            if s.get("text") or pos == [0,0,0] or abs(pos[0]-t[0])+abs(pos[2]-t[1]) < 250 or last == pos:
                break
            last = pos
        if s.get("text") or abs(pos[0]-t[0])+abs(pos[2]-t[1]) >= 250:
            break
s = screen()
print(s.get("pos"), s.get("place"), s.get("text"), s.get("exits"), s.get("candidates"))
```

> rest of your team should be all better now!  
> We hope to see you again!  
> Wedgehurst Station now.  

### Turn 327 · 02:01:21

Route 3 reached with the team healed. I'll head west along it, stopping for any wild Pokémon or trainer.

```python
last = None
for t in ([16500,8500],[14000,8500],[11500,8500]):
    for i in range(6):
        r = go(*t)
        s = screen()
        pos = s.get("pos") or [0,0,0]
        print(t, r.get("outcome"), r.get("nearest"), r.get("why"), pos, s.get("text"), s.get("place"), s.get("candidates"))
        if s.get("text") and [x for x in s["text"] if x[0]!="Route 3"] or pos == [0,0,0] or abs(pos[0]-t[0])+abs(pos[2]-t[1]) < 250 or last == pos:
            break
        last = pos
    if pos == [0,0,0] or abs(pos[0]-t[0])+abs(pos[2]-t[1]) >= 250:
        break
film(240)
s = screen()
print(s.get("pos"), s.get("place"), s.get("text"), s.get("exits"), s.get("candidates"))
```

### Turn 328 · 02:01:29

A Galarian Zigzagoon is the first Route 3 encounter, and Obstagoon would be a great addition, so I'll try to catch it.

```python
r = battle_wait()
s = screen()
print(r.get("outcome"), s.get("text"), s.get("hp_bar_percent"))
rows = [t[0] for t in (s.get("text") or [])]
if "Fight" in rows:
    use_item("Poké Ball", None)
```

> You encountered a wild Zigzagoon!  
> A spray-type medicine for treating wounds. It can be used to restore 20 HP to a single Pokémon.  
> A device for catching wild Pokémon. It’s thrown like a ball at a Pokémon, comfortably encapsulating its target.  
> You used a Poké Ball.  
> Zigzagoon was caught!  
> Your Pokémon gained Exp. Points!  
> Its restlessness has it constantly running around. If it sees another Pokémon, it will purposely run into them in order to start a fight.  

### Turn 329 · 02:02:14

Caught with the first ball. I'll nickname it Ziggy and add it to the party.

```python
press("A")
wait(45)
s = screen()
print(s.get("text"), s.get("cursor"))
rows = [t[0] for t in (s.get("text") or [])]
if "Yes" in rows:
    p = pick("Yes")
    print(p.get("outcome"))
    wait(45)
    s = screen()
    print(s.get("keyboard"), s.get("text"))
    if s.get("keyboard"):
        type_name("Ziggy")
        wait(30)
        r = scene(2000)
        print(r.get("outcome"), r.get("log"))
s = screen()
print(s.get("pos"), s.get("text"), s.get("cursor"), s.get("place"))
```

> Its restlessness has it constantly running around. If it sees another Pokémon, it will purposely run into them in order to start a fight.  

### Turn 330 · 02:02:34

Ziggy joined the team. There's an item ball just to the left, so I'll grab it on the way.

```python
r = follow(238,163,62,172,talk=True)
print(r.get("outcome"), r)
wait(20)
s = screen()
print(s.get("pos"), s.get("text"))
if s.get("text"):
    r = scene(1500)
    print(r.get("outcome"), r.get("log"))
s = screen()
print(s.get("pos"), s.get("text"), s.get("candidates"), s.get("place"))
```

### Turn 331 · 02:02:40

The ball is right beside me on the right; I'll pick it up.

```python
stick(1,0.2,4)
press("A")
wait(25)
s = screen()
print(s.get("pos"), s.get("text"))
if not s.get("text"):
    stick(1,-0.3,6)
    press("A")
    wait(25)
    s = screen()
if s.get("text"):
    r = scene(1500)
    print(r.get("outcome"), r.get("log"))
s = screen()
print(s.get("pos"), s.get("text"), s.get("place"))
```

> A remedial Poké Ball that restores the HP of a Pokémon caught with it and eliminates any status conditions.  

### Turn 332 · 02:02:51

The ledge to the left is one-way, so the route must bend south around it. I'll head southwest.

```python
last = None
for t in ([14600,10500],[13000,11000],[11000,11000]):
    for i in range(5):
        r = go(*t)
        s = screen()
        pos = s.get("pos") or [0,0,0]
        print(t, r.get("outcome"), r.get("nearest"), r.get("why"), r.get("feature"), pos, s.get("text"))
        if s.get("text") or pos == [0,0,0] or abs(pos[0]-t[0])+abs(pos[2]-t[1]) < 250 or last == pos:
            break
        last = pos
    if s.get("text") or pos == [0,0,0]:
        break
film(300)
s = screen()
print(s.get("pos"), s.get("text"), s.get("candidates"), s.get("blocked"))
```

### Turn 333 · 02:02:57

A grass encounter. This place is already used, so I'll just knock it out for experience.

```python
r = battle_wait()
s = screen()
print(r.get("outcome"), s.get("text"), s.get("hp_bar_percent"))
rows = [t[0] for t in (s.get("text") or [])]
if "Fight" in rows:
    foe = rows[0]
    m = "Double Kick" if foe in ("Zigzagoon","Nickit","Stunky") else "Ember"
    if foe == "Nickit" or foe == "Stunky": m = "Ember"
    move(m)
```

> You encountered a wild Klink!  
> Ember used Ember!  
> It’s super effective!  
> The wild Klink fainted!  
> Your Pokémon gained Exp. Points!  

### Turn 334 · 02:03:30

Klink is down. The dirt path curves around the grass on the left and continues west, so I'll take that.

```python
last = None
for t in ([13900,10000],[13300,9500],[12000,9300],[10000,9300]):
    for i in range(6):
        r = go(*t)
        s = screen()
        pos = s.get("pos") or [0,0,0]
        print(t, r.get("outcome"), r.get("nearest"), r.get("why"), r.get("feature"), pos, s.get("text"))
        if s.get("text") or pos == [0,0,0] or abs(pos[0]-t[0])+abs(pos[2]-t[1]) < 250 or last == pos:
            break
        last = pos
    if s.get("text") or pos == [0,0,0]:
        break
film(300)
s = screen()
print(s.get("pos"), s.get("text"), s.get("candidates"), s.get("blocked"))
```

### Turn 335 · 02:03:38

A Schoolgirl spotted me. Ember is at full HP, so I'll start the battle.

```python
r = scene(3000)
print(r.get("outcome"), r.get("log"))
r = battle_wait()
s = screen()
print(r.get("outcome"), s.get("text"), s.get("cursor"), s.get("hp_bar_percent"))
```

> You are challenged by Schoolgirl Hannah!  
> Schoolgirl Hannah sent out Pancham!  

### Turn 336 · 02:03:55

Pancham's defenses are even, so I'll use Charcoal-boosted Ember and repeat it while HP stays comfortable.

```python
for i in range(5):
    s = screen()
    rows = [t[0] for t in (s.get("text") or [])]
    hp = (s.get("hp_bar_percent") or {}).get("own", 100)
    if "Fight" not in rows or hp < 40:
        break
    r = move("Ember")
    print(r.get("outcome"), hp)
s = screen()
print(s.get("text"), s.get("hp_bar_percent"), s.get("pos"), s.get("cursor"))
```

> Ember used Ember!  
> The opposing Pancham used Circle Throw!  
> Talon was dragged out!  

### Turn 337 · 02:04:24

Circle Throw dragged Talon in, which is lucky: Peck is super effective and Talon resists Fighting.

```python
move("Peck")
```

> Talon used Peck!  
> It’s super effective!  
> The opposing Pancham used Tackle!  
> A critical hit!  

### Turn 338 · 02:04:42

Peck did 35% and Pancham has 27.5% left, so another one finishes it, and even a critical Tackle wouldn't faint Talon.

```python
r = move("Peck")
print(r.get("outcome"))
s = screen()
if any("about to send out" in t[0] for t in (s.get("text") or [])):
    a = advance()
    print(a.get("log"))
    wait(20)
elif r.get("outcome") in ("quiet",):
    r = battle_wait()
    print(r.get("outcome"))
s = screen()
print(s.get("text"), s.get("cursor"), s.get("pos"))
```

> Talon used Peck!  
> It’s super effective!  
> The opposing Pancham fainted!  
> Your Pokémon gained Exp. Points!  
> Talon grew to Lv. 14!  
> You defeated Schoolgirl Hannah!  
> What?! I lost... My Pokémon savvy wasn’t enough?  
> You got 936 for winning!  

### Turn 339 · 02:05:15

Hannah is beaten. The path winds northwest between the grass patches, so I'll follow it up there.

```python
for d,n in (("northwest",1300),("northwest",1300),("west",1500)):
    for i in range(3):
        r = walk(d,distance=n,center=False)
        s = screen()
        pos = s.get("pos") or [0,0,0]
        print(d, r.get("outcome"), r.get("left"), r.get("nearest"), r.get("why"), r.get("feature"), pos, s.get("text"))
        if r.get("outcome") not in ("wild alert","approaching motion") or s.get("text") or pos == [0,0,0]:
            break
    if s.get("text") or pos == [0,0,0]:
        break
film(300)
```

### Turn 340 · 02:05:50

I'll run from this Tyrogue to save time and HP, then continue northwest along Route 3.

```python
print(pick("Run")["outcome"])
r=scene(300)
print(r.get("outcome"),r.get("log"))
s=screen()
print(s.get("pos"),s.get("text"))
if s.get("pos") and s["pos"][0]!=0 and not s.get("text"):
    for d,n in (("west",700),("northwest",1200),("west",1500)):
        r=walk(d,distance=n,center=False)
        s=screen()
        print(d,r.get("outcome"),r.get("left"),r.get("nearest"),s.get("pos"),s.get("text"))
        if s.get("text") or not s.get("pos") or s["pos"][0]==0: break
film()
```

> You got away safely!  

### Turn 341 · 02:06:05

I'll go through Sonia's scene and then look at the route ahead.

```python
for i in range(4):
    r=scene(3000)
    print(r.get("outcome"),r.get("log"))
    s=screen()
    if r.get("outcome")!="quiet": break
    wait(30)
    s=screen()
    if s.get("pos") and s["pos"][0]!=0 and not s.get("text"): break
print(s.get("pos"),s.get("text"),s.get("exits"),s.get("candidates"))
```

> the opening ceremony!  
> Oh, but where’s Hop?  

### Turn 342 · 02:06:15

I'll answer that Hop went on ahead and finish the talk, then keep walking.

```python
pick("He went on ahead")
for i in range(5):
    r=scene(3000)
    print(r.get("outcome"),r.get("log"))
    if r.get("outcome")!="quiet": break
    wait(30)
    s=screen()
    if s.get("pos") and s["pos"][0]!=0 and not s.get("text"): break
s=screen()
print(s.get("pos"),s.get("text"),s.get("exits"),s.get("candidates"))
if not s.get("text"):
    for d,n in (("west",1500),("northwest",1000)):
        r=walk(d,distance=n,center=False)
        s=screen()
        print(d,r.get("outcome"),r.get("left"),r.get("nearest"),s.get("pos"),s.get("text"))
        if s.get("text") or not s.get("pos") or s["pos"][0]==0: break
film()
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

### Turn 343 · 02:06:46

Free healing: I'll finish the scene and continue west.

```python
for i in range(5):
    r=scene(3000)
    print(r.get("outcome"),r.get("log"))
    if r.get("outcome")!="quiet": break
    wait(30)
    s=screen()
    if s.get("pos") and s["pos"][0]!=0 and not s.get("text"): break
s=screen()
print(s.get("pos"),s.get("text"),s.get("exits"),s.get("candidates"))
if not s.get("text"):
    for d,n in (("west",1500),("northwest",1000),("west",1500)):
        r=walk(d,distance=n,center=False)
        s=screen()
        print(d,r.get("outcome"),r.get("left"),r.get("nearest"),s.get("pos"),s.get("text"))
        if s.get("text") or not s.get("pos") or s["pos"][0]==0: break
film()
```

> I’ll heal up your Pokémon, too!  
> kind of challenge in its own right.  
> Good luck, Gym Challenger!  

### Turn 344 · 02:06:58

The team is healed, so I'll head on west.

```python
for d,n in (("west",2500),("west",2000),("west",2000)):
    r=walk(d,distance=n,center=False)
    s=screen()
    print(d,r.get("outcome"),r.get("left"),r.get("why"),r.get("nearest"),s.get("pos"),s.get("text"))
    if s.get("text") or not s.get("pos") or s["pos"][0]==0: break
film()
```

### Turn 345 · 02:07:07

A wild Rolycoly caught me in the grass. I'll run and continue west out of the patch.

```python
r=battle_wait()
print(r.get("outcome"))
pick("Run")
r=scene(300)
s=screen()
print(r.get("outcome"),s.get("pos"),s.get("text"))
if s.get("pos") and s["pos"][0]!=0 and not s.get("text"):
    for d,n in (("west",1500),("southwest",1500),("west",2000)):
        r=walk(d,distance=n,center=False)
        s=screen()
        print(d,r.get("outcome"),r.get("left"),r.get("why"),r.get("nearest"),s.get("pos"),s.get("text"))
        if s.get("text") or not s.get("pos") or s["pos"][0]==0: break
film()
```

> You encountered a wild Rolycoly!  
> You got away safely!  

### Turn 346 · 02:07:26

The mine entrance is visible at the upper left, so I'll keep going west towards it.

```python
for d,n in (("west",1500),("west",1500),("northwest",1000),("north",1000)):
    r=walk(d,distance=n,center=False)
    s=screen()
    print(d,r.get("outcome"),r.get("left"),r.get("why"),r.get("nearest"),s.get("pos"),s.get("text"),s.get("exits"),s.get("candidates"))
    if s.get("text") or not s.get("pos") or s["pos"][0]==0: break
film()
```

> type has strong points and weak ones.  

### Turn 347 · 02:07:32

A trainer battle begins; I'll advance to the first choice.

```python
r=advance()
print(r["log"])
r=battle_wait()
print(r.get("outcome"),r["state"].get("text"))
```

> type has strong points and weak ones.  
> You are challenged by Schoolboy Peter!  
> Schoolboy Peter sent out Sizzlipede!  

### Turn 348 · 02:07:51

Charcoal-boosted Ember is my strongest neutral hit here; I'll use it and watch for Flash Fire.

```python
r=move("Ember")
print(r.get("outcome"),r["state"].get("hp_bar_percent"))
print(r.get("moves"))
```

> Ember used Ember!  
> The power of the opposing Sizzlipede’s Fire-type moves rose!  
> The opposing Sizzlipede used Wrap!  
> Ember was wrapped by the opposing Sizzlipede!  
> Ember is hurt by Wrap!  

### Turn 349 · 02:08:17

It has Flash Fire, and Wrap keeps me from switching, so I'll use Tackle repeatedly with an HP guard.

```python
for i in range(4):
    r=move("Tackle")
    st=r["state"]; hp=st.get("hp_bar_percent")
    print(r.get("outcome"),hp,[t[0] for t in st.get("text") or []][:4])
    if r.get("outcome")!="commands" or not hp or hp["own"]<45: break
    if "Ember" not in [t[0] for t in st.get("text")] or "Sizzlipede" not in [t[0] for t in st.get("text")]: break
```

> Ember used Tackle!  
> The opposing Sizzlipede used Bite!  
> Ember is hurt by Wrap!  

### Turn 350 · 02:08:56

One more hit finishes it. Quick Attack has the same power and always goes first.

```python
r=move("Quick Attack")
print(r.get("outcome"),r["state"].get("text"),r["state"].get("hp_bar_percent"))
```

> Ember used Quick Attack!  
> The opposing Sizzlipede fainted!  
> Your Pokémon gained Exp. Points!  
> Percy grew to Lv. 14!  
> Volt grew to Lv. 12!  
> the move Quick Attack.  
> replaced with Quick Attack?  

### Turn 351 · 02:09:34

I'll keep Volt's current moves to save time, then see the next opponent.

```python
r=pick("Keep old moves")
wait(30)
print(advance()["log"])
r=battle_wait()
print(r.get("outcome"),r["state"].get("text"))
```

### Turn 352 · 02:09:45

Dottler is Bug/Psychic, so I'll bring in the healthy Talon for Peck.

```python
advance(); wait(20)
r=pick("Switch Pokémon")
print(r.get("outcome"),r["state"].get("text"))
wait(30)
s=screen(); print(s.get("text"),s.get("cursor"))
```

> Schoolboy Peter is about to send out Dottler.  
> Will you switch your Pokémon?  
> Powers up Fire-type moves when the Pokémon’s HP is low.  

### Turn 353 · 02:10:00

I'll select Talon and attack with Peck.

```python
press("DOWN"); wait(10)
s=screen(); print(s.get("cursor"))
if s["cursor"][0]=="Talon":
    r=press("A"); wait(20)
    s=screen(); print([t[0] for t in s.get("text")][-6:],s.get("cursor"))
    if s.get("cursor") and any("Swap Pokémon"==t[0] for t in s["text"]):
        pick("Swap Pokémon")
    elif s.get("cursor") and any("Switch Pokémon"==t[0] for t in s["text"]):
        pick("Switch Pokémon")
    r=battle_wait()
    st=r["state"]; print(r.get("outcome"),st.get("text"))
    if r.get("outcome")=="commands":
        for i in range(3):
            r=move("Peck"); st=r["state"]; hp=st.get("hp_bar_percent")
            print(r.get("outcome"),hp)
            if r.get("outcome")!="commands" or not hp or hp["own"]<50: break
```

> Powers up Fire-type moves when the Pokémon’s HP is low.  
> Keen eyes prevent other Pokémon from lowering this Pokémon’s accuracy.  
> Ember, switch out!  
> Schoolboy Peter sent out Dottler!  
> Talon used Peck!  
> It’s super effective!  
> The opposing Dottler used Confusion!  

### Turn 354 · 02:10:56

Talon survives even a critical hit, so one more Peck and then I'll reassess.

```python
r=move("Peck"); st=r["state"]; hp=st.get("hp_bar_percent")
print(r.get("outcome"),hp)
t=str(r.get("messages"))
conf="confus" in t.lower().replace("used confusion","")
print(t,conf)
if r.get("outcome")=="commands" and hp and hp["own"]>=20 and not conf:
    r=move("Peck"); print(r.get("outcome"),r["state"].get("hp_bar_percent"),r["state"].get("text"))
```

> Talon used Peck!  
> It’s super effective!  
> The opposing Dottler used Light Screen!  
> The opposing Dottler fainted!  
> Your Pokémon gained Exp. Points!  
> Talon grew to Lv. 15!  
> Ember grew to Lv. 17!  
> Acorn grew to Lv. 14!  
> You defeated Schoolboy Peter!  
> I’m weak to people older than me...  
> You got 840 for winning!  
> Acorn is evolving!  

### Turn 355 · 02:12:03

Acorn is evolving into Nuzleaf; I'll follow the scene to its end.

```python
for i in range(5):
    r=scene(2000)
    print(r.get("outcome"),r.get("log"))
    s=screen()
    if r.get("outcome")!="quiet" or (s.get("pos") and s["pos"][0]!=0): break
print(s.get("pos"),s.get("text"),s.get("cursor"),s.get("candidates"))
```

> It lives deep in forests. With the leaf on its head, it makes a flute whose song makes listeners uneasy.  

### Turn 356 · 02:12:24

I'll close the Pokédex page and see whether a new move is offered.

```python
press("A"); wait(45)
r=scene(1500)
print(r.get("outcome"),r.get("log"))
s=screen()
print(s.get("pos"),s.get("text"),s.get("cursor"))
```

> It lives deep in forests. With the leaf on its head, it makes a flute whose song makes listeners uneasy.  
> the move Razor Leaf.  
> replaced with Razor Leaf?  

### Turn 357 · 02:12:33

Razor Leaf is a great STAB move for the Water Gym, so it replaces Astonish.

```python
pick("Forget an old move"); wait(40)
s=screen(); print(s.get("text"),s.get("cursor"))
r=pick("Astonish"); wait(20)
s=screen(); print(r.get("outcome"),[t for t in s.get("text") or []][-8:],s.get("cursor"))
```

> replaced with Razor Leaf?  
> A physical attack in which the user charges and slams into the target with its whole body.  
> The user continually rolls into the target over five turns. It becomes more powerful each time it hits.  
> A nutrient-draining attack. The user’s HP is restored by half the damage taken by the target.  
> The user attacks the target while shouting in a startling fashion. This may also make the target flinch.  
> and learn Razor Leaf?  

### Turn 358 · 02:12:52

Confirm Razor Leaf, then patch up Ember and Talon with Potions and put Acorn (Grass/Dark, ideal for the mine) in front.

```python
pick("Yes"); wait(30)
r=scene(1000); print(r.get("outcome"),r.get("log"))
wait(30)
s=screen(); print(s.get("pos"),s.get("text"))
if s.get("pos") and s["pos"][0]!=0 and not s.get("text"):
    r=use_item("Potion",["Ember","Ember","Talon"]); print(r.get("used"),r.get("reason"))
    r=swap("Ember","Acorn"); print(r)
```

> The user attacks the target while shouting in a startling fashion. This may also make the target flinch.  
> and learn Razor Leaf?  
> Acorn forgot Astonish!  
> And it learned Razor Leaf instead!  

### Turn 359 · 02:13:08

Back in the field: healing and reordering, then on towards the mine.

```python
r=use_item("Potion",["Ember","Ember","Talon"]); print(r.get("used"),r.get("reason"))
r=swap("Ember","Acorn"); print(r)
for d,n in (("west",2000),("northwest",1200)):
    r=walk(d,distance=n,center=False)
    s=screen()
    print(d,r.get("outcome"),r.get("left"),r.get("why"),r.get("nearest"),s.get("pos"),s.get("text"),s.get("exits"))
    if s.get("text") or not s.get("pos") or s["pos"][0]==0: break
film()
```

> Pass through Route 3 and beyond in order to reach Turffield next!  
> Star-shaped rays are shot at opposing Pokémon. This attack never misses.  
> A compact device that automatically collects and records advice when a Trainer is out on an adventure.  
> A spray-type medicine for treating wounds. It can be used to restore 20 HP to a single Pokémon.  
> Which Pokémon will you use it on?  
> Which Pokémon do you want to swap with?  

### Turn 360 · 02:14:18

Another Rolycoly; I'll run and head for the mine entrance to the northwest.

```python
r=battle_wait(); print(r.get("outcome"))
pick("Run"); r=scene(300)
s=screen(); print(s.get("pos"),s.get("text"))
if s.get("pos") and s["pos"][0]!=0 and not s.get("text"):
    for d,n in (("west",1300),("northwest",1000),("north",1200)):
        r=walk(d,distance=n,center=False)
        s=screen()
        print(d,r.get("outcome"),r.get("left"),r.get("why"),r.get("nearest"),s.get("pos"),s.get("text"),s.get("exits"))
        if s.get("text") or not s.get("pos") or s["pos"][0]==0: break
film(200)
```

> You encountered a wild Rolycoly!  
> You got away safely!  

### Turn 361 · 02:14:30

Run again, then go straight up the ramp to the mine.

```python
r=battle_wait(); print(r.get("outcome"),[t[0] for t in r["state"].get("text")][:3])
pick("Run"); r=scene(300)
s=screen(); print(s.get("pos"),s.get("text"))
if s.get("pos") and s["pos"][0]!=0 and not s.get("text"):
    for d,n in (("north",400),("northwest",900),("north",1500)):
        r=walk(d,distance=n,center=False)
        s=screen()
        print(d,r.get("outcome"),r.get("left"),r.get("why"),r.get("nearest"),s.get("pos"),s.get("text"),s.get("exits"))
        if s.get("text") or not s.get("pos") or s["pos"][0]==0: break
film(200)
```

> You encountered a wild Rookidee!  
> Your team is too nervous to eat Berries!  
> You got away safely!  

### Turn 362 · 02:14:43

A loop that runs from any wild battle and resumes the climb to the mine will save turns.

```python
def clear():
    for k in range(3):
        s=screen()
        if s.get("pos") and s["pos"][0]!=0: return s
        r=battle_wait()
        if r.get("outcome")!="commands": 
            print("bw",r.get("outcome"),r["state"].get("text")); return r["state"]
        print("wild",[t[0] for t in r["state"]["text"]][:3])
        if not any(t[0]=="Run" for t in r["state"]["text"]): return r["state"]
        pick("Run"); scene(300)
    return screen()
s=clear()
steps=[("northwest",650),("north",1500),("north",1500)]
i=0;n=0
while i<len(steps) and n<8:
    n+=1
    if s.get("text") or not s.get("pos") or s["pos"][0]==0: break
    d,m=steps[i]
    r=walk(d,distance=m,center=False); s=screen()
    print(d,r.get("outcome"),r.get("left"),r.get("nearest"),s.get("pos"),s.get("place"),s.get("text"))
    if r.get("outcome") in ("wild alert","approaching motion"): continue
    if r.get("outcome")=="screen changed" and s.get("pos",[0])[0]==0:
        s=clear(); continue
    i+=1
film(200)
```

> You encountered a wild Rolycoly!  
> You got away safely!  

### Turn 363 · 02:14:57

Into the mine.

```python
r=pad([[90,[0,1]]]); wait(90)
s=screen()
print(s.get("pos"),s.get("place"),s.get("text"),s.get("exits"),s.get("candidates"))
```

### Turn 364 · 02:15:08

First wild one here is my catch. Heading north.

```python
for d,n in (("north",2500),("north",2000)):
    r=walk(d,distance=n,center=False)
    s=screen()
    print(d,r.get("outcome"),r.get("left"),r.get("why"),r.get("nearest"),s.get("pos"),s.get("text"),s.get("exits"),s.get("candidates"))
    if s.get("text") or not s.get("pos") or s["pos"][0]==0: break
film()
```

### Turn 365 · 02:15:12

I'll go to the nearest reachable point and look at the cave.

```python
r=go(9064,11366); s=screen()
print(r.get("outcome"),r.get("nearest"),s.get("pos"),s.get("text"),s.get("exits"),s.get("candidates"))
```

### Turn 366 · 02:15:43

Timburr would be a strong addition, so I'll weaken it with one Razor Leaf and then throw a Poké Ball.

```python
r=move("Razor Leaf")
print(r)
s=screen()
hp=(s.get("hp_bar_percent") or {})
print(hp)
if hp.get("opponent") and hp.get("own",0)>45 and s.get("cursor") and s["cursor"][0]=="Fight":
    print(use_item("Poké Ball",None))
```

> Acorn used Razor Leaf!  
> The wild Timburr used Focus Energy!  
> The wild Timburr is getting pumped!  
> A spray-type medicine for treating wounds. It can be used to restore 20 HP to a single Pokémon.  
> A device for catching wild Pokémon. It’s thrown like a ball at a Pokémon, comfortably encapsulating its target.  
> You used a Poké Ball.  
> Timburr was caught!  
> Your Pokémon gained Exp. Points!  
> Ziggy grew to Lv. 13!  
> It loves helping out with construction projects. It loves it so much that if rain causes work to halt, it swings its log around and throws a tantrum.  

### Turn 367 · 02:16:40

Timburr is caught, so I'll give it a nickname.

```python
press("A"); wait(45)
print(pick("Yes")); wait(45)
print(type_name("Girder")); wait(30)
r=scene(600)
print(r.get("outcome"), r.get("log"), r.get("state"))
```

> It loves helping out with construction projects. It loves it so much that if rain causes work to halt, it swings its log around and throws a tantrum.  
> Where do you want to send Girder to?  

### Turn 368 · 02:16:59

Talon already covers Flying, so I'll add Girder to the party in place of Percy.

```python
print(pick("Add to your party")); wait(40)
s=screen(); print(s)
```

> Where do you want to send Girder to?  
> Please select a Pokémon to swap from your party.  

### Turn 369 · 02:17:06

I'll turn the page and see how the party list looks.

```python
print(press("A")); wait(60)
print(screen())
print(press("DOWN")); wait(10); print(press("DOWN")); wait(10); print(screen())
```

> Please select a Pokémon to swap from your party.  

### Turn 370 · 02:17:17

The cursor is on Percy, so I'll confirm and get back to the mine.

```python
print(press("A")); wait(40)
s=screen(); print(s)
if not s.get("cursor"):
    print(scene(400)); print(screen())
```

> and Percy will be sent to a Box.  

### Turn 371 · 02:17:24

I'll finish the message and take a look at the mine.

```python
print(scene(900).get("outcome")); wait(60)
s=screen(); print(s)
```

> and Percy will be sent to a Box.  

### Turn 372 · 02:17:31

The rails lead west, so I'll head that way and avoid the Woobat.

```python
print(walk("west",distance=4000))
print(screen())
```

### Turn 373 · 02:17:35

The tunnel follows the rails west and bends north, so I'll keep going.

```python
for i in range(5):
    r=walk("west",distance=4000)
    s=screen()
    print(r.get("outcome"),r.get("left"),r.get("nearest"),r.get("why"),s.get("pos"),s.get("text"),s.get("place"))
    if s.get("text") or s.get("pos")==[0,0,0] or r.get("outcome") in("no path","partway","arrived"): break
print(screen())
```

### Turn 374 · 02:17:46

There's a golden item ball right beside me, which usually means a TM, so I'll grab it.

```python
r=follow(62,192,97,178,talk=True); print(r)
s=screen(); print(s)
if not s.get("text"):
    stick(0.6,0.2,3); print(press("A")); wait(20)
print(scene(400))
print(screen())
```

### Turn 375 · 02:17:56

I overshot it. The ball is now just to my left, so I'll step back and face it.

```python
print(stick(-1,-0.05,5)); wait(6)
print(press("A")); wait(20)
s=screen(); print(s)
if not s.get("text"):
    print(stick(-1,-0.1,4)); print(press("A")); wait(20); print(screen())
print(scene(400).get("log"))
```

### Turn 376 · 02:18:06

```python
print(go(4790,8690,talk=True)); wait(10)
s=screen(); print(s)
if not s.get("text"):
    stick(-1,-0.3,5); print(press("A")); wait(20); print(screen())
print(scene(400).get("log")); print(screen())
```

### Turn 377 · 02:18:13

One firm push toward the ball should put me in reach.

```python
print(pad([[8,[-1,-0.25]]])); wait(6)
print(press("A")); wait(20)
s=screen(); print(s)
if not s.get("text"):
    pad([[6,[-1,-0.15]]]); wait(6); print(press("A")); wait(20); print(screen())
print(scene(400).get("log")); print(screen())
```

### Turn 378 · 02:18:22

The ball is now directly in front of me toward the camera, so I'll turn down to it.

```python
pad([[4,[-0.4,-1]]]); wait(6)
print(press("A")); wait(20)
s=screen(); print(s)
print(scene(500).get("log")); print(screen())
```

> The user frightens the target with a scary face to harshly lower its Speed stat.  

### Turn 379 · 02:18:38

Only Scary Face, so I'll move on and probe for where the main path continues.

```python
for d in ["southwest","west","northwest","north"]:
    r=walk(d,distance=2500)
    s=screen()
    print(d,r.get("outcome"),r.get("left"),r.get("nearest"),r.get("why"),r.get("closest"),s.get("pos"),s.get("text"))
    if s.get("text") or s.get("pos")==[0,0,0]: break
print(screen())
```

### Turn 380 · 02:18:43

The terrain data says the north is reachable by a detour from the junction, so I'll go back there and head north.

```python
r=walk_path([[5800,8800],[6700,8780]]); print(r.get("outcome"))
for d in ["north","north","northwest","west"]:
    r=walk(d,distance=4000)
    s=screen()
    print(d,r.get("outcome"),r.get("left"),r.get("nearest"),r.get("why"),s.get("pos"),s.get("text"))
    if s.get("text") or s.get("pos")==[0,0,0]: break
print(screen())
```

### Turn 381 · 02:18:50

A miner spotted me, so it's a trainer battle with Acorn in the lead.

```python
print(advance().get("log"))
print(battle_wait())
print(moves())
```

> You are challenged by Worker Georgia!  
> Worker Georgia sent out Timburr!  

### Turn 382 · 02:19:14

Acorn is part Dark and a Low Kick could take it out, so I'll switch to Ember, which is healthier and harder to hurt here.

```python
press("B"); wait(15)
print(pick("Pokémon")); wait(40)
s=screen(); print(s)
press("DOWN"); wait(12); press("DOWN"); wait(12)
s=screen(); print(s.get("cursor"))
if s.get("cursor") and s["cursor"][0]!="Ember":
    press("DOWN"); wait(12); print(screen().get("cursor"))
```

> Boosts the Pokémon’s Speed stat in harsh sunlight.  
> Keen eyes prevent other Pokémon from lowering this Pokémon’s accuracy.  
> Removes additional effects to increase the power of moves when attacking.  
> Powers up Fire-type moves when the Pokémon’s HP is low.  

### Turn 383 · 02:19:32

Timburr does know Low Kick and Rock Throw at this level, so sending in Ember was right.

```python
press("A"); wait(20)
print(screen().get("text")[-6:])
print(pick("Swap Pokémon"))
print(battle_wait())
def own(s): return (s.get("hp_bar_percent") or {}).get("own",0)
for i in range(4):
    s=screen()
    if not s.get("cursor") or s["cursor"][0]!="Fight" or own(s)<58: break
    r=move("Ember"); print(r)
```

> Powers up Fire-type moves when the Pokémon’s HP is low.  
> Acorn, switch out!  
> The opposing Timburr used Rock Throw!  
> It’s super effective!  
> Ember used Ember!  
> The opposing Timburr used Pound!  
> The opposing Timburr used Low Kick!  

### Turn 384 · 02:20:24

One more Ember should finish Timburr, and Ember moves first.

```python
r=move("Ember"); print(r.get("outcome"),r.get("state"))
if r.get("outcome") in("quiet","inspect"): print(battle_wait())
```

> Ember used Ember!  
> The opposing Timburr fainted!  
> Your Pokémon gained Exp. Points!  
> Worker Georgia is about to send out Timburr.  

### Turn 385 · 02:20:49

Ember outpaces it and three hits do the job, so I'll stay in and stop to heal if it drops too low.

```python
advance(); wait(20)
print(pick("Keep current Pokémon"))
print(battle_wait().get("outcome"))
def st():
    s=screen(); h=None
    for t in s.get("text") or []:
        m=re.match(r"^(\d+)/52$",t[0])
        if m: h=int(m.group(1))
    return s,h
healed=False
for i in range(5):
    s,h=st()
    print(h,s.get("hp_bar_percent"),s.get("cursor"))
    if not s.get("cursor") or s["cursor"][0]!="Fight" or h is None: break
    opp=(s.get("hp_bar_percent") or {}).get("opponent",100)
    if h<20 and opp>40:
        print(use_item("Potion","Ember").get("outcome")); continue
    r=move("Ember"); print(r.get("outcome"),r.get("state"))
```

> Worker Georgia is about to send out Timburr.  
> Will you switch your Pokémon?  
> Worker Georgia sent out Timburr!  
> Ember used Ember!  
> The opposing Timburr used Pound!  
> The opposing Timburr fainted!  
> Your Pokémon gained Exp. Points!  
> Acorn grew to Lv. 15!  

### Turn 386 · 02:21:57

A third Timburr. I'll keep Ember in but heal first, since 20 HP is close to critical-hit range.

```python
advance(); wait(20)
print(pick("Keep current Pokémon"))
print(battle_wait().get("outcome"))
def st():
    s=screen(); h=None
    for t in s.get("text") or []:
        m=re.match(r"^(\d+)/52$",t[0])
        if m: h=int(m.group(1))
    return s,h
for i in range(7):
    s,h=st()
    print(h,s.get("hp_bar_percent"),s.get("cursor"))
    if not s.get("cursor") or s["cursor"][0]!="Fight" or h is None: break
    opp=(s.get("hp_bar_percent") or {}).get("opponent",100)
    if h<=22 and opp>40:
        print(use_item("Potion","Ember").get("outcome")); continue
    r=move("Ember"); print(r.get("outcome"),r.get("state"))
```

> Worker Georgia is about to send out Timburr.  
> Will you switch your Pokémon?  
> Worker Georgia sent out Timburr!  
> A spray-type medicine for treating wounds. It can be used to restore 20 HP to a single Pokémon.  
> Which Pokémon will you use it on?  
> You used a Potion.  
> Ember had its HP restored.  
> The opposing Timburr used Pound!  

### Turn 387 · 02:22:39

Ember is at 35 HP, which is safe, so I'll finish this Timburr.

```python
for i in range(5):
    s=screen(); h=None
    names=[t[0] for t in s.get("text") or []]
    for n in names:
        m=re.match(r"^(\d+)/52$",n)
        if m: h=int(m.group(1))
    print(h,s.get("hp_bar_percent"),s.get("cursor"))
    if "Fight" not in names or h is None or h<14: break
    r=move("Ember"); print(r.get("outcome"),r.get("state"))
```

> Ember used Ember!  
> The opposing Timburr used Low Kick!  
> The opposing Timburr used Pound!  
> The opposing Timburr fainted!  
> Your Pokémon gained Exp. Points!  
> Girder grew to Lv. 13!  
> You defeated Worker Georgia!  
> You made for some good training.  
> You got 1,400 for winning!  

### Turn 388 · 02:23:35

Georgia is beaten, so I'll keep going north past her.

```python
for d in ["north","north","northwest","west"]:
    r=walk(d,distance=4500)
    s=screen()
    print(d,r.get("outcome"),r.get("left"),r.get("nearest"),r.get("why"),r.get("trail",[])[-1:],s.get("pos"),s.get("text"))
    if s.get("text") or s.get("pos")==[0,0,0]: break
print(screen())
```

> Working women are good at Pokémon battles, too!  

### Turn 389 · 02:23:48

Another worker wants a battle, so I'll see what she leads with.

```python
print(advance().get("log"))
print(battle_wait().get("outcome")); print(screen())
```

> You are challenged by Worker Sandra!  
> Worker Sandra sent out Diglett!  

### Turn 390 · 02:24:03

A Diglett is ideal for Razor Leaf.

```python
r=move("Razor Leaf"); print(r.get("outcome"),r.get("state"))
if r.get("outcome")=="commands": 
    r=move("Razor Leaf"); print(r.get("outcome"),r.get("state"))
```

> The opposing Diglett used Astonish!  
> It’s not very effective...  
> Acorn flinched and couldn’t move!  
> The opposing Diglett used Growl!  
> Acorn’s Attack fell!  
> Acorn used Razor Leaf!  
> It’s super effective!  
> The opposing Diglett fainted!  
> Your Pokémon gained Exp. Points!  
> Talon grew to Lv. 16!  
> the move Pluck.  
> replaced with Pluck?  

### Turn 391 · 02:24:53

Pluck is simply a stronger Peck, so I'll replace Peck with it.

```python
print(pick("Forget an old move")); wait(40)
print(screen().get("text"),screen().get("cursor"))
print(pick("Peck")); wait(20)
s=screen(); print(s.get("text")[-6:],s.get("cursor"))
print(pick("Yes")); wait(30)
r=battle_wait(); print(r.get("outcome"),r.get("state"))
```

> replaced with Pluck?  
> The target is jabbed with a sharply pointed beak or horn.  
> and learn Pluck?  
> Talon forgot Peck!  
> And it learned Pluck instead!  
> Volt grew to Lv. 13!  
> Worker Sandra is about to send out Drilbur.  

### Turn 392 · 02:25:23

Drilbur is Ground too, so Acorn stays in with Razor Leaf.

```python
advance(); wait(20)
print(pick("Keep current Pokémon"))
print(battle_wait().get("outcome"))
for i in range(4):
    s=screen(); h=None
    names=[t[0] for t in s.get("text") or []]
    for n in names:
        m=re.match(r"^(\d+)/50$",n)
        if m: h=int(m.group(1))
    print(h,s.get("hp_bar_percent"))
    if "Fight" not in names or h is None or h<20: break
    r=move("Razor Leaf"); print(r.get("outcome"),r.get("state"))
```

> Worker Sandra is about to send out Drilbur.  
> Will you switch your Pokémon?  
> Worker Sandra sent out Drilbur!  
> Acorn used Razor Leaf!  
> It’s super effective!  
> The opposing Drilbur used Rapid Spin!  
> The opposing Drilbur’s Speed rose!  
> The opposing Drilbur fainted!  
> Your Pokémon gained Exp. Points!  
> Acorn grew to Lv. 16!  
> Ember grew to Lv. 18!  
> You defeated Worker Sandra!  
> Your Pokémon... I want to scout them!  
> You got 1,500 for winning!  

### Turn 393 · 02:26:41

Sandra is down. I'll use a Potion each on Acorn and Ember, then cross the bridge.

```python
r=use_item("Potion",["Acorn","Ember"]); print(r.get("used"),r.get("reason"))
for d in ["north","north","northwest"]:
    r=walk(d,distance=5000)
    s=screen()
    print(d,r.get("outcome"),r.get("left"),r.get("nearest"),r.get("why"),r.get("trail",[])[-1:],s.get("pos"),s.get("text"))
    if s.get("text") or s.get("pos")==[0,0,0]: break
print(screen())
```

> Pass through Route 3 and beyond in order to reach Turffield next!  
> A spray-type medicine for treating wounds. It can be used to restore 20 HP to a single Pokémon.  
> Which Pokémon will you use it on?  

### Turn 394 · 02:27:16

That's Bede with the exit behind him. Acorn is in the lead at 48/52 and immune to Psychic, so I'm ready.

```python
r=scene(900); print(r.get("outcome"),r.get("log"))
s=screen(); print(s)
if not s.get("text"):
    r=battle_wait(); print(r.get("outcome")); print(screen())
```

> Coming this way?  
> I’d advise against it.  

### Turn 395 · 02:27:20

```python
print(advance().get("log"))
for i in range(4):
    r=scene(1500); print(r.get("outcome"),r.get("log"))
    s=screen()
    if "Fight" in [t[0] for t in s.get("text") or []]: break
    if r.get("outcome")=="quiet": wait(50)
    elif r.get("outcome") not in("question",): break
    else: advance()
print(screen())
```

> Coming this way?  
> I’d advise against it.  
> from me and my Pokémon!  

### Turn 396 · 02:27:26

I have control back, so I'll walk up to Bede.

```python
r=follow(240,195,217,104,talk=True); print(r.get("outcome"),r.get("state"))
s=screen(); print(s)
if not s.get("text"):
    r=walk("north",distance=3000); print(r.get("outcome"),r.get("nearest"),r.get("why")); print(screen())
```

### Turn 397 · 02:27:31

Bede is right in front of me, so I'll talk to him.

```python
print(press("A")); wait(20)
s=screen(); print(s.get("text"))
if not s.get("text"):
    stick(0,1,4); print(press("A")); wait(20); print(screen().get("text"))
print(advance().get("log")); r=battle_wait(); print(r.get("outcome")); print(screen())
```

> important than the Champion, right?  
> makes me more amazing than you!  
> pathetic you are and how strong I am.  
> You are challenged by Pokémon Trainer Bede!  
> Pokémon Trainer Bede sent out Solosis!  

### Turn 398 · 02:28:04

Solosis mostly attacks with Psychic, which can't touch Acorn, so it's Razor Leaf time.

```python
for i in range(5):
    s=screen(); h=None
    names=[t[0] for t in s.get("text") or []]
    for n in names:
        m=re.match(r"^(\d+)/52$",n)
        if m: h=int(m.group(1))
    print(h,s.get("hp_bar_percent"))
    if "Fight" not in names or h is None or h<24: break
    r=move("Razor Leaf"); print(r.get("outcome"),r.get("state"))
```

> Acorn used Razor Leaf!  
> The opposing Solosis used Endeavor!  

### Turn 399 · 02:28:29

Endeavor can't knock anyone out by itself, and another Razor Leaf should finish Solosis.

```python
r=move("Razor Leaf"); print(r.get("outcome"),r.get("state"))
```

> Acorn used Razor Leaf!  
> Your Pokémon gained Exp. Points!  
> Ziggy grew to Lv. 14!  
> Pokémon Trainer Bede is about to send out Hatenna.  

### Turn 400 · 02:28:58

Acorn is at 17 HP and Hatenna may carry Disarming Voice, so I'll use the free switch to bring in Ember.

```python
advance(); wait(20)
print(pick("Switch Pokémon")); wait(40)
for i in range(6):
    s=screen(); c=s.get("cursor")
    if c and c[0]=="Ember": break
    press("DOWN"); wait(12)
print(c)
if c and c[0]=="Ember":
    press("A"); wait(20); print(pick("Swap Pokémon")); r=battle_wait(); print(r.get("outcome")); s=screen(); print(s)
    if "Fight" in [t[0] for t in s.get("text") or []]:
        r=move("Ember"); print(r.get("outcome"),r.get("state"))
```

> Pokémon Trainer Bede is about to send out Hatenna.  
> Will you switch your Pokémon?  
> Boosts the Pokémon’s Speed stat in harsh sunlight.  
> Keen eyes prevent other Pokémon from lowering this Pokémon’s accuracy.  
> Removes additional effects to increase the power of moves when attacking.  
> Powers up Fire-type moves when the Pokémon’s HP is low.  
> Acorn, switch out!  
> Pokémon Trainer Bede sent out Hatenna!  
> Ember used Ember!  
> The opposing Hatenna used Confusion!  

### Turn 401 · 02:29:52

Two more Embers should win this, and Ember only takes one more hit on the way.

```python
r=move("Ember"); print(r.get("outcome"),r.get("state"))
s=screen(); hp=(s.get("hp_bar_percent") or {})
if r.get("outcome")=="commands" and hp.get("own",0)>25:
    r=move("Ember"); print(r.get("outcome"),r.get("state"))
```

> Ember used Ember!  
> The opposing Hatenna used Confusion!  
> The opposing Hatenna fainted!  
> Your Pokémon gained Exp. Points!  
> Girder grew to Lv. 14!  
> Pokémon Trainer Bede is about to send out Gothita.  

### Turn 402 · 02:30:32

Gothita is Psychic, so full-health Ziggy, who is Dark and immune to it, is the pick.

```python
advance(); wait(20)
print(pick("Switch Pokémon").get("outcome")); wait(40)
for i in range(7):
    s=screen(); c=s.get("cursor")
    if c and c[0]=="Ziggy": break
    press("DOWN"); wait(12)
if c and c[0]=="Ziggy":
    print(s.get("text"))
    press("A"); wait(20); print(pick("Swap Pokémon").get("outcome")); r=battle_wait(); print(r.get("outcome"))
    r=moves(); print(r)
```

> Pokémon Trainer Bede is about to send out Gothita.  
> Will you switch your Pokémon?  
> Powers up Fire-type moves when the Pokémon’s HP is low.  
> Keen eyes prevent other Pokémon from lowering this Pokémon’s accuracy.  
> Removes additional effects to increase the power of moves when attacking.  
> Boosts the Pokémon’s Speed stat in harsh sunlight.  
> The Pokémon draws in all Electric-type moves. Instead of being hit by Electric-type moves, it boosts its Sp. Atk.  
> The Pokémon may pick up the item an opposing Pokémon used during a battle. It may pick up items outside of battle, too.  
> Ember, switch out!  
> whatever. Let’s just get this over with.  
> Pokémon Trainer Bede sent out Gothita!  

### Turn 403 · 02:31:18

Ziggy has Snarl, which is super effective here, so I'll use it until Gothita drops.

```python
for i in range(5):
    r=move("Snarl"); print(r.get("outcome"),r.get("state"))
    if r.get("outcome")!="commands": break
    s=screen(); hp=s.get("hp_bar_percent") or {}
    print(hp)
    if hp.get("own",0)<40: break
```

> Ziggy used Snarl!  
> It’s super effective!  
> The opposing Gothita’s Sp. Atk fell!  
> The opposing Gothita’s Sp. Atk rose sharply!  
> The opposing Gothita used Tickle!  
> Ziggy’s Attack fell!  
> Ziggy’s Defense fell!  
> The opposing Gothita fainted!  
> Your Pokémon gained Exp. Points!  
> You defeated Pokémon Trainer Bede!  
> that hard anyway.  
> You got 1,920 for winning!  

### Turn 404 · 02:32:58

Bede is beaten, so I'll finish his dialogue and head for the mine's exit to Route 4.

```python
r = scene()
print(r["outcome"], r["log"])
wait(45)
r = scene(600)
print(r["outcome"], r["log"])
s = screen()
if not s.get("text"):
    for i in range(4):
        w = go(3852,1522)
        print(w.get("outcome"), w.get("pos"), w.get("left"))
        s = screen()
        if s.get("text") or s.get("pos") == [0,0,0]:
            break
        if w.get("outcome") in ("arrived","no path"):
            break
    print(s.get("place"), s.get("exits"))
```

> Well, that was unexpected.  
> I suppose you’re more able than I thought.  
> strategies now.  
> we face each other in an official match.  
> any more time on you.  

### Turn 405 · 02:33:11

I have control again, so I'll put healthy Talon in the lead and walk out through the bright exit.

```python
r = swap("Acorn","Talon")
print(r.get("order"), r.get("reason"))
w = go(3852,1522)
print(w.get("outcome"), w.get("pos"), w.get("left"), w.get("why"))
s = screen()
if s.get("place") == "Galar Mine" and not s.get("text"):
    pad([[90,[0,1]]])
    wait(90)
    s = screen()
print(s.get("pos"), s.get("place"), s.get("text"), s.get("exits"))
```

> Pass through Route 3 and beyond in order to reach Turffield next!  
> Which Pokémon do you want to swap with?  

### Turn 406 · 02:33:39

Route 4 reached. I'll walk out toward the signpost and look at what's ahead.

```python
s = screen()
print(s.get("candidates"), s.get("exits"))
w = walk("north",distance=1800)
print(w.get("outcome"), w.get("pos"), w.get("why"), w.get("nearest"))
s = screen()
print(s.get("pos"), s.get("text"), s.get("candidates"))
```

### Turn 407 · 02:33:46

The planner doesn't know this terrain, so I'll walk forward with the stick and see how the coordinates move.

```python
r = pad([[70,[0.1,1]]])
s = screen()
print(s.get("pos"), s.get("text"))
if not s.get("text"):
    r = pad([[60,[0.2,1]]])
    s = screen()
    print(s.get("pos"), s.get("text"), s.get("candidates"), s.get("exits"))
```

### Turn 408 · 02:33:54

Turffield's stadium is straight ahead, so I'll follow the dirt path north toward it.

```python
for i in range(4):
    w = walk("north",distance=3000)
    s = screen()
    print(w.get("outcome"), w.get("why"), w.get("nearest"), s.get("pos"), s.get("text"), s.get("place"), s.get("candidates"))
    if s.get("text") or s.get("pos") == [0,0,0] or w.get("outcome") == "no path":
        break
```

### Turn 409 · 02:34:03

This looks like Milo's introduction with the Wooloo, so I'll play the scene through.

```python
r = scene()
print(r["outcome"], r["log"])
s = screen()
if r["outcome"] == "quiet":
    wait(50)
    r = scene()
    print(r["outcome"], r["log"])
s = screen()
print(s.get("pos"), s.get("text"), s.get("place"), s.get("candidates"))
```

> Where do you think you’re going?!  
> Wooloo crashed into you and stopped!  
> My... Are you OK? You took that Tackle head on...  

### Turn 410 · 02:34:26

I'll tell Milo yes and carry on with the scene.

```python
r = pick("Yes, indeed!")
wait(30)
r = scene()
print(r["outcome"], r["log"])
if r["outcome"] == "quiet":
    wait(50)
    r = scene()
    print(r["outcome"], r["log"])
s = screen()
print(s.get("pos"), s.get("text"), s.get("place"), s.get("candidates"))
```

> Ahhh, I thought so.  
> I saw you at the opening ceremony.  
> Champion-endorsed Gym Challengers are...  
> Let me find out at the Gym Stadium!  
> right into my stadium. See you there!  
> Come on now. Back to the stadium with you, too!  
> We can’t keep the Gym Challengers waiting!  

### Turn 411 · 02:34:53

I'll head to the Turffield Pokémon Center first to heal before trying for a Route 4 catch.

```python
for i in range(4):
    w = walk("northeast" if i==1 else "north",distance=3500 if i==0 else 1500)
    s = screen()
    print(w.get("outcome"), w.get("why"), w.get("nearest"), s.get("pos"), s.get("text"), s.get("place"), s.get("candidates"))
    if s.get("text") or s.get("pos") == [0,0,0] or i==1:
        break
```

### Turn 412 · 02:35:00

The Pokémon Center is up and to the right; I'll walk to the crossroads and look for its door.

```python
wait(20)
s = screen()
print(s.get("pos"), s.get("candidates"), s.get("exits"))
w = follow(240,185,322,97)
s = screen()
print(w.get("outcome"), s.get("pos"), s.get("text"), s.get("candidates"), s.get("exits"))
```

> Look! Just take a look at that, Claude!  

### Turn 413 · 02:35:05

Hop has turned up. I'll hear him out and see where that leaves me.

```python
r = scene()
print(r["outcome"], r["log"])
if r["outcome"] == "quiet":
    wait(50)
    r = scene()
    print(r["outcome"], r["log"])
s = screen()
print(s.get("pos"), s.get("text"), s.get("place"), s.get("candidates"), s.get("exits"))
```

> That’s Turffield Stadium down there!  
> The Gym Leader just returned, too.  
> Milo’s his name.  
> But the place is jam-packed with challengers.  
> It’ll be ages before our turn comes up...  
> But Sonia was looking for you, Claude.  
> She wanted to ask you about something.  
> She tried asking me, but I had no idea.  
> She’s up on that what’s-her-face hill.  
> You know the one.  
> What? You don’t know the hill?  
> Well, have a look at your map if you’re not sure!  
> Oh! If it isn’t Sonia’s Yamper!  
> He’s a good boy. He’ll show you the way!  

### Turn 414 · 02:35:31

I'll heal first: over to the Pokémon Center door on the right.

```python
w = follow(240,185,462,160)
s = screen()
print(w.get("outcome"), s.get("pos"), s.get("text"), s.get("candidates"), s.get("exits"))
```

### Turn 415 · 02:35:37

The door is just to the right; I'll line up with it and walk in.

```python
w = go(10590,8330)
print(w.get("outcome"), w.get("why"), w.get("nearest"))
s = screen()
if w.get("outcome")!="arrived" and not s.get("text"):
    w = go(10590,8330); s=screen()
print(s.get("pos"), s.get("text"), s.get("exits"))
if not s.get("text"):
    pad([[60,[0,1]]])
    wait(90)
    s = screen()
    print(s.get("pos"), s.get("place"), s.get("text"))
```

### Turn 416 · 02:35:47

I overshot slightly, so I'll step left to the door and go in.

```python
w = go(10495,8370)
print(w.get("outcome"))
pad([[50,[0,1]]])
wait(90)
s = screen()
print(s.get("pos"), s.get("place"), s.get("text"))
```

### Turn 417 · 02:35:56

I'm still just right of the door. I'll step back, shift left and push through.

```python
pad([[8,[0,-1]],[9,[-1,-0.2]]])
s = screen(); print(s.get("pos"))
x = s["pos"][0]
if abs(x-10525)>25:
    w = go(10525,8400); print(w.get("outcome"), screen().get("pos"))
pad([[50,[0,1]]])
wait(90)
s = screen()
print(s.get("pos"), s.get("place"), s.get("text"))
```

### Turn 418 · 02:36:08

I'm in. Straight to the counter to heal the team.

```python
w = go(1050,870)
print(w.get("outcome"), screen().get("pos"))
pad([[8,[0,1]]])
wait(5)
press("A")
wait(20)
s = screen(); print(s.get("text"), s.get("next_page"))
for i in range(3):
    s = screen()
    t = [x[0] for x in (s.get("text") or [])]
    if "Yes" in t:
        break
    advance(); wait(20)
s = screen()
if "Yes" in [x[0] for x in (s.get("text") or [])]:
    r = pick("Yes"); print(r.get("outcome"))
    wait(60)
    r = scene(900); print(r["outcome"], r["log"])
print(screen().get("text"), screen().get("pos"))
```

> Hello, and welcome to the Pokémon Center.  
> Would you like to rest your Pokémon?  
> I’ll take your Pokémon for a few seconds, then.  

### Turn 419 · 02:36:29

The healing animation is playing. I'll finish the dialogue and check the team is topped up.

```python
wait(90)
r = scene(900); print(r["outcome"], r["log"])
wait(30)
r = scene(400); print(r["outcome"], r["log"])
s = screen(); print(s.get("text"), s.get("pos"))
if not s.get("text"):
    print(party())
```

> rest of your team should be all better now!  
> We hope to see you again!  
> Wedgehurst Station now.  

### Turn 420 · 02:36:44

The team is healed. Now outside to find Yamper and follow him to Sonia's hill.

```python
go(1070,1380)
pad([[60,[0,-1]]])
wait(90)
s = screen()
print(s.get("pos"), s.get("place"), s.get("text"), s.get("candidates"))
if s.get("place") and "Turff" in str(s.get("place")):
    w = walk("west",distance=900)
    s = screen()
    print(w.get("outcome"), s.get("pos"), s.get("text"), s.get("candidates"))
```

### Turn 421 · 02:36:56

Yamper is waiting off to the left on the western path. I'll go around Hop and head that way.

```python
walk_path([[9950,8560],[9500,8480]])
s = screen(); print(s.get("pos"), s.get("text"))
for i in range(3):
    w = walk("west",distance=2000)
    s = screen()
    print(w.get("outcome"), w.get("why"), w.get("nearest"), s.get("pos"), s.get("text"), s.get("bubbles"), s.get("candidates"))
    if s.get("text") or w.get("outcome")=="no path": break
```

### Turn 422 · 02:37:01

Hop's movement keeps tripping the travel stop, so I'll use the stick directly to go west past the sign.

```python
for i in range(4):
    pad([[75,[-1,0.12 if i<2 else 0]]])
    s = screen()
    print(s.get("pos"), s.get("text"), s.get("bubbles"), s.get("candidates"), s.get("place"))
    if s.get("text"): break
film(330)
```

### Turn 423 · 02:37:11

Yamper is guiding me west. I'll clear his bark and keep following the path.

```python
r = scene(600); print(r["outcome"], r["log"])
s = screen(); print(s.get("pos"))
for i in range(5):
    s = screen()
    if s.get("text"):
        r = scene(600); print(r["outcome"], r["log"])
    p0 = screen().get("pos")
    pad([[70,[-1,0.05]]])
    s = screen()
    print(p0, s.get("pos"), s.get("text"), s.get("place"))
    if s.get("pos") and p0 and abs(s["pos"][0]-p0[0])+abs(s["pos"][2]-p0[2])<100: break
film(400)
```

### Turn 424 · 02:37:38

This is a dead end at the standing stones; the real path climbs behind the hedge. Back to the fork and up.

```python
w = go(5800,8080); print(w.get("outcome"), screen().get("pos"))
for d in range(5):
    p0 = screen().get("pos")
    pad([[60,[-0.45,1]]])
    s = screen()
    print(p0, s.get("pos"), s.get("text"), s.get("place"))
    if s.get("text"):
        r = scene(600); print(r["outcome"], r["log"])
    elif p0 and s.get("pos") and abs(s["pos"][0]-p0[0])+abs(s["pos"][2]-p0[2])<100: break
film(400)
```

### Turn 425 · 02:37:56

The "go" got stuck on the rope. I'll run down the path to the right by stick, then turn up at the fork.

```python
pad([[45,[1,-0.6]]])
s = screen(); print(s.get("pos"))
pad([[25,[1,-0.2]]])
s = screen(); print(s.get("pos"), s.get("candidates"))
for i in range(4):
    p0 = screen().get("pos")
    pad([[50,[-0.4,1]]])
    s = screen()
    print(p0, s.get("pos"), s.get("text"), s.get("place"))
    if s.get("text"):
        r = scene(600); print(r["outcome"], r["log"])
    elif p0 and s.get("pos") and abs(s["pos"][0]-p0[0])+abs(s["pos"][2]-p0[2])<100: break
film(400)
```

### Turn 426 · 02:38:11

The rising path is just to my right, past the end of the hedge. Right first, then up-left along it.

```python
pad([[22,[1,0.15]],[70,[-0.42,1]]])
s = screen(); print(s.get("pos"), s.get("text"))
for i in range(4):
    p0 = s.get("pos")
    if s.get("text"):
        r = scene(600); print(r["outcome"], r["log"])
    pad([[50,[-0.42,1]]])
    s = screen()
    print(s.get("pos"), s.get("text"), s.get("place"))
    if p0 and s.get("pos") and not s.get("text") and abs(s["pos"][0]-p0[0])+abs(s["pos"][2]-p0[2])<100: break
```

> So, that geoglyph...  
> What do you think of it?  

### Turn 427 · 02:38:38

I found Sonia. I'll answer "Dynamax?" and finish the scene.

```python
r = pick("Dynamax?")
print(r.get("outcome"))
for i in range(4):
    wait(40)
    r = scene(1500)
    print(r["outcome"], r["log"])
    if r["outcome"] != "quiet" or not r["log"]: break
s = screen(); print(s.get("pos"), s.get("text"), s.get("place"))
```

> So, that geoglyph...  
> What do you think of it?  
> Seems likely...  
> It certainly looks like a gigantic Pokémon.  
> similar to Dynamax. It can’t just be coincidence.  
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

### Turn 428 · 02:39:18

That's the last of it. Then I'll retrace the path down to the stadium entrance.

```python
r = scene(600); print(r["outcome"], r["log"])
wait(30)
s = screen()
if s.get("text"):
    r = scene(600); print(r["outcome"], r["log"])
w = walk_path([[4300,6950],[4978,7311],[5800,8080],[6639,8394],[7931,8332],[8533,8410],[9400,8350]],tol=200,skip=True)
print(w)
s = screen(); print(s.get("pos"), s.get("text"), s.get("candidates"))
```

### Turn 429 · 02:39:27

Control is back. Down the hill and over to the stadium front.

```python
pts=[[4000,7000],[4500,7080],[4978,7311],[5800,8080],[6639,8394],[7931,8332],[8533,8410],[9500,8350]]
i=0; n=0
while i<len(pts) and n<16:
    n+=1
    w = walk_path(pts[i:],tol=200,skip=True)
    s = screen()
    wp = w.get("waypoints") or []
    done = sum(1 for q in wp if q.get("outcome") in ("arrived","skipped"))
    print(w.get("outcome"), done, s.get("pos"), s.get("text"))
    i += done
    if s.get("text") or s.get("pos")==[0,0,0]: break
    if w.get("outcome") not in ("arrived",) and i<len(pts):
        p=s["pos"]; dx=pts[i][0]-p[0]; dz=pts[i][1]-p[2]; m=max(abs(dx),abs(dz),1)
        pad([[30,[dx/m,-dz/m]]])
```

> More people are coming to see the geoglyph these days.  
> Time for the Gym Challenge. How exciting!  

### Turn 430 · 02:39:47

The stadium doors are straight ahead, so in I go for the Grass Gym.

```python
for i in range(5):
    w = walk("north",distance=1500) if i else follow(240,185,257,92)
    s = screen()
    print(w.get("outcome"), w.get("why"), w.get("nearest"), s.get("pos"), s.get("text"), s.get("place"), s.get("candidates"))
    if s.get("text") or s.get("place")!="Turffield" or w.get("outcome")=="no path": break
```

### Turn 431 · 02:39:54

Hop is standing on the emblem by the doors. I'll walk up and handle whatever he says.

```python
for i in range(4):
    pad([[60,[0.05,1]]])
    s = screen()
    print(s.get("pos"), s.get("text"), s.get("place"))
    if s.get("text"):
        r = scene(); print(r["outcome"], r["log"])
        break
    if s.get("place")!="Turffield": break
wait(30)
s = screen(); print(s.get("pos"), s.get("text"), s.get("place"), s.get("candidates"))
```

> Take a look at this, Claude!  
> I got it in one try!  
> comes to wrangling Wooloo...  
> I’ve had plenty of practice at it, after all!  
> But I’m sure you can win this one, too.  
> After all, you are my rival!  

### Turn 432 · 02:40:09

Hop's done and the way is clear. Into the stadium.

```python
pad([[70,[0,1]]])
wait(90)
s = screen()
print(s.get("pos"), s.get("text"), s.get("place"), s.get("candidates"), s.get("exits"))
if s.get("text"):
    r = scene(); print(r["outcome"], r["log"])
```

### Turn 433 · 02:40:20

Straight up the green carpet to the receptionist by the far door.

```python
for i in range(4):
    p0 = screen().get("pos")
    pad([[60,[0,1]]])
    s = screen()
    print(s.get("pos"), s.get("text"), s.get("candidates"))
    if s.get("text") or abs(s["pos"][2]-p0[2])<60: break
s = screen()
if not s.get("text"):
    press("A"); wait(20)
r = scene(); print(r["outcome"], r["log"])
s = screen(); print(s.get("pos"), s.get("text"))
```

> Allow me to help you through your registration.  
> about the Gym Challenge?  
> and gather eight Gym Badges!  

### Turn 434 · 02:40:33

I know the rules already: "Got it!", then register and change.

```python
r = pick("Got it!"); print(r.get("outcome"))
for i in range(5):
    wait(40)
    r = scene()
    print(r["outcome"], r["log"])
    if r["outcome"] != "quiet" or not r["log"]: break
s = screen(); print(s.get("pos"), s.get("text"), s.get("place"), s.get("candidates"))
```

> So, would you like to attempt the Gym mission?  

### Turn 435 · 02:40:39

The team is healthy, so I'm starting the Gym mission.

```python
r = pick("Let’s do it!"); print(r.get("outcome"))
for i in range(8):
    wait(60)
    r = scene()
    print(r["outcome"], r["log"])
    s = screen()
    if r["outcome"] != "quiet": break
    if not r["log"] and s.get("pos")!=[0,0,0] and i>1: break
s = screen(); print(s.get("pos"), s.get("text"), s.get("place"), s.get("candidates"))
```

> So, would you like to attempt the Gym mission?  
> please change into your uniform!  
> Then let the Gym mission begin!  
> Give it your best shot!  

### Turn 436 · 02:41:09

An automatic lift is carrying me in. I'll wait for the introduction.

```python
for i in range(5):
    wait(90)
    r = scene(900)
    print(r["outcome"], r["log"])
    s = screen()
    print(s.get("pos"), s.get("text"))
    if r["outcome"] != "quiet" and r["outcome"]!="field": break
    if i>=2 and not r["log"]: break
s = screen(); print(s.get("place"), s.get("candidates"))
```

> To chase our unruly Wooloo!  
> straw over there!  
> Oh, by the way, you can call me Dan.  
> the results of battles to the League HQ.  
> Now, let the Gym mission begin!  

### Turn 437 · 02:41:42

I need to drive all the Wooloo into the straw barricade at the far end. I'll run up behind the main flock and see how they react.

```python
pad([[45,[0,1]]])
s=screen(); print(s.get("pos"), s.get("text"), s.get("candidates"))
film(60)
```

### Turn 438 · 02:41:49

They run straight away from me, which helps. I'll swing left to gather the stragglers inward, then check.

```python
pad([[34,[-0.75,0.65]],[22,[0.35,1]]])
s=screen(); print(s.get("pos"), s.get("text"))
film(75)
```

### Turn 439 · 02:41:55

Everyone is in two tidy groups. I'll send the near three up into the gate first.

```python
pad([[14,[-0.5,0.8]],[34,[0.22,1]]])
s=screen(); print(s.get("pos"), s.get("text"))
film(60)
```

### Turn 440 · 02:42:01

One more nudge puts these three in the pen, then I'll go around the big flock's right side.

```python
pad([[20,[0.1,1]]])
s=screen(); print(s.get("pos"), s.get("text"))
wait(20)
film(50)
```

### Turn 441 · 02:42:07

Four are in. Now I'll loop wide below and to the right of the big flock so I can push it up-left.

```python
w=walk_path([[3400,24300],[4200,24450]],tol=150)
print(w.get("outcome"), w.get("waypoints"))
s=screen(); print(s.get("pos"))
film(120)
```

### Turn 442 · 02:42:12

Perfect angle: I'm behind and right of the flock. Up along the wall, then curve left behind them.

```python
pad([[26,[0,1]],[30,[-0.35,1]]])
s=screen(); print(s.get("pos"), s.get("text"))
film(75)
```

### Turn 443 · 02:42:17

The whole flock is moving together right in front of the pen. I'll finish the push up-left.

```python
pad([[40,[-0.38,1]]])
s=screen(); print(s.get("pos"), s.get("text"))
if not s.get("text"):
    wait(30)
s=screen(); print(s.get("pos"), s.get("text"))
film(80)
```

### Turn 444 · 02:42:23

20/20, first stage done. I'll let the barricade cutscene play out.

```python
for i in range(4):
    r = scene(900)
    s=screen()
    print(r["outcome"], r["log"], s.get("pos"), s.get("text"))
    wait(60)
    if r["outcome"]!="quiet": break
s=screen(); print(s.get("pos"), s.get("text"), s.get("candidates"))
```

### Turn 445 · 02:42:36

The bales are down and the flock has moved on. Through the gap to look at the second field.

```python
pad([[34,[-0.55,1]],[10,[0,1]]])
s=screen(); print(s.get("pos"), s.get("text"))
film(60)
```

### Turn 446 · 02:42:41

The flock is bunched together and the next pen is straight behind it. I'll drive them forward from directly below.

```python
pad([[18,[-0.35,1]],[40,[0,1]]])
s=screen(); print(s.get("pos"), s.get("text"))
film(75)
```

### Turn 447 · 02:42:48

They veered to the left wall. I'll get in below them against that wall and drive them up and right along it.

```python
pad([[24,[-1,-0.25]],[14,[-0.9,0.3]]])
s=screen(); print(s.get("pos"), s.get("text"))
film(50)
```

### Turn 448 · 02:42:52

Most are nearly at the pen already. I'll hug the wall behind the last few and sweep them after the others.

```python
pad([[24,[-0.5,1]],[30,[0.4,1]]])
s=screen(); print(s.get("pos"), s.get("text"))
film(75)
```

### Turn 449 · 02:42:57

15 of 20 already. A last push toward the pen from below should put the rest in.

```python
pad([[34,[0.35,1]]])
s=screen(); print(s.get("pos"), s.get("text"))
wait(20)
s=screen(); print(s.get("pos"), s.get("text"))
film(75)
```

### Turn 450 · 02:43:03

A few are sitting on the edge of the mat. I'll close in a bit more to shuffle them inside.

```python
pad([[26,[0.3,1]]])
wait(25)
s=screen(); print(s.get("pos"), s.get("text"))
film(75)
```

### Turn 451 · 02:43:08

Second field done with no trainer fight. On to the third.

```python
r = scene(600)
print(r["outcome"], r["log"])
pad([[40,[0.4,1]],[24,[0,1]]])
s=screen(); print(s.get("pos"), s.get("text"))
film(60)
```

> send you packing. It’s my job.  

### Turn 452 · 02:43:20

A Gym Trainer, probably with Grass types. Talon leads with Pluck, which is just right.

```python
advance()
b = battle_wait()
s = screen()
print(b.get("outcome"), s.get("text"))
for i in range(6):
    t=[x[0] for x in (screen().get("text") or [])]
    if "Fight" not in t: break
    m = move("Pluck")
    print(m.get("outcome"), m.get("state",{}).get("text"))
    if m.get("outcome")!="commands": break
```

> send you packing. It’s my job.  
> You are challenged by Gym Trainer Samuel!  
> Gym Trainer Samuel sent out Gossifleur!  
> I know you can do it!  
> Talon used Pluck!  
> It’s super effective!  
> A critical hit!  
> The opposing Gossifleur used Rapid Spin!  
> The opposing Gossifleur’s Speed rose!  
> The opposing Gossifleur fainted!  
> Your Pokémon gained Exp. Points!  
> You defeated Gym Trainer Samuel!  
> Pokémon are in perfect sync with each other!  
> You got 1,536 for winning!  

### Turn 453 · 02:44:21

Samuel is beaten easily. Into the third field once the screen returns.

```python
wait(60)
r=scene(400); print(r["outcome"], r["log"])
s=screen(); print(s.get("pos"), s.get("text"))
pad([[40,[0.1,1]]])
s=screen(); print(s.get("pos"), s.get("text"))
film(60)
```

### Turn 454 · 02:44:33

The flock sits right in front of a corridor between two hedges. I'll push them straight through the middle, away from the Yamper on the left and the trainer on the right.

```python
pad([[40,[-0.03,1]]])
s=screen(); print(s.get("pos"), s.get("text"))
film(50)
```

### Turn 455 · 02:45:02

The flock has drifted to the left of the left hedge, so I'll run up behind it on the outer left side and look again.

```python
r=pad([[45,[-0.5,0.87]]])
print(screen().get("pos"))
film(50)
```

### Turn 456 · 02:45:06

I'll keep to the left wall and run up behind the flock, so it gets pushed north and to the right.

```python
r=pad([[45,[-0.25,0.97]]])
print(screen().get("pos"))
film(48)
```

### Turn 457 · 02:45:11

The flock is already at the left edge of the pen, so I'll keep running up the left side to push it in.

```python
r=pad([[70,[0,1]]])
print(screen().get("pos"))
film(72)
```

### Turn 458 · 02:45:17

One push from below and slightly to the left should put the flock on the mat.

```python
r=pad([[55,[0.12,1]]])
print(screen().get("pos"), screen().get("text"))
film(60)
```

### Turn 459 · 02:45:22

The flock is right in front of the mat, so I'll go straight up and slightly right behind it.

```python
r=pad([[45,[0.3,0.95]]])
s=screen()
print(s.get("pos"), s.get("text"))
film(56)
```

### Turn 460 · 02:45:26

Field 3 reached 20/20, so I'll sit through the cutscene and then run north through the opened bales.

```python
r=scene(600)
print(r.get("outcome"), r.get("log"))
print(pad([[60,[0.1,1]]]).get("pos"))
print(screen().get("pos"))
film(60)
```

### Turn 461 · 02:45:38

This is field 4, with the flock ahead and hedges beyond it. I'll come up a little to its right so it runs north and slightly left, toward the left gap.

```python
r=pad([[30,[0.45,0.9]],[30,[0,1]]])
print(screen().get("pos"))
film(64)
```

### Turn 462 · 02:45:47

The flock is drifting left, and the left lane between wall and hedge worked last time. I'll come around its right side and push it northwest.

```python
r=pad([[14,[0.5,0.87]],[36,[-0.45,0.9]]])
print(screen().get("pos"))
film(64)
```

### Turn 463 · 02:45:52

The flock went into the left gap. I'll follow it north through there.

```python
r=pad([[22,[-0.6,0.8]],[35,[-0.05,1]]])
print(screen().get("pos"))
film(64)
```

### Turn 464 · 02:45:57

The flock is out in the open, with the pen up and a little to the right. I'll get to its left and push north-northeast, keeping clear of the trainer.

```python
r=pad([[22,[-0.6,0.8]],[36,[0.12,1]]])
print(screen().get("pos"),screen().get("text"))
film(64)
```

### Turn 465 · 02:46:01

It's going the right way, so I'll keep pushing north with a slight lean to the right.

```python
r=pad([[60,[0.12,1]]])
print(screen().get("pos"),screen().get("text"))
film(64)
```

### Turn 466 · 02:46:07

The trainer never noticed me, and the flock is close to the pen's left edge. I'll swing left and push it right and up.

```python
r=pad([[24,[-0.65,0.76]],[40,[0.35,0.93]]])
print(screen().get("pos"),screen().get("text"))
film(64)
```

### Turn 467 · 02:46:12

Field 4 is done too. I'll let the cutscene play out and see where the mission leads.

```python
r=scene(900)
print(r.get("outcome"), r.get("log"))
s=screen()
print(s.get("pos"),s.get("text"),s.get("candidates"),s.get("exits"))
```

### Turn 468 · 02:46:20

The way ahead is a green path up to Milo. I'll wait until I have control, then heal Talon with a Potion before going on.

```python
r=scene(600)
print(r.get("outcome"), r.get("log"))
wait(30)
u=use_item("Potion","Talon")
print(u)
```

### Turn 469 · 02:46:32

Control is back now. I'll retry the Potion, then head north.

```python
u=use_item("Potion","Talon")
print(u.get("outcome"),u.get("used"),u.get("reason"),u.get("party"))
if u.get("used"):
    pad([[25,[0.35,0.94]],[90,[0,1]]])
    print(screen().get("pos"),screen().get("text"))
```

> Take the next step in your Gym Challenge by heading to Turffield Stadium!  
> A spray-type medicine for treating wounds. It can be used to restore 20 HP to a single Pokémon.  
> Which Pokémon will you use it on?  

### Turn 470 · 02:46:54

The whole team is at full health. I'll take the green path up the stairs to Milo.

```python
r=pad([[22,[0.35,0.94]],[120,[0,1]]])
s=screen();print(s.get("pos"),s.get("text"))
r=pad([[120,[0,1]]])
r=scene(600)
print(r.get("outcome"), r.get("log"))
s=screen();print(s.get("pos"),s.get("text"))
```

> Gym mission cleared!  

### Turn 471 · 02:47:17

The mission is cleared and this is the tunnel to the pitch. Talon leads and Ember is ready behind it, so I'll walk out.

```python
r=pad([[120,[0,1]]])
r=scene(1500)
print(r.get("outcome"), r.get("log"))
s=screen();print(s.get("pos"),s.get("text"))
```

### Turn 472 · 02:47:32

Milo is here, so I'll follow the intro into the battle.

```python
for i in range(4):
    r=scene(1500)
    print(r.get("outcome"), r.get("log"))
    if r.get("outcome")!="quiet": break
    wait(45)
s=screen();print(s.get("pos"),s.get("text"))
```

> lot of challengers.  
> This is gonna be a doozy of a battle!  
> if I want to win!  
> You are challenged by Gym Leader Milo!  

### Turn 473 · 02:48:04

I'll start the battle and open with Talon's Pluck, which hits Grass hard.

```python
r=advance()
r=battle_wait()
print(r.get("outcome"))
s=screen();print(s.get("text"))
if "Fight" in str(s.get("text")):
    move("Pluck")
```

> You are challenged by Gym Leader Milo!  
> Gym Leader Milo sent out Gossifleur!  
> I know you can do it!  

### Turn 474 · 02:48:23

That's only the Dynamax tutorial, so I'll close it and attack with Pluck.

```python
press("B")
wait(20)
s=screen();print(s.get("text"))
if "Dynamax Phenomenon" in str(s.get("text")):
    press("B"); wait(20)
print(move("Pluck"))
```

> Talon used Pluck!  
> It’s super effective!  
> The opposing Gossifleur used Round!  

### Turn 475 · 02:48:45

Pluck took half and Round only does 11, so I'll use Pluck again.

```python
r=move("Pluck")
print(r.get("outcome"))
print(screen().get("text"))
```

> Talon used Pluck!  
> It’s super effective!  
> Your Pokémon gained Exp. Points!  
> Talon grew to Lv. 17!  
> Gym Leader Milo is about to send out Eldegoss.  

### Turn 476 · 02:49:13

Gossifleur is down and Talon grew to Lv17. Milo's last is Eldegoss, so I'll switch to Ember for free.

```python
advance(); wait(20)
print(pick("Switch Pokémon").get("outcome")); wait(40)
s=screen()
print(s.get("text"), s.get("cursor"))
for i in range(5):
    c=str(screen().get("cursor"))
    if "Ember" in c: break
    press("DOWN"); wait(12)
print(screen().get("cursor"))
```

> Gym Leader Milo is about to send out Eldegoss.  
> Will you switch your Pokémon?  
> Keen eyes prevent other Pokémon from lowering this Pokémon’s accuracy.  
> Boosts the Pokémon’s Speed stat in harsh sunlight.  
> Removes additional effects to increase the power of moves when attacking.  
> Powers up Fire-type moves when the Pokémon’s HP is low.  

### Turn 477 · 02:49:33

The cursor is on Ember. I'll send it in and Dynamax at once with Max Flare.

```python
press("A"); wait(20)
print(pick("Swap Pokémon").get("outcome"))
r=battle_wait(); print(r.get("outcome"))
s=screen(); print(s.get("text"))
if "Fight" in str(s.get("text")):
    r=max_move("Ember")
    print(r.get("outcome"), r.get("moves"), r.get("slot"))
```

> Powers up Fire-type moves when the Pokémon’s HP is low.  
> Talon, switch out!  
> easy! We’re tough as weeds!  
> Gym Leader Milo sent out Eldegoss!  

### Turn 478 · 02:50:22

Ember is Dynamaxing, so I'll watch the turn play out.

```python
for i in range(4):
    r=battle_wait(); print(r.get("outcome"))
    if r.get("outcome")!="quiet": break
print(screen().get("text"))
```

> to be uprooted!  
> Ember used Max Flare!  
> It’s super effective!  
> The sunlight turned harsh!  
> The opposing Eldegoss used Max Strike!  
> Ember’s Speed fell!  

### Turn 479 · 02:53:42

Max Strike lowered Ember's Speed, but the sun now boosts Fire. Another Max Flare should do far more damage, and Ember's 46 HP survives another normal hit, so I'll attack again.

```python
r=max_move("Ember",3)
print(r.get("outcome"))
for i in range(4):
    if r.get("outcome")!="quiet": break
    r=battle_wait(); print(r.get("outcome"))
print(screen().get("text"))
```

> The opposing Eldegoss used Max Overgrowth!  
> It’s not very effective...  
> Grass grew to cover the battlefield!  
> Ember used Max Flare!  
> It’s super effective!  
> The opposing Eldegoss had its HP restored.  
> Ember had its HP restored.  

### Turn 480 · 02:55:30

Eldegoss outspeeds Ember now and is still Dynamaxed for this turn, so at 28 HP another hit could knock Ember out. I'll use a Potion now and finish it once its Dynamax has worn off.

```python
r=use_item("Potion","Ember")
print(r.get("outcome"),r.get("reason"))
for i in range(4):
    if r.get("outcome")!="quiet": break
    r=battle_wait(); print(r.get("outcome"))
print(screen().get("text"))
```

> A spray-type medicine for treating wounds. It can be used to restore 20 HP to a single Pokémon.  
> Which Pokémon will you use it on?  
> You used a Potion.  
> Ember had its HP restored.  
> The opposing Eldegoss used Max Strike!  
> Ember’s Speed fell!  
> The opposing Eldegoss had its HP restored.  

### Turn 481 · 02:56:21

Both are back to normal size. A Round could still finish Ember at 14 HP, so I'll use one more Potion first.

```python
r=use_item("Potion","Ember")
print(r.get("outcome"),r.get("reason"))
for i in range(4):
    if r.get("outcome")!="quiet": break
    r=battle_wait(); print(r.get("outcome"))
print(screen().get("text"))
```

> A spray-type medicine for treating wounds. It can be used to restore 20 HP to a single Pokémon.  
> Which Pokémon will you use it on?  
> You used a Potion.  
> Ember had its HP restored.  
> The opposing Eldegoss used Leafage!  
> It’s not very effective...  
> The opposing Eldegoss had its HP restored.  

### Turn 482 · 02:56:52

At 30 HP, Ember survives even a critical Round. The sun should be up for one more turn, so Ember's Fire move should finish it.

```python
r=move("Ember")
print(r.get("outcome"))
for i in range(4):
    if r.get("outcome")!="quiet": break
    r=battle_wait(); print(r.get("outcome"))
print(screen().get("text"))
```

> The opposing Eldegoss used Round!  
> Ember used Ember!  
> It’s super effective!  
> The opposing Eldegoss fainted!  
> Your Pokémon gained Exp. Points!  
> Ember grew to Lv. 19!  
> the move Flame Charge.  
> replaced with Flame Charge?  

### Turn 483 · 02:57:30

Eldegoss fainted and Milo is beaten with nobody lost. Flame Charge suits Ember's higher Attack, so I'll replace Tackle with it.

```python
print(pick("Forget an old move").get("outcome")); wait(40)
print(pick("Tackle").get("outcome")); wait(20)
s=screen(); print(s.get("text"),s.get("cursor"))
if "Yes" in str(s.get("text")):
    print(pick("Yes").get("outcome")); wait(30)
r=battle_wait(); print(r.get("outcome"))
s=screen(); print(s.get("text"),s.get("cursor"))
```

> replaced with Flame Charge?  
> A physical attack in which the user charges and slams into the target with its whole body.  
> and learn Flame Charge?  
> Ember forgot Tackle!  
> And it learned Flame Charge instead!  
> Acorn grew to Lv. 17!  
> Girder grew to Lv. 15!  
> Volt grew to Lv. 14!  
> Ziggy grew to Lv. 15!  
> the move Baby-Doll Eyes.  
> replaced with Baby-Doll Eyes?  

### Turn 484 · 02:58:24

Ziggy doesn't need Baby-Doll Eyes, so I'll keep its moves and carry on through the Badge scene.

```python
print(pick("Keep old moves").get("outcome")); wait(30)
r=advance(); print(r.get("log"))
r=battle_wait(); print(r.get("outcome"))
for i in range(6):
    r=scene(1500); print(r.get("outcome"), r.get("log"))
    if r.get("outcome")!="quiet": break
    s=r.get("state") or {}
    wait(50)
s=screen(); print(s.get("pos"),s.get("text"),s.get("cursor"))
```

> You defeated Gym Leader Milo!  
> The power of Grass has wilted...  
> What an incredible Gym Challenger!  
> You got 3,200 for winning!  
> battle for you!  
> with your very own Grass Badge!  

**Grass Badge**

