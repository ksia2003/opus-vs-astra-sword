# Claude Opus 5.6: after the Fighting Badge

### Turn 1191 · 08:47:09

I'll follow the badge ceremony through.

```python
advance()
for i in range(12):
    r=scene()
    print(r.get("outcome"),(r.get("log") or [])[-1:])
    s=screen()
    if s.get("cursor") and not s.get("next_page"): break
    if r.get("outcome") in ("field","choice"): break
    wait(60)
```

> Thank you for the battle.  
> Facing you gave me all the explanation I needed.  
> Battling against you and your team...  
> I hadn’t expected it, but it made my heart dance.  
> It’s good to be unshakable in the face of battle.  
> But it’s good to be moved by battle, as well.  
> Thank you again.  
> Take the Fighting Badge.  

### Turn 1192 · 08:47:36

That's the Fighting Badge. I'll go on through the rest of the scene until I'm back in the field.

```python
advance()
for i in range(8):
    try:
        r=scene()
    except Exception as e:
        print(str(e)); break
    print(r.get("outcome"),(r.get("log") or [])[-2:])
    s=screen()
    if s.get("place") not in (None,"unknown"): break
    if s.get("cursor") and not s.get("next_page"): break
    wait(60)
```

> You can now catch Pokémon of up to Lv. 40!  
> and have many more matches in the future.  
> will nourish your spirit.  
> Congratulations on defeating Leader Bea!  
> Please take this TM to remember your victory by!  
> This attack move’s power is doubled if the user has been hurt by the opponent in the same turn.  

### Turn 1193 · 08:47:59

The TM box needs an A press, and after that the receptionist may have more to say.

```python
press("A"); wait(30)
for i in range(6):
    r=scene()
    print(r.get("outcome"),(r.get("log") or [])[-3:])
    if r.get("outcome")=="item":
        press("A"); wait(30); continue
    if r.get("outcome")=="field": break
    s=screen()
    if s.get("cursor") and not s.get("next_page"): break
    wait(45)
```

> This attack move’s power is doubled if the user has been hurt by the opponent in the same turn.  
> as well, as a souvenir.  
> The Fighting Badge suits you, Claude.  
> I hope you’ll carry on just as you’ve been doing!  

### Strategy time · 08:50:11

Astra is one Badge ahead and about 3h25 faster on the record, and three of those hours are my extra losses. I can't close that by rushing, so the way back is to finish, lose nobody else, and cut wasted time in menus and repeat waits. Before Opal, the biggest gains are Ember and Talon evolving, because a Steel-type Talon should be my best answer to her Fairy team.

```python
plan_write("""STANDING (after the Fighting Badge): my record 19:59:50, 4 Badges, 4 lost (Girder, Ziggy, Riff, Marina). Rival 16:34:46, 5 Badges, 1 lost, in Circhester. I am about 3h25 behind and one Badge short; 3h of that is losses. Finishing comes first; no more losses, then less wasted time.

LESSONS SO FAR
- Continue a move loop only if own HP is above 1.5x the biggest hit seen in this battle. After any hit over 40 percent, stop and decide by hand.
- Against an ace, plan for a critical hit = 1.5x the normal hit, plus chip damage. Trapping moves stop switching.
- Bea's Machamp: Max Airstream from Sage did 52.5 percent, then finished it; its Max Strike did 107 to Dynamaxed Sage. Two super effective Max Moves beat an ace, but heal the user to full BEFORE Dynamaxing.
- Save my Dynamax for the ace. Heal on an earlier weak opponent or switch at the free prompt.
- Underleveled Pokemon do not lead against trainers.

NOW (Stow-on-Side stadium lobby, team fully healed at the last reading)
- Leave the stadium, save by hand. Follow the story: scene with Bede at the mural in town (from memory), then Glimwood Tangle, then Ballonlea. A Hop or Bede battle is possible: keep everybody healed before walking into scenes.
- Catch limit is now Lv40. 20 Great Balls, 2 Premier Balls.
- Glimwood Tangle is a new place: one catch. First one met counts. From memory: Impidimp, Morelull, Phantump, Ponyta (Galarian, Psychic), Sinistea, Hattrem line. Save before entering. Weaken with something that cannot knock it out: Night Shade does fixed damage equal to level.
- Fight the trainers on the road for Exp if the matchup is safe.

TEAM GOALS
- Ember (Raboot Lv34) evolves at Lv35 from memory: one level. Do not cancel it.
- Talon (Corvisquire Lv35) evolves at Lv38 from memory into a Steel/Flying type, which resists Fairy. Very valuable for the 5th Gym: give Talon Exp first, take a Steel move if offered.
- Dojo (Sawk) is weak to Fairy: keep OUT of the 5th Gym. TM42 Revenge is in the Bag, no hurry.
- Sage (Noctowl Lv33): Reflect, Air Slash, Extrasensory, Uproar. Uproar locks him in for 3 turns: use only when he is safe.
- Wick (Litwick Lv32): resists Fairy, Will-O-Wisp, Night Shade. Hex has few PP. Evolves about Lv41 from memory.
- Slate (Yamask Lv34): the evolution needs a trip back to the Dusty Bowl; skip unless on the way.
- 5 Exp. Candy XS: use on Ember or Talon if just short of evolving.
- Reserves in the Box: Acorn, Truffle, Volt, Percy.

5TH GYM, OPAL (Fairy, from memory, not seen): Galarian Weezing (Poison/Fairy), Mawile (Steel/Fairy), Togekiss (Fairy/Flying), Alcremie (Gigantamax), about Lv36 to 38.
- Quiz answers from memory: Gym Trainers: Fairy is weak to Poison and Steel; the previous trainer's name is Annette; breakfast is omelets. Opal: nickname the wizard, favourite colour purple, age 16. Right answers raise my stats, wrong ones lower them.
- Mawile: Ember's Fire. Alcremie: Talon with a Steel move if evolved, else Ember or Wick; my Dynamax goes here. Weezing: Sage's Extrasensory. Togekiss: watch its Flying and Fairy hits; nobody weak to them stays in.
- Want Ember and Talon at Lv36 to 38, all healed, 20+ Super Potions, status heals. Save by hand before the pitch.

TIME
- Bundle travel, dialogue and menus. scene() returns "quiet" early: repeat after a short wait. Item boxes need press("A"), so handle outcome "item" in the loop. Think briefly in the field, longer when a Pokemon is at risk.
""")
say("Four Badges and a very happy owl over here. Save me a spot on that stage, I'm still coming!")
```

### Turn 1194 · 08:50:14

The team is fully healed, so I'll save here and then walk south out of the stadium.

```python
press("X"); wait(20); press("R"); wait(45)
s=screen(); print(s.get("text"),s.get("cursor"))
```

> Have a look around Stow-on-Side and see what it has to offer!  

### Turn 1195 · 08:50:23

I'll save and head out the south door.

```python
press("A"); wait(120)
s=screen(); print(s.get("text"),s.get("pos"))
if s.get("text"):
    press("B"); wait(40)
r=walk("south",distance=3000)
print(r.get("outcome"),r.get("pos"))
s=screen(); print(s.get("place"),s.get("exits"))
pad([[80,[0,-1]]]); wait(90)
r=scene(); print(r.get("outcome"),r.get("log"))
```

> Now saving your Pokémon adventure... Don’t turn off the power.  
> You saved your progress!  
> Have a look around Stow-on-Side and see what it has to offer!  
> Looks like my Yamper really likes you, huh?  
> You know the mural here in Stow-on-Side?  
> of the ancient art that used to be here...  
> it came from the direction of the ruins, too...  
> Let’s have a look! Come along, Yamper!  

### Turn 1196 · 08:51:06

Sonia ran off toward the ruins. I'll look at the exits and the map to find the way there.

```python
s=screen(); print(s.get("place"),s.get("exits"),s.get("candidates"))
press("X"); wait(20)
s=screen()
print(s.get("cursor"),[t for t in s["text"] if "look" in t[0] or "ruin" in t[0].lower() or "mural" in t[0].lower()])
```

> Go to see the ancient mural on the cliffside that towers over Stow-on-Side!  

### Turn 1197 · 08:51:13

The mural is on the cliffside above town, so I'll check the map to see which side the path up is on.

```python
press("PLUS"); wait(60)
s=screen(); print(s.get("text"),s.get("cursor"))
film()
```

> Go to see the ancient mural on the cliffside that towers over Stow-on-Side!  

### Turn 1198 · 08:51:21

The town map has no local detail, so I'll go back to the field and look along the stadium plaza for the way up, starting on the east side.

```python
press("B"); wait(50)
s=screen()
if s.get("text"): press("B"); wait(40)
r=walk("east",distance=3000)
print(r.get("outcome"),r.get("why"),r.get("nearest"),r.get("left"))
s=screen(); print(s.get("pos"),s.get("place"),s.get("exits"),s.get("candidates"),s.get("bubbles"))
film()
```

> Go to see the ancient mural on the cliffside that towers over Stow-on-Side!  

### Turn 1199 · 08:51:32

A signpost points east, so I'll keep going that way and read it from the pictures.

```python
for i in range(4):
    r=walk("east",distance=3000)
    print(r.get("outcome"),r.get("why"),r.get("nearest"),r.get("left"),r.get("trail",[])[-1:])
    if r.get("outcome") in ("no path","arrived","text","transition","scene changed"): break
s=screen(); print(s.get("pos"),s.get("place"),s.get("exits"),s.get("candidates"))
film()
```

### Turn 1200 · 08:51:41

The path runs up a gorge to the north, so I'll follow it through the lampposts.

```python
r=go(24400,19662); print(r.get("outcome"),r.get("why"))
for d in ("north","north","northwest","north"):
    r=walk(d,distance=4000)
    print(d,r.get("outcome"),r.get("why"),r.get("nearest"),r.get("left"),r.get("trail",[])[-1:])
    s=screen()
    if s.get("text") or not s.get("pos"): break
s=screen(); print(s.get("pos"),s.get("place"),s.get("exits"))
film()
```

### Turn 1201 · 08:51:53

The gorge continues north toward an exit, so I'll move back to the middle of the path and push on through it.

```python
start=screen().get("pos")
for t in ([24300,17600],[24390,16600],[24390,15900]):
    r=go(*t)
    print(t,r.get("outcome"),r.get("why"),r.get("nearest"),r.get("closest"))
    s=screen()
    if s.get("text"): break
s=screen(); print(s.get("pos"),s.get("place"),s.get("exits"),s.get("candidates"))
film()
```

### Turn 1202 · 08:52:01

The tool won't cross the exit itself, so I'll steer by hand up the middle of the path.

```python
pad([[25,[0.9,0.4]],[80,[0,1]]])
s=screen(); print(s.get("pos"),s.get("text"))
if not s.get("text"):
    pad([[90,[0,1]]])
    wait(60)
s=screen(); print(s.get("pos"),s.get("place"),s.get("exits"),s.get("text"))
film()
```

### Turn 1203 · 08:52:11

I've ended up in Glimwood Tangle, so the mural is somewhere else. The story still wants the mural first, so I'll turn back and look on the other side of the stadium plaza.

```python
pad([[60,[-0.9,-0.6]]]); 
s=screen(); print(s.get("pos"),s.get("place"),s.get("exits"))
wait(60)
s=screen(); print(s.get("pos"),s.get("place"),s.get("exits"))
film()
```

### Turn 1204 · 08:52:20

I'm back in Stow-on-Side, so I'll run back past the stadium and check the west side of the plaza.

```python
for t in ([23300,20500],[21600,21650],[19573,22300]):
    r=go(*t); print(t,r.get("outcome"),r.get("why"),screen().get("pos"))
r=walk("west",distance=4000)
print(r.get("outcome"),r.get("why"),r.get("nearest"),r.get("left"))
s=screen(); print(s.get("pos"),s.get("exits"),s.get("text"))
film()
```

### Turn 1205 · 08:52:37

A big staircase climbs the cliff on this side, which fits the mural. I'll go up to the landing and take the second flight.

```python
for d,dist in (("northwest",1800),("north",3000),("northeast",2500),("north",3000)):
    r=walk(d,distance=dist)
    s=screen()
    print(d,r.get("outcome"),r.get("why"),r.get("nearest"),r.get("left"),s.get("pos"),s.get("text"))
    if s.get("text"): break
film()
```

### Turn 1206 · 08:52:52

I've found the mural, and Bede is there with his Copperajah smashing it. If he battles with Psychic types as I remember, Wick in the lead with Hex suits it, so I'll follow the scene.

```python
for i in range(10):
    r=scene()
    print(r.get("outcome"),r.get("log"))
    s=screen()
    if r.get("outcome") in ("field","choice","battle","commands","item"): break
    if s.get("cursor") and not s.get("next_page"): break
    wait(60)
film()
```

> Destroy it! Destroy it all!  
> We’re going to find those Wishing Stars!  
> Wishing Stars if we want to please him!  

### Turn 1207 · 08:53:07

I have control again next to Bede, so I'll save-check the party quickly and then talk to him.

```python
p=party(); print(p.get("reason"),[(m.get("name"),m.get("hp"),m.get("max_hp")) for m in (p.get("party") or [])])
r=follow(241,215,243,182,talk=True); print(r.get("outcome"))
wait(30)
s=screen(); print(s.get("pos"),s.get("text"))
if s.get("text"):
    r=scene(); print(r.get("outcome"),r.get("log"))
```

> Go find out what has happened at the mural!  
> Wishing Stars now and get in the chairman’s favor?  
> That’s the way of things, is it?  
> I see. So you do have some cunning in you.  
> But I won’t have it!  
> I won’t allow anyone to stand in my way!  
> You are challenged by Pokémon Trainer Bede!  

### Turn 1208 · 08:53:28

The Bede battle is starting with the whole team at full HP. I'll see his first Pokémon and then use Wick's Hex if it's a Psychic type.

```python
r=battle_wait()
print(r.get("outcome"),r.get("log"))
s=screen(); print(s.get("text"))
if s.get("cursor") and s["cursor"][0]=="Fight":
    m=moves(); print(m)
```

> You are challenged by Pokémon Trainer Bede!  
> Pokémon Trainer Bede sent out Duosion!  
> I know you can do it!  

### Turn 1209 · 08:53:48

Duosion is up first. Two Hexes should finish it, which takes no longer than burning it first.

```python
r=move("Hex"); print(r.get("outcome"),r.get("hp_changes"))
```

> The opposing Duosion used Psyshock!  
> It’s super effective!  
> judge you and your team’s abilities.  

### Turn 1210 · 08:54:24

Psyshock took 57 of Wick's 75 HP and Duosion moves first, so Wick can't stay in. Ember should survive a Psyshock on the way in, then outspeed and finish Duosion with Flame Charge.

```python
r=pick("Pokémon"); wait(40)
s=screen(); print([t for t in s["text"]],s.get("cursor"))
names=["Wick","Slate","Sage","Dojo","Ember","Talon"]
ys=sorted([(t[2],t[0]) for t in s["text"] if t[0] in names])
print(ys)
i=[n for _,n in ys].index("Ember")
for k in range(i): press("DOWN")
s=screen(); print(s.get("cursor"))
```

> Contact with the Pokémon may burn the attacker.  
> The Pokémon exchanges Abilities with a Pokémon that hits it with a move that makes direct contact.  
> Keen eyes prevent other Pokémon from lowering this Pokémon’s accuracy.  
> It cannot be knocked out with one hit. One-hit KO moves cannot knock it out, either.  
> Powers up Fire-type moves when the Pokémon’s HP is low.  

### Turn 1211 · 08:54:41

The cursor is on Ember, so I'll swap him in and see what Duosion does.

```python
press("A"); wait(20)
r=pick("Swap Pokémon"); print(r.get("outcome"))
r=battle_wait(); print(r.get("outcome"))
s=screen(); print(s.get("text"),s.get("hp_bar_percent"))
if s.get("cursor") and s["cursor"][0]=="Fight":
    hp=[t[0] for t in s["text"] if "/95" in t[0]]
    print(hp)
    if hp and int(hp[0].split("/")[0])>=40:
        r=move("Flame Charge"); print(r.get("outcome"))
```

> Powers up Fire-type moves when the Pokémon’s HP is low.  
> Good job, Wick!  
> Go for it, Ember!  
> The opposing Duosion used Psybeam!  
> Ember used Flame Charge!  
> Ember’s Speed rose!  
> The opposing Duosion fainted!  
> Your Pokémon gained Exp. Points!  
> Wick grew to Lv. 33!  

### Turn 1212 · 08:55:39

Duosion is down, and Ember took 49 damage from Psybeam on the way in. Gothorita is next, so I'll use the free switch to bring in Sage, who has the best Special Defense and is at full HP.

```python
advance(); 
r=pick("Switch Pokémon"); print(r.get("outcome")); wait(40)
s=screen()
ys=sorted([(t[2],t[0]) for t in s["text"] if t[0] in ("Wick","Slate","Sage","Dojo","Ember","Talon") and t[1]<450 and t[2]<900])
print(ys,s.get("cursor"))
names=[n for _,n in ys]
k=names.index("Sage")
for _ in range(k): press("DOWN")
s=screen(); print(s.get("cursor"))
if s["cursor"][0]=="Sage":
    press("A"); wait(20)
    r=pick("Swap Pokémon"); print(r.get("outcome"))
    r=battle_wait(); print(r.get("outcome"))
```

> Pokémon Trainer Bede is about to send out Gothorita.  
> Will you switch your Pokémon?  
> Powers up Fire-type moves when the Pokémon’s HP is low.  
> The Pokémon exchanges Abilities with a Pokémon that hits it with a move that makes direct contact.  
> Keen eyes prevent other Pokémon from lowering this Pokémon’s accuracy.  
> Ember, switch out!  
> Pokémon Trainer Bede sent out Gothorita!  

### Turn 1213 · 08:56:10

Sage is in at 111/111 against Gothorita. Uproar should take about half its HP per hit, so I'll use that.

```python
r=move("Uproar"); print(r.get("outcome"))
```

> Sage used Uproar!  
> Sage caused an uproar!  
> The opposing Gothorita used Rock Tomb!  
> It’s super effective!  
> Sage’s Speed fell!  
> Sage is making an uproar!  
> A critical hit!  
> The opposing Gothorita fainted!  
> Your Pokémon gained Exp. Points!  

### Turn 1214 · 08:57:06

Gothorita fainted, but Rock Tomb with a critical hit left Sage at 39 HP. I'll take him out at the free prompt and bring in Talon at full HP for Hattrem, if Uproar lets me switch.

```python
advance()
s=screen(); print(s.get("text"),s.get("cursor"))
if s.get("cursor") and s["cursor"][0]=="Switch Pokémon":
    r=pick("Switch Pokémon"); print(r.get("outcome")); wait(40)
    s=screen()
    ys=sorted([(t[2],t[0]) for t in s["text"] if t[0] in ("Wick","Slate","Sage","Dojo","Ember","Talon") and t[1]<450 and t[2]<900])
    print(ys,s.get("cursor"))
    k=[n for _,n in ys].index("Talon")
    for _ in range(k): press("DOWN")
    s=screen(); print(s.get("cursor"))
    if s["cursor"][0]=="Talon":
        press("A"); wait(20)
        r=pick("Swap Pokémon"); print(r.get("outcome"))
        r=battle_wait(); print(r.get("outcome"))
        s=screen()
        if s.get("cursor") and s["cursor"][0]=="Fight":
            r=move("Drill Peck"); print(r.get("outcome"))
```

> Pokémon Trainer Bede is about to send out Hattrem.  
> Will you switch your Pokémon?  
> Keen eyes prevent other Pokémon from lowering this Pokémon’s accuracy.  
> The Pokémon exchanges Abilities with a Pokémon that hits it with a move that makes direct contact.  
> Powers up Fire-type moves when the Pokémon’s HP is low.  
> It cannot be knocked out with one hit. One-hit KO moves cannot knock it out, either.  
> Contact with the Pokémon may burn the attacker.  
> Sage, switch out!  
> Pokémon Trainer Bede sent out Hattrem!  
> The opposing Hattrem shuddered!  
> Talon used Drill Peck!  
> The opposing Hattrem used Psybeam!  

### Turn 1215 · 08:58:11

Drill Peck did 47% and Psybeam took 40 from Talon. Only a critical hit would threaten him at 55 HP, and a potion would just reset the same exchange, so I'll keep attacking.

```python
r=move("Drill Peck"); print(r.get("outcome"))
```

> Talon used Drill Peck!  
> A critical hit!  
> The opposing Hattrem fainted!  
> Your Pokémon gained Exp. Points!  
> Dojo grew to Lv. 33!  
> Pokémon Trainer Bede is about to send out Ponyta.  

### Turn 1216 · 08:58:50

Talon crit and Hattrem fainted. Ponyta is last, and since Talon at 55 HP should survive one hit even if it's a crit, he'll stay in for one Drill Peck and I'll reassess after that.

```python
advance()
r=pick("Keep current Pokémon"); print(r.get("outcome"))
r=battle_wait(); print(r.get("outcome"))
s=screen(); print(s.get("text"))
if s.get("cursor") and s["cursor"][0]=="Fight":
    r=move("Drill Peck"); print(r.get("outcome"))
```

> Pokémon Trainer Bede is about to send out Ponyta.  
> Will you switch your Pokémon?  
> think I’d let you keep me from everything I want?  
> Pokémon Trainer Bede sent out Ponyta!  
> The opposing Ponyta used Agility!  
> The opposing Ponyta’s Speed rose sharply!  
> Talon used Drill Peck!  

### Turn 1217 · 08:59:31

Ponyta spent its turn on Agility and is at 42.5%, so one more Drill Peck should finish it, with Talon still at 55 HP.

```python
r=move("Drill Peck"); print(r.get("outcome"))
s=screen()
if not (s.get("cursor") and s["cursor"][0]=="Fight"):
    for i in range(6):
        if s.get("cursor") and not s.get("next_page"): break
        r=scene(); print(r.get("outcome"),r.get("log"))
        if r.get("outcome") in ("choice","field","item"): break
        wait(50); s=screen()
```

> The opposing Ponyta used Agility!  
> The opposing Ponyta’s Speed rose sharply!  
> Talon used Drill Peck!  
> The opposing Ponyta fainted!  
> Your Pokémon gained Exp. Points!  
> Talon grew to Lv. 36!  
> You defeated Pokémon Trainer Bede!  
> You got 4,200 for winning!  
> But why...? How can this be?  
> How could someone like you get in my way?  
> I was the one chosen by the chairman...  
> I was the one who was to defeat the Champion...  
> the future of the Galar region!  
> to borrow Chairman Rose’s Copperajah...  
> Pokémon to destroy a historical site!  
> thousand years are at stake?!  
> It pains me to have to say this, but...  
> I am truly disappointed.  
> back when you were all alone...  
> of myself, back when I was young.  
> give you a chance at success.  
> history! You show no love toward Galar!  
> We will decide what to do with you later.  
> For now, you will return to Hammerlocke.  
> You...you must be joking, right?  
> You’re disqualifying me from the Gym Challenge?  
> But you’re the one who endorsed me!  
> possible option?!  
> Wishing Stars that you have gathered.  
> Terrible shame, all this. An absolute disaster.  
> sort of reason.  
> fair and sportsmanlike.  
> the announcer say that Bede has no family.  
> What an awful turn of events...  
> I hope the mural survived all that.  
> brought into the light for us to see...  
> What does this tell us about Galar’s legends?  
> A sword and shield?  

### Turn 1218 · 09:01:28

Bede is beaten with no losses, and Talon reached Lv36. The statue shows two Pokémon, so I'll give that answer and finish the scene.

```python
r=pick("Pokémon?"); print(r.get("outcome"))
wait(20)
for i in range(8):
    r=scene(); print(r.get("outcome"),r.get("log"))
    if r.get("outcome")=="item": press("A"); wait(30); continue
    s=screen()
    if s.get("cursor") and not s.get("next_page"): break
    if r.get("outcome")=="field": break
    wait(50)
s=screen(); print(s.get("pos"),s.get("place"))
```

> What does this tell us about Galar’s legends?  
> A sword and shield?  
> that appear to be Pokémon that stand out!  
> Anything else look interesting to you?  
> The hero...was actually two people?  
> The same as the tapestries?  

### Turn 1219 · 09:01:41

I'll answer that the hero was two people and carry on until I can move again.

```python
r=pick("The hero...was actually two people?"); print(r.get("outcome"))
wait(20)
for i in range(10):
    r=scene(); print(r.get("outcome"),r.get("log"))
    if r.get("outcome")=="item": press("A"); wait(30); continue
    s=screen()
    if s.get("cursor") and not s.get("next_page"): break
    if r.get("outcome")=="field": break
    wait(50)
s=screen(); print(s.get("pos"),s.get("place"),s.get("text"))
```

> Anything else look interesting to you?  
> The hero...was actually two people?  
> The same as the tapestries?  
> Oh, good observation!  
> us the real truth.  
> The sword is a Pokémon!  
> The shield is a Pokémon!  

### Turn 1220 · 09:01:57

Either answer moves this along, so I'll pick the sword and continue.

```python
r=pick("The sword is a Pokémon!"); print(r.get("outcome"))
wait(20)
for i in range(10):
    r=scene(); print(r.get("outcome"),(r.get("log") or [])[-4:])
    if r.get("outcome")=="item": press("A"); wait(30); continue
    s=screen()
    if s.get("cursor") and not s.get("next_page"): break
    if r.get("outcome")=="field": break
    if s.get("place") and not s.get("text") and i>0: break
    wait(50)
s=screen(); print(s.get("pos"),s.get("place"),s.get("text"))
```

> The sword is a Pokémon!  
> The shield is a Pokémon!  
> Yup! I was thinking the same thing!  
> Pokémon and treated as the same thing...  
> But then what? They just faded from history?  
> depicted in artwork?  
> Guess you’ll be headed to Ballonlea next, right?  

### Turn 1221 · 09:02:26

The mural scene is done and Ballonlea is next. Sage, Ember and Wick are hurt, and the Center is only a short detour, so I'll run down there to heal before Glimwood Tangle.

```python
r=walk_path([[16889,16800],[15984,17495],[15560,18900],[15533,20251],[16218,21028],[17862,21668],[19500,22400],[19537,24400],[19537,25250],[21600,25250],[21738,24977]],tol=200,skip=True)
print(r.get("outcome"),r.get("waypoints"))
s=screen(); print(s.get("pos"),s.get("text"),s.get("place"))
film()
```

> I can’t wait to catch more Pokémon!  
> What a match! A fantastic battle, that!  

### Turn 1222 · 09:02:50

It only stopped for passers-by. I'll go the rest of the way to the Center and heal at the nurse.

```python
r=walk_path([[19537,24400],[19537,25250],[21600,25250],[21738,24977]],tol=160,skip=True)
print(r.get("outcome"))
if r.get("outcome") not in ("arrived","complete","completed"):
    r=go(21738,24977); print(r.get("outcome"))
p=screen().get("pos"); print(p)
if abs(p[0]-21738)<200 and abs(p[2]-24977)<250:
    pad([[60,[0,1]]]); wait(90)
    s=screen(); print(s.get("pos"),s.get("place"))
    if s["pos"][0]<10000:
        pad([[70,[0,1]]]); press("A"); wait(30)
        for i in range(8):
            r=scene(); print(r.get("outcome"),r.get("log"))
            s=screen()
            if s.get("cursor") and not s.get("next_page"): break
            if r.get("outcome")=="field": break
            wait(45)
```

> Hello, and welcome to the Pokémon Center.  
> Would you like to rest your Pokémon?  

### Turn 1223 · 09:03:14

I'll say yes, let the nurse heal everyone, then put Talon in the lead, since he needs the Exp to evolve, and head out.

```python
r=pick("Yes"); print(r.get("outcome"))
wait(60)
for i in range(8):
    r=scene(); print(r.get("outcome"),r.get("log"))
    s=screen()
    if s.get("cursor") and not s.get("next_page"): break
    if not s.get("text") and i>0: break
    wait(45)
r=swap("Talon","Wick"); print(r)
pad([[80,[0,-1]]]); wait(90)
s=screen(); print(s.get("pos"),s.get("place"),s.get("text"))
```

> Hello, and welcome to the Pokémon Center.  
> Would you like to rest your Pokémon?  
> I’ll take your Pokémon for a few seconds, then.  

### Turn 1224 · 09:03:47

I finish the nurse's dialogue, put Talon in the lead and walk out of the Pokémon Center.

```python
r=scene()
print(r.get("outcome"),r.get("log"))
wait(30)
s=screen()
if s.get("text"):
    r=scene(); print(r.get("outcome"),r.get("log"))
p=party()
print(p)
names=[m.get("name") for m in p.get("party",[])]
if names and names[0]!="Talon":
    print(swap("Talon",names[0]))
pad([[80,[0,-1]]])
wait(90)
print(screen())
```

> rest of your team should be all better now!  
> We hope to see you again!  
> Wedgehurst Station now.  

### Turn 1225 · 09:03:57

The heal is done, so I put Talon in the lead, leave the Center and head for Glimwood Tangle.

```python
r=swap("Talon","Wick")
print(r)
pad([[80,[0,-1]]])
wait(90)
s=screen()
print(s.get("pos"),s.get("place"))
if s.get("place")!="Pokémon Center":
    for t in [(21600,24000),(21600,21650),(23300,20500),(24250,18300)]:
        for k in range(3):
            g=go(*t)
            print(t,g.get("outcome"),g.get("pos") or (g.get("state") or {}).get("pos"))
            if g.get("outcome") in ("arrived","reached","partway","no path"): break
```

> Find your way through Glimwood Tangle to reach Ballonlea!  
> Which Pokémon do you want to swap with?  

### Turn 1226 · 09:04:50

Talon leads and I'm in the gorge, so I push north into Glimwood Tangle and look around.

```python
pad([[90,[0,1]]])
wait(90)
s=screen()
print(s)
if not s.get("text"):
    g=walk("northeast",distance=1500)
    print(g)
film()
```

### Turn 1227 · 09:05:02

I follow the path up and to the right past the first mushrooms, nudging by stick and then using longer walks.

```python
print(pad([[50,[0.6,0.8]]]))
s=screen()
print(s)
for d in ("northeast","north","east"):
    g=walk(d,distance=2500)
    print(d,g.get("outcome"),g.get("nearest"),g.get("why"),g.get("state"))
    if (g.get("state") or {}).get("text"): break
film()
```

### Turn 1228 · 09:05:12

There's a wild alert by the grass, so I keep going east through it and take the first encounter as my one catch chance here.

```python
for d,dist in (("east",2000),("northeast",2000),("north",2000),("east",2000),("northeast",2000)):
    g=walk(d,distance=dist)
    st=g.get("state") or {}
    print(d,g.get("outcome"),g.get("left"),g.get("nearest"),g.get("why"),st.get("pos"),st.get("text"))
    if st.get("text") or st.get("pos") in ([0,0,0],[20000,0,20000]): break
s=screen()
print(s)
film()
```

### Turn 1229 · 09:05:20

The path curves left past the green mushroom, so I follow it to the reachable point at (8240,5609) and carry on north.

```python
def bad(st): return bool(st.get("text")) or st.get("pos") in ([0,0,0],[20000,0,20000])
stop=False
for k in range(4):
    g=go(8240,5609); st=g.get("state") or {}
    print(g.get("outcome"),st.get("pos"),st.get("text"))
    if bad(st): stop=True;break
    if g.get("outcome") in ("arrived","partway","no path"): break
if not stop:
    for d in ("north","northeast","north","northeast"):
        g=walk(d,distance=2500); st=g.get("state") or {}
        print(d,g.get("outcome"),g.get("left"),g.get("nearest"),g.get("why"),st.get("pos"),st.get("text"))
        if bad(st): break
print(screen())
film()
```

> people and Pokémon at once!  

### Turn 1230 · 09:05:25

A trainer couple spotted me, so I go through their dialogue into the double battle and look at the opponents.

```python
for i in range(4):
    r=scene(); print(r.get("outcome"),r.get("log"))
    if r.get("outcome")!="quiet": break
    wait(50)
print(screen())
film()
```

> people and Pokémon at once!  
> I came to ride a Galar train...  
> I wonder if meeting you will change my life.  
> You are challenged by Daring Couple Robert and Jacqueline!  

### Turn 1231 · 09:05:35

I follow the battle opening until the command screen to see which Pokémon they send out.

```python
for i in range(4):
    r=battle_wait(); print(r.get("outcome"),r.get("log") or r.get("messages"))
    if r.get("outcome")!="quiet": break
    wait(45)
print(screen())
```

> You are challenged by Daring Couple Robert and Jacqueline!  
> Rail Staff Robert sent out Ninetales!  
> Beauty Jacqueline sent out Kirlia!  
> Go! Talon and Slate!  

### Turn 1232 · 09:05:58

Ninetales threatens Slate, so Talon will use Drill Peck on Kirlia while Slate switches out for Ember, who resists Fire. First I pick Talon's move and look at the target screen.

```python
r=move("Drill Peck")
print(r.get("outcome"),r)
print(screen())
```

### Turn 1233 · 09:06:04

The cursor is on Kirlia, so I confirm and then open the Pokémon list for Slate's turn.

```python
press("A")
wait(30)
s=screen()
print(s.get("cursor"),s.get("text"))
if s.get("cursor") and s["cursor"][0]=="Fight":
    print(pick("Pokémon"))
    wait(40)
    print(screen())
```

> Keen eyes prevent other Pokémon from lowering this Pokémon’s accuracy.  

### Turn 1234 · 09:06:17

I select Ember to replace Slate this turn.

```python
for i in range(4): press("DOWN")
s=screen(); c=s.get("cursor"); print(c)
if c and c[0]=="Ember":
    press("A"); wait(20)
    print(pick("Swap Pokémon"))
    r=battle_wait(); print(r)
```

> Keen eyes prevent other Pokémon from lowering this Pokémon’s accuracy.  
> The Pokémon exchanges Abilities with a Pokémon that hits it with a move that makes direct contact.  
> It cannot be knocked out with one hit. One-hit KO moves cannot knock it out, either.  
> Powers up Fire-type moves when the Pokémon’s HP is low.  
> Slate, come back!  
> The opposing Ninetales used Incinerate!  
> It’s not very effective on Ember.  
> Talon used Drill Peck!  
> The opposing Kirlia fainted!  
> Your Pokémon gained Exp. Points!  
> Ember grew to Lv. 35!  
> Slate grew to Lv. 35!  

### Turn 1235 · 09:07:12

Kirlia fell in one hit and only Ninetales is left, so Talon uses Drill Peck and Ember uses Headbutt on it.

```python
r=move("Drill Peck"); print(r.get("outcome"),r.get("messages"))
s=screen(); c=s.get("cursor"); print(c)
if c and c[0]!="Fight":
    print([t for t in s["text"]])
if c and c[0]=="Fight":
    r=move("Headbutt"); print(r.get("outcome"),r.get("messages")); 
    s=screen(); print(s.get("cursor"),s.get("text"))
```

### Turn 1236 · 09:07:21

I move the target right to Ninetales, confirm, then do the same with Ember's Headbutt, checking the cursor each time.

```python
def target_right():
    s=screen(); c=s.get("cursor")
    if c and c[0]=="P_cursor_00" and c[1]<900:
        press("RIGHT"); wait(6); s=screen(); c=s.get("cursor")
    print("target",c)
    if c and c[0]=="P_cursor_00" and c[1]>900 and c[2]<500:
        press("A"); return True
    return False
if target_right():
    wait(30)
    s=screen(); print(s.get("cursor"))
    if s.get("cursor") and s["cursor"][0]=="Fight":
        r=move("Headbutt"); print(r.get("outcome"),r.get("messages"))
        if r.get("outcome")=="choice" and target_right():
            r=battle_wait(); print(r.get("outcome"),[p[2] for p in r.get("pages",[])])
```

> Ember used Headbutt!  
> The opposing Ninetales used Nasty Plot!  
> The opposing Ninetales’s Sp. Atk rose sharply!  
> Talon used Drill Peck!  

### Turn 1237 · 09:08:04

Ninetales has 25% left after Nasty Plot; Ember is faster and Headbutt did 33%, so I repeat both attacks to finish it.

```python
def target_right():
    s=screen(); c=s.get("cursor")
    if c and c[0]=="P_cursor_00" and c[1]<900:
        press("RIGHT"); s=screen(); c=s.get("cursor")
    if c and c[0]=="P_cursor_00" and c[1]>900 and c[2]<500:
        press("A"); return True
    print("target?",c); return False
r=move("Drill Peck")
if r.get("outcome")=="choice" and target_right():
    wait(30)
    s=screen()
    if s.get("cursor") and s["cursor"][0]=="Fight":
        r=move("Headbutt")
        if r.get("outcome")=="choice" and target_right():
            for i in range(4):
                r=battle_wait(); print(r.get("outcome"),[p[2] for p in r.get("pages",[])])
                if r.get("outcome")!="quiet": break
                wait(45)
```

> Ember used Headbutt!  
> The opposing Ninetales fainted!  
> Your Pokémon gained Exp. Points!  
> Sage grew to Lv. 34!  
> You defeated Daring Couple Robert and Jacqueline!  
> would be to ride the train.  
> actually beat...  
> You got 7,344 for winning!  
> Ember is evolving!  
> It juggles a pebble with its feet, turning it into a burning soccer ball. Its shots strike opponents hard and leave them scorched.  

### Turn 1238 · 09:09:09

Ember evolved into Cinderace, so I close the Pokédex page and see if it wants to learn a new move (Pyro Ball).

```python
press("A"); wait(45)
for i in range(4):
    r=battle_wait(); print(r.get("outcome"),[p[2] for p in r.get("pages",[])])
    if r.get("outcome")!="quiet": break
    wait(45)
    if screen().get("pos") not in ([0,0,0],None): break
print(screen())
```

> It juggles a pebble with its feet, turning it into a burning soccer ball. Its shots strike opponents hard and leave them scorched.  
> the move Pyro Ball.  
> replaced with Pyro Ball?  

### Turn 1239 · 09:09:21

Pyro Ball is a big upgrade; I drop Quick Attack for it and keep Flame Charge as a backup because Pyro Ball has few PP.

```python
print(pick("Forget an old move").get("outcome")); wait(40)
print(pick("Quick Attack").get("outcome")); wait(20)
s=screen(); print(s.get("text"),s.get("cursor"))
r=pick("Yes"); print(r.get("outcome")); wait(30)
r=advance(); print(r.get("log"))
for i in range(4):
    r=scene(); print(r.get("outcome"),r.get("log"))
    if r.get("outcome")!="quiet": break
    wait(40)
    if screen().get("place"): break
print(screen())
```

> replaced with Pyro Ball?  
> Cloaking itself in flame, the user attacks the target. Then, building up more power, the user raises its Speed stat.  
> The target is quickly kicked twice in succession using both feet.  
> The user sticks out its head and attacks by charging straight into the target. This may also make the target flinch.  
> The user lunges at the target at a speed that makes it almost invisible. This move always goes first.  
> and learn Pyro Ball?  
> Ember forgot Quick Attack!  
> And it learned Pyro Ball instead!  

### Turn 1240 · 09:09:51

Ember is now a Cinderace with Pyro Ball. I continue up the path toward the next green mushroom.

```python
def bad(st): return bool(st.get("text")) or st.get("pos") in ([0,0,0],[20000,0,20000])
stop=False
for k in range(3):
    g=go(8240,5609); st=g.get("state") or {}
    print(g.get("outcome"),st.get("pos"))
    if bad(st): stop=True;break
    if g.get("outcome") in ("arrived","partway","no path"): break
if not stop:
    for d in ("north","northwest","north","northeast","north"):
        for k in range(2):
            g=walk(d,distance=2500); st=g.get("state") or {}
            print(d,g.get("outcome"),g.get("left"),g.get("nearest"),g.get("why"),st.get("pos"))
            if bad(st): stop=True;break
            if g.get("outcome") in ("arrived","partway","no path"): break
        if stop: break
print(screen())
film()
```

### Turn 1241 · 09:10:07

That glowing trunk is already the way to Ballonlea. I still have my one catch here, so I go back to the grass by the mushroom and walk back and forth for an encounter.

```python
def st_of(g): return g.get("state") or {}
def bad(st): return bool(st.get("text")) or st.get("pos") in ([0,0,0],[20000,0,20000])
stop=False
for k in range(4):
    g=go(8250,6000); s=st_of(g); print(g.get("outcome"),s.get("pos"))
    if bad(s): stop=True;break
    if g.get("outcome") in ("arrived","partway","no path"): break
if not stop:
    for i in range(6):
        r=spin("right",120); s=screen()
        if bad(s): break
        r=pad([[25,[0,1]],[25,[0,-1]],[20,[-1,0]],[20,[1,0]]]); s=screen()
        if bad(s): break
        print(i,s.get("pos"))
print(screen())
film()
```

### Turn 1242 · 09:10:50

I was circling on the bare path beside the couple; the tall grass is down and left, so I go into it and run back and forth there.

```python
def bad(st): return bool(st.get("text")) or st.get("pos") in ([0,0,0],[20000,0,20000])
g=go(8080,6420); print(g.get("outcome"),g.get("nearest"),g.get("state",{}).get("pos"))
s=screen()
for i in range(7):
    if bad(s): break
    p=s.get("pos")
    pad([[12,[-1,0]],[12,[1,0]]]*8)
    s=screen()
    if bad(s): break
    q=s.get("pos"); print(p,q)
    if q and (abs(q[0]-8080)>200 or abs(q[2]-6420)>200):
        go(8080,6420); s=screen()
print(s)
film()
```

### Turn 1243 · 09:11:27

I was just left of the grass. The grass strip is around (8264,6250), so I run up and down there and watch for a rustle.

```python
def bad(st): return bool(st.get("text")) or st.get("pos") in ([0,0,0],[20000,0,20000])
s={}
for i in range(5):
    for t in ((8264,6321),(8220,6180)):
        g=go(*t); s=g.get("state") or {}
        print(t,g.get("outcome"),s.get("pos"))
        if bad(s): break
    if bad(s): break
    pad([[8,[0,1]],[8,[0,-1]]]*6); s=screen()
    if bad(s): break
print(screen())
film(240)
```

### Turn 1244 · 09:12:04

Shiinotic is my one Glimwood catch, so I'll weaken it with Pluck, which should leave it standing, then throw a Great Ball if Talon is still healthy.

```python
r = move("Pluck")
print(r)
s = screen()
hp = s.get("hp_bar_percent") or {}
own = hp.get("own") or 0
opp = hp.get("opponent") or 0
txt = [t[0] for t in (s.get("text") or [])]
if "Fight" in txt and own > 45 and 0 < opp < 60:
    print(use_item("Great Ball", None))
```

> Talon used Pluck!  
> It’s super effective!  
> Talon fell asleep!  
> The wild Shiinotic used Moonlight!  
> The wild Shiinotic had its HP restored.  

### Turn 1245 · 09:12:34

Talon is asleep, but this Shiinotic seems to hit weakly, so I'll keep throwing Great Balls and stop if Talon's HP drops too low.

```python
for i in range(5):
    r = use_item("Great Ball", None)
    s = screen()
    txt = [t[0] for t in (s.get("text") or [])]
    hp = s.get("hp_bar_percent") or {}
    print(i, r.get("outcome"), hp, txt[:12])
    if "Fight" not in txt or (hp.get("own") or 0) < 45:
        break
```

> A spray-type medicine for treating wounds. It can be used to restore 20 HP to a single Pokémon.  
> A medicine that can be used to revive a single Pokémon that has fainted. It also restores half of the Pokémon’s max HP.  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> A spray-type medicine for treating burns. It can be used to heal a single Pokémon suffering from a burn.  
> A spray-type medicine for treating poisoning. It can be used to lift the effects of being poisoned from a single Pokémon.  
> A spray-type medicine to wake the sleeping. It can be used to rouse a single Pokémon from the clutches of sleep.  
> A spray-type medicine for treating paralysis. It can be used to free a single Pokémon that has been paralyzed.  
> A good, high-performance Poké Ball that provides a higher success rate for catching Pokémon than a standard Poké Ball.  
> You used a Great Ball.  
> The Pokémon broke free!  
> The wild Shiinotic used Sleep Powder!  
> Talon is already asleep!  
> It appeared to be caught!  
> The wild Shiinotic used Moonlight!  
> The wild Shiinotic had its HP restored.  
> The wild Shiinotic used Strength Sap!  
> Talon’s Attack fell!  

### Turn 1246 · 09:14:32

Shiinotic isn't doing any real damage, so I'll keep throwing Great Balls.

```python
for i in range(7):
    r = use_item("Great Ball", None)
    s = screen()
    txt = [t[0] for t in (s.get("text") or [])]
    hp = s.get("hp_bar_percent") or {}
    print(i, r.get("outcome"), hp)
    if "Fight" not in txt or (hp.get("own") or 0) < 45:
        print(txt[:15])
        break
```

> A good, high-performance Poké Ball that provides a higher success rate for catching Pokémon than a standard Poké Ball.  
> You used a Great Ball.  
> The Pokémon broke free!  
> The wild Shiinotic used Giga Drain!  
> It’s not very effective...  
> The wild Shiinotic used Sleep Powder!  
> Talon is already asleep!  
> Shiinotic was caught!  
> Your Pokémon gained Exp. Points!  
> Wick grew to Lv. 34!  
> Its flickering spores lure in prey and put them to sleep. Once this Pokémon has its prey snoozing, it drains their vitality with its fingertips.  

### Turn 1247 · 09:16:07

Caught it! I'll close the Pokédex page and carry on to the nickname prompt.

```python
press("A")
wait(40)
r = battle_wait()
print(r)
s = screen()
if not s.get("keyboard") and any(t[0] == "Yes" for t in (s.get("text") or [])):
    print("choice shown")
```

> Its flickering spores lure in prey and put them to sleep. Once this Pokémon has its prey snoozing, it drains their vitality with its fingertips.  

### Turn 1248 · 09:16:16

Naming it Morel.

```python
print(pick("Yes"))
wait(60)
print(type_name("Morel"))
wait(60)
print(battle_wait())
```

> Where do you want to send Morel to?  

### Turn 1249 · 09:16:34

Morel has Sleep Powder, Giga Drain and healing moves, so it takes Slate's place in the party.

```python
print(pick("Add to your party"))
wait(50)
s = screen()
print(s)
film()
```

> Where do you want to send Morel to?  
> Please select a Pokémon to swap from your party.  

### Turn 1250 · 09:16:42

```python
press("A")
wait(60)
print(screen())
press("DOWN")
wait(15)
print(screen())
```

> Please select a Pokémon to swap from your party.  

### Turn 1251 · 09:16:50

The cursor is on Slate, so I'll confirm the swap.

```python
press("A")
wait(40)
s = screen(); print(s)
if any(t[0]=="Select" for t in (s.get("text") or [])):
    print(pick("Select")); wait(40)
print(battle_wait())
```

> and Slate will be sent to a Box.  

### Turn 1252 · 09:17:02

Talon needs waking and healing, then I'll follow the known path north toward Ballonlea.

```python
r = use_item("Awakening", "Talon"); print(r.get("used"), r.get("reason"))
r = use_item("Super Potion", "Talon"); print(r.get("used"), r.get("reason"), r.get("party"))
pts = [[8264,6321],[8228,5586],[7287,4753],[7587,4313],[7610,3176]]
for p in pts:
    ok = False
    for k in range(4):
        r = go(*p)
        s = screen()
        if s.get("text") or not s.get("place"):
            break
        if r.get("outcome") in ("arrived","reached"):
            ok = True; break
    print(p, r.get("outcome"), s.get("pos"))
    if s.get("text") or not s.get("place"):
        break
film()
```

> Find your way through Glimwood Tangle to reach Ballonlea!  
> A spray-type medicine for treating wounds. It can be used to restore 20 HP to a single Pokémon.  
> A medicine that can be used to revive a single Pokémon that has fainted. It also restores half of the Pokémon’s max HP.  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> A spray-type medicine for treating burns. It can be used to heal a single Pokémon suffering from a burn.  
> A spray-type medicine for treating poisoning. It can be used to lift the effects of being poisoned from a single Pokémon.  
> A spray-type medicine to wake the sleeping. It can be used to rouse a single Pokémon from the clutches of sleep.  
> Which Pokémon will you use it on?  

### Turn 1253 · 09:18:12

The hollow trunk is straight ahead, so I'll walk through it.

```python
pad([[150,[0,1]]])
wait(60)
s = screen(); print(s)
if s.get("place") == "Glimwood Tangle":
    pad([[120,[0,1]]]); wait(90); print(screen())
print(scene(600))
```

> Find your way through Glimwood Tangle to reach Ballonlea!  

### Turn 1254 · 09:18:22

Ballonlea! The Pokémon Center is straight ahead, so I'll go in and heal.

```python
r = walk("north", distance=4500); print(r.get("outcome"), r.get("state"))
wait(30)
s = screen(); print(s)
film(120)
```

### Turn 1255 · 09:18:37

```python
r = go(3840,9520); print(r.get("outcome"))
wait(10)
pad([[70,[0,1]]])
wait(90)
s = screen(); print(s)
film(200)
```

### Turn 1256 · 09:18:53

```python
pad([[70,[0,1]]])
wait(10)
press("A")
wait(30)
r = scene(1500); print(r)
```

> Hello, and welcome to the Pokémon Center.  
> Would you like to rest your Pokémon?  

### Turn 1257 · 09:19:02

```python
print(pick("Yes").get("outcome"))
for i in range(3):
    r = scene(1500); print(r["outcome"], r["log"])
    s = screen()
    if not s.get("text") and s.get("place"): break
    wait(30)
pad([[80,[0,-1]]])
wait(90)
print(screen())
```

> Hello, and welcome to the Pokémon Center.  
> Would you like to rest your Pokémon?  
> I’ll take your Pokémon for a few seconds, then.  
> rest of your team should be all better now!  

### Turn 1258 · 09:19:19

```python
scene(600); wait(30)
s = screen()
if s.get("text"): scene(600)
pad([[90,[0,-1]]])
wait(90)
s = screen(); print(s)
r = go(3100,9700); print(r.get("outcome"), r["state"])
r = walk("north", distance=2500); print(r)
film(400)
```

> rest of your team should be all better now!  
> We hope to see you again!  
> Wedgehurst Station now.  

### Turn 1259 · 09:19:36

```python
for k in range(4):
    r = walk("north", distance=3500)
    s = screen(); print(r.get("outcome"), s.get("pos"), r.get("trail",[])[-3:])
    if s.get("text") or r.get("outcome") in ("blocked","no path","arrived","partway"): break
film()
```

### Turn 1260 · 09:19:44

The Fairy stadium is just across the bridge, so I'll head in.

```python
r = go(3919,4650); print(r.get("outcome"), r["state"])
wait(10)
pad([[120,[0,1]]])
wait(100)
s = screen(); print(s)
film(300)
```

### Turn 1261 · 09:19:57

```python
r = scene(2000); print(r["outcome"], r["log"])
wait(45)
s = screen()
if s.get("text"): 
    r = scene(2000); print(r["outcome"], r["log"])
s = screen(); print(s)
if not s.get("text"):
    r = walk("north", distance=1500); print(r)
```

> gonna have to watch out for you, huh?  
> Look, even Morpeko is wary of you.  
> actually like Claude?  
> Ugh! We’ve already had a serious battle with him.  
> He’s an opposin’ Gym Challenger!  
> You got Marnie’s League Card!  
> You put the League Card in your album.  
> think of you as my rival from now on, OK?  
> y’know. So we’re meetin’ in the Finals.  

### Turn 1262 · 09:20:28

```python
r = walk("north", distance=1300); print(r.get("outcome"), r["state"])
wait(5); press("A"); wait(30)
r = scene(1500); print(r["outcome"], r["log"])
```

### Turn 1263 · 09:20:37

The receptionist is behind the ropes at the end of the pink carpet, so I'll go back to it.

```python
go(2417,2050)
pad([[25,[0,1]]])
wait(5)
press("A"); wait(30)
s = screen(); print(s)
if s.get("text"):
    r = scene(1500); print(r["outcome"], r["log"])
```

> Would you like to challenge our Gym?  

### Turn 1264 · 09:20:46

```python
pick("Of course!")
for i in range(8):
    r = scene(3000); print(r["outcome"], r["log"], r["state"].get("pos"), r["state"].get("place"))
    if r["outcome"] != "quiet": break
    wait(60)
    s = screen()
    if i >= 2 and not s.get("text") and s.get("pos") not in ([0,0,0],): break
film(400)
```

> Would you like to challenge our Gym?  
> It is a very serious examination.  
> That uniform looks good on you.  
> Now relax, clear your mind, and go break a leg.  
> Ah, there you are, my dear Gym Challenger.  
> Though you are really lacking in the color pink.  
> the role of Gym Leader here.  
> Oh, don’t worry. It’s simple enough.  
> answer the questions they ask along the way.  
> Think carefully before answering, though, child.  
> Pokémon will get lowered.  
> will get a stat boost.  
> magic to make things interesting.  
> Now, I want you to go all out.  
> Show me what you can do!  

### Turn 1265 · 09:21:39

```python
wait(60)
for i in range(3):
    r = walk("north", distance=2500); s = screen()
    print(r.get("outcome"), s.get("pos"), s.get("text"))
    if s.get("text") or r.get("outcome") in ("blocked","no path"): break
if s.get("text"):
    r = scene(2500); print(r["outcome"], r["log"])
film(300)
```

> Now, let the Gym mission begin!  
> Battle with all your skill!  

### Turn 1266 · 09:21:51

The person standing by the stage should start the first battle.

```python
r = follow(240,164,340,122,talk=True); print(r.get("outcome"), r.get("state"))
s = screen()
if not s.get("text"):
    pad([[60,[1,0.4]]]); s = screen()
print(s)
r = scene(2500); print(r["outcome"], r["log"])
print(screen())
film(300)
```

### Turn 1267 · 09:22:02

Facing the trainer now, so I'll talk to her.

```python
stick(1,0.2,6)
press("A"); wait(30)
r = scene(2500); print(r["outcome"], r["log"])
print(screen())
film(200)
```

> Did you need something?  
> What was the mission?  
> I’m good to go!  

### Turn 1268 · 09:22:10

This is only the Gym helper, so I'll finish talking and walk right onto the stage.

```python
pick("I’m good to go!")
r = scene(600); print(r["outcome"], r["log"])
pad([[20,[0,-1]],[90,[1,0]]])
s = screen(); print(s)
if not s.get("text"):
    pad([[90,[1,0]]]); s = screen(); print(s)
r = scene(2500); print(r["outcome"], r["log"])
film(300)
```

> Did you need something?  
> What was the mission?  
> I’m good to go!  
> In that case, good luck!  
> You are challenged by Gym Trainer Annette!  

### Turn 1269 · 09:22:34

```python
r = battle_wait(); print(r)
```

> You are challenged by Gym Trainer Annette!  
> Gym Trainer Annette sent out Spritzee!  
> I know you can do it!  

### Turn 1270 · 09:22:50

```python
r = move("Drill Peck"); print(r.get("outcome"), r["state"])
```

> Talon used Drill Peck!  
> The opposing Spritzee used Sweet Kiss!  
> Talon became confused!  

### Turn 1271 · 09:23:11

```python
for i in range(4):
    r = battle_wait(); print(r["outcome"], r["state"])
    if r["outcome"] not in ("quiet",): break
    wait(30)
```

> Do you know about Fairy type’s weaknesses?  

### Turn 1272 · 09:23:16

Both answers are correct, so I'll take the first one and attack again.

```python
print(pick("Poison type").get("outcome"))
for i in range(4):
    r = battle_wait(); print(r["outcome"], r["state"])
    if r["outcome"] != "quiet": break
    wait(30)
if r["outcome"] == "commands":
    r = move("Drill Peck"); print(r["outcome"])
```

> Do you know about Fairy type’s weaknesses?  
> is the Poison type.  
> Talon’s Attack and Sp. Atk rose!  
> Talon is confused!  
> It hurt itself in its confusion!  
> The opposing Spritzee used Echoed Voice!  

### Turn 1273 · 09:23:44

Talon is at 64 HP and the worst turn so far cost 33, so one more attack is safe.

```python
r = move("Drill Peck"); print(r.get("outcome"))
for i in range(4):
    if r["outcome"] != "quiet": break
    wait(30); r = battle_wait(); print(r["outcome"], r["state"].get("text"))
```

> Talon is confused!  
> It hurt itself in its confusion!  
> The opposing Spritzee used Draining Kiss!  
> Talon had its energy drained!  

### Turn 1274 · 09:24:11

Talon is confused and down to 25 HP, so another turn could kill him. I'll switch to Ember.

```python
pick("Pokémon"); wait(40)
for i in range(6):
    s = screen(); c = s.get("cursor")
    if c and c[0] == "Ember": break
    press("DOWN"); wait(10)
print(c)
if c and c[0] == "Ember":
    press("A"); wait(20)
    print(pick("Swap Pokémon").get("outcome"))
    r = battle_wait(); print(r["outcome"], r["state"])
    if r["outcome"] == "quiet": wait(30); r = battle_wait()
    if r["outcome"] == "commands" and (r["state"].get("hp_bar_percent") or {}).get("own",0) > 50:
        r = move("Pyro Ball"); print(r["outcome"])
```

> Keen eyes prevent other Pokémon from lowering this Pokémon’s accuracy.  
> Contact with the Pokémon may inflict poison, sleep, or paralysis on its attacker.  
> It cannot be knocked out with one hit. One-hit KO moves cannot knock it out, either.  
> Powers up Fire-type moves when the Pokémon’s HP is low.  
> You’re in charge, Ember!  
> The opposing Spritzee used Draining Kiss!  
> It’s not very effective...  
> Ember had its energy drained!  
> Ember used Pyro Ball!  
> The opposing Spritzee fainted!  
> Your Pokémon gained Exp. Points!  

### Turn 1275 · 09:25:19

Ember resists Fairy and Pyro Ball hits hard, so Ember stays in against Slurpuff.

```python
press("A"); wait(30)
s = screen(); print(s)
if any(t[0]=="No" for t in s.get("text") or []):
    print(pick("No").get("outcome"))
    r = battle_wait(); print(r["outcome"], r["state"])
elif any("switch" in t[0].lower() for t in s.get("text") or []):
    r = battle_wait(); print(r["outcome"], r["state"])
```

> Gym Trainer Annette is about to send out Slurpuff.  
> Will you switch your Pokémon?  

### Turn 1276 · 09:25:29

```python
pick("Keep current Pokémon")
r = battle_wait(); print(r["outcome"])
if r["outcome"]=="quiet": wait(30); r = battle_wait()
if r["outcome"]=="commands":
    r = move("Pyro Ball"); print(r["outcome"], r["state"].get("hp_bar_percent"))
    if r["outcome"]=="commands" and r["state"]["hp_bar_percent"]["own"]>45:
        r = move("Pyro Ball"); print(r["outcome"], r["state"])
```

> Will you switch your Pokémon?  
> Gym Trainer Annette sent out Slurpuff!  
> Ember used Pyro Ball!  
> The opposing Slurpuff used Energy Ball!  
> It’s not very effective...  
> The opposing Slurpuff fainted!  
> Your Pokémon gained Exp. Points!  
> Ember grew to Lv. 36!  
> Talon grew to Lv. 37!  
> You defeated Gym Trainer Annette!  
> it doesn’t matter what’s right or wrong.  
> You got 3,264 for winning!  

### Turn 1277 · 09:26:42

Annette is beaten, and Talon needs just one more level to evolve. I'll heal him and then move on to the next trainer.

```python
r = scene(600); print(r["outcome"], r["log"])
wait(30)
s = screen(); print(s)
if not s.get("text"):
    r = use_item("Super Potion", ["Talon","Talon"]); print(r.get("used"), r.get("reason"))
    pad([[90,[1,0]]]); s = screen(); print(s)
    if s.get("text"):
        r = scene(2500); print(r["outcome"], r["log"])
film(500)
```

> at least piqued my interest.  

### Turn 1278 · 09:26:54

```python
wait(60)
r = use_item("Super Potion", ["Talon","Talon"]); print(r.get("used"), r.get("reason"))
pad([[60,[1,0]]]); s = screen(); print(s)
if s.get("text"):
    r = scene(2500); print(r["outcome"], r["log"])
film(500)
```

> question. Let’s keep moving forward.  

### Turn 1279 · 09:27:02

The next trainer started right away, so Talon comes out at about 27 HP. I'll see what she sends before choosing.

```python
r = battle_wait(); print(r["outcome"], r["state"])
```

> You are challenged by Gym Trainer Teresa!  
> Gym Trainer Teresa sent out Swirlix!  
> I know you can do it!  

### Turn 1280 · 09:27:24

Talon has already counted as a participant, so I'll bring in Ember. I'll use Flame Charge to save the last three Pyro Balls for Opal.

```python
pick("Pokémon"); wait(40)
for i in range(6):
    s = screen(); c = s.get("cursor")
    if c and c[0] == "Ember": break
    press("DOWN"); wait(6)
if c and c[0] == "Ember":
    press("A"); wait(20)
    print(pick("Swap Pokémon").get("outcome"))
    r = battle_wait(); print(r["outcome"], r["state"].get("hp_bar_percent"))
    for k in range(3):
        if r["outcome"] == "quiet": wait(30); r = battle_wait()
        if r["outcome"] == "commands" and (r["state"].get("hp_bar_percent") or {}).get("own",0) > 45:
            r = move("Flame Charge"); print(r["outcome"], r["state"].get("hp_bar_percent"), r["state"].get("text"))
        else: break
```

> Keen eyes prevent other Pokémon from lowering this Pokémon’s accuracy.  
> Contact with the Pokémon may inflict poison, sleep, or paralysis on its attacker.  
> It cannot be knocked out with one hit. One-hit KO moves cannot knock it out, either.  
> Powers up Fire-type moves when the Pokémon’s HP is low.  
> Talon, switch out!  
> The opposing Swirlix used Cotton Spore!  
> Ember’s Speed harshly fell!  
> What was the previous Trainer’s name?  

### Turn 1281 · 09:28:10

The previous trainer was Annette. That gives a stat boost, then I'll use Flame Charge.

```python
print(pick("Annette").get("outcome"))
r = battle_wait(); print(r["outcome"])
for k in range(3):
    if r["outcome"] == "quiet": wait(30); r = battle_wait()
    if r["outcome"] == "commands" and (r["state"].get("hp_bar_percent") or {}).get("own",0) > 45 and "Swirlix" in str(r["state"].get("text")):
        r = move("Flame Charge"); print(r["outcome"], r["state"].get("hp_bar_percent"), r["state"].get("text"))
    else: break
```

> What was the previous Trainer’s name?  
> Ember’s Speed rose!  
> Ember used Flame Charge!  
> The opposing Swirlix used Energy Ball!  
> It’s not very effective...  
> The opposing Swirlix fainted!  
> Your Pokémon gained Exp. Points!  
> Gym Trainer Teresa is about to send out Aromatisse.  

### Turn 1282 · 09:29:01

```python
press("A"); wait(30)
r = battle_wait(); print(r["outcome"])
if r["outcome"]=="choice":
    print(pick("Keep current Pokémon").get("outcome"))
    r = battle_wait(); print(r["outcome"])
prev = 72
for k in range(5):
    if r["outcome"] == "quiet": wait(30); r = battle_wait()
    own = (r["state"].get("hp_bar_percent") or {}).get("own",0)
    if r["outcome"] == "commands" and own > 1.6*(prev-own) and own > 38:
        prev = own
        r = move("Flame Charge"); print(r["outcome"], r["state"].get("hp_bar_percent"))
    else: break
```

> Gym Trainer Teresa is about to send out Aromatisse.  
> Will you switch your Pokémon?  
> Gym Trainer Teresa sent out Aromatisse!  
> Ember used Flame Charge!  
> Ember’s Speed rose!  
> The opposing Aromatisse used Draining Kiss!  
> It’s not very effective...  
> Ember had its energy drained!  
> The opposing Aromatisse used Echoed Voice!  
> A critical hit!  
> The opposing Aromatisse fainted!  
> Your Pokémon gained Exp. Points!  
> Dojo grew to Lv. 34!  
> You defeated Gym Trainer Teresa!  
> You got 3,264 for winning!  

### Turn 1283 · 09:30:25

```python
for i in range(4):
    r = scene(1500); print(r["outcome"], r["log"])
    if r["outcome"] in ("battle","commands"): break
    wait(45)
    s = screen()
    if not s.get("text"):
        pad([[30,[1,0]]])
s = screen(); print(s)
```

> moving forward.  

### Turn 1284 · 09:30:34

```python
wait(75)
r = scene(1500); print(r["outcome"], r["log"])
r = battle_wait(); print(r["outcome"], r["state"])
```

> become the Fairy-type Gym Leader.  
> You are challenged by Gym Trainer Theodora!  
> Gym Trainer Theodora sent out Morgrem!  
> I know you can do it!  

### Turn 1285 · 09:30:59

Talon is still weak, so Sage goes in. He's healthy and Air Slash should beat Morgrem in two hits.

```python
pick("Pokémon"); wait(30)
press("DOWN"); wait(6); press("DOWN"); wait(10)
s = screen(); c = s.get("cursor"); print(c)
if c and c[0] == "Sage":
    press("A"); wait(20)
    print(pick("Swap Pokémon").get("outcome"))
    r = battle_wait(); print(r["outcome"], r["state"].get("hp_bar_percent"), r["state"].get("text"))
    if r["outcome"] == "commands" and r["state"]["hp_bar_percent"]["own"] > 60:
        r = move("Air Slash"); print(r["outcome"], r["state"].get("hp_bar_percent"), r["state"].get("text"))
```

> Keen eyes prevent other Pokémon from lowering this Pokémon’s accuracy.  
> Contact with the Pokémon may inflict poison, sleep, or paralysis on its attacker.  
> Talon, switch out!  
> The opposing Morgrem used Fake Out!  
> What do I eat for breakfast every morning?  

### Turn 1286 · 09:31:32

I remember the answer as omelets. After that I'll use Air Slash.

```python
print(pick("Omelets").get("outcome"))
r = battle_wait(); print(r["outcome"])
prev = 88
for k in range(4):
    if r["outcome"] == "quiet": wait(30); r = battle_wait()
    own = (r["state"].get("hp_bar_percent") or {}).get("own",0)
    if r["outcome"] == "commands" and own > 1.6*(prev-own) and own > 40 and "Morgrem" in str(r["state"].get("text")):
        prev = own
        r = move("Air Slash"); print(r["outcome"], r["state"].get("hp_bar_percent"), r["state"].get("text"))
    else: break
```

> What do I eat for breakfast every morning?  
> Correct! I prefer cheese omelets...  
> Sage’s Defense and Sp. Def rose!  
> Sage used Air Slash!  
> The opposing Morgrem used False Surrender!  
> The opposing Morgrem used Flatter!  
> Sage’s Sp. Atk rose!  
> Sage became confused!  
> Sage is confused!  
> The opposing Morgrem fainted!  
> Your Pokémon gained Exp. Points!  
> Gym Trainer Theodora is about to send out Gardevoir.  

### Turn 1287 · 09:33:27

Gardevoir hits hard with special attacks. Ember outspeeds it and Pyro Ball should finish it in one hit, so I'm using the free switch for that.

```python
press("A"); wait(30)
r = battle_wait(); print(r["outcome"], r["state"].get("text"))
if r["outcome"]=="choice":
    print(pick("Switch Pokémon").get("outcome")); wait(40)
    for i in range(6):
        s = screen(); c = s.get("cursor"); print(c)
        if c and c[0] == "Ember": break
        press("DOWN"); wait(8)
    if c and c[0]=="Ember":
        press("A"); wait(20)
        s = screen()
        print([t[0] for t in s.get("text") if t[0] in ("Swap Pokémon","Cancel","Restore")])
        print(pick("Swap Pokémon").get("outcome"))
        r = battle_wait(); print(r["outcome"], r["state"])
        if r["outcome"]=="quiet": wait(30); r = battle_wait()
        if r["outcome"]=="commands" and "Ember" in str(r["state"].get("text")):
            r = move("Pyro Ball"); print(r["outcome"], r["state"])
```

> Gym Trainer Theodora is about to send out Gardevoir.  
> Will you switch your Pokémon?  
> Keen eyes prevent other Pokémon from lowering this Pokémon’s accuracy.  
> Contact with the Pokémon may inflict poison, sleep, or paralysis on its attacker.  
> It cannot be knocked out with one hit. One-hit KO moves cannot knock it out, either.  
> Powers up Fire-type moves when the Pokémon’s HP is low.  
> Sage, switch out!  
> Gym Trainer Theodora sent out Gardevoir!  
> Ember used Pyro Ball!  
> The opposing Gardevoir fainted!  
> Your Pokémon gained Exp. Points!  
> Ember grew to Lv. 37!  
> Sage grew to Lv. 35!  
> You defeated Gym Trainer Theodora!  
> became a Trainer in real life, too.  
> You got 3,360 for winning!  

### Turn 1288 · 09:34:50

Gardevoir went down in one hit and the Gym mission is finished. I'll follow the scene now.

```python
for i in range(5):
    r = scene(2500); print(r["outcome"], r["log"], r["state"].get("pos"))
    if r["outcome"] in ("battle","commands","choice"): break
    wait(60)
    s = screen()
    if not s.get("text") and i>=1: break
film(400)
```

> but Ms. Opal insisted on making this an audition.  

### Turn 1289 · 09:35:39

I'll check the team and talk to the person by the notice board to find out what comes next before I spend any potions.

```python
p=party()
print(p)
s=screen()
print(s)
print(approach(s["candidates"][0][0]) if False else s.get("candidates"))
r=follow(123,190,243,146,talk=True)
print(r)
wait(30)
print(advance())
```

> Continue your Gym Challenge by visiting Ballonlea Stadium!  
> completed the Gym mission!  

### Turn 1290 · 09:35:57

I'll decline for now. A trip to the Pokémon Center and getting Talon to evolve first will make Opal much safer.

```python
print(pick("No"))
wait(60)
for i in range(4):
    r=scene(1500)
    print(r["outcome"],r["log"],r["state"].get("pos"),r["state"].get("text"))
    if r["state"].get("text"): break
    wait(45)
s=screen()
print(s)
```

> of your progress and whatnot.  

### Turn 1291 · 09:36:11

The exit sign points up the ramp, so I'll leave that way toward the lobby.

```python
print(go(3800,850))
print(pad([[90,[0,1]]]))
wait(60)
s=screen(); print(s)
if s.get("text"):
    print(scene(1200))
```

> completed the Gym mission!  

### Turn 1292 · 09:36:25

The ramp leads straight to Opal, so I'll decline again and walk back along the stage to the first helper to leave.

```python
print(pick("No"))
wait(60)
for i in range(3):
    r=scene(1200)
    print(r["outcome"],r["log"],r["state"].get("pos"))
    if not r["state"].get("text"): break
wait(30)
for i in range(3):
    r=go(1150,1150)
    print(r)
    if r["outcome"] in("arrived","screen changed"): break
print(screen())
```

> of your progress and whatnot.  

### Turn 1293 · 09:36:38

Now I'll walk left along the stage to find the way out.

```python
for i in range(4):
    r=go(1100,1150)
    print(r)
    if r["outcome"] in("arrived","screen changed","no path"): break
print(screen())
```

> The mission has already ended.  

### Turn 1294 · 09:36:44

```python
r=scene(1200)
print(r)
```

> The mission has already ended.  

### Turn 1295 · 09:36:57

The stage is closed off, so I'll talk to the helper directly and see if he offers another way out.

```python
print(go(3250,1120))
print(pad([[8,[0,1]]]))
r=press("A"); print(r)
wait(20)
print(scene(600))
```

> completed the Gym mission!  

### Turn 1296 · 09:37:08

I'll decline and try the Escape Rope. If it doesn't work here, I'll heal from the Bag.

```python
print(pick("No"))
wait(60)
for i in range(3):
    r=scene(1200)
    if not r["state"].get("text"): break
```

> of your progress and whatnot.  

### Turn 1297 · 09:37:20

```python
r=use_item("Escape Rope",None)
print(r)
wait(60)
print(screen())
```

### Turn 1298 · 09:37:27

I'll open the Bag by hand instead.

```python
press("X"); wait(20)
s=screen(); print(s)
print(pick("BAG") if False else None)
c=s.get("cursor"); print(c)
for i in range(4):
    if c and "BAG" in str(c[0]): break
    press("RIGHT"); wait(6); c=screen().get("cursor"); print(c)
press("A"); wait(50)
print(screen())
```

> Continue your Gym Challenge by visiting Ballonlea Stadium!  
> Dynamax Pokémon spotted in the Wild Area!  

### Turn 1299 · 09:37:44

```python
press("B"); wait(40)
press("RIGHT"); wait(6); press("RIGHT"); wait(6)
c=screen().get("cursor"); print(c)
if c and 880<c[1]<980:
    press("A"); wait(50)
    print(screen())
```

> Continue your Gym Challenge by visiting Ballonlea Stadium!  
> Dynamax Pokémon spotted in the Wild Area!  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  

### Turn 1300 · 09:37:59

In this game the Escape Rope is a Key Item, and that pocket should be one press to the left.

```python
press("LEFT"); wait(15)
s=screen()
rows=[t for t in s["text"] if t[1]>1000]; print(rows, s.get("cursor"))
for i in range(12):
    s=screen(); c=s.get("cursor")
    r=[t for t in s["text"] if "Escape Rope" in t[0] and 200<t[2]<800]
    if r and c and abs((c[2] if c[0]!="P_cursor_00" else c[2]+62)-r[0][2])<25:
        print("on rope",c,r); press("A"); wait(30); break
    press("DOWN"); wait(5)
print(screen())
```

> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> A compact device that automatically collects and records advice when a Trainer is out on an adventure.  
> Use it by the water to fish up various kinds of Pokémon.  
> A letter of recommendation that you’ll need in order to participate in the Gym Challenge.  
> A stone found in the Galar region with a mysterious power. It’s said that your dreams come true if you find one.  
> A Wishing Star has been affixed to it. It lets out a light that allows Pokémon to Dynamax when at a Power Spot.  
> Everything you need to set up a tent and get cooking in a Wild Area or at a camping spot.  
> A device that allows you to access the Pokémon storage system. There are some places where it won’t work.  
> A long and durable rope. Use it to escape instantly from locations like caves or dungeons. It can be used any number of times.  

### Turn 1301 · 09:38:22

```python
print(pick("Use this item"))
wait(60)
print(screen()["text"])
```

> A long and durable rope. Use it to escape instantly from locations like caves or dungeons. It can be used any number of times.  
> echoing in your head...  

### Turn 1302 · 09:38:57

The rope is refused here, so this team has to face Opal as it stands. I'll heal up with potions and put Sage in the lead for Opal's likely Poison-type opener.

```python
for i in range(5):
    press("B"); wait(25)
    t=screen().get("text")
    if not t: break
print(use_item("Super Potion",["Ember","Sage","Talon","Talon"]))
print(swap("Talon","Sage"))
```

> A long and durable rope. Use it to escape instantly from locations like caves or dungeons. It can be used any number of times.  
> echoing in your head...  
> Continue your Gym Challenge by visiting Ballonlea Stadium!  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> Which Pokémon will you use it on?  

### Turn 1303 · 09:39:43

Sage is healed too. I'll close the Bag, heal Talon and change the lead.

```python
for i in range(5):
    press("B"); wait(25)
    if not screen().get("text"): break
print(use_item("Super Potion",["Talon","Talon"])["reason"] if False else "")
r=use_item("Super Potion",["Talon","Talon"]); print(r["outcome"],r.get("reason"),r.get("left"))
```
```python
```

> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> Which Pokémon will you use it on?  
> Continue your Gym Challenge by visiting Ballonlea Stadium!  

### Turn 1304 · 09:40:15

Everyone is healed, so I'll put Sage in front and tell the helper I'm ready for Opal.

```python
r=swap("Talon","Sage"); print(r.get("order"),r.get("reason"))
press("A"); wait(20)
r=scene(600); print(r["outcome"],r["log"])
if any(t[0]=="Yes" for t in r["state"].get("text") or []):
    print(pick("Yes")["outcome"])
```

> Continue your Gym Challenge by visiting Ballonlea Stadium!  
> Which Pokémon do you want to swap with?  
> completed the Gym mission!  
> Right! Then head on in!  
> Give my regards to the Gym Leader!  

### Turn 1305 · 09:40:42

```python
for i in range(5):
    r=scene(2500)
    print(r["outcome"],r["log"],r["state"].get("pos"),r["state"].get("text"))
    if r["outcome"]!="quiet": break
    wait(60)
```

> Right! Then head on in!  
> Give my regards to the Gym Leader!  

### Turn 1306 · 09:40:54

I'm in the stadium tunnel now, so I'll head onto the pitch.

```python
print(pad([[150,[0,1]]]))
for i in range(6):
    r=scene(2500)
    print(r["outcome"],r["log"],r["state"].get("pos"),r["state"].get("text"))
    if r["outcome"]!="quiet": break
    wait(60)
```

> I suppose it’s a bit late to introduce myself, but...  
> The last part of the mission is me...  
> Pokémon behave!  

### Turn 1307 · 09:41:28

```python
for i in range(4):
    r=scene(2500)
    print(r["outcome"],r["log"],r["state"].get("text"))
    if r["outcome"]!="quiet": break
    wait(60)
r=battle_wait(); print(r)
```

> You are challenged by Gym Leader Opal!  
> Gym Leader Opal sent out Weezing!  
> I know you can do it!  

### Turn 1308 · 09:41:49

It's Weezing, as I expected, and Extrasensory hits it hard.

```python
r=move("Extrasensory"); print(r.get("outcome"),r["state"].get("text"))
```

> Sage used Extrasensory!  
> It’s super effective!  
> The opposing Weezing used Sludge!  
> Sage was poisoned!  
> Sage was hurt by poison!  
> Do you know my nickname?  

### Turn 1309 · 09:42:26

Her nickname is "the wizard", and then one more Extrasensory should finish Weezing.

```python
print(pick("The wizard")["outcome"])
r=battle_wait(); print(r["outcome"],r["state"].get("text"))
if r["outcome"]=="quiet": wait(45); r=battle_wait(); print(r["outcome"])
if r["outcome"]=="commands":
    r=move("Extrasensory"); print(r.get("outcome"),r["state"].get("text"))
```

> Do you know my nickname?  
> Ding ding ding! Congratulations, you’re correct.  
> Sage’s Speed rose sharply!  
> Sage used Extrasensory!  
> It’s super effective!  
> The opposing Weezing fainted!  
> Your Pokémon gained Exp. Points!  
> Morel grew to Lv. 35!  
> Wick grew to Lv. 35!  
> Sage was hurt by poison!  
> Gym Leader Opal is about to send out Togekiss.  

### Turn 1310 · 09:43:21

Togekiss is next. Ember is fast enough and the best attacker I have for it, so I'll take the free switch.

```python
press("A"); wait(30)
r=battle_wait(); print(r["outcome"],r["state"].get("text"))
if any(t[0]=="Switch Pokémon" for t in r["state"].get("text") or []):
    print(pick("Switch Pokémon")["outcome"]); wait(50)
    s=screen()
    for i in range(6):
        s=screen(); c=s.get("cursor"); print(c)
        if c and c[0]=="Ember": break
        press("DOWN"); wait(8)
    if s.get("cursor") and s["cursor"][0]=="Ember":
        press("A"); wait(25)
        print(screen().get("text"))
```

> Gym Leader Opal is about to send out Togekiss.  
> Will you switch your Pokémon?  
> Keen eyes prevent other Pokémon from lowering this Pokémon’s accuracy.  
> Contact with the Pokémon may inflict poison, sleep, or paralysis on its attacker.  
> It cannot be knocked out with one hit. One-hit KO moves cannot knock it out, either.  
> Powers up Fire-type moves when the Pokémon’s HP is low.  

### Turn 1311 · 09:43:47

```python
print(pick("Swap Pokémon")["outcome"])
r=battle_wait(); print(r["outcome"])
if r["outcome"]=="quiet": wait(45); r=battle_wait(); print(r["outcome"])
if r["outcome"]=="commands":
    r=move("Pyro Ball"); print(r.get("outcome"))
```

> Powers up Fire-type moves when the Pokémon’s HP is low.  
> Sage, switch out!  
> Gym Leader Opal sent out Togekiss!  
> Ember used Pyro Ball!  
> The opposing Togekiss used Ancient Power!  
> It’s super effective!  

### Turn 1312 · 09:44:49

Pyro Ball left Togekiss at 32%, and a plain Flame Charge probably won't finish it. Another Ancient Power would knock Ember out, so I'll Dynamax now: Ember moves first, and Max Flare gets the KO and sets up sun for the last two.

```python
r=max_move("Flame Charge",1); print(r.get("outcome"),r.get("slot"),r["state"].get("text"))
```

### Turn 1313 · 09:45:30

Max Flare is landing on Togekiss, so I follow the battle messages to the next choice.

```python
r=battle_wait()
print(r.get("outcome"),r.get("state",{}).get("text"))
if r.get("outcome")=="quiet":
    wait(50)
    r=battle_wait()
    print(r.get("outcome"),r.get("state",{}).get("text"))
```

> The sunlight turned harsh!  
> The opposing Togekiss fainted!  
> Your Pokémon gained Exp. Points!  
> Talon grew to Lv. 38!  
> Dojo grew to Lv. 35!  
> the move Brick Break.  
> replaced with Brick Break?  

### Turn 1314 · 09:46:03

Togekiss is down. Dojo learns Brick Break (75 power) over Double Kick (60).

```python
r=pick("Forget an old move")
wait(40)
s=screen(); print([t[0] for t in s.get("text",[])])
r=pick("Double Kick"); print(r.get("outcome"))
wait(20)
s=screen(); print([t[0] for t in s.get("text",[])],s.get("cursor"))
if any(t[0]=="Yes" for t in s.get("text",[])):
    r=pick("Yes"); wait(30)
    r=battle_wait(); print(r.get("outcome"),r["state"].get("text"))
```

> replaced with Brick Break?  
> The target is quickly kicked twice in succession using both feet.  
> and learn Brick Break?  
> Dojo forgot Double Kick!  
> And it learned Brick Break instead!  
> Gym Leader Opal is about to send out Mawile.  

### Turn 1315 · 09:46:27

Mawile is weak to Fire and slower, so Ember stays in and uses sun-boosted Max Flare.

```python
press("A"); wait(30)
r=battle_wait(); print(r.get("outcome"),r["state"].get("text"))
t=[x[0] for x in r["state"].get("text",[])]
if "Keep current Pokémon" in t:
    pick("Keep current Pokémon")
    for i in range(5):
        wait(50)
        r=battle_wait(); print(r.get("outcome"),r["state"].get("text"))
        t=[x[0] for x in r["state"].get("text",[])]
        if "Fight" in t: break
    if "Fight" in t:
        r=max_move("Flame Charge",1); print(r.get("outcome"))
```

> Gym Leader Opal is about to send out Mawile.  
> Will you switch your Pokémon?  
> Gym Leader Opal sent out Mawile!  
> Ember’s Attack fell!  
> What is my favorite color?  

### Turn 1316 · 09:47:02

Her favourite colour is purple. Then Max Flare.

```python
r=pick("Purple"); print(r.get("outcome"))
t=[]
for i in range(6):
    wait(40)
    r=battle_wait(); print(r.get("outcome"),r["state"].get("text"))
    t=[x[0] for x in r["state"].get("text",[])]
    if "Fight" in t: break
if "Fight" in t:
    r=max_move("Flame Charge",1); print(r.get("outcome"))
```

> What is my favorite color?  
> Yes, a nice, deep purple...  
> Truly grand, don’t you think?  
> Ember’s Defense and Sp. Def rose sharply!  
> Ember used Max Flare!  
> It’s super effective!  
> The opposing Mawile fainted!  
> Your Pokémon gained Exp. Points!  

### Turn 1317 · 09:47:55

Ember has one Dynamax turn left, with sharply raised Speed and defences. He resists Fairy, so I keep him in and use Max Flare on Alcremie.

```python
press("A"); wait(30)
r=battle_wait(); print(r.get("outcome"),r["state"].get("text"))
t=[x[0] for x in r["state"].get("text",[])]
if "Keep current Pokémon" in t:
    pick("Keep current Pokémon")
    for i in range(6):
        wait(40)
        r=battle_wait(); print(r.get("outcome"),r["state"].get("text"))
        t=[x[0] for x in r["state"].get("text",[])]
        if "Fight" in t or any(x.isdigit() and len(x)==2 and x in("16","88") for x in t) or any("old" in x and "?" in x for x in t): break
    if "Fight" in t:
        r=max_move("Flame Charge",1); print(r.get("outcome"))
```

> Gym Leader Opal is about to send out Alcremie.  
> Will you switch your Pokémon?  
> moment too soon!  
> Gym Leader Opal sent out Alcremie!  

### Turn 1318 · 09:48:37

Alcremie is Gigantamaxing, so I follow the turn through.

```python
for i in range(7):
    r=battle_wait(); s=r["state"]; print(r.get("outcome"),s.get("text"),s.get("hp_bar_percent"))
    if r.get("outcome")!="quiet": break
    wait(50)
```

> Ember used Max Flare!  
> Here, let us give you some.  
> The opposing Alcremie used G-Max Finale!  
> It’s not very effective...  
> The opposing Alcremie had its HP restored.  

### Turn 1319 · 09:49:32

G-Max Finale only did 17, but a critical hit could take 51 and Ember has 36. I heal first.

```python
r=use_item("Super Potion","Ember")
print(r.get("outcome"),r.get("had"),r.get("hp_changes") and "ok")
for i in range(5):
    s=screen(); t=[x[0] for x in s.get("text",[])]
    if "Fight" in t: break
    r=battle_wait(); print(r.get("outcome"),r["state"].get("text"),r["state"].get("hp_bar_percent"))
    if r.get("outcome")!="quiet": break
    wait(50)
```

> A spray-type medicine for treating wounds. It can be used to restore 20 HP to a single Pokémon.  
> A medicine that can be used to revive a single Pokémon that has fainted. It also restores half of the Pokémon’s max HP.  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> Which Pokémon will you use it on?  
> You used a Super Potion.  
> Ember had its HP restored.  
> The opposing Alcremie used G-Max Finale!  
> It’s not very effective...  
> A critical hit!  
> The opposing Alcremie had its HP restored.  

### Turn 1320 · 09:50:16

That was the critical hit, and the potion saved Ember. He is at 46, and another one could finish him, so I heal once more through her last Gigantamax turn.

```python
r=use_item("Super Potion","Ember")
print(r.get("outcome"),r.get("had"))
for i in range(5):
    s=screen(); t=[x[0] for x in s.get("text",[])]
    if "Fight" in t: break
    r=battle_wait(); print(r.get("outcome"),r["state"].get("text"),r["state"].get("hp_bar_percent"))
    if r.get("outcome")!="quiet": break
    wait(50)
```

> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> Which Pokémon will you use it on?  
> You used a Super Potion.  
> Ember had its HP restored.  
> The opposing Alcremie used G-Max Finale!  
> It’s not very effective...  
> The opposing Alcremie had its HP restored.  
> The harsh sunlight faded.  
> All righty then... How old am I?  

### Turn 1321 · 09:51:06

Sixteen, of course. That should raise Ember's attacks, then I use Flame Charge.

```python
pick("16 years old")
t=[]
for i in range(6):
    wait(40)
    r=battle_wait(); print(r.get("outcome"),r["state"].get("text"))
    t=[x[0] for x in r["state"].get("text",[])]
    if "Fight" in t: break
for k in range(3):
    if "Fight" not in t: break
    hp=[x for x in t if re.match(r"^\d+/114$",x)]
    print(hp)
    if not hp or int(hp[0].split("/")[0])<62: break
    r=move("Flame Charge"); print(r.get("outcome"),r["state"].get("hp_bar_percent"))
    t=[x[0] for x in r["state"].get("text",[])]
```

> All righty then... How old am I?  
> I like your answer!  
> Ember’s Attack and Sp. Atk rose sharply!  
> Ember used Flame Charge!  
> Ember’s Speed rose!  
> The opposing Alcremie used Sweet Kiss!  
> Ember became confused!  

### Turn 1322 · 09:51:41

Flame Charge did 57% and she has 42.8% left. Ember is confused, but at 88 HP a self-hit is affordable, so I attack again.

```python
for i in range(4):
    r=battle_wait(); t=[x[0] for x in r["state"].get("text",[])]
    if "Fight" in t: break
    wait(40)
for k in range(2):
    hp=[x for x in t if re.match(r"^\d+/114$",x)]
    print(hp)
    if "Fight" not in t or not hp or int(hp[0].split("/")[0])<66: break
    r=move("Flame Charge"); print(r.get("outcome"),r["state"].get("hp_bar_percent"),r["state"].get("text"))
    t=[x[0] for x in r["state"].get("text",[])]
```

> Ember is confused!  
> Ember used Flame Charge!  
> The opposing Alcremie fainted!  
> Your Pokémon gained Exp. Points!  
> Ember grew to Lv. 38!  
> the move Counter.  
> replaced with Counter?  

### Turn 1323 · 09:52:10

Opal is beaten with no losses. Ember doesn't need Counter, so I keep the old moves and follow the ending, including Talon's evolution and Badge scenes.

```python
r=pick("Keep old moves"); wait(30)
for i in range(14):
    r=scene(2500); s=r.get("state",{}); 
    print(i,r.get("outcome"),[x for x in (r.get("log") or [])][-3:],s.get("text"),s.get("place"))
    o=r.get("outcome")
    if o in("quiet",): wait(50); continue
    if o=="item": press("A"); wait(40); continue
    if o in("inspect",): press("A"); wait(40); continue
    break
```

### Turn 1324 · 09:52:20

I turn this page and follow the rest of the battle messages into the scenes after it.

```python
for i in range(16):
    r=battle_wait() if i<5 else scene(2500)
    s=r.get("state",{}); o=r.get("outcome")
    print(i,o,(r.get("log") or [])[-2:],s.get("text"))
    if o in("quiet","battle","ended","field"):
        t=[x[0] for x in s.get("text",[])] if s.get("text") else []
        if s.get("next_page") or s.get("cursor"): advance()
        wait(50); continue
    if o in("item","inspect"): press("A"); wait(40); continue
    break
```

> Sage grew to Lv. 36!  
> You defeated Gym Leader Opal!  
> Trainer with some excellent Pokémon.  
> You got 6,080 for winning!  
> Talon is evolving!  
> This Pokémon reigns supreme in the skies of the Galar region. The black luster of its steel body could drive terror into the heart of any foe.  
> the move Steel Wing.  
> replaced with Steel Wing?  

**Fairy Badge**

