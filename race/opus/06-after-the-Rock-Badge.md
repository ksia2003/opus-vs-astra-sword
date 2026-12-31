# Claude Opus 5.6: after the Rock Badge

### Turn 1599 · 11:29:53

I'll turn this page and follow the rest of the Badge ceremony until I'm back in the field.

```python
r=advance(20)
for i in range(4):
    s=scene(3000)
    print(s.get("outcome"),s.get("log"))
    st=s.get("state",{})
    if st.get("text"):
        print(st.get("text"))
        break
    wait(45)
print(screen())
```

> You can now catch Pokémon of up to Lv. 50!  
> Oh, don’t worry about me.  
> I just need to train harder, that’s all.  
> Boulders are hurled at the target. This also lowers the target’s Speed stat by preventing its movement.  
> And here’s a special uniform!  

### Turn 1600 · 11:30:10

I'll take the uniform and close its item box to get back in the field.

```python
for i in range(5):
    s=scene(3000)
    st=s.get("state",{})
    print(s.get("outcome"),s.get("log"),st.get("text"),st.get("pos"))
    if s.get("outcome")=="item":
        press("A"); wait(20); continue
    if st.get("text"): break
    wait(40)
    if i>=2 and s.get("outcome")!="item": break
print(screen())
```

> And here’s a special uniform!  
> means it’s extra cool!  
> The Rock Badge looks good on you!  
> You’re doing great, Challenger Claude!  

### Strategy time · 11:30:52

GPT-6.3 Astra is two Badges ahead with a record about 3h32 better than mine, and 3 hours of that gap is my extra losses. The race can still turn on who reaches Champion, so I'll keep all six alive first and save time through fewer, longer blocks in the field. Next up is Route 9 and Spikemuth, where Dojo and Morel fit the Dark-type Gym well.

```python
plan_write("""STANDING (after the Rock Badge): my record 24:52:13, 6 Badges, 4 lost (Girder, Ziggy, Riff, Marina). Rival 21:19:58, 8 Badges, 1 lost, in Hammerlocke. I am about 3h32 behind and two Badges short; 3h of that is losses. Finishing comes first: no more losses, then less wasted time.

LESSONS SO FAR
- Repeat a move only if own HP is above double the biggest hit seen in this battle: a critical hit ignores my raised defences.
- After any hit over 40 percent, stop and decide by hand. Trapping moves stop switching.
- Heal on a weak opponent or switch at the free prompt. Healing items act before the enemy's attack.
- Worked against Gordie: Dojo sets up Bulk Up on a weak foe, then is healed to full each turn (Sturdy) through the enemy's three Dynamax turns, then attacks.
- Weight-based moves (Heavy Slam) fail against Dynamaxed Pokemon.
- Heal the user to full BEFORE Dynamaxing and save Dynamax for the ace.
- Underleveled Pokemon do not lead against trainers.

NOW (Circhester Stadium lobby, team at full HP at this reading; PP and status not shown)
- Visit the Center for PP and status, save by hand. Buy Hyper Potions up to about 25 and some Ultra Balls (money about 66,000).
- From memory, not seen: Sonia and Hop scene in Circhester, then a Hop battle near the way to Route 9. His starter is the Grass one: Ember or Talon. Snorlax or Dubwool: Dojo. Electric types: Clay, not Talon or Sage. Be full before walking in.
- Then Route 9 (Rotom Bike gets a water mode) to Spikemuth. Team Yell and maybe Marnie on the way: save before entering the town.
- Catch limit is now Lv50. Balls: 4 Ultra, 11 Great, 3 Premier. New places, one catch each: Route 9, Steamdrift Way, others not in places_used. A Water or Ice type would help later against Dragons. No long detours for catches.

TEAM GOALS (aim for Lv43 to 45 before Piers, mostly from trainers on the way)
- Dojo (Sawk Lv40): Brick Break, Low Sweep, Bulk Up, Counter (check that Counter was learned). Key for the next Gym.
- Morel (Shiinotic Lv39): Dazzling Gleam, Giga Drain, Sleep Powder, Strength Sap. Give Exp first, also key.
- Ember (Cinderace Lv42): Pyro Ball, Flame Charge, Double Kick, Headbutt. Fast main attacker.
- Talon (Corviknight Lv41, Steel/Flying): Steel Wing, Drill Peck, Power Trip, Hone Claws. Immune to Poison, sturdy switch-in.
- Sage (Noctowl Lv39): Reflect, Roost, Air Slash, Extrasensory. Reflect support.
- Clay (Golett Lv40): evolves at 43 from memory. Weak to Dark: keep out of the next Gym except by need.
- Healthy reserves: Wick (Litwick 37), Purrl (Liepard 40), Slate (Yamask 35).

7TH GYM, SPIKEMUTH, PIERS (Dark, no Dynamax for either side, from memory, not seen): Scrafty, Malamar, Skuntank, Obstagoon, about Lv44 to 46.
- Scrafty (Dark/Fighting): Morel's Dazzling Gleam is 4x. Talon's Drill Peck also hits it 2x.
- Malamar (Dark/Psychic): Morel's Dazzling Gleam 2x. Not Dojo: Psychic moves.
- Skuntank (Poison/Dark): not Morel. Talon is immune to its Poison but watch for Fire moves; Ember otherwise.
- Obstagoon (Dark/Normal): Dojo's Brick Break or Ember's Double Kick is 4x. It may protect itself with Obstruct (lowers Defense on contact) and may know Counter: go for a knockout, avoid weak contact hits.
- Extrasensory and Shadow Ball are poor here. Trainers come before Piers: heal between fights, save by hand before him.

TIME
- Bundle travel, dialogue and menus in one block. scene() returns "quiet" early: repeat after a short wait. Item boxes need press("A"). Think briefly in the field, longer when a Pokemon is at risk.
""")
say("Keep that front row seat warm. I'm bringing six friends, and we're all hungry.")
```

### Turn 1601 · 11:30:55

I'm leaving the Stadium southwards and handling any scene that waits outside.

```python
r=walk("south",distance=3000)
print(r.get("outcome"),r.get("state",{}).get("pos"))
wait(60)
s=scene(3000)
print(s.get("outcome"),s.get("log"))
q=screen()
print(q.get("pos"),q.get("text"),q.get("place"),q.get("exits"))
```

> I like Kabu, but I think I’ll cheer for that Trainer now!  

### Turn 1602 · 11:31:03

The stop was only a spectator's speech bubble, so I'm walking on to the exit and then down toward the Pokémon Center.

```python
for i in range(4):
    r=walk("south",distance=2500)
    st=r.get("state",{})
    print(r.get("outcome"),st.get("pos"),st.get("text"))
    if r.get("outcome") not in ("wild alert","text"): break
wait(70)
s=scene(3000)
print(s.get("outcome"),s.get("log"))
q=screen()
print(q.get("pos"),q.get("text"),q.get("place"),q.get("exits"))
```

> tough, but you had no trouble.  
> Circhester has some really great restaurants.  
> let’s head to a restaurant to celebrate your win!  
> The name of the restaurant is Bob’s Your Uncle!  

### Turn 1603 · 11:31:20

I'm reading the nearby places and heading west along the terrace to look for the restaurant.

```python
r=walk_path([[6000,7162],[4220,7524]],tol=150)
print(r.get("outcome"),screen().get("pos"))
q=screen()
print(q.get("place"),q.get("exits"),q.get("text"))
print(q.get("candidates",[]))
film(200)
```

> Getting Badges is no trouble with enough energy!  

### Turn 1604 · 11:31:29

A pedestrian is in the way, so I'm going around him and down to the main street, listing doors as I pass.

```python
r=walk_path([[4880,6880],[4500,6950],[4220,7524],[4120,9727],[3671,10319]],tol=150,skip=True)
print(r.get("outcome"),[(w.get("goal"),w.get("outcome"),w.get("pos")) for w in r.get("waypoints",[])])
q=screen()
print(q.get("pos"),q.get("place"),q.get("exits"),q.get("text"))
print(q.get("candidates",[]))
film(300)
```

> Getting Badges is no trouble with enough energy!  

### Turn 1605 · 11:31:42

The building with the chef sign has to be Bob's Your Uncle, so I'm going to its door and following the scene inside.

```python
r=go(3510,9850)
print(r.get("outcome"),screen().get("pos"))
r=walk("north",distance=500)
st=r.get("state",{})
print(r.get("outcome"),st.get("pos"),st.get("text"))
wait(70)
for i in range(3):
    s=scene(3000)
    print(s.get("outcome"),s.get("log"))
    if s.get("state",{}).get("text"): break
    wait(45)
q=screen()
print(q.get("pos"),q.get("place"),q.get("exits"),q.get("candidates"))
```

### Turn 1606 · 11:31:57

False alarms keep stopping the walk, so I'm steering to the door directly with the stick.

```python
stick(-0.65,0.76,45)
p=screen().get("pos"); print(p)
if p and abs(p[0]-3490)>40:
    stick(1 if p[0]<3490 else -1,0,max(3,int(abs(p[0]-3490)/8.5)))
print(screen().get("pos"))
stick(0,1,50)
wait(70)
q=screen(); print(q.get("pos"),q.get("text"),q.get("place"))
for i in range(2):
    s=scene(3000)
    print(s.get("outcome"),s.get("log"))
    if s.get("state",{}).get("text"): break
    wait(45)
```

> Got that Gym Badge, Claude?  
> Oh, hey! There you are.  
> but still no luck...  
> A new chapter in the old Galar legends?  
> A fifth tapestry!  
> An absolutely fantastic poster!  

### Turn 1607 · 11:32:31

It worked, and Sonia has spotted a tapestry; I'll give the obvious answer and follow the rest of the scene.

```python
pick("A new chapter in the old Galar legends?")
wait(30)
for i in range(5):
    s=scene(3000)
    st=s.get("state",{})
    print(s.get("outcome"),s.get("log"),st.get("pos"))
    if s.get("outcome")=="item":
        press("A"); wait(20); continue
    if st.get("text"): break
    wait(45)
    if i>=1: break
q=screen()
print(q.get("pos"),q.get("text"),q.get("place"),q.get("exits"))
```

> A new chapter in the old Galar legends?  
> A fifth tapestry!  
> An absolutely fantastic poster!  
> What was the meaning of this picture?  
> An end to the legend?  
> Some kind of seal?  

### Turn 1608 · 11:32:39

Either answer only colours the talk, so I'm taking the first and carrying on with the scene.

```python
pick("An end to the legend?")
wait(30)
for i in range(6):
    s=scene(3000)
    st=s.get("state",{})
    print(s.get("outcome"),s.get("log"),st.get("pos"))
    if s.get("outcome")=="item":
        press("A"); wait(20); continue
    if st.get("text"): break
    wait(45)
    if i>=1: break
q=screen()
print(q.get("pos"),q.get("text"),q.get("place"),q.get("exits"))
```

> An end to the legend?  
> Some kind of seal?  
> What was the meaning of this picture?  
> they went into some kind of sleep?  
> actually two Pokémon, right?  
> That’s right! That’s my take on it, at least.  
> You remember the Pokémon we met that day?  
> Do you think...it could’ve been one of them?  
> Either the sword or the shield Pokémon?  
> You...met them?  

### Turn 1609 · 11:33:01

I'm confirming the Slumbering Weald and following the talk through to its end.

```python
pick("In the Slumbering Weald?")
wait(30)
for i in range(6):
    s=scene(3000)
    st=s.get("state",{})
    print(s.get("outcome"),s.get("log"),st.get("pos"))
    if s.get("outcome")=="item":
        press("A"); wait(20); continue
    if st.get("text"): break
    wait(45)
    if i>=1: break
q=screen()
print(q.get("pos"),q.get("text"),q.get("place"),q.get("exits"))
```

> The mad Pokémon we ran into in the fog!  
> Don’t you think that could’ve been it?  
> me to, but this is turning out to be too much fun!  
> You’ve got to tell me more.  
> what do you want to eat? Let’s get our orders in!  
> done eating is to have a look around Circhester!  
> Let’s inspect the Hero’s Bath!  

### Turn 1610 · 11:33:30

Next is the Hero's Bath, probably the columned building beside the slope, so I'm leaving the restaurant and heading there.

```python
walk_path([[470,1250],[449,1400]],tol=60)
stick(0,-1,30)
wait(60)
q=screen(); print(q.get("pos"),q.get("text"),q.get("place"))
if q.get("pos") and q["pos"][0]>2000:
    r=walk_path([[3700,10000],[4350,10250]],tol=120,skip=True)
    print(r.get("outcome"),r.get("waypoints"))
    s=scene(600); print(s.get("outcome"),s.get("log"))
q=screen()
print(q.get("pos"),q.get("text"),q.get("place"),q.get("exits"),q.get("candidates"))
film(250)
```

### Turn 1611 · 11:33:39

The exit is the lit mat at the lower left, so I'm steering there by stick and then on to the bath.

```python
stick(-1,0,24)
print(screen().get("pos"))
stick(0,-1,40)
wait(70)
q=screen(); print(q.get("pos"),q.get("text"),q.get("place"))
if q.get("pos") and q["pos"][0]>2000:
    r=walk_path([[3700,10000],[4350,10250]],tol=120,skip=True)
    print(r.get("outcome"),r.get("waypoints"))
    s=scene(600); print(s.get("outcome"),s.get("log"))
q=screen()
print(q.get("pos"),q.get("text"),q.get("place"),q.get("exits"),q.get("candidates"))
film(250)
```

> Fa fa fa fa fabua!  
> down that evil presence, long ago.  
> I think I’ll have to look into that.  

### Turn 1612 · 11:34:08

The bath scene has started by itself, so I'm following it until a choice comes or I can move again.

```python
for i in range(6):
    s=scene(3000)
    st=s.get("state",{})
    print(s.get("outcome"),s.get("log"),st.get("pos"))
    if s.get("outcome")=="item":
        press("A"); wait(20); continue
    if st.get("text"): break
    wait(45)
    if i>=1: break
q=screen()
print(q.get("pos"),q.get("text"),q.get("place"),q.get("exits"),q.get("candidates"))
```

> Perhaps...you two can become new heroes.  
> shield? Pull the other one.  
> Why don’t we show her, Claude!  
> Think we can pull off a real heroic battle?  
> Give me a minute...  

### Turn 1613 · 11:34:25

Hop is a five-Pokémon fight, so I'll ask for a minute to check status, put Dojo in front, and save first.

```python
pick("Give me a minute...")
wait(30)
for i in range(2):
    s=scene(1500)
    print(s.get("outcome"),s.get("log"),s.get("state",{}).get("text"))
    if s.get("state",{}).get("text"): break
    wait(30)
p=party(); print(p)
print(swap("Morel","Dojo"))
q=screen(); print(q.get("pos"),q.get("candidates"))
press("X"); wait(25); press("R"); wait(45)
```

> Why don’t we show her, Claude!  
> Think we can pull off a real heroic battle?  
> All right, I get it. Prepare as much as you like!  

### Turn 1614 · 11:34:37

I'm back in control beside Hop; now the party check, the swap and the save menu.

```python
p=party(); print(p)
print(swap("Morel","Dojo"))
press("X"); wait(25); press("R"); wait(45)
print(screen().get("text"))
```

> Head to the Hero’s Bath in Circhester!  
> Which Pokémon do you want to swap with?  

### Turn 1615 · 11:35:07

Dojo leads now; I'm saving and then talking to Hop, who stands just to my right.

```python
press("A"); wait(130)
q=screen(); print(q.get("pos"),q.get("text"))
if q.get("text"):
    press("B"); wait(40)
stick(1,0.2,5); wait(8)
press("A"); wait(25)
s=scene(1500)
print(s.get("outcome"),s.get("log"),s.get("state",{}).get("text"))
```

> Now saving your Pokémon adventure... Don’t turn off the power.  
> You saved your progress!  
> Why don’t we show her, Claude!  
> Think we can pull off a real heroic battle?  
> Give me a minute...  

### Turn 1616 · 11:35:23

The game is saved, so I'm accepting the battle and looking at Hop's first Pokémon and my moves.

```python
pick("Absolutely!")
wait(40)
b=battle_wait()
print(b.get("outcome"),b.get("state",{}).get("text"))
for i in range(4):
    if b.get("outcome") in ("command","choice"): break
    wait(45)
    b=battle_wait()
    print(b.get("outcome"),b.get("state",{}).get("text"))
m=moves()
print(m)
```

> Why don’t we show her, Claude!  
> Think we can pull off a real heroic battle?  
> might just as well see what you can do.  
> so give it your best!  

### Turn 1617 · 11:35:37

Sonia is healing the whole team before the fight, which is handy; I'm waiting for the battle to open and reading Dojo's moves.

```python
b=None
for i in range(8):
    b=battle_wait()
    st=b.get("state",{})
    print(b.get("outcome"),st.get("text"))
    if b.get("outcome") in ("command","choice","decision"): break
    if any("Fight" in str(t[0]) for t in (st.get("text") or [])): break
    s=scene(900)
    print(s.get("outcome"),s.get("log"))
    wait(45)
m=moves()
print(m)
```

> You are challenged by Pokémon Trainer Hop!  
> Pokémon Trainer Hop sent out Dubwool!  
> I know you can do it!  
> I’m counting on you, partner!  

### Turn 1618 · 11:36:04

It is Dubwool, weak to Fighting, so I'm attacking straight away with Brick Break before the hail wears Dojo down.

```python
move("Brick Break")
```

> Dojo used Brick Break!  
> It’s super effective!  
> Now that’s a proper move!  
> The opposing Dubwool fainted!  
> Your Pokémon gained Exp. Points!  
> Talon grew to Lv. 42!  
> the move Swagger.  
> replaced with Swagger?  

### Turn 1619 · 11:36:35

One hit took Dubwool out. Swagger is no use to Talon, so I'm keeping the old moves and going on to Hop's next Pokémon.

```python
pick("Keep old moves")
wait(30)
for i in range(4):
    b=battle_wait()
    st=b.get("state",{})
    print(b.get("outcome"),st.get("text"))
    if b.get("outcome")=="choice" or st.get("text"): break
    wait(45)
```

> Ember grew to Lv. 43!  
> Dojo is buffeted by the hail!  
> Pokémon Trainer Hop is about to send out Corviknight.  

### Turn 1620 · 11:37:00

Corviknight is Steel, so I'm using the free switch to bring in Ember for Pyro Ball.

```python
press("A"); wait(30)
b=battle_wait(); print(b.get("outcome"),b.get("state",{}).get("text"))
r=pick("Switch Pokémon"); wait(40)
for i in range(6):
    q=screen(); c=q.get("cursor")
    if c and c[0]=="Ember": break
    press("DOWN"); wait(8)
q=screen(); print(q.get("cursor"))
if q.get("cursor") and q["cursor"][0]=="Ember":
    press("A"); wait(25)
    print(pick("Swap Pokémon").get("outcome"))
    for i in range(3):
        b=battle_wait(); print(b.get("outcome"),b.get("state",{}).get("text"))
        if b.get("outcome")=="commands": break
        wait(45)
    if b.get("outcome")=="commands":
        move("Pyro Ball")
```

> Pokémon Trainer Hop is about to send out Corviknight.  
> Will you switch your Pokémon?  
> It cannot be knocked out with one hit. One-hit KO moves cannot knock it out, either.  
> Contact with the Pokémon may inflict poison, sleep, or paralysis on its attacker.  
> By putting pressure on the opposing Pokémon, it raises their PP usage.  
> Powers up Fire-type moves when the Pokémon’s HP is low.  
> Dojo, switch out!  
> Pokémon Trainer Hop sent out Corviknight!  
> Your team is too nervous to eat Berries!  
> Ember used Pyro Ball!  
> It’s super effective!  
> The opposing Corviknight fainted!  
> Your Pokémon gained Exp. Points!  
> Sage grew to Lv. 40!  
> Clay grew to Lv. 41!  
> Ember is buffeted by the hail!  
> Pokémon Trainer Hop is about to send out Pincurchin.  

### Turn 1621 · 11:38:26

Ember is far faster and Pyro Ball should knock Pincurchin out in one hit, so I'm keeping Ember in; Clay would risk a Dark move.

```python
press("A"); wait(30)
b=battle_wait(); print(b.get("outcome"),b.get("state",{}).get("text"))
pick("Keep current Pokémon"); wait(30)
for i in range(3):
    b=battle_wait(); print(b.get("outcome"),b.get("state",{}).get("text"))
    if b.get("outcome")=="commands": break
    wait(45)
if b.get("outcome")=="commands":
    move("Pyro Ball")
```

> Pokémon Trainer Hop is about to send out Pincurchin.  
> Will you switch your Pokémon?  
> Pokémon Trainer Hop sent out Pincurchin!  
> Ember used Pyro Ball!  
> The opposing Pincurchin fainted!  
> Your Pokémon gained Exp. Points!  
> Morel grew to Lv. 40!  
> Dojo grew to Lv. 41!  
> Ember is buffeted by the hail!  
> Pokémon Trainer Hop is about to send out Snorlax.  

### Turn 1622 · 11:39:38

Snorlax is a job for Dojo, so I'm swapping him in and using Brick Break, repeating only if he is still in good shape.

```python
press("A"); wait(30)
b=battle_wait(); print(b.get("outcome"),b.get("state",{}).get("text"))
pick("Switch Pokémon"); wait(40)
for i in range(6):
    q=screen(); c=q.get("cursor")
    if c and c[0]=="Dojo": break
    press("DOWN"); wait(8)
q=screen(); print(q.get("cursor"))
if q.get("cursor") and q["cursor"][0]=="Dojo":
    press("A"); wait(25)
    print(pick("Swap Pokémon").get("outcome"))
    for i in range(3):
        b=battle_wait(); print(b.get("outcome"))
        if b.get("outcome")=="commands": break
        wait(45)
    if b.get("outcome")=="commands":
        r=move("Brick Break")
        q=screen(); h=q.get("hp_bar_percent") or {}
        print(r.get("outcome"),h,q.get("text"))
        if r.get("outcome")=="commands" and (h.get("own") or 0)>42 and (h.get("opponent") or 100)<50:
            move("Brick Break")
```

> Pokémon Trainer Hop is about to send out Snorlax.  
> Will you switch your Pokémon?  
> Powers up Fire-type moves when the Pokémon’s HP is low.  
> Contact with the Pokémon may inflict poison, sleep, or paralysis on its attacker.  
> By putting pressure on the opposing Pokémon, it raises their PP usage.  
> It cannot be knocked out with one hit. One-hit KO moves cannot knock it out, either.  
> Ember, switch out!  
> Pokémon Trainer Hop sent out Snorlax!  
> Dojo used Brick Break!  
> It’s super effective!  
> The opposing Snorlax used Body Slam!  
> Dojo is paralyzed!  
> It may be unable to move!  
> Dojo is buffeted by the hail!  
> The opposing Snorlax is buffeted by the hail!  
> Pokémon Trainer Hop used a Hyper Potion!  
> The opposing Snorlax had its HP restored.  

### Turn 1623 · 11:41:12

A critical Body Slam could finish paralysed Dojo, so I'm switching to Talon, who resists Normal, and finishing Snorlax with Drill Peck.

```python
print(pick("Pokémon").get("outcome")); wait(40)
for i in range(6):
    q=screen(); c=q.get("cursor")
    if c and c[0]=="Talon": break
    press("DOWN"); wait(8)
q=screen(); print(q.get("cursor"))
if q.get("cursor") and q["cursor"][0]=="Talon":
    press("A"); wait(25)
    print(pick("Swap Pokémon").get("outcome"))
    for i in range(3):
        b=battle_wait(); print(b.get("outcome"),b.get("state",{}).get("hp_bar_percent"))
        if b.get("outcome")=="commands": break
        wait(45)
    h=screen().get("hp_bar_percent") or {}
    if b.get("outcome")=="commands" and (h.get("own") or 0)>50:
        move("Drill Peck")
```

> It cannot be knocked out with one hit. One-hit KO moves cannot knock it out, either.  
> Contact with the Pokémon may inflict poison, sleep, or paralysis on its attacker.  
> By putting pressure on the opposing Pokémon, it raises their PP usage.  
> Good job, Dojo!  
> Your opponent’s weak!  
> Talon is exerting its pressure!  
> The opposing Snorlax used Body Slam!  
> It’s not very effective...  
> Talon is buffeted by the hail!  
> The opposing Snorlax is buffeted by the hail!  
> Talon used Drill Peck!  
> The opposing Snorlax fainted!  
> Your Pokémon gained Exp. Points!  

### Turn 1624 · 11:42:17

The last one is Rillaboom, slower than Ember and weak to Fire, so I'm switching Ember in for Pyro Ball.

```python
press("A"); wait(30)
b=battle_wait(); print(b.get("outcome"))
pick("Switch Pokémon"); wait(40)
for i in range(6):
    q=screen(); c=q.get("cursor")
    if c and c[0]=="Ember": break
    press("DOWN"); wait(8)
q=screen(); print(q.get("cursor"))
if q.get("cursor") and q["cursor"][0]=="Ember":
    press("A"); wait(25)
    print(pick("Swap Pokémon").get("outcome"))
    for i in range(3):
        b=battle_wait(); print(b.get("outcome"),b.get("state",{}).get("hp_bar_percent"))
        if b.get("outcome")=="commands": break
        wait(45)
    if b.get("outcome")=="commands":
        move("Pyro Ball")
```

> Pokémon Trainer Hop is about to send out Rillaboom.  
> Will you switch your Pokémon?  
> By putting pressure on the opposing Pokémon, it raises their PP usage.  
> Contact with the Pokémon may inflict poison, sleep, or paralysis on its attacker.  
> It cannot be knocked out with one hit. One-hit KO moves cannot knock it out, either.  
> Powers up Fire-type moves when the Pokémon’s HP is low.  
> Talon, switch out!  
> Think you’ve got me cornered? Not even close!  
> It’ll be the greatest when I steal this win back!  
> Pokémon Trainer Hop sent out Rillaboom!  
> Ember used Pyro Ball!  
> It’s super effective!  
> The opposing Rillaboom fainted!  
> Your Pokémon gained Exp. Points!  
> Ember grew to Lv. 44!  
> You defeated Pokémon Trainer Hop!  
> I still can’t even beat you, my true rival...  
> But I think I’m starting to see the light!  
> You got 4,920 for winning!  

### Turn 1625 · 11:43:57

Hop is beaten with no losses, so I'll follow the rest of this scene with Sonia and Hop through to the field.

```python
r = scene()
print(r.get("outcome"), r.get("log"))
s = r.get("state") or {}
if r.get("outcome") == "quiet":
    wait(45)
    r = scene()
    print(r.get("outcome"), r.get("log"))
s = screen()
print(s.get("pos"), s.get("text"), s.get("place"), s.get("exits"))
```

> Thanks! You two gave a right proper battle...  
> unbeatable Leon may be in trouble!  
> things in the Slumbering Weald.  
> I’m going to keep challenging that Gym!  
> for Route 9 to take on Spikemuth next.  
> Seems like he finally shook off that gloom.  
> Leon’d worry if Hop wasn’t feeling all right.  
> As his rival, you wouldn’t like it either, right?  

### Turn 1626 · 11:44:24

I'll walk out of the bath to the west and head down to the Pokémon Center to heal.

```python
r = walk_path([[6058,9850],[4300,9904],[3680,10319],[3750,13010],[2805,13010]], tol=200, skip=True)
print(r)
s = screen()
print(s.get("pos"), s.get("text"), s.get("exits"), s.get("candidates"))
```

### Turn 1627 · 11:44:40

I'll go in and heal at the nurse, then look at where the shop clerk stands.

```python
stick(0,1,40)
wait(60)
s=screen(); print(s.get("pos"),s.get("place"))
print(go(1018,900).get("outcome"))
stick(0,1,8)
press("A"); wait(30)
r=scene(); print(r.get("outcome"), r.get("log"))
s=screen(); print(s.get("pos"),s.get("text"),s.get("cursor"),s.get("candidates"),s.get("exits"))
```

> Hello, and welcome to the Pokémon Center.  
> Would you like to rest your Pokémon?  

### Turn 1628 · 11:44:54

```python
pick("Yes"); wait(30)
r=scene(); print(r.get("outcome"), r.get("log"))
if r.get("outcome")!="field":
    wait(45); r=scene(); print(r.get("outcome"), r.get("log"))
print(go(1560,1000).get("outcome"))
s=screen(); print(s.get("pos"),s.get("text"))
```

> Hello, and welcome to the Pokémon Center.  
> Would you like to rest your Pokémon?  
> I’ll take your Pokémon for a few seconds, then.  

### Turn 1629 · 11:45:05

```python
wait(60)
r=scene(); print(r.get("outcome"), r.get("log"))
```

> rest of your team should be all better now!  
> We hope to see you again!  
> Wedgehurst Station now.  

### Turn 1630 · 11:45:15

Healed; now over to the shop counter on the right.

```python
print(go(1600,960).get("outcome"))
s=screen(); print(s.get("pos"),s.get("candidates"))
stick(0,1,10)
press("A"); wait(40)
s=screen(); print(s.get("pos"),s.get("text"),s.get("cursor"))
```

### Turn 1631 · 11:45:24

The clerk is a little to my left, so I'll step over and talk across the counter.

```python
print(go(1440,1110).get("outcome"))
stick(0,1,10)
press("A"); wait(40)
s=screen(); print(s.get("pos"),s.get("text"),s.get("cursor"))
if not s.get("text"):
    stick(-1,0,8); stick(0,1,8); press("A"); wait(40)
    s=screen(); print(s.get("pos"),s.get("text"),s.get("cursor"))
```

> Welcome to the Poké Mart!  
> May I help you?  

### Turn 1632 · 11:45:31

```python
advance(); wait(30)
s=screen(); print(s.get("text"),s.get("cursor"))
r=pick("Buy") if any("Buy"==t[0] for t in (s.get("text") or [])) else pick("I’m here to buy")
print(r); wait(50)
s=screen(); print(s.get("text"),s.get("cursor"))
```

> Welcome to the Poké Mart!  
> May I help you?  
> A device for catching wild Pokémon. It’s thrown like a ball at a Pokémon, comfortably encapsulating its target.  

### Turn 1633 · 11:45:42

First, 10 Ultra Balls.

```python
press("DOWN"); wait(6); press("DOWN"); wait(6)
press("A"); wait(20); press("RIGHT"); wait(8)
s=screen(); print(s.get("text"),s.get("cursor"))
```

> A device for catching wild Pokémon. It’s thrown like a ball at a Pokémon, comfortably encapsulating its target.  
> A good, high-performance Poké Ball that provides a higher success rate for catching Pokémon than a standard Poké Ball.  
> An ultra-high-performance Poké Ball that provides a higher success rate for catching Pokémon than a Great Ball.  
> So how many Ultra Balls?  

### Turn 1634 · 11:45:50

11 Ultra Balls is fine; I'll confirm, then set up the Hyper Potions.

```python
press("A"); wait(35)
print(pick("Yes")); wait(40)
press("A"); wait(30)
s=screen(); print(s.get("text"),s.get("cursor"))
```

> An ultra-high-performance Poké Ball that provides a higher success rate for catching Pokémon than a Great Ball.  
> So how many Ultra Balls?  
> So you want 11 Ultra Balls?  
> It’ll be 8,800. All right?  
> Then here you are.  
> Thank you for your business!  
> And have 1 Premier Ball on the house!  

### Turn 1635 · 11:45:59

Now the Hyper Potions, three rows further down.

```python
press("A"); wait(25)
for i in range(3):
    press("DOWN"); wait(6)
press("A"); wait(20); press("RIGHT"); wait(8)
for i in range(3):
    press("UP"); wait(5)
s=screen(); print(s.get("text"),s.get("cursor"))
```

> An ultra-high-performance Poké Ball that provides a higher success rate for catching Pokémon than a Great Ball.  
> And have 1 Premier Ball on the house!  
> A spray-type medicine for treating wounds. It can be used to restore 20 HP to a single Pokémon.  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> A spray-type medicine for treating wounds. It can be used to restore 120 HP to a single Pokémon.  
> So how many Hyper Potions?  

### Turn 1636 · 11:46:18

I'll buy the 14 Hyper Potions, close the shop, leave the Center and open the menu to save.

```python
press("A"); wait(35)
print(pick("Yes")["outcome"]); wait(40)
press("A"); wait(25)
press("B"); wait(40)
s=screen(); print(s.get("text"))
if any("No, thanks"==t[0] for t in (s.get("text") or [])):
    print(pick("No, thanks")["outcome"]); wait(30)
r=scene(); print(r.get("outcome"),r.get("log"))
print(go(1105,1380).get("outcome")); stick(0,-1,30); wait(60)
s=screen(); print(s.get("pos"),s.get("place"),s.get("exits"))
```

> A spray-type medicine for treating wounds. It can be used to restore 120 HP to a single Pokémon.  
> So how many Hyper Potions?  
> So you want 14 Hyper Potions?  
> It’ll be 21,000. All right?  
> Then here you are.  
> Thank you for your business!  
> Is there anything else I can do for you?  

### Turn 1637 · 11:46:45

Healed, stocked and autosaved. I believe Route 9 is reached from the east side of town, so I'll try heading east past the lower square.

```python
print(walk_path([[2805,13060],[3750,13060]],tol=200)["outcome"])
r=walk("east",distance=5000); print(r.get("outcome"),r.get("left"),r.get("trail"))
s=screen(); print(s.get("pos"),s.get("text"),s.get("place"),s.get("exits"),s.get("candidates"))
```

### Turn 1638 · 11:46:57

```python
r=walk("east",distance=5000); print(r.get("outcome"),r.get("left"),(r.get("trail") or [])[-1:])
s=screen(); print(s.get("pos"),s.get("text"),s.get("place"),s.get("exits"))
film(120)
```

### Turn 1639 · 11:47:02

"The way passes a door or a way out", so there's an exit to the east; I'll walk to the reported point and look.

```python
r=go(9555,12940); print(r.get("outcome"),(r.get("trail") or [])[-1:])
s=screen(); print(s.get("pos"),s.get("text"),s.get("place"),s.get("exits"),s.get("candidates"))
r=walk("east",distance=1500); print(r)
```

### Turn 1640 · 11:47:11

The salon is a dead end; the street going north between the buildings is next.

```python
print(go(8500,12700).get("outcome"))
r=walk("north",distance=6000); print(r.get("outcome"),r.get("left"),r.get("nearest"),r.get("why"),(r.get("trail") or [])[::4])
s=screen(); print(s.get("pos"),s.get("text"),s.get("place"),s.get("exits"),s.get("candidates"))
```

### Turn 1641 · 11:47:25

That only loops back to the Stadium terrace. The middle terrace had an eastern side I passed; I'll check it.

```python
print(go(8330,10250).get("outcome"))
r=walk("east",distance=6000); print(r.get("outcome"),r.get("left"),r.get("nearest"),r.get("why"),(r.get("trail") or [])[::4])
s=screen(); print(s.get("pos"),s.get("text"),s.get("place"),s.get("exits"),s.get("candidates"))
```

### Turn 1642 · 11:47:33

I'll stop guessing and check the Town Map.

```python
press("X"); wait(30)
s=screen(); print(s.get("text"),s.get("cursor"))
```

> Pass through Route 9 to reach Spikemuth!  

### Turn 1643 · 11:47:37

```python
press("PLUS"); wait(90)
s=screen(); print(s.get("text"),s.get("cursor"))
```

> Pass through Route 9 to reach Spikemuth!  

### Turn 1644 · 11:47:47

The map puts Route 9 on the right side of town, then south. I'll go back to the lower street's east end and try south there.

```python
press("B"); wait(40); press("B"); wait(40)
print(screen().get("text"))
print(go(9050,13050).get("outcome"))
r=walk("south",distance=4000); print(r.get("outcome"),r.get("left"),r.get("nearest"),r.get("why"),(r.get("trail") or [])[::4])
s=screen(); print(s.get("pos"),s.get("text"),s.get("place"),s.get("exits"),s.get("candidates"))
```

> Pass through Route 9 to reach Spikemuth!  

### Turn 1645 · 11:48:05

Route 9 found. I'll continue south with Dojo in front.

```python
r=walk("south",distance=4000); print(r.get("outcome"),r.get("left"),r.get("nearest"),r.get("why"),(r.get("trail") or [])[::4])
s=screen(); print(s.get("pos"),s.get("text"),s.get("place"),s.get("exits"),s.get("candidates"))
```

### Turn 1646 · 11:48:13

Something is swimming under the bridge, out of reach for now. I'll keep going south.

```python
r=walk("south",distance=4000,center=True); print(r.get("outcome"),r.get("left"),r.get("nearest"),r.get("why"),(r.get("trail") or [])[::4])
s=screen(); print(s.get("pos"),s.get("text"),s.get("place"),s.get("exits"),s.get("candidates"),s.get("bubbles"))
```

### Turn 1647 · 11:48:26

The road bends southeast. I'd rather save this route's one catch for a Water type, so I'll keep clear of the grass and follow the road.

```python
r=walk("southeast",distance=3500); print(r.get("outcome"),r.get("left"),r.get("nearest"),r.get("why"),(r.get("trail") or [])[::4])
s=screen(); print(s.get("pos"),s.get("text"),s.get("place"),s.get("exits"),s.get("candidates"),s.get("bubbles"))
```

### Turn 1648 · 11:48:33

Circhester Bay. I'll keep going down.

```python
r=walk("southeast",distance=4000,center=True); print(r.get("outcome"),r.get("left"),r.get("nearest"),r.get("why"),(r.get("trail") or [])[::4])
s=screen(); print(s.get("pos"),s.get("text"),s.get("place"),s.get("exits"),s.get("candidates"),s.get("bubbles"))
```

### Turn 1649 · 11:48:38

A scene with Team Yell and a Drednaw has started; I'll follow it.

```python
r=scene(); print(r.get("outcome"),r.get("log"))
if r.get("outcome")=="quiet":
    wait(45); r=scene(); print(r.get("outcome"),r.get("log"))
s=screen(); print(s.get("pos"),s.get("text"),s.get("cursor"))
```

> go on to Route 9!  
> over the water!  
> Rotom Bikes can ride on water...  
> Challenger friend!  
> Remember me? I gave you that bike!  
> and teach these ruffians a lesson or two?  
> It’s our duty to protect Drednaw!  
> about a Pokémon battle?!  

### Turn 1650 · 11:49:02

Team is at full health and Dojo leads, which suits Dark types. Accepting.

```python
pick("Yes"); wait(30)
r=battle_wait(); print(r.get("outcome"))
if r.get("outcome")=="quiet":
    wait(45); r=battle_wait(); print(r.get("outcome"))
s=screen(); print(s.get("text"),s.get("cursor"))
```

> about a Pokémon battle?!  
> I’ll send you packin’!  
> For the sake of Drednaw, of course.  
> You are challenged by the Team Yell Grunt!  
> The Team Yell Grunt sent out Linoone!  
> I know you can do it!  

### Turn 1651 · 11:49:22

Galarian Linoone (Dark/Normal): Brick Break is 4x.

```python
r=move("Brick Break"); print(r.get("outcome"),screen().get("text"))
```

> Dojo used Brick Break!  
> It’s super effective!  
> The opposing Linoone fainted!  
> Your Pokémon gained Exp. Points!  
> Dojo is buffeted by the hail!  
> The Team Yell Grunt is about to send out Pangoro.  

### Turn 1652 · 11:49:50

Pangoro is Fighting/Dark, 4x weak to Fairy: Morel's target. Switching at the free prompt.

```python
press("A"); wait(30); r=battle_wait(); print(r.get("outcome"))
pick("Switch Pokémon"); wait(40)
ok=False
for i in range(6):
    c=screen().get("cursor")
    if c and c[0]=="Morel": ok=True; break
    press("DOWN"); wait(8)
print(ok)
if ok:
    press("A"); wait(25); pick("Swap Pokémon"); r=battle_wait(); print(r.get("outcome"))
    if r.get("outcome")=="commands":
        r=move("Dazzling Gleam"); print(r.get("outcome"),screen().get("text"))
```

> The Team Yell Grunt is about to send out Pangoro.  
> Will you switch your Pokémon?  
> It cannot be knocked out with one hit. One-hit KO moves cannot knock it out, either.  
> Contact with the Pokémon may inflict poison, sleep, or paralysis on its attacker.  
> Dojo, switch out!  
> The Team Yell Grunt sent out Pangoro!  
> The opposing Pangoro used Bullet Punch!  
> It’s super effective!  
> Morel used Dazzling Gleam!  
> The opposing Pangoro fainted!  
> Your Pokémon gained Exp. Points!  
> You defeated the Team Yell Grunt!  
> I wanna go back to Spikemuth. I really do.  
> You got 3,200 for winning!  

### Turn 1653 · 11:50:55

Both down cleanly. On with the scene.

```python
wait(60)
r=scene(); print(r.get("outcome"),r.get("log"))
if r.get("outcome")=="quiet":
    wait(60); r=scene(); print(r.get("outcome"),r.get("log"))
s=screen(); print(s.get("pos"),s.get("text"),s.get("cursor"))
```

> Gah! He’s gonna ride the Drednaw!  
> first and ride it away!  
> All right! Get a move on, Drednaw!  
> See ya later, Gym Challenger!  
> Seems you’ve come to my aid yet again.  
> How’s the cycling life been treating you?  
> Are you having fun?  
> Rotom Bike on the water, too?  
> surface...just for you!  
> This bike can be combined with the Pokémon Rotom to not only do a turbo boost but also run on the water.  

### Turn 1654 · 11:51:30

Got the water mode. I'll finish the scene, heal Morel and put it in front: Sleep Powder will help with a Water-type catch.

```python
r=scene(); print(r.get("outcome"),r.get("log"))
if r.get("outcome")=="quiet":
    wait(40); r=scene(); print(r.get("outcome"),r.get("log"))
s=screen(); print(s.get("pos"),s.get("text"))
if not s.get("text"):
    print(use_item("Super Potion","Morel"))
    print(swap("Dojo","Morel"))
```

> like a Pokémon with Swift Swim!  

### Turn 1655 · 11:51:41

```python
s=screen(); print(s.get("pos"),s.get("text"))
if s.get("text"):
    print(scene())
r=use_item("Super Potion","Morel"); print(r.get("used"),r.get("reason"))
r=swap("Dojo","Morel"); print(r.get("order"),r.get("reason"))
press("PLUS"); wait(30)
s=screen(); print(s.get("pos"),s.get("text"),s.get("candidates"))
```

> Find your way into Spikemuth!  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> Which Pokémon will you use it on?  
> Which Pokémon do you want to swap with?  

### Turn 1656 · 11:52:18

On the bike now. I'll ride out south over the water in stages.

```python
r=walk("south",distance=3000,center=True); print(r.get("outcome"),r.get("left"),r.get("nearest"),r.get("why"),(r.get("trail") or [])[::4])
s=screen(); print(s.get("pos"),s.get("text"),s.get("place"),s.get("candidates"))
```

### Turn 1657 · 11:52:23

The planner treats water as a wall, so I'll steer by stick.

```python
for i in range(3):
    r=stick(0,-1,60); s=screen(); print(s.get("pos"),s.get("text"))
    if s.get("text"): break
film(180)
```

> You encountered a wild Wailmer!  

### Turn 1658 · 11:53:03

Wailmer is a good Water catch, so I'll put it to sleep and then throw an Ultra Ball.

```python
r=move("Sleep Powder")
print(r.get("outcome"), r.get("log"))
s=screen()
t=[x[0] for x in s.get("text") or []]
if "Fight" in t:
    r2=use_item("Ultra Ball",None)
    print(r2)
```

> The wild Wailmer used Rest!  
> The wild Wailmer’s HP is full!  
> Morel used Sleep Powder!  
> The wild Wailmer fell asleep!  
> The wild Wailmer is buffeted by the hail!  
> Morel is buffeted by the hail!  
> A spray-type medicine for treating wounds. It can be used to restore 20 HP to a single Pokémon.  
> A medicine that can be used to revive a single Pokémon that has fainted. It also restores half of the Pokémon’s max HP.  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> A spray-type medicine for treating burns. It can be used to heal a single Pokémon suffering from a burn.  
> A spray-type medicine for treating poisoning. It can be used to lift the effects of being poisoned from a single Pokémon.  
> A spray-type medicine to wake the sleeping. It can be used to rouse a single Pokémon from the clutches of sleep.  
> A spray-type medicine for treating paralysis. It can be used to free a single Pokémon that has been paralyzed.  
> A spray-type medicine for treating wounds. It can be used to restore 120 HP to a single Pokémon.  
> A good, high-performance Poké Ball that provides a higher success rate for catching Pokémon than a standard Poké Ball.  
> A somewhat rare Poké Ball that was made as a commemorative item used to celebrate an event of some sort.  
> An ultra-high-performance Poké Ball that provides a higher success rate for catching Pokémon than a Great Ball.  
> You used an Ultra Ball.  
> It appeared to be caught!  
> The wild Wailmer is fast asleep.  

### Turn 1659 · 11:54:15

The ball nearly held and Wailmer is still asleep, so I'll throw up to two more Ultra Balls.

```python
r=use_item("Ultra Ball",None)
print(r.get("outcome"))
s=screen()
t=[x[0] for x in s.get("text") or []]
if "Fight" in t and "Run" in t and r.get("outcome")=="commands":
    r=use_item("Ultra Ball",None)
    print(r.get("outcome"))
```

> An ultra-high-performance Poké Ball that provides a higher success rate for catching Pokémon than a Great Ball.  
> You used an Ultra Ball.  
> The Pokémon broke free!  
> The wild Wailmer is fast asleep.  
> The wild Wailmer is buffeted by the hail!  
> Morel is buffeted by the hail!  
> It appeared to be caught!  

### Turn 1660 · 11:55:07

I'll keep throwing Ultra Balls, up to three more.

```python
for i in range(3):
    s=screen()
    t=[x[0] for x in s.get("text") or []]
    if not("Fight" in t and "Run" in t): break
    r=use_item("Ultra Ball",None)
    print(r.get("outcome"))
    if r.get("outcome")!="commands": break
```

> An ultra-high-performance Poké Ball that provides a higher success rate for catching Pokémon than a Great Ball.  
> You used an Ultra Ball.  
> Wailmer was caught!  
> Your Pokémon gained Exp. Points!  
> Talon grew to Lv. 43!  
> It shows off by spraying jets of seawater from the nostrils above its eyes. It eats a solid ton of Wishiwashi every day.  

### Turn 1661 · 11:55:45

Wailmer is caught, so I'll close the Pokédex page and go on to the nickname.

```python
press("A"); wait(60)
r=battle_wait()
print(r.get("outcome"))
s=screen(); print(s.get("text"), s.get("cursor"), s.get("keyboard"))
```

> It shows off by spraying jets of seawater from the nostrils above its eyes. It eats a solid ton of Wishiwashi every day.  

### Turn 1662 · 11:55:57

I'll name it Buoy.

```python
press("A"); wait(50)
r=type_name("Buoy")
wait(40)
r=battle_wait()
print(r.get("outcome"))
s=screen(); print(s.get("text"), s.get("cursor"))
```

> Where do you want to send Buoy to?  

### Turn 1663 · 11:56:13

Buoy joins the party in place of Sage. I'll open the list first.

```python
r=pick("Add to your party"); wait(45)
s=screen(); print(s.get("text"), s.get("cursor"))
```

> Where do you want to send Buoy to?  
> Please select a Pokémon to swap from your party.  

### Turn 1664 · 11:56:21

```python
press("A"); wait(50)
s=screen(); print(s.get("text"), s.get("cursor"))
for i in range(4):
    press("DOWN"); wait(8)
s=screen(); print(s.get("text"), s.get("cursor"))
```

I'll turn the page and move the cursor down to Sage.

> Please select a Pokémon to swap from your party.  

### Turn 1665 · 11:56:35

I'll confirm Sage, then check which prompts follow.

```python
press("A"); wait(50)
s=screen(); print(s.get("text"), s.get("cursor"), s.get("next_page"))
```

> and Sage will be sent to a Box.  

### Turn 1666 · 11:56:43

I'll finish this, return to the field and steer south onto the water.

```python
press("A"); wait(60)
r=battle_wait(); print(r.get("outcome"))
wait(60)
s=screen(); print(s.get("text"), s.get("pos"), s.get("candidates"))
r=stick(0,-1,60); s=screen(); print(s.get("pos"), s.get("text"))
r=stick(0,-1,60); s=screen(); print(s.get("pos"), s.get("text"))
film()
```

> and Sage will be sent to a Box.  

### Turn 1667 · 11:56:52

The bike is on the water, so I'll ride south and test whether walk works here too.

```python
r=walk("south",distance=5000)
print(r)
s=screen(); print(s.get("pos"), s.get("text"))
if not s.get("text"):
    pad([[100,[0,-1]]]); s=screen(); print(s.get("pos"), s.get("text"), s.get("candidates"))
film()
```

> You encountered a wild Mantyke!  

### Turn 1668 · 11:57:01

I don't need this Mantyke, so I'll run and keep riding south.

```python
r=battle_wait(); print(r.get("outcome"))
r=pick("Run"); wait(50)
r=battle_wait(); print(r.get("outcome"))
wait(20)
s=screen(); print(s.get("pos"), s.get("text"))
r=walk("south",distance=5000); print(r)
s=screen(); print(s.get("pos"), s.get("text"))
```

> You got away safely!  

### Turn 1669 · 11:57:22

Another Wailmer chased me down. Morel's Giga Drain is super effective and restores its HP, so I'll beat it for Exp. Points.

```python
r=battle_wait(); print(r.get("outcome"))
r=move("Giga Drain"); print(r.get("outcome"))
s=screen(); t=[x[0] for x in s.get("text") or []]; print(s.get("hp_bar_percent"))
hp=(s.get("hp_bar_percent") or {})
if "Fight" in t and (hp.get("own") or 0)>50:
    r=move("Giga Drain"); print(r.get("outcome"))
```

> You encountered a wild Wailmer!  
> The wild Wailmer used Body Slam!  
> Morel used Giga Drain!  
> It’s super effective!  
> The wild Wailmer had its energy drained!  
> The wild Wailmer fainted!  
> Your Pokémon gained Exp. Points!  
> Morel grew to Lv. 41!  

### Turn 1670 · 11:57:49

Giga Drain knocked it out in one hit and healed Morel to full. Next I'll ride south, dodging the ice floe.

```python
for i in range(4):
    r=walk("south",distance=6000); print(r)
    s=screen(); print(s.get("pos"), s.get("text"))
    if s.get("text") or not s.get("pos") or s["pos"][0]==0: break
film()
```

> You encountered a wild Wailmer!  

### Turn 1671 · 11:57:54

Another Wailmer, so I'll repeat the Giga Drain and carry on south right after.

```python
r=battle_wait(); print(r.get("outcome"))
r=move("Giga Drain"); print(r.get("outcome"))
s=screen(); t=[x[0] for x in s.get("text") or []]; hp=(s.get("hp_bar_percent") or {}); print(hp)
if "Fight" in t and (hp.get("own") or 0)>50:
    r=move("Giga Drain"); print(r.get("outcome"))
if r.get("outcome")=="field":
    for i in range(3):
        w=walk("south",distance=6000); print(w)
        s=screen(); print(s.get("pos"), s.get("text"))
        if s.get("text") or not s.get("pos") or s["pos"][0]==0: break
```

> I know you can do it!  
> The wild Wailmer used Amnesia!  

### Turn 1672 · 11:58:09

It used Amnesia, so Giga Drain will do about half damage. I'll let this turn finish, then run and move on.

```python
wait(45)
r=battle_wait(); print(r.get("outcome"))
s=screen(); print(s.get("hp_bar_percent"))
if r.get("outcome")=="commands":
    r=pick("Run"); wait(50)
    r=battle_wait(); print(r.get("outcome"))
if r.get("outcome")=="field":
    wait(10)
    for i in range(3):
        w=walk("south",distance=6000); print(w)
        s=screen(); print(s.get("pos"), s.get("text"))
        if s.get("text") or not s.get("pos") or s["pos"][0]==0: break
```

> The wild Wailmer’s Sp. Def rose sharply!  
> Morel used Giga Drain!  
> It’s super effective!  
> The wild Wailmer is buffeted by the hail!  
> Morel is buffeted by the hail!  
> You got away safely!  

### Turn 1673 · 11:58:28

There's a cliff to the south, so I'll check the route on the Town Map.

```python
press("X"); wait(30); press("PLUS"); wait(80)
s=screen(); print(s.get("text"), s.get("cursor"))
film(30)
```

> Find your way into Spikemuth!  

### Turn 1674 · 11:58:45

The route bends southwest and then south, so I'll close the map and ride west around the cliff.

```python
press("B"); wait(40); press("B"); wait(40)
s=screen(); print(s.get("pos"), s.get("text"))
for d in ["southwest","west","southwest","south"]:
    w=walk(d,distance=3500); print(d,w.get("outcome"),w.get("closest"))
    s=screen(); print(s.get("pos"), s.get("text"))
    if s.get("text") or not s.get("pos") or s["pos"][0]==0: break
film()
```

> Find your way into Spikemuth!  

### Turn 1675 · 11:59:01

Water opens up to the west and southwest. I'll steer around the ice with the stick.

```python
def p(): 
    s=screen(); print(s.get("pos"), s.get("text")); return s
pad([[20,[-0.7,0.7]],[45,[-1,0]]]); p()
pad([[60,[-0.7,-0.7]]]); p()
pad([[80,[-0.4,-0.9]]]); p()
film()
```

> You encountered a wild Wailmer!  

### Turn 1676 · 11:59:12

The water carries on southwest. I'll Giga Drain this Wailmer for Exp. Points first, then keep riding.

```python
r=battle_wait(); print(r.get("outcome"))
r=move("Giga Drain"); print(r.get("outcome"))
for i in range(2):
    if r.get("outcome")=="quiet":
        wait(50); r=battle_wait(); print(r.get("outcome"))
s=screen(); t=[x[0] for x in s.get("text") or []]; hp=(s.get("hp_bar_percent") or {}); print(hp)
if "Fight" in t and (hp.get("own") or 0)>50:
    r=move("Giga Drain"); print(r.get("outcome"))
s=screen(); print(s.get("pos"), s.get("text"))
if r.get("outcome")=="field":
    pad([[60,[-0.7,-0.7]]]); s=screen(); print(s.get("pos"))
    film(60)
```

> I know you can do it!  
> The wild Wailmer used Amnesia!  
> The wild Wailmer’s Sp. Def rose sharply!  
> Morel used Giga Drain!  
> It’s super effective!  
> The wild Wailmer had its energy drained!  
> The wild Wailmer is buffeted by the hail!  
> Morel is buffeted by the hail!  
> The wild Wailmer used Body Slam!  
> Morel is paralyzed!  
> It may be unable to move!  

### Turn 1677 · 11:59:40

That second Giga Drain should finish it. Then I'll heal the paralysis and keep riding.

```python
r=battle_wait(); print(r.get("outcome"))
if r.get("outcome")=="quiet":
    wait(50); r=battle_wait(); print(r.get("outcome"))
s=screen(); t=[x[0] for x in s.get("text") or []]; print(t, s.get("pos"))
if r.get("outcome")=="field":
    u=use_item("Paralyze Heal","Morel"); print(u.get("reason"), u.get("used"), [(q.get("name"),q.get("level"),q.get("hp")) for q in u.get("party") or []])
    pad([[60,[-0.7,-0.7]]]); s=screen(); print(s.get("pos"), s.get("text"))
    film(60)
```

> Morel used Giga Drain!  
> It’s super effective!  
> The wild Wailmer had its energy drained!  
> The wild Wailmer fainted!  
> Your Pokémon gained Exp. Points!  
> Dojo grew to Lv. 42!  
> Clay grew to Lv. 42!  
> Find your way into Spikemuth!  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> A spray-type medicine for treating burns. It can be used to heal a single Pokémon suffering from a burn.  
> A spray-type medicine for treating poisoning. It can be used to lift the effects of being poisoned from a single Pokémon.  
> A spray-type medicine to wake the sleeping. It can be used to rouse a single Pokémon from the clutches of sleep.  
> A spray-type medicine for treating paralysis. It can be used to free a single Pokémon that has been paralyzed.  
> Which Pokémon will you use it on?  
> Morel was cured of paralysis!  
> You encountered a wild Wailmer!  

### Turn 1678 · 12:00:20

These Wailmer keep interrupting, so I'll run and carry on southwest.

```python
r=battle_wait(); print(r.get("outcome"))
r=pick("Run"); wait(50)
r=battle_wait(); print(r.get("outcome"))
wait(10)
def p():
    s=screen(); print(s.get("pos"), s.get("text")); return bool(s.get("pos") and s["pos"][0]!=0 and not s.get("text"))
if p():
    pad([[70,[-0.7,-0.7]]])
    if p():
        pad([[90,[-0.3,-0.95]]]); p()
film(170)
```

> I know you can do it!  
> You couldn’t get away!  
> The wild Wailmer used Body Slam!  
> The wild Wailmer is paralyzed!  
> It may be unable to move!  
> Morel is buffeted by the hail!  
> The wild Wailmer is buffeted by the hail!  

### Turn 1679 · 12:00:40

Running failed, but the Wailmer is now paralyzed. A Giga Drain should nearly finish it and heal Morel. After that I'll put Talon in front, since it's faster and resists Body Slam.

```python
r=move("Giga Drain"); print(r.get("outcome"))
for i in range(4):
    if r.get("outcome")=="quiet":
        wait(50); r=battle_wait(); print(r.get("outcome"))
s=screen(); t=[x[0] for x in s.get("text") or []]; hp=(s.get("hp_bar_percent") or {}); print(hp,s.get("pos"))
if "Fight" in t and (hp.get("own") or 0)>50:
    r=move("Giga Drain"); print(r.get("outcome"))
    if r.get("outcome")=="quiet":
        wait(50); r=battle_wait(); print(r.get("outcome"))
if r.get("outcome")=="field":
    w=swap("Morel","Talon"); print(w.get("order"),w.get("reason"))
    pad([[70,[-0.7,-0.7]]]); s=screen(); print(s.get("pos"), s.get("text"))
    if s.get("pos") and s["pos"][0]!=0 and not s.get("text"):
        pad([[90,[-0.3,-0.95]]]); s=screen(); print(s.get("pos"), s.get("text"))
    film(170)
```

> Morel used Giga Drain!  
> It’s super effective!  
> The wild Wailmer had its energy drained!  
> The wild Wailmer fainted!  
> Your Pokémon gained Exp. Points!  
> Find your way into Spikemuth!  
> Dynamax Pokémon spotted in the Wild Area!  
> Which Pokémon do you want to swap with?  
> You encountered a wild Wailmer!  
> I know you can do it!  

### Turn 1680 · 12:01:27

Talon leads now, so running should work. I'll flee and ride southwest straight away.

```python
r=battle_wait(); print(r.get("outcome"))
r=pick("Run"); wait(50)
r=battle_wait(); print(r.get("outcome"))
def p():
    s=screen(); print(s.get("pos"), s.get("text")); return bool(s.get("pos") and s["pos"][0]!=0 and not s.get("text"))
if r.get("outcome")=="commands":
    r=pick("Run"); wait(50); r=battle_wait(); print(r.get("outcome"))
if p():
    pad([[70,[-0.7,-0.7]]])
    if p():
        pad([[60,[-0.3,-0.95]]]); p()
film(170)
```

> Talon is exerting its pressure!  
> You got away safely!  

### Turn 1681 · 12:01:44

There's open water to the east of the boulder, so I'll go around it and then south.

```python
def p():
    s=screen(); print(s.get("pos"), s.get("text")); return bool(s.get("pos") and s["pos"][0]!=0 and not s.get("text"))
pad([[45,[1,0.1]],[20,[0.7,-0.7]]])
if p():
    pad([[90,[0,-1]]]); p()
film(170)
```

> You encountered a wild Wailmer!  

### Turn 1682 · 12:02:24

I'll run from this Wailmer and look at the water around me right away.

```python
r=pick("Run")
wait(50)
b=battle_wait()
s=screen()
print(s.get("pos"),s.get("text"),s.get("place"))
if s.get("pos") and s["pos"][0]!=0:
    pad([[40,[0.3,-1]],[40,[0,-1]]])
    s=screen()
    print(s.get("pos"),s.get("exits"),s.get("text"))
film(150)
```

> You got away safely!  

### Turn 1683 · 12:02:37

The rock arch blocks the south, so I'll go around its east end, through the gap by the right-hand rocks.

```python
pad([[55,[1,0.12]],[18,[1,-0.2]]])
s=screen();print(s.get("pos"),s.get("text"))
if s.get("pos") and s["pos"][0]!=0:
    pad([[50,[0.35,-1]]])
    s=screen();print(s.get("pos"),s.get("text"))
film(150)
```

### Turn 1684 · 12:02:47

The wider channel is west of the middle rock, so I'll go back a little and turn south there.

```python
pad([[14,[-0.7,0.7]],[36,[-1,0.05]]])
s=screen();print(s.get("pos"),s.get("text"))
if s.get("pos") and s["pos"][0]!=0:
    pad([[70,[0,-1]]])
    s=screen();print(s.get("pos"),s.get("text"))
film(150)
```

### Turn 1685 · 12:02:56

I overshot to the west. The gap is just east of this small rock, so I'll go up, across, then south using position checks.

```python
pad([[10,[0.3,1]],[26,[1,0.1]]])
s=screen();print(s.get("pos"))
for i in range(4):
    x=s["pos"][0]
    if x==0 or s.get("text"): break
    if abs(x-7340)<110: break
    d=1 if x<7340 else -1
    pad([[max(4,int(abs(7340-x)/28)),[d,0]]])
    s=screen();print(s.get("pos"))
if s["pos"][0]!=0:
    pad([[80,[0,-1]]])
    s=screen();print(s.get("pos"),s.get("text"))
film(180)
```

### Turn 1686 · 12:03:05

The gap worked. A Mantyke caught me, so I'll run and keep heading south between the rocks.

```python
wait(120)
b=battle_wait();print(b.get("outcome"))
if b.get("outcome")!="field":
    s=screen()
    if not any("Run"==t[0] for t in s.get("text",[]) or []):
        wait(60);battle_wait()
    pick("Run");wait(50);b=battle_wait();print(b.get("outcome"))
s=screen();print(s.get("pos"),s.get("text"))
if s.get("pos") and s["pos"][0]!=0:
    pad([[22,[0.6,-0.8]],[55,[0,-1]]])
    s=screen();print(s.get("pos"),s.get("text"))
film(170)
```

> You encountered a wild Grapploct!  
> I know you can do it!  
> Talon is exerting its pressure!  
> You got away safely!  

### Turn 1687 · 12:03:33

Green land ahead: this should be the junction. I'll push onto the shore and follow the coast southeast.

```python
pad([[25,[0,-1]],[50,[0.8,-0.6]]])
s=screen();print(s.get("pos"),s.get("text"),s.get("place"),s.get("exits"))
if s.get("pos") and s["pos"][0]!=0:
    pad([[40,[0,-1]]])
    s=screen();print(s.get("pos"),s.get("text"),s.get("place"),s.get("exits"),s.get("candidates"))
film(150)
```

### Turn 1688 · 12:03:42

Landed at Outer Spikemuth. I'll carry on southeast and check the exits as I go.

```python
s=screen();print(s.get("exits"),s.get("candidates"))
r=walk("southeast",distance=1800);print(r.get("outcome"),r.get("left"))
s=screen();print(s.get("pos"),s.get("text"),s.get("exits"))
r=walk("south",distance=2000);print(r.get("outcome"),r.get("left"))
s=screen();print(s.get("pos"),s.get("text"),s.get("exits"),s.get("candidates"))
film(200)
```

### Turn 1689 · 12:03:49

The dirt path leads down and to the right, so I'll follow it past the tall grass.

```python
pad([[60,[0.15,-1]]])
s=screen();print(s.get("pos"),s.get("text"),s.get("exits"))
if not s.get("text"):
    pad([[45,[0.5,-0.9]]])
    s=screen();print(s.get("pos"),s.get("text"),s.get("exits"),s.get("candidates"))
film(130)
```

### Turn 1690 · 12:03:59

Spikemuth's entrance is to the east. I expect Marnie there, so I'll put Dojo in front and open the save screen.

```python
r=swap("Talon","Dojo");print(r.get("order"),r.get("reason"))
u=use_item("Super Potion","Buoy");print(u.get("used"),u.get("party"),u.get("reason"))
press("X");wait(25);press("R");wait(45)
```

> Find your way into Spikemuth!  
> Which Pokémon do you want to swap with?  
> A spray-type medicine for treating paralysis. It can be used to free a single Pokémon that has been paralyzed.  
> A spray-type medicine to wake the sleeping. It can be used to rouse a single Pokémon from the clutches of sleep.  
> A spray-type medicine for treating poisoning. It can be used to lift the effects of being poisoned from a single Pokémon.  
> A spray-type medicine for treating burns. It can be used to heal a single Pokémon suffering from a burn.  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> Which Pokémon will you use it on?  

### Turn 1691 · 12:04:50

I'll save, then ride east toward the people at the gate.

```python
press("A");wait(130)
s=screen()
print(s.get("text"),s.get("pos"))
if s.get("pos") and s["pos"][0]!=0:
    pad([[45,[1,0.25]]])
    s=screen();print(s.get("pos"),s.get("text"),s.get("exits"),s.get("candidates"),s.get("place"))
film(90)
```

> Now saving your Pokémon adventure... Don’t turn off the power.  
> You saved your progress!  

### Turn 1692 · 12:05:02

The gate scene has started, so I'll follow it through.

```python
for i in range(4):
    r=scene();print(r.get("outcome"),r.get("log"))
    if r.get("outcome") not in("quiet",): break
    wait(50)
s=screen();print(s.get("pos"),s.get("text"),s.get("exits"))
```

> around here this whole time...  
> supposed to get the Gym Badge now?!  

### Turn 1693 · 12:05:17

The scene handed control back. I'll look for where Marnie went.

```python
wait(40)
s=screen();print(s.get("pos"),s.get("text"),s.get("bubbles"),s.get("candidates"))
r=scene();print(r.get("outcome"),r.get("log"))
pad([[14,[0,-1]]])
s=screen();print(s.get("pos"),s.get("text"),s.get("bubbles"),s.get("candidates"))
film(120)
```

### Turn 1694 · 12:05:23

Marnie should be around the corner to the south, so I'll head that way along the wall.

```python
pad([[30,[0.2,-1]]])
s=screen();print(s.get("pos"),s.get("text"),s.get("candidates"))
if not s.get("text"):
    pad([[25,[0.8,-0.6]]])
    s=screen();print(s.get("pos"),s.get("text"),s.get("candidates"))
film(90)
```

### Turn 1695 · 12:05:31

The path continues past the building to the southeast. I'll go down along the fence and around it.

```python
pad([[45,[0,-1]]])
s=screen();print(s.get("pos"),s.get("text"),s.get("candidates"))
if not s.get("text") and s["pos"][0]!=0:
    pad([[45,[1,-0.1]]])
    s=screen();print(s.get("pos"),s.get("text"),s.get("candidates"))
film(120)
```

### Turn 1696 · 12:05:40

The fence forces me further south, so I'll go through the grass below it and then east.

```python
pad([[14,[-0.2,-1]],[30,[0.1,-1]],[60,[1,0]]])
s=screen();print(s.get("pos"),s.get("text"),s.get("candidates"))
film(120)
```

### Turn 1697 · 12:05:46

Marnie is right there. I'll go north through the grass and over to her.

```python
pad([[28,[-0.05,1]]])
s=screen();print(s.get("pos"),s.get("text"))
if s["pos"][0]!=0 and not s.get("text"):
    pad([[24,[0.35,1]]])
    s=screen();print(s.get("pos"),s.get("text"),s.get("candidates"))
    if s["pos"][0]!=0 and not s.get("text"):
        press("A");wait(20)
        r=scene();print(r.get("outcome"),r.get("log"))
film(150)
```

> You encountered a wild Jellicent!  
> I know you can do it!  

### Turn 1698 · 12:06:03

I'll run from Jellicent and go straight to Marnie.

```python
pick("Run");wait(50);b=battle_wait();print(b.get("outcome"),b.get("log"))
s=screen();print(s.get("pos"),s.get("text"),s.get("candidates"))
film(30)
```

> You got away safely!  

### Turn 1699 · 12:06:17

I'll go up and talk to Marnie.

```python
r=follow(240,172,315,146,talk=True);print(r.get("outcome"))
wait(20)
for i in range(3):
    r=scene();print(r.get("outcome"),r.get("log"))
    if r.get("outcome")!="quiet":break
    if r.get("log"): wait(45)
s=screen();print(s.get("pos"),s.get("text"))
```

> I was born ’ere so I know another way in.  
> show you the way?  
> me in a battle first, got it?  

### Turn 1700 · 12:06:26

Dojo leads and the team is healthy, so I'll accept.

```python
r=pick("With pleasure!");print(r.get("outcome"))
wait(20)
for i in range(4):
    r=scene();print(r.get("outcome"),r.get("log"))
    if r.get("outcome")!="quiet":break
    wait(45)
b=battle_wait();print(b.get("outcome"),b.get("log"))
print(moves())
```

> me in a battle first, got it?  
> around losin’ now!  
> You are challenged by Pokémon Trainer Marnie!  
> Pokémon Trainer Marnie sent out Liepard!  
> I know you can do it!  
> lot into the ground, got it?  

### Turn 1701 · 12:07:02

Brick Break should take Liepard down in one hit.

```python
r=move("Brick Break");print(r.get("outcome"),r.get("log"))
```

> The opposing Liepard used Nasty Plot!  
> The opposing Liepard’s Sp. Atk rose sharply!  
> Dojo used Brick Break!  
> It’s super effective!  
> The opposing Liepard fainted!  
> Your Pokémon gained Exp. Points!  
> Pokémon Trainer Marnie is about to send out Toxicroak.  

### Turn 1702 · 12:07:31

Talon resists nearly everything Toxicroak has, and Drill Peck is super effective, so I'll switch to it.

```python
press("A");wait(30);b=battle_wait();print(b.get("outcome"))
r=pick("Switch Pokémon");wait(40)
for i in range(6):
    s=screen();c=s.get("cursor");print(c)
    if c and "Talon" in str(c[0]): break
    press("DOWN");wait(8)
press("A");wait(25)
pick("Swap Pokémon")
b=battle_wait();print(b.get("outcome"))
if b.get("outcome")=="quiet": wait(50);b=battle_wait();print(b.get("outcome"))
r=move("Drill Peck");print(r.get("outcome"),r.get("log"))
```

> Pokémon Trainer Marnie is about to send out Toxicroak.  
> Will you switch your Pokémon?  
> It cannot be knocked out with one hit. One-hit KO moves cannot knock it out, either.  
> By putting pressure on the opposing Pokémon, it raises their PP usage.  
> Dojo, switch out!  
> Pokémon Trainer Marnie sent out Toxicroak!  
> Talon is exerting its pressure!  
> The opposing Toxicroak used Swagger!  
> Talon’s Attack rose sharply!  

### Turn 1703 · 12:08:19

Swagger confused Talon but doubled its Attack. I'll see how this turn ends.

```python
b=battle_wait();print(b.get("outcome"),b.get("log"))
if b.get("outcome")=="quiet": wait(50);b=battle_wait();print(b.get("outcome"),b.get("log"))
```

> Talon became confused!  
> Talon is confused!  
> Talon used Drill Peck!  
> It’s super effective!  
> The opposing Toxicroak fainted!  
> Your Pokémon gained Exp. Points!  
> Pokémon Trainer Marnie is about to send out Morpeko.  

### Turn 1704 · 12:08:43

Dojo's Brick Break is super effective on Morpeko, so Dojo goes back in.

```python
press("A");wait(30);b=battle_wait();print(b.get("outcome"))
pick("Switch Pokémon");wait(40)
for i in range(6):
    s=screen();c=s.get("cursor");print(c)
    if c and "Dojo" in str(c[0]): break
    press("DOWN");wait(8)
press("A");wait(25)
pick("Swap Pokémon")
b=battle_wait();print(b.get("outcome"))
if b.get("outcome")=="quiet": wait(50);b=battle_wait();print(b.get("outcome"))
r=move("Brick Break");print(r.get("outcome"))
if r.get("outcome")=="quiet": wait(50);b=battle_wait();print(b.get("outcome"))
```

> Pokémon Trainer Marnie is about to send out Morpeko.  
> Will you switch your Pokémon?  
> By putting pressure on the opposing Pokémon, it raises their PP usage.  
> It cannot be knocked out with one hit. One-hit KO moves cannot knock it out, either.  
> Talon, switch out!  
> Pokémon Trainer Marnie sent out Morpeko!  
> just such an occasion!  
> The opposing Morpeko used Spark!  
> Dojo is paralyzed!  
> It may be unable to move!  
> Dojo used Brick Break!  
> It’s super effective!  
> The opposing Morpeko fainted!  
> Your Pokémon gained Exp. Points!  
> Pokémon Trainer Marnie is about to send out Scrafty.  

### Turn 1705 · 12:09:45

Scrafty is 4x weak to Morel's Dazzling Gleam and Morel resists its moves, so I'll send Morel in.

```python
press("A");wait(30);b=battle_wait();print(b.get("outcome"))
pick("Switch Pokémon");wait(40)
for i in range(6):
    s=screen();c=s.get("cursor");print(c)
    if c and "Morel" in str(c[0]): break
    press("DOWN");wait(8)
press("A");wait(25)
pick("Swap Pokémon")
b=battle_wait();print(b.get("outcome"))
if b.get("outcome")=="quiet": wait(50);b=battle_wait();print(b.get("outcome"))
r=move("Dazzling Gleam");print(r.get("outcome"))
if r.get("outcome")=="quiet": wait(50);b=battle_wait();print(b.get("outcome"))
```

> Pokémon Trainer Marnie is about to send out Scrafty.  
> Will you switch your Pokémon?  
> It cannot be knocked out with one hit. One-hit KO moves cannot knock it out, either.  
> By putting pressure on the opposing Pokémon, it raises their PP usage.  
> Contact with the Pokémon may inflict poison, sleep, or paralysis on its attacker.  
> Dojo, switch out!  
> get me riled up!  
> Pokémon Trainer Marnie sent out Scrafty!  
> The opposing Scrafty used Crunch!  
> It’s not very effective...  
> The opposing Scrafty fell asleep!  
> Morel used Dazzling Gleam!  
> It’s super effective!  
> The opposing Scrafty fainted!  
> Your Pokémon gained Exp. Points!  
> Morel grew to Lv. 42!  
> You defeated Pokémon Trainer Marnie!  
> chance to really do their thing at all. Ugh!  
> You got 5,280 for winning!  

### Turn 1706 · 12:11:08

Marnie is beaten without a loss. I'll follow the scene into Spikemuth.

```python
for i in range(6):
    r=scene();print(r.get("outcome"),r.get("log"))
    if r.get("outcome")!="quiet":break
    if not r.get("log") and i>1: break
    wait(50)
s=screen();print(s.get("pos"),s.get("text"),s.get("place"),s.get("exits"),s.get("candidates"))
```

> you and your strength, and I think I get it now.  
> just so I can have a rematch with you.  
> Don’cha forget it!  
> I’ll get my revenge in the Champion Cup!  

### Turn 1707 · 12:11:23

I'm free to move, so I'll go north through the alley.

```python
pad([[70,[0,1]]])
wait(40)
s=screen();print(s.get("pos"),s.get("text"),s.get("place"),s.get("exits"),s.get("candidates"))
film(110)
```

> Head into Spikemuth!  

### Turn 1708 · 12:11:32

The Pokémon Center is right ahead. I'll go in and heal.

```python
pad([[60,[0,1]]])
wait(60)
s=screen();print(s.get("pos"),s.get("place"))
r=go(1018,870);print(r.get("outcome"))
stick(0,1,6)
press("A");wait(20)
for i in range(4):
    r=scene();print(r.get("outcome"),r.get("log"))
    if r.get("outcome")!="quiet":break
    if not r.get("log"):break
    wait(50)
film(120)
```

> Hello, and welcome to the Pokémon Center.  
> Would you like to rest your Pokémon?  

### Turn 1709 · 12:11:48

Heal, then leave and head west down the street toward the Gym.

```python
pick("Yes");wait(30)
for i in range(6):
    r=scene();print(r.get("outcome"),r.get("log"))
    if r.get("outcome")!="quiet":break
    s=screen()
    if i>0 and not r.get("log"):break
    wait(60)
r=go(1025,1380);print(r.get("outcome"))
stick(0,-1,30);wait(70)
s=screen();print(s.get("pos"),s.get("place"),s.get("exits"),s.get("text"))
film(60)
```

> Hello, and welcome to the Pokémon Center.  
> Would you like to rest your Pokémon?  
> I’ll take your Pokémon for a few seconds, then.  

### Turn 1710 · 12:12:22

The healing is finished, so I'll close the nurse's dialogue, check the team, and leave the Center to head into Spikemuth.

```python
r=scene()
print(r.get("outcome"), r.get("log"))
wait(30)
p=party()
print(p)
g=go(1105,1380)
print(g.get("outcome"))
stick(0,-1,40)
wait(90)
s=screen()
print(s)
```

> rest of your team should be all better now!  
> We hope to see you again!  
> Wedgehurst Station now.  

### Turn 1711 · 12:12:31

The team is healed, so I'm leaving the Center and heading into town.

```python
g=go(1060,1385)
print(g.get("outcome"))
stick(0,-1,45)
wait(100)
print(screen())
```

### Turn 1712 · 12:12:42

I'll follow the street west to look for the Gym.

```python
g=go(3285,2800); print(g.get("outcome"))
w=walk("west",distance=5000,center=False); print(w.get("outcome"),w.get("state"))
film()
```

### Turn 1713 · 12:12:49

The closed front gate was west of the side alley, so the way out on the west is probably that gate. I'll try east instead.

```python
w=walk("east",distance=6000,center=False); print({k:w.get(k) for k in("outcome","why","nearest","distance")}, w.get("state"))
s=screen(); print(s)
film()
```

### Turn 1714 · 12:12:54

East was the right way, since Marnie is here with a scene. I'll follow it and then keep going east.

```python
for i in range(3):
    r=scene(); print(r.get("outcome"), r.get("log")); wait(45)
print(screen())
w=walk("east",distance=6000,center=False); print({k:w.get(k) for k in("outcome","why","nearest","distance")})
film()
```

> able to challenge the Gym...  
> I gotta look into this.  
> give you one, got it?  
> You can handle yourself, right?  
> You got Piers’s League Card!  
> You put the League Card in your album.  
> Oi! Welcome to Spikemuth, kid!  
> Hope yer ready for the Gym mission!  
> mission, you’d better change into yer uniform!  
> ahead from here!  

### Turn 1715 · 12:13:18

The Gym mission has begun, so I'm carrying on east towards the first Team Yell trainer.

```python
w=walk("east",distance=6000,center=False); print({k:w.get(k) for k in("outcome","why","nearest","distance")})
print(screen())
film()
```

### Turn 1716 · 12:13:23

Two Team Yell members are walking over, so I'll let their dialogue play and start the battle.

```python
wait(30)
r=scene(); print(r.get("outcome"), r.get("log"))
wait(60)
r=battle_wait(); print(r)
wait(45)
print(screen())
```

> You wanna get past me, but I don’t want that.  
> Basically, it’s a battle between our desires.  
> You are challenged by the Team Yell Grunt!  
> The Team Yell Grunt sent out Linoone!  
> I know you can do it!  

### Turn 1717 · 12:13:46

Galarian Linoone is Dark/Normal, so Brick Break hits it for 4x.

```python
r=move("Brick Break"); print(r)
```

> The opposing Linoone used Fury Swipes!  
> The Pokémon was hit 2 times!  
> Dojo used Brick Break!  
> It’s super effective!  
> The opposing Linoone fainted!  
> Your Pokémon gained Exp. Points!  
> Dojo grew to Lv. 43!  
> Ember grew to Lv. 45!  
> You defeated the Team Yell Grunt!  
> You and your Pokémon broke through!  
> You got 3,360 for winning!  

### Turn 1718 · 12:14:30

One hit finished it. I'll advance to the next Grunt and into that battle.

```python
for i in range(4):
    r=scene(); print(r.get("outcome"), r.get("log"))
    if r.get("outcome")=="battle": break
    w=walk("east",distance=3000,center=False); print(w.get("outcome"),w.get("closest"))
    wait(40)
wait(50)
r=battle_wait(); print(r.get("outcome"))
wait(30)
print(screen())
```

> waitin’ all squeezed in this crack.  
> But since I lost, it was really all for nothin’!  
> Whatever. You won, so I guess I’ll step aside.  

### Turn 1719 · 12:14:53

A Mr. Mime is blocking the street with two Grunts standing nearby, so I'll talk to the Mime first and then the Grunts.

```python
stick(1,0,10); press("A"); wait(20)
r=scene(); print(r.get("outcome"), r.get("log"), r.get("state"))
if r.get("outcome")!="battle" and not screen().get("text"):
    g=follow(348,197,163,176,talk=True); print(g.get("outcome")); wait(20)
    r=scene(); print(r.get("outcome"), r.get("log"))
```

> There’s some kind of invisible wall!  
> You can’t get through, no matter how you try!  
> What’s this? A Gym Challenger made it through?  
> All us Team Yell members have blocked the way.  
> Don’t think we’ll just let you waltz through!  
> You are challenged by the Team Yell Grunt!  

### Turn 1720 · 12:15:08

Another Team Yell battle is starting, so I'll advance to the first choice.

```python
r=battle_wait(); print(r.get("outcome"))
wait(20)
print(screen())
```

> You are challenged by the Team Yell Grunt!  
> The Team Yell Grunt sent out Thievul!  
> I know you can do it!  

### Turn 1721 · 12:15:23

Thievul is pure Dark and frail, so Brick Break again.

```python
r=move("Brick Break"); print(r.get("outcome"))
if r.get("outcome")=="field":
    for i in range(2):
        q=scene(); print(q.get("outcome"), q.get("log")); wait(45)
    print(screen())
```

> Dojo used Brick Break!  
> It’s super effective!  
> The opposing Thievul fainted!  
> Your Pokémon gained Exp. Points!  
> Talon grew to Lv. 44!  
> Buoy grew to Lv. 43!  
> You defeated the Team Yell Grunt!  
> I wasn’t able...to properly greet you.  
> You got 3,360 for winning!  
> Buoy is evolving!  

### Turn 1722 · 12:16:06

Buoy is evolving into Wailord, so I'll let it finish and see what follows.

```python
wait(200)
for i in range(3):
    r=scene(); print(r.get("outcome"), r.get("log"))
    if r.get("outcome") not in("quiet",): break
    wait(60)
print(screen())
```

> It can sometimes knock out opponents with the shock created by breaching and crashing its big body onto the water.  

### Turn 1723 · 12:16:29

I'll close the Pokédex page and carry on with whatever comes after it.

```python
press("A"); wait(60)
for i in range(3):
    r=scene(); print(r.get("outcome"), r.get("log"))
    if r.get("outcome") not in("quiet",): break
    wait(45)
print(screen())
```

> It can sometimes knock out opponents with the shock created by breaching and crashing its big body onto the water.  
> Pokémon are in awe of you and your team.  
> while you’re at it.  

### Turn 1724 · 12:16:53

The Mr. Mime has cleared off, so I'll keep going east until the next interruption.

```python
wait(60)
r=scene(); print(r.get("outcome"), r.get("log"))
last=None
for i in range(7):
    w=walk("east",distance=4000,center=False); print(w.get("outcome"),w.get("closest"))
    s=screen()
    if s.get("text") or w.get("outcome") not in("approaching motion","arrived","partway"):
        wait(40)
        r=scene(); print(r.get("outcome"), r.get("log"))
        if r.get("outcome")=="battle": 
            print(battle_wait().get("outcome")); break
        if w.get("closest")==last: break
    last=w.get("closest")
film()
```

> I’m yellin’ for no reason!  
> much my legs hurt from that landin’!  
> so bad I might cry...  
> So I’ll shake it off with a battle!  
> You are challenged by the Team Yell Grunt!  
> The Team Yell Grunt sent out Scrafty!  
> I know you can do it!  

### Turn 1725 · 12:17:28

Dojo would probably need two hits here, while Morel's Dazzling Gleam is 4x and it needs the Exp. I'll switch to Morel and attack.

```python
pick("Pokémon"); wait(45)
for i in range(6):
    s=screen(); c=s.get("cursor")
    if c and "Morel" in str(c[0]): break
    press("DOWN"); wait(8)
print(screen())
press("A"); wait(25)
r=pick("Swap Pokémon"); print(r.get("outcome"))
r=battle_wait(); print(r.get("outcome"), r.get("state"))
if r.get("outcome")=="commands":
    r=move("Dazzling Gleam"); print(r.get("outcome"))
```

> It cannot be knocked out with one hit. One-hit KO moves cannot knock it out, either.  
> By putting pressure on the opposing Pokémon, it raises their PP usage.  
> Contact with the Pokémon may inflict poison, sleep, or paralysis on its attacker.  
> Dojo, switch out!  
> The opposing Scrafty used Payback!  
> It’s not very effective...  
> The opposing Scrafty is paralyzed!  
> It may be unable to move!  
> Morel used Dazzling Gleam!  
> It’s super effective!  
> The opposing Scrafty fainted!  
> Your Pokémon gained Exp. Points!  
> You defeated the Team Yell Grunt!  
> I lost! My leg pain’s back, so it’s a double shock!  
> You got 3,360 for winning!  

### Turn 1726 · 12:18:31

Scrafty fell in one hit. I'll finish the Grunt's dialogue and keep going east.

```python
wait(40)
for k in range(2):
    r=scene(); print(r.get("outcome"), r.get("log"))
    if r.get("outcome")=="battle": break
    wait(40)
if r.get("outcome")!="battle":
    last=None
    for i in range(6):
        w=walk("east",distance=4000,center=False); print(w.get("outcome"),w.get("closest"))
        s=screen()
        if s.get("text") or w.get("outcome") not in("approaching motion","arrived","partway"):
            wait(40)
            r=scene(); print(r.get("outcome"), r.get("log"))
            if r.get("outcome")=="battle": break
            if w.get("closest")==last: break
        last=w.get("closest")
if r.get("outcome")=="battle": print(battle_wait().get("outcome"))
film()
```

> the pain, so you should praise me for that!  
> better get outta here.  

### Turn 1727 · 12:18:44

The Grunts have left, and there's an item ball on the way, so I'll grab it and then carry on east.

```python
g=follow(241,204,421,184,talk=True); print(g.get("outcome"), g.get("closest"))
wait(25)
r=scene(); print(r.get("outcome"), r.get("log"))
w=walk("east",distance=4000,center=False); print(w.get("outcome"),w.get("closest"))
r=scene(); print(r.get("outcome"), r.get("log"))
if r.get("outcome")!="battle":
    w=walk("east",distance=4000,center=False); print(w.get("outcome"),w.get("closest"))
    r=scene(); print(r.get("outcome"), r.get("log"))
if r.get("outcome")=="battle": print(battle_wait().get("outcome"))
film()
```

### Turn 1728 · 12:18:58

I overran the item and will leave it. Another Mime blocks the street, but there's a dark alley just to the left, so I'll head into that.

```python
g=follow(342,184,226,168,talk=True); print(g.get("outcome"), g.get("closest"))
r=scene(); print(r.get("outcome"), r.get("log"))
if r.get("outcome")!="battle":
    w=walk("north",distance=1500,center=False); print(w.get("outcome"),w.get("closest"))
    r=scene(); print(r.get("outcome"), r.get("log"))
if r.get("outcome")=="battle": print(battle_wait().get("outcome"))
film()
```

### Turn 1729 · 12:19:07

The alley is at about x 14543, so I'll go into it directly, and try the Mime if it's a dead end.

```python
stick(1,0,8)
g=go(14543,2540); print(g.get("outcome"), g.get("state"))
stick(0,1,45)
print(screen())
r=scene(); print(r.get("outcome"), r.get("log"))
if r.get("outcome")!="battle" and screen().get("pos",[0,0,0])[2]>2400:
    press("A"); r=scene(); print(r.get("outcome"), r.get("log"))
if r.get("outcome")!="battle" and screen().get("pos",[0,0,0])[2]>2400:
    g=go(14905,2690); stick(1,0,10); press("A"); r=scene(); print(r.get("outcome"), r.get("log"))
if r.get("outcome")=="battle": print(battle_wait().get("outcome"))
film()
```

> There’s some kind of invisible wall!  
> You can’t get through, no matter how you try!  

### Turn 1730 · 12:19:28

The Mime still won't move, so something must trigger it. I'll check the shutters here, then go back for the item ball I ran past.

```python
def act(x,z):
    g=go(x,z); stick(0,1,12); press("A"); r=scene(); print(x, g.get("outcome"), r.get("outcome"), r.get("log"))
    return r.get("outcome")=="battle" or bool(r.get("log"))
hit=False
for x in (14790,14650,14330,14150,13950):
    if act(x,2545): hit=True; break
if not hit:
    g=go(11800,2640); stick(-1,0,12); press("A"); r=scene(); print(r.get("outcome"), r.get("log"), g.get("outcome"))
if r.get("outcome")=="battle" if not hit else False: print(battle_wait().get("outcome"))
film()
```

> The HP of your Pokémon not lookin’ so good?  
> pop star would be jealous of those moves.  
> Were you surprised? Oi, be surprised, you!  
> win this battle!  

### Turn 1731 · 12:19:47

That was the trigger. Two Grunts jumped out, so I'll see what they send.

```python
r=battle_wait(); print(r.get("outcome"))
print(screen())
```

> You are challenged by the Team Yell Grunt!  
> The Team Yell Grunt sent out Weavile!  
> I know you can do it!  
> The opposing Weavile is exerting its pressure!  

### Turn 1732 · 12:20:05

Weavile is Dark/Ice, so Brick Break is 4x and should knock it out.

```python
r=move("Brick Break"); print(r.get("outcome"))
if r.get("outcome")=="field":
    q=scene(); print(q.get("outcome"), q.get("log"))
```

> The opposing Weavile used Metal Claw!  
> Dojo used Brick Break!  
> It’s super effective!  
> The opposing Weavile fainted!  
> Your Pokémon gained Exp. Points!  
> Clay grew to Lv. 43!  
> You defeated the Team Yell Grunt!  
> Huh? Seriously? You’ve gotta be kiddin’...  
> It’s over already? Wha—?!  
> You got 3,440 for winning!  
> Clay is evolving!  

### Turn 1733 · 12:20:51

Clay is evolving into Golurk. I'll let it finish and stop if a new move is offered.

```python
wait(300)
r=scene(); print(r.get("outcome"), r.get("log"))
s=screen()
if "No. " in str(s.get("text")):
    press("A"); wait(60)
    r=scene(); print(r.get("outcome"), r.get("log"))
print(screen())
```

> Artillery platforms built into the walls of ancient castles served as perches from which Golurk could fire energy beams.  
> my backflip skills...  
> you from now on.  

### Turn 1734 · 12:21:31

Clay is a Golurk now and the Mime is moving off, so I'll walk on east.

```python
w=walk("east",distance=5000,center=False); print(w.get("outcome"),w.get("closest"))
r=scene(); print(r.get("outcome"), r.get("log"))
if r.get("outcome")!="battle":
    w=walk("east",distance=5000,center=False); print(w.get("outcome"),w.get("closest"))
    r=scene(); print(r.get("outcome"), r.get("log"))
if r.get("outcome")=="battle": print(battle_wait().get("outcome"))
film()
```

> cool secret hangout!  
> whatever it takes to win!  
> disguise ready!  
> The Team Yell Grunt sent out Liepard!  
> Gym Trainer Joshua sent out Drapion!  
> Go! Dojo and Talon!  
> Talon is exerting its pressure!  

### Turn 1735 · 12:22:24

It's a double battle, and both opponents could aim at Dojo, who is on 80/122. I'll use a Hyper Potion to put Dojo at full with Sturdy active again, then choose Talon's move.

```python
r=use_item("Hyper Potion","Dojo"); print(r)
print(screen())
```

> A spray-type medicine for treating wounds. It can be used to restore 20 HP to a single Pokémon.  
> A medicine that can be used to revive a single Pokémon that has fainted. It also restores half of the Pokémon’s max HP.  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> A spray-type medicine for treating burns. It can be used to heal a single Pokémon suffering from a burn.  
> A spray-type medicine for treating poisoning. It can be used to lift the effects of being poisoned from a single Pokémon.  
> A spray-type medicine to wake the sleeping. It can be used to rouse a single Pokémon from the clutches of sleep.  
> A spray-type medicine for treating paralysis. It can be used to free a single Pokémon that has been paralyzed.  
> A spray-type medicine for treating wounds. It can be used to restore 120 HP to a single Pokémon.  
> Which Pokémon will you use it on?  

### Turn 1736 · 12:22:46

The potion is queued and it's Talon's turn to choose. I'll use Drill Peck and see how the target choice looks.

```python
r=move("Drill Peck"); print(r.get("outcome")); print(screen())
```

### Turn 1737 · 12:22:52

The cursor is on Drapion and I want the frailer Liepard, so I'll move right, confirm the target and watch the turn.

```python
press("RIGHT"); wait(8); s=screen(); print(s.get("cursor"))
if s.get("cursor") and s["cursor"][1]>900 and s["cursor"][2]<450:
    press("A"); wait(20)
    r=battle_wait(); print(r.get("outcome"))
    print(screen())
```

> You used a Hyper Potion.  
> Dojo had its HP restored.  
> The opposing Liepard used Taunt!  
> Dojo fell for the taunt!  
> The opposing Drapion used Toxic Spikes!  
> around your team!  
> Talon used Drill Peck!  

### Turn 1738 · 12:23:29

Dojo is back at full. Dojo will finish Liepard while Talon starts on Drapion.

```python
r=move("Brick Break"); print(r.get("outcome"))
s=screen(); print(s.get("cursor"))
def target(right):
    c=screen().get("cursor")
    if c and right and c[1]<900: press("RIGHT"); wait(8)
    if c and not right and c[1]>900: press("LEFT"); wait(8)
    c=screen().get("cursor"); print(c)
    if c and ((c[1]>900)==right) and c[2]<450:
        press("A"); wait(25); return True
    return False
if r.get("outcome")=="choice" and target(True):
    print(screen().get("text"))
    r=move("Drill Peck"); print(r.get("outcome"))
    if r.get("outcome")=="choice" and target(False):
        r=battle_wait(); print(r.get("outcome")); print(screen())
```

> The opposing Liepard used Hone Claws!  
> The opposing Liepard’s Attack rose!  
> The opposing Liepard’s accuracy rose!  
> Dojo used Brick Break!  
> It’s super effective!  
> The opposing Liepard fainted!  
> Your Pokémon gained Exp. Points!  
> Dojo grew to Lv. 44!  
> The opposing Drapion used Bug Bite!  
> It’s not very effective...  
> Talon used Drill Peck!  

### Turn 1739 · 12:24:35

Only Drapion is left, at 63%. Both will attack it, with a target check in case one still appears.

```python
def conf():
    s=screen(); t=str(s.get("text")); c=s.get("cursor")
    print(c)
    if "Drapion" in t and "Claude" in t:
        if c and c[1]>900: press("LEFT"); wait(8)
        c=screen().get("cursor")
        if c and c[1]<900 and c[2]<450: press("A"); wait(25)
r=move("Brick Break"); print(r.get("outcome"))
if r.get("outcome")=="choice": conf()
s=screen()
if "Back" in str(s.get("text")) or "Fight" in str(s.get("text")):
    r=move("Drill Peck"); print(r.get("outcome"))
    if r.get("outcome")=="choice": conf(); r=battle_wait(); print(r.get("outcome"))
print(screen())
```

> Dojo used Brick Break!  
> The opposing Drapion used Poison Fang!  
> Talon used Drill Peck!  
> The opposing Drapion fainted!  
> Your Pokémon gained Exp. Points!  
> Morel grew to Lv. 43!  
> You defeated the Team Yell Grunt and Gym Trainer Joshua!  
> It would’ve been better if you’d just lost to us...  
> beaten as a Gym Trainer?  
> You got 7,568 for winning!  

### Turn 1740 · 12:25:34

Both are beaten and the Gym Leader is next. I'll finish the dialogue, top up Dojo and Morel, and put Morel in front, since Piers should lead with Scrafty.

```python
r=scene(); print(r.get("outcome"), r.get("log"))
u=use_item("Super Potion","Dojo"); print(u.get("outcome"),u.get("used"),u.get("reason"))
u=use_item("Super Potion","Morel"); print(u.get("outcome"),u.get("used"),u.get("reason"))
w=swap("Dojo","Morel"); print(w)
print(party())
```

> he’s really strong. Got that?  
> my disguise on, right? I sure hope so...  
> Challenge the Gym based in Spikemuth!  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> Which Pokémon will you use it on?  
> Which Pokémon do you want to swap with?  

### Turn 1741 · 12:27:03

I save by hand here with Morel in front and the team healed, then continue east toward the stage.

```python
press("X")
wait(25)
press("R")
wait(45)
print(screen().get("text"))
press("A")
wait(130)
print(screen().get("text"))
r=walk("east",distance=6000)
print(r.get("outcome"),r.get("pos"))
print(screen())
```

> Challenge the Gym based in Spikemuth!  
> Now saving your Pokémon adventure... Don’t turn off the power.  
> You saved your progress!  

### Turn 1742 · 12:27:19

The save went through, and the figure on the right looks like Marnie, so I continue east and follow whatever scene starts.

```python
for i in range(4):
    r=walk("east",distance=4000)
    print(r.get("outcome"),r.get("state",{}).get("pos"))
    s=screen()
    if s.get("text") or r.get("outcome") not in ("approaching motion","blocked","arrived","partway"):
        break
s=scene()
print(s.get("outcome"),s.get("log"))
print(screen())
```

> Uh... I’m really sorry!  
> locked down the city for my sake...  
> Spikemuth just keeps gettin’ worse and worse.  
> And all Piers says is “Don’t worry”...  
> Team Yell and sabotage the other challengers.  
> make it to the Champion Cup!  
> That’s no way to help someone at all!  
> preparations, or whatever.  
> Go on in and face the Gym Leader!  

### Turn 1743 · 12:27:49

Marnie sends me on to the Gym Leader, so I walk east to the stage and stop at any dialogue.

```python
wait(40)
for i in range(8):
    r=walk("east",distance=8000)
    st=r.get("state",{})
    print(r.get("outcome"),r.get("trail",[None])[-1],st.get("text"))
    s=screen()
    print(s.get("pos"),s.get("place"),s.get("text"))
    if s.get("text"):
        break
film()
```

### Turn 1744 · 12:27:59

The Gym Leader's scene has started, so I follow it into the battle.

```python
for i in range(4):
    s=scene()
    print(s.get("outcome"),s.get("log"))
    if s.get("outcome")!="quiet": break
    wait(60)
b=battle_wait()
print(b.get("outcome"))
print(screen())
```

### Turn 1745 · 12:28:11

Piers is singing, so I wait out the rest of the scene.

```python
s=scene()
print(s.get("outcome"),s.get("log"))
s=wait(300)
```

> So you’re finally here, huh?  
> See, I’m...I’m really not a great Gym Leader.  
> about the city bein’ shut up.  
> Dynamax our Pokémon, but well...  
> I still hope you enjoy the battle.  

### Turn 1746 · 12:28:41

The cutscene is still running with no text, so I follow it into the battle.

```python
b=battle_wait()
print(b.get("outcome"))
b=battle_wait()
print(b.get("outcome"))
m=moves()
```

> Piers, the Dark-type user!  

### Turn 1747 · 12:28:49

Piers is introducing himself, so I turn the pages and open the move list once the battle begins.

```python
s=scene()
print(s.get("outcome"),s.get("log"))
for i in range(3):
    b=battle_wait()
    print(b.get("outcome"))
    if b.get("outcome") not in ("quiet","field"): break
m=moves()
print(m)
```

> Piers, the Dark-type user!  
> know you’ll lose?  
> Then this song’s for you, foolish Trainer!  
> Get ready for a mosh pit with me and my party!  
> Spikemuth, it’s time to rock!  
> You are challenged by Gym Leader Piers!  
> Gym Leader Piers sent out Scrafty!  
> I know you can do it!  
> Scrafty! Intimidate the opponent!  
> Morel’s Attack fell!  

### Turn 1748 · 12:29:25

Scrafty is out as expected, and Dazzling Gleam hits it for 4x.

```python
r=move("Dazzling Gleam")
print(r)
```

> The opposing Scrafty used Fake Out!  
> The opposing Scrafty fell asleep!  
> Morel flinched and couldn’t move!  

### Turn 1749 · 12:29:41

Effect Spore put Scrafty to sleep, so Dazzling Gleam should land freely now.

```python
r=move("Dazzling Gleam")
print(r.get("outcome"))
```

> The opposing Scrafty is fast asleep.  
> Morel used Dazzling Gleam!  
> It’s super effective!  
> The opposing Scrafty fainted!  
> Your Pokémon gained Exp. Points!  
> Gym Leader Piers is about to send out Malamar.  

### Turn 1750 · 12:30:05

Dazzling Gleam knocked Scrafty out in one hit. Morel stays in against Malamar, since it takes 2x from Dazzling Gleam as well.

```python
press("A")
wait(30)
b=battle_wait()
print(b.get("outcome"),screen().get("text"))
p=pick("Keep current Pokémon")
print(p.get("outcome"))
b=battle_wait()
print(b.get("outcome"))
r=move("Dazzling Gleam")
print(r.get("outcome"))
```

> Gym Leader Piers is about to send out Malamar.  
> Will you switch your Pokémon?  
> Gym Leader Piers sent out Malamar!  
> The opposing Malamar used Psycho Cut!  
> Morel used Dazzling Gleam!  
> It’s super effective!  

### Turn 1751 · 12:30:48

Psycho Cut did 49 and Morel has 48 left against a faster Malamar, so I switch to Talon, whose Steel typing resists it, and finish with Drill Peck.

```python
pick("Pokémon")
wait(45)
for i in range(6):
    c=screen().get("cursor")
    if c and "Talon" in str(c[0]): break
    press("DOWN")
    wait(8)
print(screen().get("cursor"))
if "Talon" in str(screen().get("cursor")):
    press("A")
    wait(25)
    pick("Swap Pokémon")
    b=battle_wait()
    print(b.get("outcome"),screen().get("text"),screen().get("hp_bar_percent"))
```

> Contact with the Pokémon may inflict poison, sleep, or paralysis on its attacker.  
> By putting pressure on the opposing Pokémon, it raises their PP usage.  
> Good job, Morel!  
> Go for it, Talon!  
> Talon is exerting its pressure!  
> The opposing Malamar used Psycho Cut!  
> It’s not very effective...  

### Turn 1752 · 12:31:19

Talon took only 18, so Drill Peck goes for the last third of Malamar's HP.

```python
r=move("Drill Peck")
print(r.get("outcome"),screen().get("text"),screen().get("hp_bar_percent"))
```

> The opposing Malamar used Foul Play!  
> Talon used Drill Peck!  

### Turn 1753 · 12:31:40

Malamar has a sliver left but moves first, and a critical Foul Play could take all 70 of Talon's HP. I heal with a Hyper Potion this turn and finish it the next.

```python
r=use_item("Hyper Potion","Talon")
print(r.get("outcome"),r.get("messages"))
s=screen()
print(s.get("text"),s.get("hp_bar_percent"))
if r.get("outcome")=="commands" and s.get("hp_bar_percent",{}).get("own",0)>58:
    r=move("Drill Peck")
    print(r.get("outcome"))
```

> A spray-type medicine for treating wounds. It can be used to restore 20 HP to a single Pokémon.  
> A medicine that can be used to revive a single Pokémon that has fainted. It also restores half of the Pokémon’s max HP.  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> A spray-type medicine for treating burns. It can be used to heal a single Pokémon suffering from a burn.  
> A spray-type medicine for treating poisoning. It can be used to lift the effects of being poisoned from a single Pokémon.  
> A spray-type medicine to wake the sleeping. It can be used to rouse a single Pokémon from the clutches of sleep.  
> A spray-type medicine for treating paralysis. It can be used to free a single Pokémon that has been paralyzed.  
> A spray-type medicine for treating wounds. It can be used to restore 120 HP to a single Pokémon.  
> Which Pokémon will you use it on?  
> You used a Hyper Potion.  
> Talon had its HP restored.  
> The opposing Malamar used Foul Play!  
> Talon used Drill Peck!  
> The opposing Malamar fainted!  
> Your Pokémon gained Exp. Points!  
> Talon grew to Lv. 45!  
> Gym Leader Piers is about to send out Obstagoon.  

### Turn 1754 · 12:32:47

Malamar is down. Dojo comes in at full HP with Sturdy, and Brick Break is 4x on Obstagoon.

```python
press("A")
wait(30)
b=battle_wait()
p=pick("Switch Pokémon")
wait(45)
for i in range(6):
    c=screen().get("cursor")
    if c and "Dojo" in str(c[0]): break
    press("DOWN")
    wait(12)
c=screen().get("cursor")
print(c)
if "Dojo" in str(c):
    press("A")
    wait(25)
    pick("Swap Pokémon")
    b=battle_wait()
    print(b.get("outcome"),screen().get("text"))
    r=move("Brick Break")
    print(r.get("outcome"))
```

> Gym Leader Piers is about to send out Obstagoon.  
> Will you switch your Pokémon?  
> By putting pressure on the opposing Pokémon, it raises their PP usage.  
> Contact with the Pokémon may inflict poison, sleep, or paralysis on its attacker.  
> It cannot be knocked out with one hit. One-hit KO moves cannot knock it out, either.  
> Talon, switch out!  
> Gym Leader Piers sent out Obstagoon!  
> Time to meet another member of my crew!  
> Face the proud, high roar of my Obstagoon!  
> The opposing Obstagoon used Obstruct!  
> The opposing Obstagoon protected itself!  
> Dojo used Brick Break!  
> Dojo’s Defense harshly fell!  

### Turn 1755 · 12:33:46

Obstruct blocked the hit and lowered Dojo's Defense. At full HP Sturdy keeps Dojo standing through any single hit, so I use Brick Break again.

```python
r=move("Brick Break")
print(r.get("outcome"),screen().get("text"),screen().get("hp_bar_percent"))
```

> Dojo used Brick Break!  
> It’s super effective!  
> The opposing Obstagoon used Counter!  
> Dojo endured the hit!  

### Turn 1756 · 12:34:14

Counter took Dojo to 1 HP, saved by Sturdy, and Obstagoon is at 26%. Dojo comes out now for Ember, who is healthy, fast and has Double Kick for 4x.

```python
pick("Pokémon")
wait(45)
for i in range(7):
    c=screen().get("cursor")
    if c and "Ember" in str(c[0]): break
    press("DOWN")
    wait(12)
c=screen().get("cursor")
if "Ember" in str(c):
    press("A")
    wait(25)
    pick("Swap Pokémon")
    b=battle_wait()
    print(b.get("outcome"),screen().get("text"),screen().get("hp_bar_percent"))
```

> It cannot be knocked out with one hit. One-hit KO moves cannot knock it out, either.  
> Contact with the Pokémon may inflict poison, sleep, or paralysis on its attacker.  
> By putting pressure on the opposing Pokémon, it raises their PP usage.  
> Powers up Fire-type moves when the Pokémon’s HP is low.  
> Good job, Dojo!  
> Just a little more! Hang in there, Ember!  
> The opposing Obstagoon used Shadow Claw!  

### Turn 1757 · 12:34:49

Shadow Claw took just 26 from Ember. Double Kick should finish Obstagoon before it moves.

```python
r=move("Double Kick")
print(r.get("outcome"),screen().get("text"),screen().get("hp_bar_percent"))
```

> The opposing Obstagoon used Obstruct!  
> The opposing Obstagoon protected itself!  
> Ember used Double Kick!  
> Ember’s Defense harshly fell!  

### Turn 1758 · 12:35:13

Obstruct again, and it rarely works twice running. Even with Defense lowered, Ember survives a critical Shadow Claw at 112 HP, so I repeat Double Kick.

```python
r=move("Double Kick")
print(r.get("outcome"),screen().get("text"),screen().get("hp_bar_percent"))
```

> Ember used Double Kick!  
> It’s super effective!  
> The Pokémon was hit 2 times!  
> The opposing Obstagoon fainted!  
> Your Pokémon gained Exp. Points!  

### Turn 1759 · 12:35:43

Obstagoon is down. I open the switch list to read Buoy's moves before deciding who faces the last Pokémon, because Ember's Defense is still lowered.

```python
b=battle_wait()
print(b.get("outcome"),screen().get("text"))
press("A")
wait(30)
b=battle_wait()
s=screen()
print(b.get("outcome"),s.get("text"))
if "Switch Pokémon" in str(s.get("text")):
    pick("Switch Pokémon")
    wait(45)
    for i in range(7):
        c=screen().get("cursor")
        if c and "Buoy" in str(c[0]): break
        press("DOWN")
        wait(12)
    print([t[0] for t in screen().get("text")])
```

> Your Pokémon gained Exp. Points!  
> Ember grew to Lv. 46!  
> the move Bounce.  
> replaced with Bounce?  

### Turn 1760 · 12:36:00

Bounce beats Headbutt: it adds Flying coverage and becomes a speed-raising Max Move under Dynamax. I teach it, then look at the switch list.

```python
pick("Forget an old move")
wait(40)
p=pick("Headbutt")
print(p.get("outcome"))
wait(20)
p=pick("Yes")
print(p.get("outcome"))
wait(30)
b=battle_wait()
print(b.get("outcome"),screen().get("text"))
```

> replaced with Bounce?  
> Cloaking itself in flame, the user attacks the target. Then, building up more power, the user raises its Speed stat.  
> The target is quickly kicked twice in succession using both feet.  
> The user sticks out its head and attacks by charging straight into the target. This may also make the target flinch.  
> and learn Bounce?  
> Ember forgot Headbutt!  
> And it learned Bounce instead!  
> Dojo grew to Lv. 45!  
> the move Endure.  
> replaced with Endure?  

### Turn 1761 · 12:36:35

Dojo doesn't need Endure. I keep its moves and go on to the switch prompt for Piers's last Pokémon.

```python
p=pick("Keep old moves")
wait(30)
b=battle_wait()
s=screen()
print(b.get("outcome"),[t[0] for t in s.get("text",[])])
if "Yes" in str(s.get("text")) and "Endure" in str(s.get("text")):
    pick("Yes")
    wait(30)
    b=battle_wait()
    s=screen()
    print(b.get("outcome"),[t[0] for t in s.get("text",[])])
```

> replaced with Endure?  
> Gym Leader Piers is about to send out Skuntank.  

### Turn 1762 · 12:36:46

Skuntank is last. I open the switch list and read Buoy's moves without confirming anything yet.

```python
press("A")
wait(30)
b=battle_wait()
pick("Switch Pokémon")
wait(45)
for i in range(7):
    c=screen().get("cursor")
    if c and "Buoy" in str(c[0]): break
    press("DOWN")
    wait(12)
print([t[0] for t in screen().get("text",[])],screen().get("cursor"))
```

> Gym Leader Piers is about to send out Skuntank.  
> Will you switch your Pokémon?  
> Powers up Fire-type moves when the Pokémon’s HP is low.  
> Contact with the Pokémon may inflict poison, sleep, or paralysis on its attacker.  
> By putting pressure on the opposing Pokémon, it raises their PP usage.  
> It cannot be knocked out with one hit. One-hit KO moves cannot knock it out, either.  
> The Pokémon is oblivious, and that keeps it from being infatuated or falling for taunts.  

### Turn 1763 · 12:37:16

Buoy has 204 HP and Body Slam. It takes the first hits and chips Skuntank, and coming in through Buoy also clears Ember's lowered Defense for a later Pyro Ball.

```python
press("A")
wait(25)
pick("Swap Pokémon")
b=battle_wait()
print(b.get("outcome"),screen().get("text"))
r=move("Body Slam")
print(r.get("outcome"),screen().get("text"),screen().get("hp_bar_percent"))
```

> The Pokémon is oblivious, and that keeps it from being infatuated or falling for taunts.  
> Ember, switch out!  
> I don’t do encores, get it? Not songs...  
> Not moves... Not Pokémon!  
> Gym Leader Piers sent out Skuntank!  
> Skuntank! Use your Sucker Punch and Toxic!  
> The opposing Skuntank used Sucker Punch!  
> Buoy used Body Slam!  
> The opposing Skuntank is paralyzed!  
> It may be unable to move!  

### Turn 1764 · 12:38:12

Sucker Punch took 79 from Buoy, but Body Slam paralyzed Skuntank and left it at 76%. Sucker Punch fails against a switch, so Ember returns now with normal Defense and follows with Pyro Ball if its HP is safe.

```python
pick("Pokémon")
wait(45)
for i in range(7):
    c=screen().get("cursor")
    if c and "Ember" in str(c[0]): break
    press("DOWN")
    wait(12)
c=screen().get("cursor")
if "Ember" in str(c):
    press("A")
    wait(25)
    pick("Swap Pokémon")
    b=battle_wait()
    s=screen()
    print(b.get("outcome"),s.get("text"),s.get("hp_bar_percent"))
    if b.get("outcome")=="commands" and s.get("hp_bar_percent",{}).get("own",0)>62:
        r=move("Pyro Ball")
        print(r.get("outcome"),screen().get("text"),screen().get("hp_bar_percent"))
```

> The Pokémon is oblivious, and that keeps it from being infatuated or falling for taunts.  
> Contact with the Pokémon may inflict poison, sleep, or paralysis on its attacker.  
> By putting pressure on the opposing Pokémon, it raises their PP usage.  
> It cannot be knocked out with one hit. One-hit KO moves cannot knock it out, either.  
> Powers up Fire-type moves when the Pokémon’s HP is low.  
> You’re in charge, Ember!  
> The opposing Skuntank is paralyzed!  
> Ember used Pyro Ball!  
> The opposing Skuntank fainted!  
> Your Pokémon gained Exp. Points!  
> Buoy grew to Lv. 44!  
> Clay grew to Lv. 44!  
> You defeated Gym Leader Piers!  
> for a battle again some time...  
> You got 7,360 for winning!  

**Dark Badge**

