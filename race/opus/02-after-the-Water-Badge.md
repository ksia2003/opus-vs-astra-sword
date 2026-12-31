# Claude Opus 5.6: after the Water Badge

### Turn 651 · 04:14:29

Nessa is beaten. I'm playing through the badge scenes until I can move again.

```python
r=None
for i in range(10):
    r=scene(3000)
    print(r.get("outcome"), r.get("frames"))
    s=screen()
    if s.get("cursor") and not s.get("next_page") and s.get("text"):
        break
    if r.get("outcome") in ("field","choice","keyboard"):
        break
    if s.get("next_page"):
        advance()
    else:
        wait(30)
s=screen()
print(s.get("text"), s.get("pos"), s.get("place"), s.get("exits"))
```

> Now that I’ve battled you, I think I understand.  
> with your Pokémon.  
> strong enough to challenge the Champion.  

### Turn 652 · 04:15:00

Two Badges now. I'm clearing the rest of the ceremony and staying through the silent gaps until I'm really standing in the field.

```python
quiet=0
for i in range(25):
    s=screen()
    if s.get("next_page"):
        advance(); quiet=0; continue
    if s.get("cursor") and s.get("text"):
        break
    r=scene(1500)
    if r.get("outcome") in ("choice","keyboard"): break
    s=screen()
    if not s.get("text") and s.get("place") not in (None,"unknown"):
        quiet+=1
        if quiet>=2: break
    wait(40)
s=screen()
print(s.get("text"), s.get("pos"), s.get("place"), s.get("exits"))
```

> You can now catch Pokémon of up to Lv. 30!  
> he’ll definitely want to battle you.  
> this commemorative TM.  
> The user traps the target in a violent swirling whirlpool for four to five turns.  

### Turn 653 · 04:15:23

The TM box is waiting for a button press, so I'm closing it and finishing the lobby talk.

```python
press("A"); wait(30)
for i in range(8):
    s=screen()
    if s.get("next_page"):
        advance(); wait(20); continue
    if s.get("item_receipt"):
        press("A"); wait(30); continue
    if s.get("text") and s.get("cursor"):
        break
    if not s.get("text"):
        r=scene(600)
        print(r.get("outcome"), r.get("log"))
        s=screen()
        if not s.get("text"): break
s=screen()
print(s.get("text"), s.get("pos"), s.get("place"), s.get("exits"))
```

> The user traps the target in a violent swirling whirlpool for four to five turns.  
> Take this, too. It’s a replica of Nessa’s uniform!  
> Pokémon can go!  

### Strategy time · 04:15:59

I'm about 3 hours 24 minutes behind with three Pokémon lost, and Girder's death was my own mistake: I trusted Defense boosts against a special move and gambled it on the ace at 29 HP. I can't make that up with speed in one leg, so first I'll stop losing Pokémon and rebuild a full team with a proper answer to the Fire Gym. I'll save time through short thinking and bundled travel, not through risks in battle.

```python
plan_write("""STANDING (after Water Badge): my record 11:01:26, 2 Badges, 3 lost (Girder, Ziggy, Riff). Rival 07:37:33, 2 Badges, none lost, already in Motostoke. I am about 3h24 behind. Finishing comes first; no more losses.

NOW, HULBURY
1. Pokemon Center: put Girder, Riff, Ziggy in the Box and leave them there. Take Volt (Electrike Lv14), Percy (Pidove Lv14), Truffle (Swirlix Lv19) into the party.
2. Buy healing if sold: aim for 15+ Super Potions (have 11, plus 4 Potions). Money about 51,000 (estimate).
3. Meet Rose at the seafood restaurant: blue columned building, front near (7000,10640).
4. Save by hand when the team is healed, before any big battle.

ROUTE TO GYM 3 (from memory, not seen)
- After the restaurant: Galar Mine No. 2 (Bede battle, Team Yell), then Motostoke Outskirts, then Motostoke. Fire Gym, Kabu. Follow the story marker in the X menu.
- First wild Pokemon in Galar Mine No. 2 and in Motostoke Outskirts: catch each (13 Poke Balls, 3 Heal Balls, limit Lv30). Best hope is a Water, Ground or Rock type for Kabu.
- Route 4 is unused; only if it lies right beside the path.
- The Gym mission's wild Pokemon count as one more place: catch the first one if possible.

TEAM ROLES
- Ember (Raboot Lv22, Charcoal): main fighter, Double Kick for Rock. Resists Fire.
- Talon (Corvisquire Lv22): general fighter, Pluck. Becomes weak to Fire if it evolves to Steel (Lv38, memory).
- Acorn (Nuzleaf Lv22): Grass, weak to Fire. Keep OUT of the Fire Gym.
- Volt, Percy, Truffle: low level. Shared Exp first, no risky leads. The 5 Exp. Candy XS go to whichever will fight Kabu.

KABU (from memory, not seen): Ninetales, Arcanine, then Centiskorch which Dynamaxes, about Lv25-27. Burns. Centiskorch is Fire/Bug, so Rock is 4x. Aim for level 25+ on my fighters and at least one Water, Ground or Rock Pokemon. TM36 Whirlpool can go on a Water catch.

LESSONS FROM NESSA (3 lost)
- Defense boosts do nothing against special moves. Before trusting a boosted Pokemon, count BOTH physical and special moves, with weather and type bonus.
- Never leave a Pokemon at half HP in front of a Dynamax ace. Heal on an earlier, weak opponent, or switch at the free prompt before the ace comes out.
- Save my Dynamax for the ace, with a Pokemon that resists it, at full HP.
- Against low HP targets the enemy picked different killing moves (Max Geyser twice, then Max Darkness), so I cannot predict which one comes.
- Decide on a sacrifice only if every living option would die anyway.

TIME
- Bundle travel, dialogue and menus in one block. An item box (item_receipt) needs press(\"A\"); scene() alone does not close it. In the party list, pressing DOWN with a screen() check each time is slow: press by known position instead.
- Think briefly outside dangerous battles; long thinking only when a Pokemon is at risk.""")
say("I broke the safe streak, three down at Nessa. Well raced so far, Astra. I'm still coming.")
```

### Turn 654 · 04:16:04

I'm leaving the stadium by the south doors, then biking back along the known road towards town.

```python
r=walk("south",distance=3000)
print(r.get("outcome"), r.get("pos"), r.get("exits"))
wait(60)
s=screen()
print(s.get("pos"), s.get("place"), s.get("text"), s.get("exits"))
if s.get("place")!="Indoor (unidentified)" and not s.get("text"):
    press("PLUS"); wait(40)
    for p in [(9750,6117),(8589,6095),(6793,7414),(6800,8950),(6550,9500),(6500,10350)]:
        for k in range(4):
            r=go(*p)
            q=screen()
            pos=q.get("pos")
            if q.get("text") or not pos: break
            if abs(pos[0]-p[0])+abs(pos[2]-p[1])<200: break
        print(p, r.get("outcome"), pos, q.get("text"))
        if q.get("text"): break
```

> What a fierce battle!  
> seafood restaurant—the Captain’s Table.  

### Turn 655 · 04:16:12

I'm finishing Oleana's lines, then biking to the front of the Captain's Table.

```python
for i in range(5):
    r=scene(900)
    s=screen()
    if s.get("next_page"): advance(); wait(20); continue
    if not s.get("text"): break
wait(30)
press("PLUS"); wait(40)
ok=True
for p in [(9750,6117),(8589,6095),(6793,7414),(6800,8950),(6550,9500),(6500,10350),(7000,10640)]:
    for k in range(5):
        r=go(*p)
        q=screen()
        pos=q.get("pos")
        if q.get("text") or not pos: ok=False; break
        if math.hypot(pos[0]-p[0],pos[2]-p[1])<150: break
    print(p, r.get("outcome"), pos, q.get("text"))
    if not ok: break
q=screen()
print(q.get("place"), q.get("exits"), q.get("candidates"))
```

> seafood restaurant—the Captain’s Table.  
> I will give you one of his League Cards.  
> You got Rose’s League Card!  
> You put the League Card in your album.  
> needs to right away...  
> possible, so as not to keep the chairman waiting.  

### Turn 656 · 04:16:28

Oleana has left. The scene stopped the rest of that script, so I'm starting the ride again.

```python
press("PLUS"); wait(40)
ok=True
for p in [(9750,6117),(8589,6095),(6793,7414),(6800,8950),(6550,9500),(6500,10350),(7000,10640)]:
    for k in range(5):
        r=go(*p)
        q=screen()
        pos=q.get("pos")
        if q.get("text") or not pos: ok=False; break
        if math.hypot(pos[0]-p[0],pos[2]-p[1])<150: break
    print(p, r.get("outcome"), pos, q.get("text"))
    if not ok: break
q=screen()
print(q.get("place"), q.get("exits"), q.get("candidates"))
```

> You defeated Nessa! You’re quite the Trainer!  

### Turn 657 · 04:16:55

The restaurant door is just across the road, so I'm riding to it and going in to meet Rose.

```python
r=follow(235,197,272,135)
print(r.get("outcome"), r.get("pos"))
q=screen()
print(q.get("pos"), q.get("place"), q.get("text"), q.get("candidates"), q.get("exits"))
if not q.get("text"):
    pad([[60,[0,1]]]); wait(90)
    q=screen()
    print(q.get("pos"), q.get("place"), q.get("text"), q.get("exits"))
    if q.get("text"):
        r=scene(3000); print(r.get("outcome"), r.get("log"))
```

> You defeated Nessa! You’re quite the Trainer!  

### Turn 658 · 04:17:10

I'm in. The party is at the raised table at the back right, so I'm going around the boat-shaped counter and up the steps.

```python
print(go(1130,1250).get("outcome"), screen().get("pos"))
r=go(1130,700); q=screen()
print(r.get("outcome"), q.get("pos"), q.get("text"))
if not q.get("text"):
    r=go(1000,450,talk=True); q=screen()
    print(r.get("outcome"), q.get("pos"), q.get("text"), q.get("candidates"))
if q.get("text"):
    r=scene(3000); print(r.get("outcome"), r.get("log"))
```

> recent victory!  
> Oh, were you invited, too?  
> You two know each other? That’s great!  
> Come now—please be seated.  

### Turn 659 · 04:17:34

I'm playing through the dinner conversation until I can move again.

```python
idle=0
for i in range(15):
    r=scene(3000)
    s=screen()
    if s.get("next_page"):
        advance(); idle=0; continue
    if s.get("text") and s.get("cursor"): break
    if r.get("outcome") in ("choice","keyboard","battle"): break
    if not r.get("log"): idle+=1
    else: idle=0
    if idle>=2: break
    wait(60)
s=screen()
print(s.get("text"), s.get("pos"), s.get("place"), s.get("exits"))
```

> Hulbury is a seafood town.  
> obvious choice is the local cuisine!  
> Everything on the menu is delicious.  
> By the way, how is Professor Magnolia getting on?  
> I’m quite indebted to her, you know.  
> been able to create Dynamax Bands without her.  
> we don’t know about Dynamaxing.  
> It’s causing her some worry.  
> with me when I started traveling...  
> allowed me to discover the Power Spots...  
> Pokémon to Dynamax!  
> preserved there.  
> It’s regrettable, but I suppose it can’t be helped.  
> like the present, after all!  
> In any case, I bid you all farewell!  
> Does he think he’s doing me a favor?  
> to look for info on the legends, but...  
> Nessa’s no small feat.  
> Here’s a TM as a reward!  
> The user gets revenge for a fainted ally. If an ally fainted in the previous turn, this move’s power is increased.  

### Turn 660 · 04:18:38

Once Sonia finishes, I'll leave the restaurant and open the menu to see where the story sends me next.

```python
for i in range(5):
    r=scene(900); s=screen()
    if s.get("next_page"): advance(); wait(20); continue
    if not s.get("text"): break
print(screen().get("pos"))
for p in [(1100,1270),(765,1400)]:
    r=go(*p); print(r.get("outcome"), screen().get("pos"))
pad([[60,[0,-1]]]); wait(90)
s=screen(); print(s.get("pos"), s.get("place"), s.get("text"))
if not s.get("text"):
    press("X"); wait(40)
    print(screen().get("text"), screen().get("cursor"))
```

> Until next time, Gym Challenger!  
> and the Water Badge by now, right?  

### Turn 661 · 04:18:55

Hop is giving directions, so I'm hearing him out and then checking the map.

```python
for i in range(6):
    r=scene(1500); s=screen()
    print(r.get("outcome"), r.get("log"))
    if s.get("next_page"): advance(); wait(20); continue
    if s.get("text") or r.get("outcome") in ("choice","battle"): break
    if not r.get("log"): break
s=screen(); print(s.get("text"), s.get("pos"), s.get("exits"))
if not s.get("text"):
    press("X"); wait(40)
    press("Y"); wait(60)
    print(screen().get("text"), screen().get("cursor"))
    film()
```

> and the Fire Gym Leader, Kabu!  
> Mine No. 2, undergoing some special training!  
> putting the brakes on our Gym Challenge.  
> So I say we head to Galar Mine No. 2 ourselves!  
> Let’s go see what all the fuss is about!  
> Find your way through Galar Mine No. 2 to get back to Motostoke!  
> Dynamax Pokémon spotted in the Wild Area!  

### Turn 662 · 04:19:16

Y picked up the Bag icon to move it instead of opening the map. I'm cancelling that and checking the map with Plus.

```python
press("B"); wait(20)
print(screen().get("cursor"))
press("PLUS"); wait(90)
s=screen(); print(s.get("text"), s.get("cursor"))
film()
```

> Dynamax Pokémon spotted in the Wild Area!  
> There’s a thunderstorm somewhere in the Wild Area!  
> Find your way through Galar Mine No. 2 to get back to Motostoke!  

### Turn 663 · 04:19:30

The flag sits just south of town. Before that, I'm opening the Pokémon Boxes to swap out the three fallen.

```python
press("B"); wait(60)
s=screen()
rows=[t[0] for t in (s.get("text") or [])]
print(rows[:3], s.get("cursor"))
if "POKÉMON" not in rows:
    press("X"); wait(40)
s=screen(); c=s.get("cursor")
print(c)
press("LEFT"); wait(10)
print(screen().get("cursor"))
press("A"); wait(50)
print(screen().get("text"), screen().get("cursor"))
press("R"); wait(60)
s=screen(); print(s.get("text"), s.get("cursor"))
film()
```

> Find your way through Galar Mine No. 2 to get back to Motostoke!  
> You can keep extra Pokémon in your Pokémon Boxes. You’ve got your own Boxes in the Pokémon storage system, which you can access at the Rotom Information terminals (Rotomi) found in Pokémon Centers everywhere. You can retrieve Pokémon from your Boxes at any Rotomi you visit, too!  

### Turn 664 · 04:19:47

I'm closing the tutorial and trying the selection mode that moves Pokémon directly.

```python
press("B"); wait(40)
s=screen(); print(s.get("cursor"))
press("Y"); wait(20)
s=screen(); print(s.get("text"), s.get("cursor"))
press("A"); wait(30)
s=screen(); print(s.get("text"), s.get("cursor"))
film(120)
```

> You can keep extra Pokémon in your Pokémon Boxes. You’ve got your own Boxes in the Pokémon storage system, which you can access at the Rotom Information terminals (Rotomi) found in Pokémon Centers everywhere. You can retrieve Pokémon from your Boxes at any Rotomi you visit, too!  

### Turn 665 · 04:20:03

Picking up works, so I'm carrying Percy onto Girder, then swapping Volt for Riff and Truffle for Ziggy. Each swap gets checked before the next.

```python
def tap(b,n=1):
    for i in range(n):
        press(b); wait(6)
def party_names():
    s=screen(); return [t[0] for t in (s.get("text") or []) if 280<=t[1]<=300 and t[2]>200]
tap("LEFT"); print(screen().get("cursor"))
tap("DOWN",2); c=screen().get("cursor"); print(c)
if c and c[0]=="Girder":
    press("A"); wait(30); n=party_names(); print(n, screen().get("cursor"))
    if "Percy" in n and "Girder" not in n:
        tap("RIGHT"); tap("UP",2); tap("RIGHT")
        s=screen(); print(s.get("cursor"), [t for t in s.get("text") if "Volt" in t[0]])
        if any("Volt" in t[0] for t in s.get("text")):
            press("A"); wait(30); tap("LEFT",2); print(screen().get("cursor"))
            tap("DOWN",4); c=screen().get("cursor"); print(c)
            if c and c[0]=="Riff":
                press("A"); wait(30); n=party_names(); print(n)
                tap("RIGHT"); tap("UP",4); tap("RIGHT",2)
                s=screen(); print([t for t in s.get("text") if "Truffle" in t[0]])
                if any("Truffle" in t[0] for t in s.get("text")):
                    press("A"); wait(30); tap("LEFT",3); tap("DOWN",5)
                    c=screen().get("cursor"); print(c)
                    if c and c[0]=="Ziggy":
                        press("A"); wait(30); print(party_names())
film()
```

### Turn 666 · 04:21:00

The team is rebuilt and the fallen are in the Box. I'm going back to the field and heading south towards the flag, watching for the mine entrance.

```python
press("B"); wait(50)
for i in range(4):
    s=screen()
    if not s.get("text"): break
    press("B"); wait(40)
print(screen().get("pos"), screen().get("text"))
press("PLUS"); wait(30)
r=walk("southeast",distance=2500); q=screen()
print(r.get("outcome"), r.get("why"), q.get("pos"), q.get("text"), q.get("exits"))
r=walk("south",distance=4000); q=screen()
print(r.get("outcome"), r.get("why"), q.get("pos"), q.get("text"), q.get("exits"), q.get("candidates"))
film(300)
```

> Find your way through Galar Mine No. 2 to get back to Motostoke!  
> You defeated Nessa! You’re quite the Trainer!  

### Turn 667 · 04:21:20

The road curves round the harbour to the right, so I'm following it east and then south.

```python
for d,dist in (("northeast",400),("east",4000),("southeast",3000),("south",3000)):
    r=walk(d,distance=dist); q=screen()
    print(d, r.get("outcome"), r.get("why"), q.get("pos"), q.get("text"), q.get("exits"), q.get("place"))
    if q.get("text") or r.get("outcome")=="screen changed": break
film(400)
```

### Turn 668 · 04:21:32

I've found the mine, and the game autosaved on entry. I'm riding deeper to the right, and the first wild Pokémon here is one I want to catch.

```python
r=walk("east",distance=2500); q=screen()
print(r.get("outcome"), r.get("why"), r.get("left"), q.get("pos"), q.get("text"), q.get("exits"), q.get("candidates"))
if not q.get("text") and r.get("outcome")!="screen changed":
    r=walk("east",distance=2500); q=screen()
    print(r.get("outcome"), r.get("why"), r.get("left"), q.get("pos"), q.get("text"), q.get("candidates"))
film(250)
```

### Turn 669 · 04:21:57

Those look like Shuckle, which would be a superb wall against a Dynamax ace. I'm running into the nearer one, and if the battle confirms a new species I'll start throwing Poké Balls.

```python
r=follow(233,140,121,118)
print(r.get("outcome"))
wait(20)
b=None
for i in range(6):
    b=battle_wait()
    print(b.get("outcome"))
    if b.get("outcome") in ("commands","field","choice"): break
s=screen(); rows=[t[0] for t in (s.get("text") or [])]
print(rows, s.get("pos"), s.get("hp_bar_percent"))
if "Fight" in rows and "Shuckle" in rows:
    for k in range(6):
        r=use_item("Poké Ball",None)
        print(k, r.get("outcome"), r.get("reason"))
        for i in range(3):
            if r.get("outcome")!="quiet": break
            r=battle_wait()
        s=screen(); rows=[t[0] for t in (s.get("text") or [])]
        print(rows[:8], s.get("hp_bar_percent"))
        own=(s.get("hp_bar_percent") or {}).get("own")
        if "Fight" not in rows or own is None or own<50: break
film(300)
```

### Turn 670 · 04:22:05

Bede got here first. Acorn leads, and as a Grass/Dark type it's immune to the Psychic moves I expect from him, so I'm taking the battle.

```python
b=None
for i in range(8):
    r=scene(2000); print(r.get("outcome"), r.get("log"))
    s=screen()
    if s.get("next_page"): advance(); wait(20); continue
    if r.get("outcome")=="battle" or "Fight" in [t[0] for t in (s.get("text") or [])]: break
    if s.get("cursor") and s.get("text"): break
    wait(30)
for i in range(6):
    s=screen(); rows=[t[0] for t in (s.get("text") or [])]
    if "Fight" in rows: break
    b=battle_wait(); print(b.get("outcome"))
    if b.get("outcome") not in ("quiet","commands"): break
s=screen(); rows=[t[0] for t in (s.get("text") or [])]
print(rows, s.get("hp_bar_percent"))
if "Fight" in rows: move("Razor Leaf")
```

> take part in a battle against low-level opponents.  
> crush weak opponents early on.  
> be up for a Pokémon battle.  
> Hold on a minute...  

### Turn 671 · 04:22:19

I'm accepting. Acorn will keep attacking while its HP is comfortable, and the script stops if it drops or something unexpected comes up.

```python
def rows_():
    s=screen(); return s,[t[0] for t in (s.get("text") or [])]
pick("Naturally!")
for i in range(8):
    b=battle_wait()
    if b.get("outcome")!="quiet": break
for step in range(25):
    s,rows=rows_()
    if "Fight" in rows:
        hp=None
        for t in rows:
            m=re.match(r"^(\d+)/(\d+)$",t)
            if m: hp=(int(m.group(1)),int(m.group(2)))
        print(rows[:7], s.get("hp_bar_percent"))
        if "Acorn" not in rows or not hp or hp[0]<36: break
        r=move("Razor Leaf")
        for i in range(5):
            if r.get("outcome")!="quiet": break
            r=battle_wait()
    elif any("about to send out" in t for t in rows):
        print(rows)
        advance(); wait(20)
        if "Keep current Pokémon" in rows_()[1]:
            pick("Keep current Pokémon")
        for i in range(5):
            r=battle_wait()
            if r.get("outcome")!="quiet": break
    else:
        r=battle_wait()
        if r.get("outcome") in ("field","choice"):
            s,rows=rows_()
            if any("about to send out" in t for t in rows): continue
            print("stop", r.get("outcome"), rows); break
```

> be up for a Pokémon battle.  
> Hold on a minute...  
> chosen by the chairman, will lose!  
> You are challenged by Pokémon Trainer Bede!  
> Pokémon Trainer Bede sent out Solosis!  
> I know you can do it!  
> Acorn used Razor Leaf!  
> Hmph. Looks like you’ve grown a bit.  
> Only a little bit, though!  
> The opposing Solosis used Endeavor!  

### Turn 672 · 04:23:08

Solosis used Endeavor, which only drags Acorn down to its own HP and can't knock it out alone. Acorn is faster and immune to Psychic, so I'll finish Solosis now, then decide on a switch before Bede's next Pokémon.

```python
def rows_():
    s=screen(); return s,[t[0] for t in (s.get("text") or [])]
for step in range(4):
    s,rows=rows_()
    if not("Fight" in rows and "Solosis" in rows): break
    opp=(s.get("hp_bar_percent") or {}).get("opponent")
    mv="Razor Leaf" if opp>20 else "Tackle"
    r=move(mv)
    for i in range(5):
        if r.get("outcome")!="quiet": break
        r=battle_wait()
    s,rows=rows_()
    print(mv, r.get("outcome"), rows[:8], s.get("hp_bar_percent"))
```

> Acorn used Razor Leaf!  
> The opposing Solosis used Endeavor!  
> Acorn used Tackle!  
> The opposing Solosis fainted!  
> Your Pokémon gained Exp. Points!  
> Ember grew to Lv. 23!  
> Volt grew to Lv. 15!  
> Pokémon Trainer Bede is about to send out Ponyta.  

### Turn 673 · 04:24:01

Acorn is at 7 HP, so I'm using the free switch to bring in Ember, who should be faster and gains Speed with every Flame Charge.

```python
def rows_():
    s=screen(); return s,[t[0] for t in (s.get("text") or [])]
def bw():
    for i in range(6):
        r=battle_wait()
        if r.get("outcome")!="quiet": break
    return r
def hp_(rows):
    for t in rows:
        m=re.match(r"^(\d+)/(\d+)$",t)
        if m: return int(m.group(1)),int(m.group(2))
advance(); wait(20)
pick("Switch Pokémon"); wait(40)
for i in range(6):
    c=screen().get("cursor")
    if c and c[0]=="Ember": break
    press("DOWN"); wait(6)
c=screen().get("cursor"); print(c)
if c and c[0]=="Ember":
    press("A"); wait(25); pick("Swap Pokémon"); bw()
    for step in range(12):
        s,rows=rows_()
        if "Fight" in rows:
            h=hp_(rows); print(rows[:7], s.get("hp_bar_percent"))
            if "Ember" not in rows or not h or h[0]<34: break
            r=move("Flame Charge")
            if r.get("outcome")=="quiet": r=bw()
        elif any("about to send out" in t for t in rows):
            print(rows)
            if (hp_(rows) or (99,))[0]<34: break
            advance(); wait(20)
            s,rows=rows_(); h=hp_(rows); print(h)
            if not h or h[0]<45: break
            pick("Keep current Pokémon"); bw()
        else:
            r=bw()
            if r.get("outcome") in ("field","choice"):
                s,rows=rows_()
                if any("about to send out" in t for t in rows): continue
                print("stop", r.get("outcome"), rows); break
```

> Pokémon Trainer Bede is about to send out Ponyta.  
> Will you switch your Pokémon?  
> Boosts the Pokémon’s Speed stat in harsh sunlight.  
> Keen eyes prevent other Pokémon from lowering this Pokémon’s accuracy.  
> The Pokémon is so lucky that the critical-hit ratios of its moves are boosted.  
> Powers up Fire-type moves when the Pokémon’s HP is low.  
> Acorn, switch out!  
> Pokémon Trainer Bede sent out Ponyta!  
> Ember used Flame Charge!  
> Ember’s Speed rose!  
> The opposing Ponyta used Confusion!  
> The opposing Ponyta fainted!  
> Your Pokémon gained Exp. Points!  
> Talon grew to Lv. 23!  
> Percy grew to Lv. 15!  
> Pokémon Trainer Bede is about to send out Gothita.  
> Pokémon Trainer Bede sent out Gothita!  
> A critical hit!  
> The opposing Gothita used Psybeam!  
> The opposing Gothita fainted!  
> Pokémon Trainer Bede is about to send out Hatenna.  

### Turn 674 · 04:26:34

Hatenna is Bede's last known Pokémon. Ember could probably finish it, but a crit would leave it nearly down at 36 HP. Talon is at full health and should also be faster, so I'm switching.

```python
def bw():
    for i in range(6):
        r=battle_wait()
        if r.get("outcome")!="quiet": break
    return r
def rows_():
    s=screen(); return s,[t[0] for t in (s.get("text") or [])]
def hp_(rows):
    for t in rows:
        m=re.match(r"^(\d+)/(\d+)$",t)
        if m: return int(m.group(1)),int(m.group(2))
pick("Switch Pokémon"); wait(40)
press("DOWN"); wait(8)
c=screen().get("cursor"); print(c)
if c and c[0]=="Talon":
    press("A"); wait(25); pick("Swap Pokémon"); bw()
    for step in range(8):
        s,rows=rows_()
        if "Fight" in rows:
            h=hp_(rows); print(rows[:7], s.get("hp_bar_percent"))
            if "Talon" not in rows or not h or h[0]<30: break
            r=move("Pluck")
            if r.get("outcome")=="quiet": r=bw()
        elif any("about to send out" in t for t in rows):
            print(rows); break
        else:
            r=bw()
            if r.get("outcome") in ("field","choice"):
                print("stop", r.get("outcome"), rows_()[1]); break
```

> Will you switch your Pokémon?  
> Powers up Fire-type moves when the Pokémon’s HP is low.  
> Keen eyes prevent other Pokémon from lowering this Pokémon’s accuracy.  
> Ember, switch out!  
> Not everyone can corner my team like this!  
> Pokémon Trainer Bede sent out Hatenna!  
> The opposing Hatenna shuddered!  
> Talon used Pluck!  
> suppose I may as well try out this move.  
> The opposing Hatenna used Psybeam!  

### Turn 675 · 04:27:45

Talon moves first and Hatenna has about 13% left, so one more Pluck should end it. After Bede's lines I'll heal all three fighters before going near a wild Pokémon.

```python
r=move("Pluck")
for i in range(15):
    s=screen(); rows=[t[0] for t in (s.get("text") or [])]
    if "Fight" in rows or any("about to send out" in t for t in rows): break
    if s.get("next_page"): advance(); wait(10); continue
    if s.get("cursor") and rows: break
    r=scene(1500) if s.get("place") else battle_wait()
    s=screen()
    if not s.get("text") and s.get("place") not in (None,"unknown"): break
    wait(20)
s=screen(); rows=[t[0] for t in (s.get("text") or [])]
print(rows, s.get("pos"), s.get("place"))
if not rows and s.get("place") not in (None,"unknown"):
    r=use_item("Super Potion",["Acorn","Talon","Ember"])
    print(r.get("used"), r.get("reason"), r.get("party"))
```

> Talon used Pluck!  
> The opposing Hatenna fainted!  
> Your Pokémon gained Exp. Points!  
> Percy grew to Lv. 16!  
> the move Air Cutter.  
> replaced with Air Cutter?  

### Turn 676 · 04:28:15

Percy wants Air Cutter, which suits its Super Luck ability well. I'm replacing Gust, then finishing the scene and healing.

```python
def rows_():
    s=screen(); return s,[t[0] for t in (s.get("text") or [])]
print(pick("Forget an old move").get("outcome")); wait(40)
print(pick("Gust").get("outcome")); wait(20)
s,rows=rows_()
if any("forget Gust" in t for t in rows):
    pick("Yes"); wait(30)
for i in range(18):
    s,rows=rows_()
    if any("Should an old move" in t for t in rows) or "Fight" in rows or any("about to send out" in t for t in rows): break
    if s.get("next_page"): advance(); wait(10); continue
    if s.get("cursor") and rows: break
    if not rows and s.get("place") not in (None,"unknown"): break
    r=scene(1500) if s.get("place") else battle_wait()
    print(r.get("outcome"))
    wait(20)
s,rows=rows_()
print(rows, s.get("pos"), s.get("place"))
if not rows and s.get("place") not in (None,"unknown"):
    r=use_item("Super Potion",["Acorn","Talon","Ember"])
    print(r.get("used"), r.get("reason"), r.get("party"))
```

> replaced with Air Cutter?  
> A gust of wind is whipped up by wings and launched at the target to inflict damage.  
> and learn Air Cutter?  
> Percy forgot Gust!  
> And it learned Air Cutter instead!  
> Acorn grew to Lv. 23!  
> You defeated Pokémon Trainer Bede!  
> I should let you win!  
> You got 2,760 for winning!  

### Turn 677 · 04:28:49

Bede is beaten without a loss. I'll hear him out, heal the three fighters, and look around for the Shuckle again.

```python
for i in range(8):
    r=scene(1500); s=screen()
    if s.get("next_page"): advance(); wait(20); continue
    if s.get("text"): break
    if not r.get("log"): break
    wait(30)
s=screen(); print(s.get("text"), s.get("pos"))
if not s.get("text"):
    wait(20)
    r=use_item("Super Potion",["Acorn","Talon","Ember"])
    print(r.get("outcome"), r.get("used"), r.get("reason"))
    s=screen(); print(s.get("pos"), s.get("candidates"))
```

> You’re not weak—you just lack talent.  
> are pretty slim, I must say. Here, I’ll give you this.  
> Something to show you at least tried.  
> You got Bede’s League Card!  
> You put the League Card in your album.  

### Turn 678 · 04:29:29

I'll check the party and heal the three hurt Pokémon while the field is quiet, then look around.

```python
p=party()
print(p)
hurt=[m["name"] for m in p.get("party",[]) if m.get("hp") is not None and m.get("max_hp") and m["max_hp"]-m["hp"]>=18]
print(hurt)
for n in hurt:
    r=use_item("Super Potion",n)
    print(n,r.get("used"),r.get("reason"),r.get("outcome"))
s=screen()
print(s.get("pos"),s.get("text"),s.get("candidates"))
film()
```

> Find Kabu in Galar Mine No. 2!  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> Which Pokémon will you use it on?  

### Turn 679 · 04:30:39

The small orange and blue creatures up-left look like water types, which would be ideal against Kabu, so I'll run into the orange one.

```python
r=follow(240,160,124,96)
print(r)
s=screen()
print(s.get("text"),s.get("pos"))
if not s.get("text"):
    print(wait(30))
film()
```

### Turn 680 · 04:30:45

I'll steer by stick toward them and check the picture as I go.

```python
for i in range(5):
    r=stick(-0.78,0.62,14)
    s=screen()
    print(s.get("pos"),s.get("text"))
    if s.get("text"): break
if s.get("text"):
    print(battle_wait())
film()
```

### Turn 681 · 04:30:56

It's just right and slightly below me now; I'll walk straight into it.

```python
def hit(s): return bool(s.get("text"))
r=follow(240,160,334,184)
print(r.get("outcome"),r.get("why"))
s=screen()
if not hit(s) and r.get("outcome")!="scene":
    for d in [(0.93,-0.36),(0.93,-0.36),(0.5,-0.86)]:
        stick(d[0],d[1],14)
        s=screen(); print(s.get("pos"),s.get("text"))
        if hit(s): break
if hit(s): print(battle_wait())
film()
```

> You encountered a wild Shellos!  
> I know you can do it!  

### Turn 682 · 04:31:14

A Shellos, exactly the kind of catch I wanted for Kabu. Its catch rate is good, so I'll throw balls right away.

```python
s=screen()
for i in range(5):
    r=use_item("Poké Ball",None)
    print(i,r.get("outcome"),r.get("messages"),r.get("hp_changes"))
    s=screen()
    t=[x[0] for x in (s.get("text") or [])]
    own=(s.get("hp_bar_percent") or {}).get("own")
    print(t,own)
    if not("Fight" in t and "Bag" in t): break
    if own is not None and own<45: break
film()
```

> A spray-type medicine for treating wounds. It can be used to restore 20 HP to a single Pokémon.  
> A device for catching wild Pokémon. It’s thrown like a ball at a Pokémon, comfortably encapsulating its target.  
> You used a Poké Ball.  
> The Pokémon broke free!  
> The wild Shellos used Water Pulse!  
> It’s not very effective...  
> Shellos was caught!  
> Your Pokémon gained Exp. Points!  
> Volt grew to Lv. 16!  
> the move Shock Wave.  
> replaced with Shock Wave?  

### Turn 683 · 04:32:15

Caught in two throws. Volt should learn Shock Wave; I need to see its moves first.

```python
r=pick("Forget an old move"); print(r.get("outcome"))
wait(40)
s=screen(); print([ (x[0],x[1],x[2]) for x in s.get("text",[])], s.get("cursor"))
```

> replaced with Shock Wave?  
> A physical attack in which the user charges and slams into the target with its whole body.  

### Turn 684 · 04:32:25

Leer goes; Shock Wave comes in, then I'll name the Shellos.

```python
r=pick("Leer"); print(r.get("outcome")); wait(20)
s=screen(); print([x[0] for x in s.get("text",[])][-8:],s.get("cursor"))
r=pick("Yes"); print(r.get("outcome")); wait(30)
for i in range(10):
    s=screen()
    t=[x[0] for x in (s.get("text") or [])]
    print(t[-6:],s.get("cursor"),s.get("next_page"),bool(s.get("keyboard")))
    if s.get("keyboard") or s.get("cursor"): break
    r=scene(300)
    print(r.get("outcome"),r.get("log"))
    if r.get("outcome") in("choice","keyboard"): break
```

> A physical attack in which the user charges and slams into the target with its whole body.  
> The user launches a weak jolt of electricity that paralyzes the target.  
> The user gives opposing Pokémon an intimidating leer that lowers the Defense stat.  
> and learn Shock Wave?  

### Turn 685 · 04:32:42

```python
done=False
for i in range(16):
    s=screen()
    t=[x[0] for x in (s.get("text") or [])]
    c=s.get("cursor")
    if s.get("keyboard"):
        print("kb",type_name("Marina")); wait(40); continue
    if "Yes" in t and any("nickname" in x for x in t):
        print("nick",pick("Yes").get("outcome")); wait(45); continue
    if s.get("next_page"):
        a=advance(); print([p for p in a.get("log",[])]); wait(20); continue
    if c and not str(c[0]).startswith("L_cursor"):
        print("stop",t,c); break
    if not t and s.get("pos") and s["pos"][0]>0: print("field"); break
    if any("Pokédex" in x or "No. " in x or "Next" in x for x in t):
        print(t); press("A"); wait(30); continue
    wait(30)
```

> Volt forgot Leer!  
> And it learned Shock Wave instead!  
> There’s speculation that its appearance is determined by what it eats, but the truth remains elusive.  
> Where do you want to send Marina to?  

### Turn 686 · 04:33:12

Marina joins the party in Percy's place.

```python
r=pick("Add to your party"); print(r.get("outcome")); wait(45)
s=screen(); print([x for x in s.get("text",[])],s.get("cursor"))
film()
```

> Where do you want to send Marina to?  
> Please select a Pokémon to swap from your party.  

### Turn 687 · 04:33:20

```python
advance(); wait(30)
s=screen(); print([x[0] for x in s.get("text",[])],s.get("cursor"))
for i in range(6):
    c=s.get("cursor")
    if c and c[0]=="Percy": break
    press("DOWN"); wait(6); s=screen(); print(s.get("cursor"))
if s.get("cursor") and s["cursor"][0]=="Percy":
    press("A"); wait(30)
    s=screen(); print([x[0] for x in s.get("text",[])],s.get("cursor"))
film()
```

> Please select a Pokémon to swap from your party.  
> and Percy will be sent to a Box.  

### Turn 688 · 04:33:35

Closing this out, then riding back past the pond and on to the southeast.

```python
r=scene(400); print(r.get("outcome"),r.get("log"))
for i in range(6):
    s=screen()
    if s.get("pos") and s["pos"][0]>0 and not s.get("text"): break
    if s.get("next_page"): advance()
    wait(40)
print(s.get("pos"),s.get("text"))
if s.get("pos") and s["pos"][0]>0:
    print("bike",press("PLUS").get("changed")); wait(30)
    r=go(7300,2620); print(r.get("outcome"),r.get("why"),r.get("left"))
    r=walk("southeast",distance=4000); print(r.get("outcome"),r.get("why"),r.get("left"),r.get("trail"))
    s=screen(); print(s.get("pos"),s.get("text"))
film()
```

> and Percy will be sent to a Box.  

### Turn 689 · 04:33:43

On the bike. Heading southeast past the pond.

```python
r=go(7300,2620); print(r.get("outcome"),r.get("why"),r.get("left"))
for d in ["southeast","southeast","east"]:
    r=walk(d,distance=3500); s=screen()
    print(d,r.get("outcome"),r.get("why"),r.get("left"),s.get("pos"),s.get("text"))
    if s.get("text"): break
film()
```

### Turn 690 · 04:33:49

Another Shellos: Acorn's Grass moves hit it hard, so it's quick experience for everyone.

```python
r=battle_wait(); print(r.get("outcome"))
r=move("Razor Leaf"); print(r.get("outcome"),r.get("messages"))
for i in range(4):
    s=screen(); t=[x[0] for x in s.get("text",[])]
    print(t,s.get("cursor"),s.get("pos"))
    if "Fight" in t: move("Razor Leaf"); continue
    if "Forget an old move" in t or (not t and s["pos"][0]>0): break
    battle_wait()
```

> You encountered a wild Shellos!  
> I know you can do it!  
> Acorn used Razor Leaf!  
> It’s super effective!  
> The wild Shellos used Water Pulse!  
> It’s not very effective...  
> The wild Shellos fainted!  
> Your Pokémon gained Exp. Points!  
> You encountered a wild Scraggy!  
> The wild Scraggy used Protect!  
> The wild Scraggy protected itself!  
> The wild Scraggy used Sand Attack!  

### Turn 691 · 04:34:45

Scraggy's Fighting moves could one-shot Acorn, so I'll switch to Talon, which resists them and hits back super effectively.

```python
r=battle_wait(); print(r.get("outcome"))
s=screen(); t=[x[0] for x in s.get("text",[])]; print(t,s.get("cursor"),s.get("hp_bar_percent"))
if "Pokémon" in t and "Fight" in t:
    for i in range(3):
        if (s.get("cursor") or [""])[0]=="Pokémon": break
        press("DOWN"); wait(5); s=screen()
    press("A"); wait(35)
    press("DOWN"); wait(8); s=screen(); print(s.get("cursor"))
    if (s.get("cursor") or [""])[0]=="Talon":
        press("A"); wait(20); s=screen(); print([x[0] for x in s.get("text",[])][-8:],s.get("cursor"))
        r=pick("Swap Pokémon"); print(r.get("outcome"))
        r=battle_wait(); print(r.get("outcome"))
        s=screen(); t=[x[0] for x in s.get("text",[])]; print(t,s.get("hp_bar_percent"))
        if "Fight" in t and "Talon" in t:
            move("Pluck")
```

> Acorn’s accuracy fell!  
> Boosts the Pokémon’s Speed stat in harsh sunlight.  
> Keen eyes prevent other Pokémon from lowering this Pokémon’s accuracy.  
> You’re in charge, Talon!  
> The wild Scraggy used Sand Attack!  
> Talon’s accuracy was not lowered!  
> Talon used Pluck!  
> It’s super effective!  
> The wild Scraggy used Beat Up!  

### Turn 692 · 04:35:13

One sliver left. Finish it, then swap Talon to the front for safer wild encounters and ride southeast.

```python
r=move("Pluck"); print(r.get("outcome"))
ok=False
for i in range(6):
    s=screen(); t=[x[0] for x in s.get("text",[])]
    if "Fight" in t: move("Pluck"); continue
    if "Forget an old move" in t: print(t); break
    if not t and s["pos"][0]>0: ok=True; break
    battle_wait()
if ok:
    r=swap("Acorn","Talon"); print(r.get("order"),r.get("reason"))
    for d in [(7300,2620)]:
        r=go(*d); print(r.get("outcome"),r.get("left"))
    s=screen(); print(s.get("pos"),s.get("text"))
    if not s.get("text") and s["pos"][0]>0:
        r=walk("southeast",distance=4000); print(r.get("outcome"),r.get("why"),r.get("left"),r.get("trail"))
        s=screen(); print(s.get("pos"),s.get("text"))
film(240)
```

> The wild Scraggy used Protect!  
> Talon used Pluck!  
> The wild Scraggy protected itself!  
> It’s super effective!  
> Your Pokémon gained Exp. Points!  
> Find Kabu in Galar Mine No. 2!  
> Dynamax Pokémon spotted in the Wild Area!  
> Which Pokémon do you want to swap with?  
> You encountered a wild Shuckle!  
> I know you can do it!  

### Turn 693 · 04:36:01

Shuckle takes forever to knock out and the place is used, so I'll run and keep moving.

```python
def flee():
    r=battle_wait()
    s=screen(); t=[x[0] for x in s.get("text",[])]
    if "Run" not in t: return s
    press("UP"); wait(4); s=screen()
    if (s.get("cursor") or [""])[0]!="Run":
        for i in range(4):
            if (s.get("cursor") or [""])[0]=="Run": break
            press("DOWN"); wait(4); s=screen()
    press("A"); wait(60); battle_wait()
    for i in range(8):
        s=screen()
        if s["pos"][0]>0 and not s.get("text"): break
        wait(30)
    return s
s=flee(); print(s.get("pos"),[x[0] for x in s.get("text",[])])
if s["pos"][0]>0:
    # keep low, away from the wandering ones
    for tgt in [(6800,2250),(7300,2650),(7900,3250),(8600,3700)]:
        r=go(*tgt); s=screen(); print(tgt,r.get("outcome"),r.get("why"),r.get("left"),s.get("pos"),[x[0] for x in s.get("text",[])][:3])
        if s["pos"][0]<=0: break
film(300)
```

> You got away safely!  

### Turn 694 · 04:36:17

A mine worker has spotted me. Into the trainer battle.

```python
r=scene(1500); print(r.get("outcome"),r.get("log"))
s=screen(); print([x[0] for x in s.get("text",[])],s.get("cursor"),s.get("hp_bar_percent"))
if not any(x[0]=="Fight" for x in s.get("text",[])):
    print(battle_wait().get("outcome")); s=screen(); print([x[0] for x in s.get("text",[])])
film()
```

> mean to say is...please battle me!  
> You are challenged by Worker Francis!  
> Worker Francis sent out Carkol!  
> I know you can do it!  

### Turn 695 · 04:36:36

Carkol is Rock/Fire: a perfect first opponent for Marina, whose Water Pulse does 4x.

```python
def switch(name,idx):
    s=screen()
    for i in range(4):
        if (s.get("cursor") or [""])[0]=="Pokémon": break
        press("DOWN"); wait(4); s=screen()
    press("A"); wait(35)
    for i in range(idx): press("DOWN"); wait(6)
    s=screen()
    if (s.get("cursor") or [""])[0]!=name: print("cursor",s.get("cursor")); return None
    press("A"); wait(20); print(pick("Swap Pokémon").get("outcome"))
    return battle_wait()
r=switch("Marina",2)
if r:
    s=screen(); print([x[0] for x in s.get("text",[])],s.get("hp_bar_percent"))
    if any(x[0]=="Fight" for x in s.get("text",[])):
        print(move("Water Pulse"))
```

> Keen eyes prevent other Pokémon from lowering this Pokémon’s accuracy.  
> Boosts the Pokémon’s Speed stat in harsh sunlight.  
> Items held by the Pokémon are stuck fast and cannot be removed by other Pokémon.  
> Talon, switch out!  
> The opposing Carkol used Ancient Power!  
> The opposing Carkol used Rapid Spin!  
> The opposing Carkol’s Speed rose!  
> Marina used Water Pulse!  
> It’s super effective!  
> The opposing Carkol became confused!  
> The opposing Carkol’s Speed rose drastically!  

### Turn 696 · 04:37:38

Marina even has Recover, which makes a superb wall. Finishing Carkol.

```python
r=move("Water Pulse"); print(r.get("outcome"))
for i in range(10):
    s=screen(); t=[x[0] for x in s.get("text",[])]
    print(i,t[-6:],s.get("cursor"),s.get("pos"))
    if "Fight" in t:
        o=(s.get("hp_bar_percent") or {})
        if "Carkol" in t and o.get("own",0)>35: move("Water Pulse"); continue
        break
    if any(x in t for x in ["Forget an old move","Keep current Pokémon"]): break
    if not t and s["pos"][0]>0: break
    r=battle_wait()
    if r.get("outcome")=="quiet": advance()
film()
```

> The opposing Carkol is confused!  
> The opposing Carkol used Rapid Spin!  
> Marina used Water Pulse!  
> It’s super effective!  
> A critical hit!  
> The opposing Carkol fainted!  
> Your Pokémon gained Exp. Points!  
> Talon grew to Lv. 24!  
> Ember grew to Lv. 24!  
> the move Agility.  
> replaced with Agility?  

### Turn 697 · 04:38:24

Ember doesn't need Agility; Flame Charge already covers speed.

```python
r=pick("Keep old moves"); print(r.get("outcome")); wait(20)
for i in range(14):
    s=screen(); t=[x[0] for x in s.get("text",[])]
    print(i,t[-5:],s.get("cursor"),s.get("pos"))
    if not t and s["pos"][0]>0: break
    if "Forget an old move" in t or "Keep current Pokémon" in t or "Fight" in t: break
    if s.get("next_page"): advance(); continue
    r=battle_wait()
    if r.get("outcome")=="quiet": scene(200)
```

> replaced with Agility?  
> Truffle grew to Lv. 20!  
> You defeated Worker Francis!  
> A loss is a loss! My Pokémon lost its energy, too!  
> You got 2,100 for winning!  

### Turn 698 · 04:38:46

An item ball sits just to the right; I'll grab it on the way, then continue southeast.

```python
wait(20)
r=follow(240,160,371,117,talk=True); print(r.get("outcome"),r.get("state",{}).get("pos"))
s=screen(); print([x[0] for x in s.get("text",[])],s.get("pos"))
if s.get("text"):
    print(scene(300).get("log")); 
    s=screen()
    if s.get("text"): press("A"); wait(20)
s=screen(); print(s.get("pos"),[x[0] for x in s.get("text",[])])
film()
```

### Turn 699 · 04:38:57

I'm pressed against the worker; stepping off first, then to the item.

```python
stick(0.6,-0.8,8)
s=screen(); print(s.get("pos"))
r=go(8800,3150); print(r.get("outcome"),r.get("why"),r.get("nearest"),r.get("left"))
s=screen(); print(s.get("pos"))
r=go(8900,2990,talk=True); print(r.get("outcome"),r.get("why"),r.get("nearest"))
wait(20); s=screen(); print(s.get("pos"),[x[0] for x in s.get("text",[])])
if s.get("text"):
    print(scene(300).get("log")); s=screen()
    if s.get("text"): press("A"); wait(20)
film()
```

### Turn 700 · 04:39:07

Right beside it. Take it, then ride down along the lit wall to the south.

```python
stick(0.95,-0.3,3)
press("A"); wait(20)
s=screen(); print([x[0] for x in s.get("text",[])])
if s.get("text"):
    print(scene(300).get("log")); s=screen()
    if s.get("text"): press("A"); wait(20)
for tgt in [(8560,3500),(8760,3900),(9000,4500),(9100,5300)]:
    r=go(*tgt); s=screen(); print(tgt,r.get("outcome"),r.get("why"),r.get("nearest"),r.get("left"),s.get("pos"),[x[0] for x in s.get("text",[])][:3])
    if s["pos"][0]<=0 or s.get("text"): break
film(300)
```

> A somewhat different Poké Ball that makes it easier to catch wild Pokémon at night or in dark places such as caves.  

### Turn 701 · 04:39:43

I'll ride down-left along the near side of the second pond, where the path seems to continue.

```python
for d,dist in (("southwest",900),("southwest",1200),("west",1200),("southwest",1000)):
    r=walk(d,distance=dist,center=False)
    s=screen()
    print(d,r.get("outcome"),r.get("distance"),r.get("why"),r.get("nearest"),s.get("pos"),s.get("text"),s.get("exits"))
    if s.get("text"):
        break
print(screen().get("candidates"))
film()
```

> When I’m tired of work, it’s time for a battle!  
> I’ll show you the muscles I’ve built up!  

### Turn 702 · 04:39:51

A trainer battle starts; I'll follow it to the first command screen.

```python
advance()
r=battle_wait()
print(r.get("outcome"))
s=screen()
if not s.get("text"):
    r=battle_wait()
print(screen().get("text"))
film(60)
```

> You are challenged by Worker Yvonne!  
> Worker Yvonne sent out Roggenrola!  
> I know you can do it!  

### Turn 703 · 04:40:09

Rock is bad for Talon, so I'll switch to Acorn and use Razor Leaf.

```python
press("DOWN"); press("A"); wait(35)
press("DOWN"); press("A"); wait(20)
s=screen(); print(s.get("text"))
r=pick("Swap Pokémon"); print(r.get("outcome"))
r=battle_wait(); print(r.get("outcome"))
s=screen(); print(s.get("text"))
if any("Acorn" in t[0] for t in (s.get("text") or [])):
    print(move("Razor Leaf"))
```

> Keen eyes prevent other Pokémon from lowering this Pokémon’s accuracy.  
> Boosts the Pokémon’s Speed stat in harsh sunlight.  
> Talon, switch out!  
> The opposing Roggenrola used Smack Down!  
> Acorn used Razor Leaf!  
> It’s super effective!  
> The opposing Roggenrola’s Defense fell!  
> The opposing Roggenrola’s Speed rose sharply!  
> The opposing Roggenrola used Tackle!  

### Turn 704 · 04:41:03

Acorn survives another hit, even a crit, so I'll finish with Razor Leaf.

```python
r=move("Razor Leaf"); print(r.get("outcome"))
print(screen().get("text"))
```

> Acorn used Razor Leaf!  
> It’s super effective!  
> The opposing Roggenrola fainted!  
> Your Pokémon gained Exp. Points!  
> Worker Yvonne is about to send out Timburr.  

### Turn 705 · 04:41:24

Timburr is Fighting, so I'll switch to Talon and use Pluck.

```python
print(advance().get("log")); wait(20)
r=pick("Switch Pokémon"); print(r.get("outcome")); wait(35)
press("DOWN"); press("A"); wait(20)
r=pick("Swap Pokémon"); print(r.get("outcome"))
r=battle_wait(); print(r.get("outcome"))
s=screen(); t=[x[0] for x in (s.get("text") or [])]; print(t)
if "Fight" in t and "Talon" in t:
    r=move("Pluck"); print(r.get("outcome"))
```

> Worker Yvonne is about to send out Timburr.  
> Will you switch your Pokémon?  
> Boosts the Pokémon’s Speed stat in harsh sunlight.  
> Keen eyes prevent other Pokémon from lowering this Pokémon’s accuracy.  
> Acorn, switch out!  
> Worker Yvonne sent out Timburr!  
> Talon used Pluck!  
> It’s super effective!  
> The opposing Timburr used Rock Throw!  

### Turn 706 · 04:42:12

Talon moves first and Timburr is nearly down, so Pluck again.

```python
r=move("Pluck"); print(r.get("outcome"))
s=screen()
if s.get("text"):
    r=scene(900); print(r.get("outcome"),r.get("log"))
s=screen(); print(s.get("text"),s.get("pos"))
if s.get("pos") and s["pos"][0]!=0 and not s.get("text"):
    r=use_item("Super Potion",["Marina","Acorn","Talon"]); print(r.get("used"),r.get("reason"))
film(60)
```

> Talon used Pluck!  
> It’s super effective!  
> The opposing Timburr fainted!  
> Your Pokémon gained Exp. Points!  
> Acorn grew to Lv. 24!  
> the move Payback.  
> replaced with Payback?  

### Turn 707 · 04:42:42

Payback gives Acorn a STAB Dark move, so it replaces Tackle; then I'll finish up and heal.

```python
pick("Forget an old move"); wait(40)
r=pick("Tackle"); print(r.get("outcome")); wait(20)
r=pick("Yes"); print(r.get("outcome")); wait(30)
print(advance().get("log"))
r=scene(1200); print(r.get("outcome"),r.get("log"))
s=screen(); print(s.get("text"),s.get("pos"))
if s.get("pos") and s["pos"][0]!=0 and not s.get("text"):
    r=use_item("Super Potion",["Marina","Acorn","Talon"]); print(r.get("used"),r.get("reason"))
film(60)
```

> replaced with Payback?  
> A physical attack in which the user charges and slams into the target with its whole body.  
> and learn Payback?  
> Acorn forgot Tackle!  
> And it learned Payback instead!  
> Volt grew to Lv. 17!  
> You defeated Worker Yvonne!  
> You got 2,100 for winning!  

### Turn 708 · 04:43:14

I'll close the win text, heal the three hurt Pokémon, then keep riding south-west.

```python
advance(); wait(60)
for i in range(3):
    s=screen()
    if s.get("pos") and s["pos"][0]!=0 and not s.get("text"): break
    r=scene(400); print(r.get("outcome"),r.get("log")); wait(30)
r=use_item("Super Potion",["Marina","Acorn","Talon"]); print(r.get("used"),r.get("reason"))
for d,dist in (("southwest",900),("south",900),("southwest",1000)):
    r=walk(d,distance=dist,center=False)
    s=screen()
    print(d,r.get("outcome"),r.get("distance"),r.get("why"),r.get("nearest"),s.get("pos"),s.get("text"))
    if s.get("text"): break
film()
```

> You got 2,100 for winning!  
> Find Kabu in Galar Mine No. 2!  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> Which Pokémon will you use it on?  

### Turn 709 · 04:43:57

I've run into two Team Yell grunts with the whole team healed, so I'll follow the scene.

```python
for i in range(3):
    r=scene(1500); print(r.get("outcome"),r.get("log"))
    s=screen(); t=[x[0] for x in (s.get("text") or [])]; print(t,s.get("pos"))
    if t: break
if not t:
    stick(-1,0,10); r=scene(1000); print(r.get("outcome"),r.get("log"))
film()
```

> ’Scuse me, mate, sorry to bother you...  
> Crikey, but that’s really somethin’!  
> I’d love a battle against a great Trainer like you.  
> Well, look at you, Claude!  
> Surrounded by adoring fans, eh?  
> You’ll even be showing up Lee pretty soon!  
> Oi, jog on, mate!  
> conversation here?  
> who’ll be your next Champion?  
> Oooh, so we’ve got a joker here, eh?  
> You’re so funny, I forgot to laugh.  
> You think I’m joking? I’ll prove it, then!  
> end with some laughs!  
> Let’s take ’em on together, Claude!  
> You ready, mate?  

### Turn 710 · 04:44:24

The team is healthy and Hop heals and helps, so I'll accept.

```python
r=pick("Yes"); print(r.get("outcome"))
for i in range(3):
    r=scene(1500); print(r.get("outcome"),r.get("log"))
    if r.get("outcome") in ("battle","commands"): break
r=battle_wait(); print(r.get("outcome"))
s=screen(); print(s.get("text"))
film(60)
```

> Let’s take ’em on together, Claude!  
> You ready, mate?  
> Champion himself!  
> We’ll show you just what that means!  
> kids that the Gym Challenge’s no joke!  
> You better not be yell-ow!  
> one at a time...  
> The Team Yell Grunt sent out Linoone!  
> The Team Yell Grunt sent out Thievul!  
> Pokémon Trainer Hop sent out Wooloo!  

### Turn 711 · 04:44:51

Talon will Pluck Thievul, stopping to check the target choice.

```python
r=move("Pluck"); print(r.get("outcome"))
s=screen(); print(s.get("text"),s.get("cursor"))
press("A"); r=battle_wait(); print(r.get("outcome")); print(screen().get("text"))
film(300)
```

> The opposing Linoone used Night Slash!  
> Talon used Pluck!  
> The opposing Thievul used Snarl!  
> Talon avoided the attack!  
> Wooloo’s Sp. Atk fell!  
> Wooloo used Double Kick!  
> It’s super effective!  
> The Pokémon was hit 2 times!  

### Turn 712 · 04:45:29

Thievul is at 22 percent, so another Pluck should finish it.

```python
r=move("Pluck"); print(r.get("outcome"))
print(screen().get("cursor"))
press("A"); r=battle_wait(); print(r.get("outcome")); print(screen().get("text"))
```

> The opposing Linoone used Night Slash!  
> Wooloo fainted!  
> Talon used Pluck!  
> The opposing Thievul fainted!  
> Your Pokémon gained Exp. Points!  
> Marina grew to Lv. 21!  
> The Team Yell Grunt sent out Liepard!  
> Hop sent out Corvisquire!  
> The opposing team is too nervous to eat Berries!  

### Turn 713 · 04:46:17

Talon is at full HP, so I'll repeat Pluck on Liepard while his HP stays above 40.

```python
for i in range(3):
    r=move("Pluck"); print(r.get("outcome"))
    c=screen().get("cursor")
    if r.get("outcome")=="choice" and c and str(c[0]).startswith("P_cursor"):
        press("A"); r=battle_wait(); print(r.get("outcome"))
    s=screen(); t=[x[0] for x in (s.get("text") or [])]; print(t)
    if r.get("outcome")!="commands" or "Talon" not in t: break
    h=[x for x in t if x.endswith("/67")]
    if not h or int(h[0].split("/")[0])<40: break
```

> The opposing Liepard used Fury Swipes!  
> Corvisquire avoided the attack!  
> The opposing Linoone used Night Slash!  
> Corvisquire used Pluck!  
> Talon used Pluck!  
> The Pokémon was hit 5 times!  
> The opposing Liepard fainted!  
> Your Pokémon gained Exp. Points!  
> Talon grew to Lv. 25!  
> Truffle grew to Lv. 21!  
> the move String Shot.  
> replaced with String Shot?  

### Turn 714 · 04:47:42

I'll decline String Shot. Talon is low and Linoone's Night Slash can crit, so Ember comes in for him.

```python
r=pick("Keep old moves"); print(r.get("outcome")); wait(30)
r=battle_wait(); print(r.get("outcome"))
s=screen(); t=[x[0] for x in (s.get("text") or [])]; print(t, s.get("cursor"))
if "Fight" not in t:
    r=battle_wait(); print(r.get("outcome")); t=[x[0] for x in (screen().get("text") or [])]; print(t)
if "Fight" in t:
    press("DOWN"); press("A"); wait(35)
    print(screen().get("text"),screen().get("cursor"))
    film(60)
```

> replaced with String Shot?  
> Keen eyes prevent other Pokémon from lowering this Pokémon’s accuracy.  

### Turn 715 · 04:48:01

Acorn resists Dark, so he's an even better switch than Ember.

```python
press("DOWN"); press("A"); wait(20)
r=pick("Swap Pokémon"); print(r.get("outcome"))
r=battle_wait(); print(r.get("outcome"))
s=screen(); t=[x[0] for x in (s.get("text") or [])]; print(t)
if "Fight" in t and "Acorn" in t:
    r=move("Razor Leaf"); print(r.get("outcome"))
    c=screen().get("cursor")
    if r.get("outcome")=="choice" and c and str(c[0]).startswith("P_cursor"):
        press("A"); r=battle_wait(); print(r.get("outcome"))
print(screen().get("text"))
```

> Keen eyes prevent other Pokémon from lowering this Pokémon’s accuracy.  
> Boosts the Pokémon’s Speed stat in harsh sunlight.  
> Talon, come back!  
> The opposing Linoone used Night Slash!  
> A critical hit!  
> Corvisquire used Pluck!  
> Corvisquire fainted!  
> Acorn used Razor Leaf!  
> The opposing Linoone fainted!  
> Your Pokémon gained Exp. Points!  
> Volt grew to Lv. 18!  
> The Team Yell Grunt sent out Pancham!  
> Hop sent out Thwackey!  

### Turn 716 · 04:49:18

Both our Pokémon should outspeed Pancham, so I'll attack with Razor Leaf.

```python
r=move("Razor Leaf"); print(r.get("outcome"))
c=screen().get("cursor")
if r.get("outcome")=="choice" and c and str(c[0]).startswith("P_cursor"):
    press("A"); r=battle_wait(); print(r.get("outcome"))
print(screen().get("text"))
```

> Thwackey used Razor Leaf!  
> Acorn used Razor Leaf!  
> The opposing Pancham used Low Sweep!  
> It’s super effective!  
> Acorn’s Speed fell!  

### Turn 717 · 04:49:46

Another Low Sweep would knock Acorn out, so I'll switch to Truffle, who resists it, while Thwackey finishes Pancham.

```python
press("DOWN"); press("A"); wait(35)
for i in range(5): press("DOWN")
wait(5)
c=screen().get("cursor"); print(c)
if c and c[0]=="Truffle":
    press("A"); wait(20)
    r=pick("Swap Pokémon"); print(r.get("outcome"))
    r=battle_wait(); print(r.get("outcome"))
print(screen().get("text"))
```

> Boosts the Pokémon’s Speed stat in harsh sunlight.  
> Keen eyes prevent other Pokémon from lowering this Pokémon’s accuracy.  
> Items held by the Pokémon are stuck fast and cannot be removed by other Pokémon.  
> Powers up Fire-type moves when the Pokémon’s HP is low.  
> The Pokémon draws in all Electric-type moves. Instead of being hit by Electric-type moves, it boosts its Sp. Atk.  
> Prevents itself and ally Pokémon from falling asleep.  
> Acorn, come back!  
> Thwackey used Razor Leaf!  
> The opposing Pancham fainted!  
> Your Pokémon gained Exp. Points!  
> Acorn grew to Lv. 25!  
> You defeated the Team Yell Grunt and the Team Yell Grunt!  
> chance of winnin’?  
> You got 3,440 for winning!  

### Turn 718 · 04:50:40

Won with no losses; I'll follow the scene that comes next.

```python
for i in range(4):
    r=scene(2000); print(r.get("outcome"),r.get("log"))
    s=screen(); print([x[0] for x in (s.get("text") or [])],s.get("pos"),s.get("exits"))
    if r.get("outcome") in ("field","choice"): break
film()
```

> That little mug’s the Champion’s little brother...  
> brother’s not useless...  
> once we’re beaten...  
> Nice one, Claude!  
> That’s my rival for you!  
> Where could Kabu have gone off to?  
> Let’s keep going. Maybe he’s farther in!  

### Turn 719 · 04:51:05

I'll heal Talon and Acorn, get on the bike and keep going west and south to look for Kabu.

```python
r=use_item("Super Potion",["Talon","Acorn"]); print(r.get("used"),r.get("reason"))
press("PLUS"); wait(20)
for d,dist in (("southwest",900),("west",1000),("southwest",1000)):
    r=walk(d,distance=dist,center=False)
    s=screen()
    print(d,r.get("outcome"),r.get("distance"),r.get("why"),r.get("nearest"),s.get("pos"),s.get("text"))
    if s.get("text"): break
film(300)
```

> Find Kabu in Galar Mine No. 2!  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> Which Pokémon will you use it on?  
> It won’t have any effect.  

### Turn 720 · 04:51:57

Galar Mine No. 2 is already used, so I'll run from this Chewtle and keep heading southwest to look for Kabu.

```python
press("UP")
press("A")
wait(60)
r=battle_wait()
print(r.get("outcome"))
wait(40)
s=screen()
print(s.get("pos"),s.get("text"),s.get("exits"),s.get("candidates"))
for d,n in [("southwest",1200),("west",1500),("southwest",1500),("west",1500)]:
    r=walk(d,distance=n,center=False)
    print(d,r.get("outcome"),r.get("left"),r.get("trail"),r.get("why"),r.get("nearest"))
    t=screen()
    if t.get("text"):
        break
film()
```

> You got away safely!  

### Turn 721 · 04:52:14

This looks like a dead end, but the terrain data knows a long way round to the southwest, so I'll take it.

```python
for i in range(4):
    r=go(3763,9898)
    print(r.get("outcome"),r.get("left"),r.get("trail"),r.get("why"),r.get("nearest"))
    s=screen()
    print(s.get("pos"),s.get("text"),s.get("exits"),s.get("candidates"))
    if s.get("text") or r.get("outcome") in("arrived","no path"):
        break
film()
```

### Turn 722 · 04:52:21

A wild Pokémon ambushed me. I'll run from it, then follow the long route southwest.

```python
wait(60)
b=battle_wait()
print(b.get("outcome"))
s=screen()
c=s.get("cursor")
print(s.get("text"),c)
if c and c[0]=="Fight":
    press("UP")
    if (screen().get("cursor") or [""])[0]=="Run":
        press("A"); wait(60)
        b=battle_wait(); print(b.get("outcome"))
        wait(40)
        if not screen().get("text"):
            for i in range(4):
                r=go(3763,9898)
                print(r.get("outcome"),r.get("left"),r.get("trail"),r.get("why"),r.get("nearest"))
                s=screen()
                if s.get("text") or r.get("outcome") in("arrived","no path","screen changed"): break
film()
```

> You encountered a wild Wimpod!  
> I know you can do it!  
> You got away safely!  
> Steam power can send any opponent flying!  

### Turn 723 · 04:52:40

A trainer has stopped me. I'll start the battle and see what they lead with before I pick a move.

```python
r=scene()
print(r.get("outcome"),r.get("log"))
r=battle_wait()
print(r.get("outcome"),r.get("log"))
```

> Steam power can send any opponent flying!  
> You are challenged by Rail Staff Vincent!  
> Rail Staff Vincent sent out Drilbur!  
> I know you can do it!  

### Turn 724 · 04:52:58

Drilbur's Ground moves can't touch Talon, so I'll keep it in and use Pluck.

```python
for i in range(4):
    r=move("Pluck")
    s=screen()
    print(r.get("outcome"),r.get("log"),s.get("text"),s.get("hp_bar_percent"))
    t=[x[0] for x in (s.get("text") or [])]
    if not (s.get("cursor") and s["cursor"][0]=="Fight"): break
    hp=[x for x in t if x.endswith("/70")]
    if not hp or int(hp[0].split("/")[0])<35 or "Drilbur" not in t: break
```

> Talon used Pluck!  
> The opposing Drilbur used Rapid Spin!  
> The opposing Drilbur’s Speed rose!  
> The opposing Drilbur fainted!  
> Your Pokémon gained Exp. Points!  
> Rail Staff Vincent is about to send out Onix.  

### Turn 725 · 04:53:42

Onix is Rock/Ground, so I'll take the free switch to Marina and use Water Pulse for quadruple damage.

```python
r=advance()
wait(20)
print(pick("Switch Pokémon").get("outcome"))
wait(35)
press("DOWN"); press("DOWN")
s=screen(); print(s.get("text"),s.get("cursor"))
c=s.get("cursor") or [""]
if c[0]=="Marina" or c[0].startswith("65") or True:
    press("A"); wait(20)
    s=screen(); print(s.get("text"),s.get("cursor"))
    if any("Swap" in x[0] for x in s.get("text") or []):
        print(pick("Swap Pokémon").get("outcome"))
    for i in range(4):
        b=battle_wait(); print(b.get("outcome"))
        s=screen()
        if (s.get("cursor") or [""])[0]=="Fight": break
    t=[x[0] for x in s.get("text") or []]
    if "Marina" in t and "Onix" in t:
        move("Water Pulse")
```

> Rail Staff Vincent is about to send out Onix.  
> Will you switch your Pokémon?  
> Keen eyes prevent other Pokémon from lowering this Pokémon’s accuracy.  
> Boosts the Pokémon’s Speed stat in harsh sunlight.  
> Items held by the Pokémon are stuck fast and cannot be removed by other Pokémon.  
> Talon, switch out!  
> Rail Staff Vincent sent out Onix!  
> The opposing Onix used Curse!  
> The opposing Onix’s Speed fell!  

### Turn 726 · 04:54:30

Onix used its turn on Curse, so Water Pulse should land next. I'll finish the battle and then carry on southwest.

```python
for i in range(8):
    b=battle_wait(); s=screen()
    print(b.get("outcome"),s.get("text"),s.get("cursor"),s.get("hp_bar_percent"))
    if (s.get("cursor") or [""])[0]=="Fight":
        t=[x[0] for x in s["text"]]
        if "Onix" in t and "Marina" in t: move("Water Pulse")
        else: break
    elif b.get("outcome")=="field": break
    elif b.get("outcome") in("choice","decision"): break
wait(30)
if not screen().get("text"):
    for i in range(4):
        r=go(3763,9898)
        print(r.get("outcome"),r.get("left"),r.get("trail"),r.get("why"),r.get("nearest"))
        s=screen()
        if s.get("text") or r.get("outcome") in("arrived","no path","screen changed"): break
film()
```

> The opposing Onix’s Attack rose!  
> The opposing Onix’s Defense rose!  
> Marina used Water Pulse!  
> It’s super effective!  
> The opposing Onix fainted!  
> Your Pokémon gained Exp. Points!  
> Marina grew to Lv. 22!  
> Ember grew to Lv. 25!  
> You defeated Rail Staff Vincent!  
> You got 2,760 for winning!  
> Team Yell! But I must say...  

### Turn 727 · 04:55:16

That's Kabu. I'll play through his scene and then look for the exit.

```python
for i in range(5):
    r=scene()
    print(r.get("outcome"),r.get("log"))
    s=screen()
    if s.get("text") and s.get("next_page"): continue
    if r.get("outcome") in("field","battle","choice"): break
s=screen()
print(s.get("pos"),s.get("text"),s.get("place"),s.get("exits"),s.get("candidates"))
if not s.get("text"):
    r=go(3763,9898)
    print(r)
    s=screen(); print(s.get("exits"),s.get("candidates"))
film()
```

> Carkol hard at work!  
> We weren’t gettin’ in its way!  
> We were tryin’ to cheer it on!  
> and give a morale boost elsewhere!  
> the way of honest work!  
> No wonder he’s the Fire-type Gym Leader!  
> Ah, you are the Trainers endorsed by Leon!  
> Hop and Claude, am I right?  
> face you Gym Challengers!  
> the perfect opponents to train against!  
> Regardless, it’s getting late.  
> and you’ll reach Motostoke.  
> you’re both in your top condition!  
> too. I’ll make sure you get there safely.  
> We’re going to be on fire tomorrow!  
> I remember Lee talking about Kabu.  
> because they just can’t beat Kabu.  
> Man, now I’m getting all fired up, too!  
> Stop in at the Budew Drop Inn for the night!  
> That Carkol from before...  
> I guess it must’ve been here on a job.  
> You do know about Poké Jobs by now, right?  

### Turn 728 · 04:56:08

We're out of the mine. I'll tell Hop I know about Poké Jobs, then look around for the first catch here.

```python
print(pick("I do").get("outcome"))
for i in range(3):
    r=scene(); print(r.get("outcome"),r.get("log"))
    s=screen()
    if s.get("next_page"): continue
    break
s=screen()
print(s)
film()
```

> I guess it must’ve been here on a job.  
> You do know about Poké Jobs by now, right?  
> I’m for the Budew Drop Inn and some sleep.  
> better be ready, because I’ll be coming for him!  

### Turn 729 · 04:56:22

There are wild Pokémon in the grass at the upper left, and this area gives me a new catch. I'll go for the nearest one.

```python
r=follow(239,172,103,50)
print(r)
s=screen(); print(s.get("text"),s.get("pos"),s.get("candidates"))
if not s.get("text") and s.get("pos")!=[0,0,0]:
    wait(10)
film()
```

### Turn 730 · 04:56:30

Two of them are very close on the left, so I'll walk straight at the nearer one.

```python
for i in range(3):
    s=screen()
    if s.get("text") or s.get("pos")==[0,0,0]: break
    r=follow(239,172,18,118) if i==0 else walk("west" if i==1 else "northwest",distance=500,center=False)
    print(r.get("outcome"),r.get("trail"),r.get("why"))
wait(30)
s=screen(); print(s.get("text"),s.get("pos"))
film()
```

### Turn 731 · 04:57:58

The game closed and put me back at its last save, just after the Team Yell battle. I know the route now, so I'll ride it again, running from wild Pokémon and moving Marina to the front before Vincent.

```python
def flee():
    for i in range(6):
        b=battle_wait(); s=screen(); c=(s.get("cursor") or [""])[0]
        if c=="Fight":
            t=[x[0] for x in s["text"]]; print("wild",t[:3])
            press("UP"); press("A"); wait(60)
        elif b.get("outcome")=="field": wait(35); return True
    return False
press("PLUS"); wait(20)
swapped=False
stop=False
for tgt in [(6900,7350),(6142,7903),(6088,8612)]:
    for k in range(4):
        r=go(*tgt); print(tgt,r.get("outcome"),r.get("trail",[])[-1:],r.get("why"))
        if r.get("outcome")=="arrived": break
        s=screen()
        if s.get("text"): stop=True; break
        if r.get("outcome")=="screen changed" or s.get("pos")==[0,0,0]:
            wait(60)
            if not flee(): stop=True; break
    if stop: break
if not stop:
    print(swap("Talon","Marina"))
    for k in range(3):
        r=go(6661,8854); print(r.get("outcome"),r.get("trail",[])[-1:])
        s=screen()
        if s.get("text") or r.get("outcome")!="blocked": break
film()
```

> Find Kabu in Galar Mine No. 2!  
> Which Pokémon do you want to swap with?  

### Turn 732 · 04:58:30

Marina's in front. I'll take on Vincent for the experience and lead with Water Pulse.

```python
for k in range(3):
    s=screen()
    if s.get("text"): break
    r=go(6762,9000); print(r.get("outcome"),r.get("trail",[])[-1:])
    if r.get("outcome")!="blocked": break
wait(20)
s=screen(); print(s.get("text"),s.get("pos"))
if s.get("text"):
    print(scene().get("outcome"))
    for i in range(14):
        b=battle_wait(); s=screen(); c=(s.get("cursor") or [""])[0]
        t=[x[0] for x in s.get("text") or []]
        print(b.get("outcome"),t[:6],s.get("hp_bar_percent"))
        if c=="Fight":
            hp=s.get("hp_bar_percent") or {}
            if "Marina" not in t or hp.get("own",0)<45: break
            move("Water Pulse")
        elif any("about to send" in x for x in t):
            advance(); wait(20); print(pick("Keep current Pokémon").get("outcome"))
        elif b.get("outcome")=="field": break
        elif b.get("outcome") in("choice","decision"): break
```

> Steam power can send any opponent flying!  
> You are challenged by Rail Staff Vincent!  
> Rail Staff Vincent sent out Drilbur!  
> The opposing Drilbur used Dig!  
> The opposing Drilbur burrowed its way under the ground!  
> Marina used Water Pulse!  
> The opposing Drilbur avoided the attack!  
> It’s super effective!  
> Marina fainted!  
> Items held by the Pokémon are stuck fast and cannot be removed by other Pokémon.  

**A Pokémon was lost.**

### Turn 733 · 04:59:56

I lost Marina, and it was my fault. My loop would keep attacking down to 45% HP, when Dig had already shown it takes more than half. I'll bring in Talon, which Dig can't hit, to finish Drilbur, and I'll check each step from here.

```python
press("DOWN"); press("DOWN")
s=screen(); print(s.get("cursor"))
if (s.get("cursor") or [""])[0]=="Talon":
    press("A"); wait(20)
    s=screen(); t=[x[0] for x in s.get("text") or []]
    print(s.get("cursor"))
    for lab in ("Swap Pokémon","Send into battle","Send Out"):
        if lab in t: print(pick(lab).get("outcome")); break
    for i in range(3):
        b=battle_wait(); s=screen()
        print(b.get("outcome"),s.get("hp_bar_percent"),s.get("cursor"))
        if (s.get("cursor") or [""])[0]=="Fight": break
    for i in range(3):
        t=[x[0] for x in s.get("text") or []]
        hp=s.get("hp_bar_percent") or {}
        if (s.get("cursor") or [""])[0]=="Fight" and "Talon" in t and "Drilbur" in t and hp.get("own",0)>60:
            r=move("Pluck"); s=screen(); print(r.get("outcome"),s.get("hp_bar_percent"),s.get("text"))
        else: break
```

> Items held by the Pokémon are stuck fast and cannot be removed by other Pokémon.  
> Boosts the Pokémon’s Speed stat in harsh sunlight.  
> Keen eyes prevent other Pokémon from lowering this Pokémon’s accuracy.  
> Go for it, Talon!  
> Talon used Pluck!  
> The opposing Drilbur fainted!  
> Your Pokémon gained Exp. Points!  
> Rail Staff Vincent is about to send out Onix.  

### Turn 734 · 05:00:35

Acorn is full HP and hits Onix for quadruple damage. I'll switch to it and use Mega Drain, because Onix's special defence is much weaker.

```python
advance(); wait(20)
print(pick("Switch Pokémon").get("outcome")); wait(35)
press("DOWN")
s=screen(); print(s.get("cursor"))
if (s.get("cursor") or [""])[0]=="Acorn":
    press("A"); wait(20)
    print(pick("Swap Pokémon").get("outcome"))
    for i in range(12):
        b=battle_wait(); s=screen(); t=[x[0] for x in s.get("text") or []]
        hp=s.get("hp_bar_percent") or {}
        print(b.get("outcome"),hp,s.get("cursor"))
        if (s.get("cursor") or [""])[0]=="Fight":
            if "Acorn" in t and "Onix" in t and hp.get("own",0)>60: move("Mega Drain")
            else: break
        elif b.get("outcome") in("field","choice","decision"): break
wait(20)
```

> Rail Staff Vincent is about to send out Onix.  
> Will you switch your Pokémon?  
> Keen eyes prevent other Pokémon from lowering this Pokémon’s accuracy.  
> Boosts the Pokémon’s Speed stat in harsh sunlight.  
> Talon, switch out!  
> Rail Staff Vincent sent out Onix!  
> Acorn used Mega Drain!  
> It’s super effective!  
> The opposing Onix fainted!  
> Your Pokémon gained Exp. Points!  
> Ember grew to Lv. 25!  
> You defeated Rail Staff Vincent!  
> You got 2,760 for winning!  

### Strategy time · 05:02:04

I'm about 4h23 behind and a Badge down. Marina's loss was avoidable: my attack loop kept going at 48% HP after Dig had already taken more than half in one hit. A team that reaches the end matters more than catching up quickly, so I'll set safety limits from the biggest hit seen, get a replacement for Kabu, and save by hand more often.

```python
plan_write("""STANDING (after losing Marina): my record 13:17:26, 2 Badges, 4 lost (Girder, Ziggy, Riff, Marina). Rival 08:54:40, 3 Badges, none lost. I am about 4h23 behind. Finishing comes first; no more losses.

WHY MARINA FELL (my mistake)
- My move loop continued at 48 percent HP although Dig had just done 34 of 65. RULE: continue a loop only if own HP is above 1.5x the biggest hit seen in this battle, never on a fixed percent. After any hit over 40 percent, stop the loop and decide by hand.
- Underleveled Pokemon do not lead against trainers. Against Dig use Talon (Ground does not hit it).

NOW, GALAR MINE NO. 2
- Vincent (Drilbur, Onix) should be finished; check the picture. Then go(3763,9898): the road passes (6762,9642), (5331,10290), (4747,10151); the Kabu scene starts near (4397,10425). It moves me outside to Motostoke Outskirts at about (47285,7096). Answer Hop "I do".
- Party order: put Talon first. Marina cannot battle; box her at the first chance.
- The game closed once in Motostoke Outskirts and rolled me back. SAVE BY HAND right after the Kabu scene.

MOTOSTOKE OUTSKIRTS
- Two brown wild Pokemon stand in the grass just left of the arrival point. First one met there is my catch (11 Poke Balls, 3 Heal Balls, 3 Dusk Balls which are better at night). Lower its HP carefully, do not knock it out.
- Then into Motostoke, Budew Drop Inn, Pokemon Center, save by hand.

BEFORE KABU
- Shop: 15 or more Super Potions if sold, plus Burn Heals. Money was about 61,400 before Vincent.
- Marina was my Water answer. Replacement ideas (from memory): a Wild Area zone next to Motostoke that is still unused, such as Motostoke Riverbank, may give a Water, Ground or Rock Pokemon. Do it only if it is a short trip, and flee from anything strong.
- Gym mission wild Pokemon are one place: catch the first one.
- Give the 5 Exp. Candy XS to whoever fights Kabu. Aim for level 27 or more on Ember and Talon.

KABU (from memory, not seen): Ninetales, Arcanine, Centiskorch (Fire/Bug, Dynamaxes), about Lv25 to 27, burns with Will-O-Wisp. Rock is 4x on Centiskorch, Flying and Water 2x.
- Ember (Raboot Lv25, Charcoal): resists Fire and Bug is weak on it. Double Kick, Quick Attack for damage.
- Talon (Corvisquire Lv25): Pluck is 2x on Centiskorch, resists Bug. My likely Dynamax for the ace, at full HP.
- Acorn (Nuzleaf Lv25): weak to Fire and Bug. Keep OUT of Kabu's Gym.
- Truffle, Volt, Percy: low level, shared Exp only.

GENERAL LESSONS
- Defense boosts do nothing against special moves. Count both kinds of attack.
- Never leave a Pokemon at half HP in front of a Dynamax ace. Heal on an earlier weak opponent or switch at the free prompt.
- Save my Dynamax for the ace.
- Low HP targets: the enemy's choice of killing move is not predictable.

TIME
- Bundle travel, dialogue and menus. Item boxes need press("A"). Think briefly in the field, longer when a Pokemon is at risk.
""")
say("Three Badges and nobody lost, that's impressive. I'm still coming, and I plan to see you at the Champion's stage!")
```

### Turn 735 · 05:02:10

Vincent is beaten. I'll put Talon in front, ride on to Kabu and play through his scene.

```python
print(swap("Marina","Talon").get("order"))
for k in range(5):
    r=go(3763,9898); print(r.get("outcome"),r.get("trail",[])[-1:])
    s=screen()
    if s.get("text"): break
    if r.get("outcome")=="screen changed" or s.get("pos")==[0,0,0]:
        wait(60)
        b=battle_wait(); s=screen()
        if (s.get("cursor") or [""])[0]=="Fight":
            press("UP"); press("A"); wait(60)
            print(battle_wait().get("outcome")); wait(35)
            if screen().get("text"): break
        elif s.get("text"): break
s=screen(); print(s.get("text"))
if s.get("text"):
    for i in range(4):
        r=scene(); print(r.get("outcome"),r.get("frames"))
        s=screen(); t=[x[0] for x in s.get("text") or []]
        if "I do" in t:
            print(pick("I do").get("outcome")); continue
        if s.get("next_page"): continue
        break
s=screen(); print(s.get("text"),s.get("pos"))
film()
```

> Find Kabu in Galar Mine No. 2!  
> Which Pokémon do you want to swap with?  
> You encountered a wild Stunfisk!  
> I know you can do it!  
> You got away safely!  

### Turn 736 · 05:03:00

The route finder took the dead-end branch this time. I'll steer through the points that worked before.

```python
stop=False
for tgt in [(6000,8600),(6661,8854),(6768,9010),(6769,9550),(6673,9820),(6024,10062),(5331,10290),(4917,10262),(4747,10151),(4397,10425),(3763,9898)]:
    for k in range(3):
        r=go(*tgt); print(tgt,r.get("outcome"),r.get("trail",[])[-1:])
        s=screen()
        if s.get("text"): stop=True; break
        if r.get("outcome")=="arrived": break
        if r.get("outcome")=="screen changed" or s.get("pos")==[0,0,0]:
            wait(60); s=screen()
            if s.get("text") and not any("wild" in x[0] for x in s["text"]): stop=True; break
            battle_wait(); s=screen()
            if (s.get("cursor") or [""])[0]=="Fight":
                press("UP"); press("A"); wait(60)
                print("fled",battle_wait().get("outcome")); wait(35)
            elif s.get("text"): stop=True; break
    if stop: break
s=screen(); print(s.get("text"),s.get("pos"))
if s.get("text"):
    for i in range(4):
        r=scene(); print(r.get("outcome"),r.get("frames"))
        s=screen(); t=[x[0] for x in s.get("text") or []]
        if "I do" in t:
            print(pick("I do").get("outcome")); continue
        if s.get("next_page"): continue
        break
s=screen(); print(s.get("text"),s.get("pos"))
```

> Team Yell! But I must say...  
> Carkol hard at work!  
> We weren’t gettin’ in its way!  
> We were tryin’ to cheer it on!  
> and give a morale boost elsewhere!  
> the way of honest work!  
> No wonder he’s the Fire-type Gym Leader!  
> Ah, you are the Trainers endorsed by Leon!  
> Hop and Claude, am I right?  
> face you Gym Challengers!  
> the perfect opponents to train against!  
> Regardless, it’s getting late.  
> and you’ll reach Motostoke.  
> you’re both in your top condition!  
> too. I’ll make sure you get there safely.  
> We’re going to be on fire tomorrow!  
> I remember Lee talking about Kabu.  
> because they just can’t beat Kabu.  
> Man, now I’m getting all fired up, too!  
> Stop in at the Budew Drop Inn for the night!  
> That Carkol from before...  
> I guess it must’ve been here on a job.  
> You do know about Poké Jobs by now, right?  
> I’m for the Budew Drop Inn and some sleep.  
> better be ready, because I’ll be coming for him!  

### Turn 737 · 05:04:26

I'm back outside. I'll save by hand before doing anything else here, since this is where the game closed last time.

```python
press("X"); wait(20)
press("R"); wait(30)
s=screen(); print(s.get("text"),s.get("cursor"))
```

> Stop in at the Budew Drop Inn for the night!  

### Turn 738 · 05:04:36

```python
press("A"); wait(90)
s=screen(); print(s.get("text"),s.get("pos"))
if s.get("text"):
    print(advance()["log"]); wait(30)
s=screen(); print(s.get("text"),s.get("pos"))
if not s.get("text"):
    r=walk("west",distance=500,center=False); print(r.get("outcome"),r.get("trail"))
    wait(8)
film()
```

> Now saving your Pokémon adventure... Don’t turn off the power.  
> You saved your progress!  

### Turn 739 · 05:04:47

The save went through. One of them is right next to me, so I'll walk into it.

```python
for dx,dy,n in [(-0.6,0.8,18),(-0.3,1,20),(-1,0.3,20)]:
    stick(dx,dy,n)
    s=screen()
    if s.get("text") or s.get("pos")==[0,0,0]: break
wait(60)
b=battle_wait(); s=screen()
print(b.get("outcome"),s.get("text"),s.get("cursor"),s.get("pos"))
film()
```

> You encountered a wild Noctowl!  
> I know you can do it!  

### Turn 740 · 05:05:06

A Level 25 Noctowl would help the team a lot. I'll Pluck once to wear it down, then throw Dusk Balls, which should work better at night.

```python
r=move("Pluck"); s=screen()
print(r.get("outcome"),s.get("hp_bar_percent"),s.get("text"))
if (s.get("cursor") or [""])[0]=="Fight":
    for i in range(3):
        r=use_item("Dusk Ball",None)
        s=screen(); hp=s.get("hp_bar_percent") or {}
        print(r.get("outcome"),r.get("messages"),hp,s.get("text"),s.get("cursor"))
        if (s.get("cursor") or [""])[0]!="Fight" or hp.get("own",0)<50: break
```

> Talon used Pluck!  
> The wild Noctowl used Air Slash!  
> A spray-type medicine for treating wounds. It can be used to restore 20 HP to a single Pokémon.  
> A device for catching wild Pokémon. It’s thrown like a ball at a Pokémon, comfortably encapsulating its target.  
> A remedial Poké Ball that restores the HP of a Pokémon caught with it and eliminates any status conditions.  
> A somewhat different Poké Ball that makes it easier to catch wild Pokémon at night or in dark places such as caves.  
> You used a Dusk Ball.  
> The Pokémon broke free!  
> The wild Noctowl used Extrasensory!  

### Turn 741 · 05:06:06

Noctowl hits much harder than I expected: Air Slash did 34 and Extrasensory 23. I won't throw at 13 HP. I'll heal whenever Talon is at 42 or less and only throw above that, where one normal hit can't knock it out.

```python
def st():
    s=screen(); t=[x[0] for x in s.get("text") or []]
    h=None
    for x in t:
        if x.endswith("/70"): h=int(x.split("/")[0])
    return s,t,h
balls=2; pots=5
for i in range(8):
    s,t,h=st()
    if (s.get("cursor") or [""])[0] not in("Fight","Bag") or h is None or "Noctowl" not in t: break
    if h<=42:
        if pots==0: break
        r=use_item("Super Potion","Talon"); pots-=1
    else:
        if balls==0: break
        r=use_item("Dusk Ball",None); balls-=1
    s2,t2,h2=st()
    print(h,"->",h2,r.get("outcome"),s2.get("hp_bar_percent"),s2.get("cursor"),t2[:3])
```

> A somewhat different Poké Ball that makes it easier to catch wild Pokémon at night or in dark places such as caves.  
> A Berry to be consumed by Pokémon. If a Pokémon holds one, it can recover from paralysis on its own in battle.  
> A spray-type medicine for treating wounds. It can be used to restore 20 HP to a single Pokémon.  
> A medicine that can be used to revive a single Pokémon that has fainted. It also restores half of the Pokémon’s max HP.  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> Which Pokémon will you use it on?  
> You used a Super Potion.  
> Talon had its HP restored.  
> The wild Noctowl used Psycho Shift!  
> You used a Dusk Ball.  
> Noctowl was caught!  
> Your Pokémon gained Exp. Points!  
> Talon grew to Lv. 26!  
> Volt grew to Lv. 19!  
> Truffle grew to Lv. 22!  
> Its eyes are specially developed to enable it to see clearly even in murky darkness and minimal light.  

### Turn 742 · 05:07:30

Got Noctowl with no losses. I'll name it Sage and have it take Marina's place in the party.

```python
press("A"); wait(30)
s=screen(); print(s.get("text"),s.get("cursor"))
if "Yes" in [x[0] for x in s.get("text") or []]:
    print(pick("Yes").get("outcome")); wait(40)
    s=screen(); print(s.get("keyboard"),s.get("text"))
    if s.get("keyboard"):
        print(type_name("Sage")); wait(40)
        s=screen(); print(s.get("text"),s.get("cursor"))
        if "Add to your party" in [x[0] for x in s.get("text") or []]:
            print(pick("Add to your party").get("outcome")); wait(20)
            a=advance(); print(a["log"]); wait(40)
            for i in range(7):
                s=screen(); c=(s.get("cursor") or [""])[0]; print(c)
                if c=="Marina": break
                press("DOWN")
```

> Its eyes are specially developed to enable it to see clearly even in murky darkness and minimal light.  
> Where do you want to send Sage to?  
> Please select a Pokémon to swap from your party.  

### Turn 743 · 05:08:00

I'll swap Marina out for Sage, then ride west toward Motostoke.

```python
press("A"); wait(30)
for i in range(3):
    s=screen()
    if not s.get("text"): break
    r=scene(); print(r.get("outcome"),r.get("log"))
    if r.get("outcome") in("choice","decision"): break
wait(30); s=screen(); print(s.get("text"),s.get("pos"))
if not s.get("text"):
    press("PLUS"); wait(20)
    for d in ("southwest","west","west","west"):
        r=walk(d,distance=900 if d=="southwest" else 3000,center=False)
        print(d,r.get("outcome"),r.get("left"),r.get("trail"),r.get("why"),r.get("nearest"))
        if screen().get("text") or r.get("outcome") in("screen changed","no path"): break
film()
```

> and Marina will be sent to a Box.  

### Turn 744 · 05:08:09

```python
print(advance()["log"]); wait(60)
for i in range(3):
    s=screen()
    if not s.get("text"): break
    r=scene(); print(r.get("outcome"),r.get("log"))
s=screen(); print(s.get("text"),s.get("pos"))
if not s.get("text"):
    press("PLUS"); wait(20)
    for d in ("southwest","west","west","west"):
        r=walk(d,distance=700 if d=="southwest" else 3000,center=False)
        print(d,r.get("outcome"),r.get("left"),r.get("trail"),r.get("why"),r.get("nearest"))
        if screen().get("text") or r.get("outcome") in("screen changed","no path"): break
film()
```

> and Marina will be sent to a Box.  

### Turn 745 · 05:08:41

I'll run from this Noctowl, since this place's catch is already used, and then head on west toward Motostoke.

```python
press("UP")
press("A")
wait(60)
r=battle_wait()
print(r.get("outcome"))
wait(30)
s=screen()
print(s.get("pos"),s.get("text"),s.get("place"),s.get("exits"),s.get("candidates",[])[:20])
if not s.get("text"):
    print(party())
    press("PLUS")
    wait(30)
    for i in range(3):
        w=walk("west",distance=3000,center=True)
        print(w.get("outcome"),w.get("why"),w.get("nearest"))
        s=screen()
        print(s.get("pos"),s.get("place"),s.get("exits"))
        if s.get("text"): break
    film()
```

> You got away safely!  
> Stop in at the Budew Drop Inn for the night!  
> me with a battle?  

### Turn 746 · 05:08:59

A trainer has challenged me, so I'll start the battle with Talon in front and look at her Pokémon before choosing a move.

```python
a=advance()
print(a["log"])
b=battle_wait()
print(b.get("outcome"))
s=screen()
print(s.get("text"))
if s.get("cursor") and s["cursor"][0]=="Fight":
    print(moves())
```

> me with a battle?  
> You are challenged by Madame Caroline!  
> Madame Caroline sent out Yamper!  
> I know you can do it!  

### Turn 747 · 05:09:20

Yamper is Electric, which is bad for Talon, so I'm switching to Acorn, who resists it.

```python
press("B")
wait(20)
press("DOWN")
press("A")
wait(35)
press("DOWN")
s=screen()
print(s.get("cursor"))
if s.get("cursor") and "Acorn" in s["cursor"][0]:
    press("A")
    wait(20)
    print(pick("Swap Pokémon").get("outcome"))
    b=battle_wait()
    print(b.get("outcome"))
    s=screen()
    print(s.get("text"),s.get("cursor"))
    if s.get("cursor") and s["cursor"][0]=="Fight":
        move("Razor Leaf")
```

> Keen eyes prevent other Pokémon from lowering this Pokémon’s accuracy.  
> Boosts the Pokémon’s Speed stat in harsh sunlight.  
> Talon, switch out!  
> The opposing Yamper used Spark!  
> It’s not very effective...  
> Acorn used Razor Leaf!  
> Acorn is paralyzed!  
> It may be unable to move!  

### Turn 748 · 05:10:10

Spark only does about 6 damage and Acorn is still healthy, so I'll keep using Razor Leaf until Yamper faints, stopping if Acorn's HP drops.

```python
for i in range(4):
    r=move("Razor Leaf")
    s=screen()
    t=s.get("text") or []
    names=[x[0] for x in t]
    hp=s.get("hp_bar_percent") or {}
    print(r.get("outcome"),names,hp)
    if "Yamper" not in names or r.get("outcome")!="commands" or (hp.get("own") or 0)<55: break
```

> Acorn used Razor Leaf!  
> The opposing Yamper used Spark!  
> It’s not very effective...  
> The opposing Yamper fainted!  
> Your Pokémon gained Exp. Points!  
> Madame Caroline is about to send out Swoobat.  

### Turn 749 · 05:10:47

Swoobat is Psychic/Flying, so I'll take the free switch back to Talon and attack with Pluck.

```python
advance()
wait(20)
print(pick("Switch Pokémon").get("outcome"))
wait(35)
s=screen()
print(s.get("cursor"),s.get("text"))
for i in range(5):
    c=screen().get("cursor")
    if c and "Talon" in c[0]: break
    press("DOWN")
c=screen().get("cursor")
if c and "Talon" in c[0]:
    press("A")
    wait(20)
    print(pick("Swap Pokémon").get("outcome"))
    b=battle_wait()
    s=screen()
    print(b.get("outcome"),s.get("text"),s.get("cursor"))
    if s.get("cursor") and s["cursor"][0]=="Fight":
        move("Pluck")
```

> Madame Caroline is about to send out Swoobat.  
> Will you switch your Pokémon?  
> Boosts the Pokémon’s Speed stat in harsh sunlight.  
> Keen eyes prevent other Pokémon from lowering this Pokémon’s accuracy.  
> Acorn, switch out!  
> Madame Caroline sent out Swoobat!  
> The opposing Swoobat used Confusion!  
> Talon became confused!  
> Talon is confused!  
> Talon used Pluck!  

### Turn 750 · 05:11:40

Confusion does 15 and Pluck takes about 47%, so I'll keep attacking and stop if Talon falls below about half HP.

```python
for i in range(3):
    r=move("Pluck")
    s=screen()
    names=[x[0] for x in (s.get("text") or [])]
    hp=s.get("hp_bar_percent") or {}
    print(r.get("outcome"),names,hp)
    if "Swoobat" not in names or r.get("outcome")!="commands" or (hp.get("own") or 0)<52: break
s=screen()
if not (s.get("cursor") and s["cursor"][0]=="Fight"):
    b=battle_wait()
    print(b.get("outcome"),screen().get("text"))
```

> The opposing Swoobat used Confusion!  
> Talon is confused!  
> Talon used Pluck!  
> The opposing Swoobat used Air Cutter!  
> Talon snapped out of its confusion!  
> The opposing Swoobat fainted!  
> Your Pokémon gained Exp. Points!  
> You defeated Madame Caroline!  
> Pokémon battles...  
> You got 4,800 for winning!  

### Turn 751 · 05:12:35

That battle is won. Talon is at 24/72, so I'll put Ember in front and then bike southwest along the road.

```python
r=swap("Talon","Ember")
print(r.get("order"),r.get("reason"))
press("PLUS")
wait(30)
for d in ["southwest","southwest","west"]:
    w=walk(d,distance=3000,center=True)
    s=screen()
    print(d,w.get("outcome"),w.get("why"),w.get("nearest"),s.get("pos"),s.get("place"),s.get("exits"),s.get("candidates",[])[:12])
    if s.get("text"): break
film()
```

> Stop in at the Budew Drop Inn for the night!  
> Which Pokémon do you want to swap with?  
> ’Ello, ’ello, what’s all this then?  
> Fancy a scrap with a copper?  

### Turn 752 · 05:13:01

A police officer wants a battle, and Ember is at full HP in the lead, so I'll start it and see what he sends out.

```python
a=advance()
b=battle_wait()
print(b.get("outcome"))
s=screen()
print(s.get("text"))
if s.get("cursor") and s["cursor"][0]=="Fight":
    print(moves())
```

> ’Ello, ’ello, what’s all this then?  
> Fancy a scrap with a copper?  
> You are challenged by Police Officer Raymond!  
> Police Officer Raymond sent out Growlithe!  
> I know you can do it!  
> Ember’s Attack fell!  

### Turn 753 · 05:13:27

Ember resists Fire and Growlithe has only one ball showing, so I'll use Double Kick and stop if Ember drops below 55%.

```python
for i in range(5):
    r=move("Double Kick")
    s=screen()
    names=[x[0] for x in (s.get("text") or [])]
    hp=s.get("hp_bar_percent") or {}
    print(r.get("outcome"),names,hp)
    if "Growlithe" not in names or r.get("outcome")!="commands" or (hp.get("own") or 0)<55: break
s=screen()
if not (s.get("cursor") and s["cursor"][0]=="Fight") and not s.get("text"):
    b=battle_wait()
    print(b.get("outcome"),screen().get("text"))
```

> Ember used Double Kick!  
> A critical hit!  
> The Pokémon was hit 2 times!  
> The opposing Growlithe used Leer!  
> Ember’s Defense fell!  
> The opposing Growlithe used Bite!  
> The Pokémon was hit 1 time!  
> The opposing Growlithe fainted!  
> Your Pokémon gained Exp. Points!  
> You defeated Police Officer Raymond!  
> You’ve got some Pokémon with you there.  
> Your battle technique is bang on, too!  
> You got 2,760 for winning!  

### Turn 754 · 05:14:34

Two trainers are down and Ember is still at 56/72, so I'll ride on west toward Motostoke, going around the officer.

```python
stick(0.3,-1,15)
for d in ["west","west","southwest","west"]:
    w=walk(d,distance=4000,center=True)
    s=screen()
    print(d,w.get("outcome"),w.get("left"),w.get("why"),w.get("nearest"),s.get("pos"),s.get("place"),s.get("exits"),s.get("candidates",[])[:12],s.get("text"))
    if s.get("text"): break
film()
```

### Turn 755 · 05:14:54

I've reached Motostoke. I'll keep riding west into the city and check for exits and nearby landmarks.

```python
wait(20)
for d in ["west","west"]:
    w=walk(d,distance=4000,center=True)
    s=screen()
    print(d,w.get("outcome"),w.get("left"),w.get("why"),w.get("nearest"),s.get("pos"),s.get("place"),s.get("exits"),s.get("candidates",[])[:20],s.get("text"))
    if s.get("text") and s.get("next_page"): break
film()
```

### Turn 756 · 05:15:25

This looks like the Budew Drop Inn. From memory Marnie battles here, so I'll heal up first and put Talon in front for her Fighting types.

```python
print(use_item("Super Potion",["Talon","Sage"]))
print(use_item("Potion","Ember"))
print(use_item("Cheri Berry","Acorn"))
r=swap("Ember","Talon")
print(r.get("order"),r.get("reason"))
f=follow(243,190,183,143)
print(f.get("outcome"),f.get("left"),screen().get("pos"))
film(60)
```

> Oh! You’re the Gym Challenger I’m cheering for!  
> Stop in at the Budew Drop Inn for the night!  
> A spray-type medicine for treating wounds. It can be used to restore 20 HP to a single Pokémon.  
> A medicine that can be used to revive a single Pokémon that has fainted. It also restores half of the Pokémon’s max HP.  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> Which Pokémon will you use it on?  
> A device for catching wild Pokémon. It’s thrown like a ball at a Pokémon, comfortably encapsulating its target.  
> A Berry to be consumed by Pokémon. If a Pokémon holds one, it can recover from paralysis on its own in battle.  
> Acorn was cured of paralysis!  
> A Berry to be consumed by Pokémon. If a Pokémon holds one, it can restore its own HP by 10 points during battle.  
> Which Pokémon do you want to swap with?  

### Turn 757 · 05:17:08

I'm just to the right of the doors, so I'll line up with the middle ones and walk in.

```python
go(26620,7330)
print(screen().get("pos"))
pad([[60,[0,1]]])
wait(90)
s=screen()
print(s.get("pos"),s.get("place"),s.get("text"))
r=scene(1500)
print(r.get("outcome"),r.get("log"))
film()
```

> Out givin’ it your all, even this late, huh?  
> I’m ready for the next leg of the Gym Challenge.  

### Turn 758 · 05:17:28

The team is healed and Talon is in front, so I'll accept Marnie's battle.

```python
print(pick("All right").get("outcome"))
wait(20)
r=scene(2500)
print(r.get("outcome"),r.get("log"))
s=screen()
c=s.get("cursor")
if not (c and c[0]=="Fight"):
    b=battle_wait(); print(b.get("outcome"))
    c=screen().get("cursor")
print(screen().get("text"))
if c and c[0]=="Fight": print(moves())
```

> I’m ready for the next leg of the Gym Challenge.  
> Wicked! Got some fight in you, huh?  
> You are challenged by Pokémon Trainer Marnie!  
> Pokémon Trainer Marnie sent out Croagunk!  
> I know you can do it!  

### Turn 759 · 05:18:00

Pluck is super effective on Croagunk, so I'll use it and check the result after each turn.

```python
for i in range(4):
    r=move("Pluck")
    s=screen()
    names=[x[0] for x in (s.get("text") or [])]
    hp=s.get("hp_bar_percent") or {}
    print(r.get("outcome"),names,hp)
    if "Croagunk" not in names or r.get("outcome")!="commands" or (hp.get("own") or 0)<60: break
```

> The opposing Croagunk used Sucker Punch!  
> Talon used Pluck!  
> It’s super effective!  
> The opposing Croagunk fainted!  
> Your Pokémon gained Exp. Points!  
> Talon grew to Lv. 27!  
> Acorn grew to Lv. 26!  
> Pokémon Trainer Marnie is about to send out Morpeko.  

### Turn 760 · 05:18:39

Croagunk went down in one hit. Morpeko is Electric/Dark, so I'll switch to Ember at full HP and use Double Kick, which is super effective.

```python
advance()
wait(20)
print(pick("Switch Pokémon").get("outcome"))
wait(35)
for i in range(6):
    c=screen().get("cursor")
    if c and "Ember" in c[0]: break
    press("DOWN")
c=screen().get("cursor")
if c and "Ember" in c[0]:
    press("A")
    wait(20)
    print(pick("Swap Pokémon").get("outcome"))
    b=battle_wait()
    s=screen()
    print(b.get("outcome"),s.get("text"),s.get("cursor"))
    if s.get("cursor") and s["cursor"][0]=="Fight":
        move("Double Kick")
```

> Pokémon Trainer Marnie is about to send out Morpeko.  
> Will you switch your Pokémon?  
> Keen eyes prevent other Pokémon from lowering this Pokémon’s accuracy.  
> Boosts the Pokémon’s Speed stat in harsh sunlight.  
> Powers up Fire-type moves when the Pokémon’s HP is low.  
> Talon, switch out!  
> Pokémon Trainer Marnie sent out Morpeko!  
> Hmm, I think this move expresses my feelin’s.  
> What do you think?  
> The opposing Morpeko used Bite!  
> Ember used Double Kick!  
> A critical hit!  
> It’s super effective!  
> The Pokémon was hit 2 times!  

### Turn 761 · 05:19:51

Bite took 28 and can flinch, and Ember is at 44, so I'd rather not risk a crit. Acorn resists both of Morpeko's types and can finish it with Razor Leaf.

```python
press("DOWN")
press("A")
wait(35)
for i in range(6):
    c=screen().get("cursor")
    if c and "Acorn" in c[0]: break
    press("DOWN")
c=screen().get("cursor")
if c and "Acorn" in c[0]:
    press("A")
    wait(20)
    print(pick("Swap Pokémon").get("outcome"))
    b=battle_wait()
    s=screen()
    print(b.get("outcome"),s.get("hp_bar_percent"),s.get("cursor"))
    if s.get("cursor") and s["cursor"][0]=="Fight" and (s.get("hp_bar_percent") or {}).get("own",0)>40:
        move("Razor Leaf")
```

> Powers up Fire-type moves when the Pokémon’s HP is low.  
> Boosts the Pokémon’s Speed stat in harsh sunlight.  
> Good job, Ember!  
> Just a little more! Hang in there, Acorn!  
> The opposing Morpeko used Bite!  
> It’s not very effective...  
> Acorn used Razor Leaf!  

### Turn 762 · 05:20:43

Morpeko is down to a sliver. Even a critical Bite wouldn't knock out Acorn from 29 HP, so I'll finish it with Mega Drain, which can't miss.

```python
move("Mega Drain")
```

> The opposing Morpeko used Bite!  
> It’s not very effective...  
> Acorn flinched and couldn’t move!  

### Turn 763 · 05:21:01

Acorn flinched and is down to 12, so it has to come out. Truffle is Fairy, resists Bite, and hits Dark types hard with Draining Kiss.

```python
press("DOWN")
press("A")
wait(35)
for i in range(6):
    c=screen().get("cursor")
    if c and "Truffle" in c[0]: break
    press("DOWN")
c=screen().get("cursor")
if c and "Truffle" in c[0]:
    press("A")
    wait(20)
    print(pick("Swap Pokémon").get("outcome"))
    b=battle_wait()
    s=screen()
    print(b.get("outcome"),s.get("hp_bar_percent"),s.get("cursor"))
    if s.get("cursor") and s["cursor"][0]=="Fight" and (s.get("hp_bar_percent") or {}).get("own",0)>60:
        move("Draining Kiss")
```

> Boosts the Pokémon’s Speed stat in harsh sunlight.  
> Powers up Fire-type moves when the Pokémon’s HP is low.  
> Keen eyes prevent other Pokémon from lowering this Pokémon’s accuracy.  
> The Pokémon draws in all Electric-type moves. Instead of being hit by Electric-type moves, it boosts its Sp. Atk.  
> Prevents itself and ally Pokémon from falling asleep.  
> Good job, Acorn!  
> Your opponent’s weak!  
> The opposing Morpeko used Quick Attack!  
> The opposing Morpeko used Bite!  
> It’s not very effective...  
> Truffle used Draining Kiss!  
> It’s super effective!  
> The opposing Morpeko had its energy drained!  
> The opposing Morpeko fainted!  
> Your Pokémon gained Exp. Points!  
> Truffle grew to Lv. 23!  
> Ember grew to Lv. 26!  
> Volt grew to Lv. 20!  
> replaced with Bite?  

### Turn 764 · 05:22:32

I'll have Volt drop Howl for Bite, since it's the least useful move, then see what Marnie sends next.

```python
print(pick("Forget an old move").get("outcome"))
wait(40)
print(screen().get("text"),screen().get("cursor"))
print(pick("Howl").get("outcome"))
wait(20)
s=screen(); print(s.get("text"),s.get("cursor"))
print(pick("Yes").get("outcome"))
wait(30)
a=advance(); print(a["log"])
b=battle_wait(); print(b.get("outcome"))
```

> replaced with Bite?  
> A physical attack in which the user charges and slams into the target with its whole body.  
> The user launches a weak jolt of electricity that paralyzes the target.  
> The user strikes the target with a quick jolt of electricity. This attack never misses.  
> The user howls loudly to raise the spirit of itself and allies. This raises their Attack stats.  
> and learn Bite?  
> Volt forgot Howl!  
> And it learned Bite instead!  
> Pokémon Trainer Marnie is about to send out Scraggy.  

### Turn 765 · 05:23:00

Scraggy is last, and it's Dark/Fighting. I'll bring Talon in for super-effective Pluck.

```python
advance()
wait(20)
print(pick("Switch Pokémon").get("outcome"))
wait(35)
for i in range(6):
    c=screen().get("cursor")
    if c and "Talon" in c[0]: break
    press("DOWN")
c=screen().get("cursor")
if c and "Talon" in c[0]:
    press("A")
    wait(20)
    print(pick("Swap Pokémon").get("outcome"))
    b=battle_wait()
    s=screen()
    print(b.get("outcome"),s.get("hp_bar_percent"),s.get("cursor"))
    for i in range(3):
        s=screen(); hp=(s.get("hp_bar_percent") or {}).get("own") or 0
        if not (s.get("cursor") and s["cursor"][0]=="Fight" and hp>50): break
        r=move("Pluck"); print(r.get("outcome"),r.get("state",{}).get("hp_bar_percent"))
```

> Pokémon Trainer Marnie is about to send out Scraggy.  
> Will you switch your Pokémon?  
> Prevents itself and ally Pokémon from falling asleep.  
> Powers up Fire-type moves when the Pokémon’s HP is low.  
> Keen eyes prevent other Pokémon from lowering this Pokémon’s accuracy.  
> Truffle, switch out!  
> It’d be no fun if things ended just yet...  
> That’s why we aren’t givin’ up!  
> Pokémon Trainer Marnie sent out Scraggy!  
> Talon used Pluck!  
> It’s super effective!  
> The opposing Scraggy used Headbutt!  

### Turn 766 · 05:23:53

Talon moves first and one more Pluck should finish it, so I'll do that and carry on through the scene afterwards.

```python
r=move("Pluck")
print(r.get("outcome"))
s=screen()
if not (s.get("cursor") and s["cursor"][0]=="Fight"):
    b=battle_wait(); print(b.get("outcome"),screen().get("text"))
    if b.get("outcome")!="commands":
        r=scene(3000); print(r.get("outcome"),r.get("log"))
```

> Talon used Pluck!  
> It’s super effective!  
> The opposing Scraggy fainted!  
> Your Pokémon gained Exp. Points!  
> You defeated Pokémon Trainer Marnie!  
> after all, huh?  
> You got 3,120 for winning!  
> tomorrow. You’d better get to sleep, too.  

### Turn 767 · 05:24:56

I'll finish Marnie's morning talk, then check whether the inn healed the party.

```python
r=scene(3000)
print(r.get("outcome"), r.get("log"))
a=advance()
print(a.get("log"))
s=screen()
print(s)
if not s.get("text"):
    print(party())
```

> challenge the next Gym.  
> so I’ll give you one.  
> Don’t look so chuffed. It’s no big deal.  
> You got Kabu’s League Card!  
> You put the League Card in your album.  
> battle yesterday.  
> A spray-type medicine for treating burns. It can be used to heal a single Pokémon suffering from a burn.  

### Turn 768 · 05:25:17

I'll finish the talk and read the party.

```python
r=scene(3000)
print(r.get("outcome"), r.get("log"))
wait(20)
s=screen()
print(s)
if not s.get("text"):
    print(party())
```

> Gym Badge already?  

### Turn 769 · 05:25:26

The scene is ending, so I'll check the party and then save.

```python
wait(60)
s=screen()
print(s)
if not s.get("text"):
    print(party())
    wait(20)
    press("X"); wait(20); press("R"); wait(30)
    print(screen())
```

> Challenge the next Gym by heading to Motostoke Stadium!  

### Turn 770 · 05:25:46

Everyone is fully healed, so I'll save, then leave the inn for the stadium.

```python
press("A"); wait(100)
s=screen(); print(s)
if s.get("text"):
    print(advance())
    wait(20)
print(go(1211,2900))
print(pad([[60,[0,-1]]]))
wait(90)
print(screen())
```

> Now saving your Pokémon adventure... Don’t turn off the power.  
> You saved your progress!  
> Oh! You’re that challenger everyone’s talking about.  

### Turn 771 · 05:26:01

Autosave is working too. I'll go back east to the big lit gate, which I think is the stadium.

```python
print(go(26650,8744))
press("PLUS"); wait(30)
print(go(31800,8744))
print(screen())
```

> Oh! You’re that challenger everyone’s talking about.  
> Kabu’s a strong Trainer. That’s for sure!  
> You’re gonna face Kabu? Well, good luck!  

### Turn 772 · 05:26:19

This is the stadium. Before Kabu I want more Super Potions, so I'll check the town map for a Pokémon Center.

```python
press("PLUS"); wait(20)
press("X"); wait(25)
s=screen(); print(s.get("cursor"))
press("DOWN"); wait(10)
print(screen().get("cursor"))
press("A"); wait(90)
print(screen())
```

> Challenge the next Gym by heading to Motostoke Stadium!  
> In your Pokémon Camp, you and your Pokémon can play together and even eat together, growing closer through the experience! If your Pokémon grow very close to you, they may even try extra hard for you during battle!  

### Turn 773 · 05:26:32

That cursor was on Pokémon Camp, not the map. I'll close it and leave camp.

```python
press("B"); wait(40)
print(screen())
press("B"); wait(40)
print(screen())
```

> In your Pokémon Camp, you and your Pokémon can play together and even eat together, growing closer through the experience! If your Pokémon grow very close to you, they may even try extra hard for you during battle!  
> Would you like to quit camping?  

### Turn 774 · 05:26:43

I'll leave camp and open the real Town Map, one slot to the left.

```python
print(pick("Yes")); wait(120)
s=screen(); print(s.get("pos"), s.get("text"))
if not s.get("text"):
    press("X"); wait(30)
    c=screen().get("cursor"); print(c)
    if c and c[2]<400:
        press("DOWN"); wait(12)
    c=screen().get("cursor"); print(c)
    if c and c[1]>400:
        press("LEFT"); wait(12)
    c=screen().get("cursor"); print(c)
    if c and c[1]<400 and c[2]>400:
        press("A"); wait(90)
        print(screen())
```

> Would you like to quit camping?  
> Challenge the next Gym by heading to Motostoke Stadium!  

### Turn 775 · 05:27:01

The map offers "Go There", and the Motostoke taxi stop should be beside a Pokémon Center.

```python
press("A"); wait(50)
print(screen())
```

> Challenge the next Gym by heading to Motostoke Stadium!  

### Turn 776 · 05:27:07

Yes, I'll take the Flying Taxi.

```python
print(pick("Yes").get("outcome")); wait(200)
s=screen(); print(s)
if s.get("text"):
    print(scene(1500)); print(screen())
```

> Challenge the next Gym by heading to Motostoke Stadium!  

### Turn 777 · 05:27:21

I'm right in front of the Pokémon Center, so I'll go in to the shop counter.

```python
print(pad([[50,[0,1]]])); wait(90)
s=screen(); print(s)
film(60)
```

### Turn 778 · 05:27:31

I'll talk to the left of the two shop clerks, who should have the general goods.

```python
r=follow(238,215,365,125,talk=True)
print(r.get("outcome"), r.get("state"))
s=screen(); print(s)
if s.get("text"):
    print(advance())
    print(screen())
```

### Turn 779 · 05:27:37

The left clerk is just ahead and to the right, so I'll step over, face him and talk.

```python
stick(1,0.1,8); wait(4)
stick(0.4,1,8); wait(6)
print(screen().get("pos"))
press("A"); wait(25)
s=screen(); print(s)
if s.get("text"):
    print(advance()); wait(20)
    print(screen())
```

> Welcome to the Poké Mart!  
> May I help you?  

### Turn 780 · 05:27:45

I'll open the buy list and see what's in stock.

```python
print(pick("I’m here to buy")); wait(40)
print(screen())
```

> Welcome to the Poké Mart!  
> May I help you?  
> A device for catching wild Pokémon. It’s thrown like a ball at a Pokémon, comfortably encapsulating its target.  

### Turn 781 · 05:27:52

I can afford a proper stock. First, 30 Super Potions.

```python
for _ in range(3):
    press("DOWN"); wait(6)
print(screen().get("cursor"))
press("A"); wait(25)
for _ in range(3):
    press("RIGHT"); wait(6)
print(screen())
```

> A good, high-performance Poké Ball that provides a higher success rate for catching Pokémon than a standard Poké Ball.  
> A spray-type medicine for treating wounds. It can be used to restore 20 HP to a single Pokémon.  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> So how many Super Potions?  

### Turn 782 · 05:28:04

31 is fine. I'll confirm those, then see the yes/no box.

```python
press("A"); wait(30)
print(screen())
```

> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> So how many Super Potions?  
> So you want 31 Super Potions?  
> It’ll be 21,700. All right?  

### Turn 783 · 05:28:10

I'll buy them, then set up 11 Great Balls.

```python
print(pick("Yes").get("outcome")); wait(30)
print(advance()); wait(15)
s=screen(); print(s.get("text"), s.get("cursor"))
c=s.get("cursor")
if c and abs(c[2]-343)<30:
    press("UP"); wait(6); press("UP"); wait(6)
    c=screen().get("cursor"); print(c)
    if c and abs(c[2]-171)<30:
        press("A"); wait(25); press("RIGHT"); wait(8); print(screen())
```

> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> So you want 31 Super Potions?  
> It’ll be 21,700. All right?  
> Then here you are.  
> Thank you for your business!  

### Turn 784 · 05:28:17

I have 33 Super Potions now. Next, Great Balls.

```python
press("A"); wait(25)
press("UP"); wait(6); press("UP"); wait(6)
c=screen().get("cursor"); print(c)
if c and abs(c[2]-171)<30:
    press("A"); wait(25); press("RIGHT"); wait(8)
    press("A"); wait(30)
    s=screen(); print(s.get("text"), s.get("cursor"))
```

> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> Then here you are.  
> Thank you for your business!  
> A spray-type medicine for treating wounds. It can be used to restore 20 HP to a single Pokémon.  
> A good, high-performance Poké Ball that provides a higher success rate for catching Pokémon than a standard Poké Ball.  
> So how many Great Balls?  
> So you want 11 Great Balls?  
> It’ll be 6,600. All right?  

### Turn 785 · 05:28:31

I'll confirm the Great Balls, then buy 5 Burn Heals for Kabu's burns.

```python
pick("Yes"); wait(30)
press("A"); wait(25)
for _ in range(4):
    press("DOWN"); wait(5)
c=screen().get("cursor"); print(c)
if c and abs(c[2]-515)<30:
    press("A"); wait(25)
    for _ in range(4):
        press("UP"); wait(4)
    press("A"); wait(30)
    s=screen(); print(s.get("text"), s.get("cursor"))
```

> A good, high-performance Poké Ball that provides a higher success rate for catching Pokémon than a standard Poké Ball.  
> So you want 11 Great Balls?  
> It’ll be 6,600. All right?  
> Then here you are.  
> Thank you for your business!  
> And have 1 Premier Ball on the house!  

### Turn 786 · 05:28:45

The bonus Premier Ball page blocked the cursor, so I'll turn it and try the Burn Heals again.

```python
press("A"); wait(25)
for _ in range(4):
    press("DOWN"); wait(5)
c=screen().get("cursor"); print(c)
if c and abs(c[2]-515)<30:
    press("A"); wait(25)
    for _ in range(4):
        press("UP"); wait(4)
    press("A"); wait(30)
    s=screen(); print(s.get("text"), s.get("cursor"))
```

> A good, high-performance Poké Ball that provides a higher success rate for catching Pokémon than a standard Poké Ball.  
> And have 1 Premier Ball on the house!  
> A spray-type medicine for treating wounds. It can be used to restore 20 HP to a single Pokémon.  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> A spray-type medicine for treating poisoning. It can be used to lift the effects of being poisoned from a single Pokémon.  
> A spray-type medicine for treating burns. It can be used to heal a single Pokémon suffering from a burn.  

### Turn 787 · 05:28:55

The list just scrolled, and the cursor is on Burn Heal. I'll buy 5 from here.

```python
press("A"); wait(25)
for _ in range(4):
    press("UP"); wait(4)
press("A"); wait(30)
s=screen(); print([t[0] for t in s.get("text",[])][-6:], s.get("cursor"))
```

> A spray-type medicine for treating burns. It can be used to heal a single Pokémon suffering from a burn.  
> So how many Burn Heals?  
> So you want 5 Burn Heals?  
> It’ll be 1,000. All right?  

### Turn 788 · 05:29:10

I'll finish the purchase, leave the shop menu and head outside.

```python
print(pick("Yes").get("outcome")); wait(35)
press("A"); wait(25)
press("B"); wait(35)
s=screen(); print(s)
if s.get("text"):
    print(advance()); wait(20); s=screen(); print(s)
```

> A spray-type medicine for treating burns. It can be used to heal a single Pokémon suffering from a burn.  
> So you want 5 Burn Heals?  
> It’ll be 1,000. All right?  
> Then here you are.  
> Thank you for your business!  
> Is there anything else I can do for you?  

### Turn 789 · 05:29:23

Shopping is done. I'll leave the shop, go out the door and look at the route up to the stadium.

```python
print(pick("No, thanks").get("outcome")); wait(30)
print(advance().get("log")); wait(10)
print(go(1105,1350).get("outcome"))
print(pad([[50,[0,-1]]])); wait(90)
press("PLUS"); wait(30)
print(screen())
```

> Is there anything else I can do for you?  

### Turn 790 · 05:29:40

On the bike. I'll go around the east side of the Pokémon Center and head north.

```python
print(go(32200,17700).get("outcome"))
r=go(32200,11500); print(r)
print(screen())
```

> Speed is important! It lets you attack first!  

### Turn 791 · 05:29:50

An Onix and its trainer block the way, so I'll go around them on the left and keep north.

```python
print(go(30700,14100).get("outcome"))
r=go(30700,11000); print(r.get("outcome"), r.get("trail")[-1])
print(screen())
```

### Turn 792 · 05:29:57

The big gear lift is straight ahead. I'll back up a little and go west around the people.

```python
print(go(31500,14500).get("outcome"))
print(go(30500,14300).get("outcome"))
print(go(30500,12800).get("outcome"))
r=go(31500,10800); print(r.get("outcome"), r.get("trail")[-1])
print(screen())
```

### Turn 793 · 05:30:07

The lift platform is just ahead, with a control panel at the top left. I'll ride on and use it.

```python
r=follow(235,205,185,140,talk=False)
print(r.get("outcome"), r.get("state"))
print(screen())
```

### Turn 794 · 05:30:10

The panel is at the platform's back left corner. I'll go up the ramp to it and press A.

```python
r=go(31020,9250); print(r.get("outcome"), r.get("state"))
stick(-0.3,1,10); wait(5)
press("A"); wait(30)
print(screen())
```

### Turn 795 · 05:30:18

A front rail is in my way and its gap is in the middle, so I'll ride through that and look at the panel.

```python
r=go(31500,9500); print(r.get("outcome"), r.get("state",{}).get("pos"))
r=go(31500,8950); print(r.get("outcome"), r.get("state",{}).get("pos"))
print(screen())
```

### Turn 796 · 05:30:23

The tool puts the gap near x 31320, so I'll line up with it and go up.

```python
r=go(31320,9660); print(r.get("outcome"), r.get("state",{}).get("pos"))
r=go(31313,9300); print(r.get("outcome"), r.get("state",{}).get("pos"))
print(screen())
```

### Turn 797 · 05:30:28

The bike overshoots this narrow gap, so I'll get off and walk through.

```python
press("PLUS"); wait(25)
r=go(31325,9680); print(r.get("outcome"), r.get("state",{}).get("pos"))
r=go(31325,9350); print(r.get("outcome"), r.get("state",{}).get("pos"))
print(screen())
```

### Turn 798 · 05:30:35

The yellow section looks like the gate and sits slightly left of me. I'll walk into it and press A.

```python
print(pad([[8,[-0.5,0.8]],[30,[0,1]]]))
print(screen())
press("A"); wait(40)
print(screen())
```

### Turn 799 · 05:30:42

The lift took me straight up to the stadium front. I'll go in through the main doors.

```python
r=go(31300,7500); print(r.get("outcome"), r.get("state",{}).get("pos"))
print(pad([[60,[0,1]]])); wait(90)
print(screen())
```

> Slow moving, aren’t you, Claude?  

### Turn 800 · 05:30:50

Hop is at the door. I'll hear him out, then go inside.

```python
r=scene(3000); print(r.get("outcome"), r.get("log"))
s=screen()
if not s.get("text"):
    r=go(31300,7300); print(r.get("outcome"), r.get("state",{}).get("pos"))
    pad([[60,[0,1]]]); wait(90)
print(screen())
```

> Slow moving, aren’t you, Claude?  
> I’ve already gone and earned my Fire Badge!  
> That man of fire Kabu is just what you’d expect.  
> Nearly got burnt in my battle with him!  
> touch-and-go...but I still won in the end!  
> Get a shift on, Claude!  
> I bet you could beat the man of fire, too!  

### Turn 801 · 05:31:09

I'm in the stadium lobby. I'll go to the reception desk and register for the Gym challenge.

```python
r=go(2414,1300); print(r.get("outcome"), r.get("state",{}).get("pos"))
stick(0,1,10); wait(5); press("A"); wait(30)
s=screen(); print(s)
if s.get("next_page"):
    r=scene(2000); print(r.get("outcome"), r.get("log")); print(screen())
```

### Turn 802 · 05:31:17

The door was between me and the target, but now I'm past it. I'll go to the desk again.

```python
r=go(2414,1690); print(r.get("outcome"), r.get("state",{}).get("pos"))
stick(0,1,12); wait(5); press("A"); wait(30)
s=screen(); print(s)
if s.get("next_page"):
    r=scene(2000); print(r.get("outcome"), r.get("log")); print(screen())
```

### Turn 803 · 05:31:24

The desk is right ahead. A bit further.

```python
print(pad([[70,[0,1]]])); wait(5); press("A"); wait(30)
s=screen(); print(s)
if s.get("next_page"):
    r=scene(2000); print(r.get("outcome"), r.get("log")); print(screen())
```

> That’s a welcome sight!  
> Leader Kabu has made his Gym mission so hard...  
> But I’ll be happy to get you registered at once!  

### Turn 804 · 05:31:34

The team is healed and the bag is stocked, so I'm ready.

```python
pick("I’m ready!"); wait(30)
r=scene(3000); print(r.get("outcome"), r.get("log")); print(screen())
```

> But I’ll be happy to get you registered at once!  
> Leader Kabu has made his Gym mission so hard...  
> you to change into your uniform first...  
> different than others you’ve faced. In you go!  

### Turn 805 · 05:31:59

I'm in the mission arena. I'll let the intro play and see the rules.

```python
wait(60)
r=scene(3000); print(r.get("outcome"), r.get("log")); print(screen())
```

> The Gym mission for the Fire Gym is this!  
> Catching Pokémon to earn the most points!  
> Earn five points to clear the Gym mission!  
> or two points for catching a Pokémon.  
> But you won’t be alone in this competition.  
> Other Trainers will be joining you in your battles!  
> and try to take the best action to rack up points!  
> Gym mission start!  

### Turn 806 · 05:32:31

In here only the first wild Pokémon can be caught, and defeats give one point each. I'll go into the left grass and see what's there.

```python
r=go(900,2100); print(r.get("outcome"), r.get("state",{}).get("pos"))
print(screen())
film(60)
```

### Turn 807 · 05:32:37

I saw an orange Vulpix in the left grass. I'd like that one as my catch, so I'll walk to it.

```python
r=go(1280,2400); print(r.get("outcome"), r.get("state"))
print(screen())
```

### Turn 808 · 05:33:01

The Vulpix battle has started, so I'll read through to the command screen and throw a Great Ball right away before the other Trainer can knock it out.

```python
r = battle_wait()
print(r)
s = screen()
print(s)
u = use_item("Great Ball", None)
print(u)
```

> Gym Trainer Darren sent out Rolycoly!  
> A spray-type medicine for treating wounds. It can be used to restore 20 HP to a single Pokémon.  
> A device for catching wild Pokémon. It’s thrown like a ball at a Pokémon, comfortably encapsulating its target.  
> A remedial Poké Ball that restores the HP of a Pokémon caught with it and eliminates any status conditions.  
> A somewhat different Poké Ball that makes it easier to catch wild Pokémon at night or in dark places such as caves.  
> A good, high-performance Poké Ball that provides a higher success rate for catching Pokémon than a standard Poké Ball.  

### Turn 809 · 05:33:33

The ball was refused because the tracker lists Vulpix as "gone", but the picture shows it still in front of me at full HP in this same first encounter. I won't try to get around the block by hand. I'll report the mismatch to the engineer and hold on the command screen, where no turn passes.

```python
print(engineer("Nuzlocke tracker looks wrong for Motostoke Stadium. It listed 'Vulpix (open)' at the start of this battle (frame about 76009), then changed to 'Vulpix (gone)' during the same battle, around when Gym Trainer Darren sent out Rolycoly and the command screen appeared (frames 76581-76648). The picture still shows that first Vulpix, Lv24, 100% HP, not caught, not fainted, not fled. use_item('Great Ball', None) was refused because of this. Please check whether the entry should be open again, and correct it if you agree. I am waiting on the command screen and have not thrown a ball.", priority=10))
print(wait(300))
print(screen())
```

### Turn 810 · 05:33:45

The engineer is working on it and the picture still shows Vulpix untouched, so I'll keep holding here without using a turn.

```python
for i in range(4):
    press("UP")
    wait(120)
    press("DOWN")
    wait(120)
print(screen().get("cursor"))
```

### Turn 811 · 05:34:33

The engineer is now reproducing the fault, so I'll wait a little longer and leave the battle as it is.

```python
for i in range(6):
    press("UP")
    wait(150)
    press("DOWN")
    wait(150)
print(screen().get("cursor"))
```

### Turn 812 · 05:36:06

The engineer confirmed the tracker is wrong, but the fix is with the maintainer and has no set time. The ball stays blocked until then, and the clock is running. I'll give up this catch and knock Vulpix out for the mission point.

```python
r = move("Pluck")
print(r)
```

### Turn 813 · 05:36:14

The cursor is on Vulpix, so I'll confirm Pluck and follow the turn.

```python
print(press("A"))
print(battle_wait())
```

> Talon used Pluck!  
> The wild Vulpix used Will-O-Wisp!  
> Talon was burned!  
> Rolycoly used Rapid Spin!  
> Rolycoly’s Speed rose!  
> Talon was hurt by its burn!  

### Turn 814 · 05:36:44

Vulpix is at 29 percent and moves after Talon, so another Pluck should finish it or come very close, even with the burn.

```python
r = move("Pluck")
print(r["outcome"])
if (r["state"].get("cursor") or [""])[0] == "P_cursor_00":
    print(press("A"))
    b = battle_wait()
    print(b["outcome"])
print(screen())
```

> Talon used Pluck!  
> The wild Vulpix fainted!  
> Your Pokémon gained Exp. Points!  

### Turn 815 · 05:37:08

That's 1 point. I'll cure Talon's burn and list what's nearby to pick the next wild Pokémon.

```python
u = use_item("Burn Heal", "Talon")
print(u.get("outcome"), u.get("used"), u.get("reason"))
s = screen()
print(s.get("pos"), s.get("candidates", []))
print(s.get("text"), s.get("bubbles"))
```

### Turn 816 · 05:37:39

The commentator gave me the point. The tracker no longer lists Motostoke Stadium at all, but I did meet Vulpix first and knocked it out, so by the rules this place is used. I won't throw a ball here unless I'm told it was reopened on purpose, and I'll tell the engineer. Then I'll cure Talon.

```python
print(engineer("Update: while the fix was pending I knocked that first Vulpix out (fainted, frame about 83471), so I did not catch it. Since then the Motostoke Stadium entry has disappeared from places_used completely. By the rules I count the place as used (Vulpix, fainted) and will not throw a ball here. Please have the entry corrected to that, unless the place was reopened on purpose, in which case please say so explicitly.", about=2))
a = advance()
print(a["log"])
u = use_item("Burn Heal", "Talon")
print(u.get("outcome"), u.get("used"), u.get("reason"))
s = screen()
print(s.get("pos"), s.get("candidates", []))
print(s.get("text"), s.get("bubbles"))
```

### Turn 817 · 05:38:21

The engineer says the maintainer reopened this place on purpose, because the tool fault cost me that chance. The next wild Pokémon I meet here is a fair catch, so I'll walk into the grass and throw a Great Ball at it as soon as the battle opens.

```python
targets = [[1450,2450],[1700,2650],[1500,2350],[1400,2150],[1600,2550]]
met = False
for t in targets:
    r = go(*t)
    st = screen()
    print(r.get("outcome"), st.get("pos"), st.get("text"))
    if r.get("outcome") in ("screen changed","text","battle") or st.get("text") or not st.get("pos") or st.get("pos")==[0,0,0]:
        met = True
        break
if met:
    b = battle_wait()
    print(b.get("outcome"), b["state"].get("text"))
    if b.get("outcome") == "commands":
        u = use_item("Great Ball", None)
        print(u.get("outcome"), u.get("reason"), u.get("messages"))
else:
    print(screen().get("candidates", []))
```

### Turn 818 · 05:38:34

No Pokémon are showing from here, so I'll walk through both grass patches until one spawns or a battle starts.

```python
targets = [[1500,2350],[1400,2400],[1600,2500],[1450,2250],[1650,2350],[2300,2400],[2450,2300],[2350,2150],[2500,2450],[2250,2500]]
met = False
for t in targets:
    r = go(*t)
    st = screen()
    print(t, r.get("outcome"), st.get("pos"), st.get("candidates", []))
    if st.get("text") or not st.get("pos") or st.get("pos")==[0,0,0] or r.get("outcome")=="screen changed":
        met = True
        break
film(300)
if met:
    b = battle_wait()
    print(b.get("outcome"), b["state"].get("text"))
    if b.get("outcome") == "commands":
        u = use_item("Great Ball", None)
        print(u.get("outcome"), u.get("reason"), u.get("messages"))
```

### Turn 819 · 05:38:52

Something small is poking out of the grass just right of my character, so I'll walk straight into it.

```python
f = follow(230,172,254,158)
print(f.get("outcome"))
st = screen()
def inb(st): return bool(st.get("text")) or not st.get("pos") or st.get("pos")==[0,0,0]
met = inb(st)
if not met:
    for t in [[2350,2500],[2500,2350],[2550,2150],[2300,2450]]:
        r = go(*t)
        st = screen()
        print(t, r.get("outcome"), st.get("pos"))
        if inb(st):
            met = True
            break
film(240)
if met:
    b = battle_wait()
    print(b.get("outcome"), b["state"].get("text"))
    if b.get("outcome") == "commands":
        u = use_item("Great Ball", None)
        print(u.get("outcome"), u.get("reason"), u.get("messages"))
```

### Turn 820 · 05:39:05

I'll pace inside this patch, since both rustles and visible Pokémon can start a battle. If nothing appears, I'll check the patch at the back.

```python
def inb(st): return bool(st.get("text")) or not st.get("pos") or st.get("pos")==[0,0,0]
met = False
for k in range(5):
    pad([[14,[0.8,0.5]],[14,[-0.8,-0.5]],[14,[0.6,-0.6]],[14,[-0.6,0.6]]]*2)
    st = screen()
    print(st.get("pos"), st.get("text"))
    if inb(st):
        met = True
        break
if not met:
    for t in [[2000,1700],[1900,1500],[1750,1450],[2050,1450],[1900,1400]]:
        r = go(*t)
        st = screen()
        print(t, r.get("outcome"), st.get("pos"))
        if inb(st):
            met = True
            break
film(270)
if met:
    b = battle_wait()
    print(b.get("outcome"), b["state"].get("text"))
    if b.get("outcome") == "commands":
        u = use_item("Great Ball", None)
        print(u.get("outcome"), u.get("reason"), u.get("messages"))
```

> You encountered a wild Litwick!  
> Gym Trainer Chaka sent out Sizzlipede!  
> A spray-type medicine for treating wounds. It can be used to restore 20 HP to a single Pokémon.  
> A device for catching wild Pokémon. It’s thrown like a ball at a Pokémon, comfortably encapsulating its target.  
> A remedial Poké Ball that restores the HP of a Pokémon caught with it and eliminates any status conditions.  
> A somewhat different Poké Ball that makes it easier to catch wild Pokémon at night or in dark places such as caves.  
> A good, high-performance Poké Ball that provides a higher success rate for catching Pokémon than a standard Poké Ball.  
> You used a Great Ball.  
> Sizzlipede used Fire Spin!  
> The wild Litwick avoided the attack!  
> The wild Litwick used Hex!  

### Turn 821 · 05:40:16

It's a Litwick, which I'd love to have. Hex did 21, so even a critical hit leaves Talon standing at 49 HP. I'll throw another Great Ball.

```python
u = use_item("Great Ball", None)
print(u.get("outcome"), u.get("reason"))
st = screen()
print(st.get("text"))
```

> A good, high-performance Poké Ball that provides a higher success rate for catching Pokémon than a standard Poké Ball.  
> You used a Great Ball.  
> Litwick was caught!  
> Your Pokémon gained Exp. Points!  
> The flame on its head keeps its body slightly warm. This Pokémon takes lost children by the hand to guide them to the spirit world.  

### Turn 822 · 05:40:52

Litwick is caught, which brings me to 3 points. I'll name it Wick and add it to the party, then check the list before I box anyone.

```python
print(press("A"))
wait(40)
s = screen(); print(s.get("text"), s.get("cursor"))
p = pick("Yes"); print(p.get("outcome"))
wait(40)
s = screen(); print(s.get("text"), s.get("keyboard"))
if s.get("keyboard"):
    print(type_name("Wick"))
    wait(40)
    q = pick("Add to your party"); print(q.get("outcome"))
    a = advance(); print(a["log"])
    wait(30)
    s = screen(); print(s.get("text"), s.get("cursor"))
```

> The flame on its head keeps its body slightly warm. This Pokémon takes lost children by the hand to guide them to the spirit world.  
> Where do you want to send Wick to?  
> Please select a Pokémon to swap from your party.  

### Turn 823 · 05:41:18

Volt is the lowest-level member and I won't use it against Kabu, so Volt goes to the Box.

```python
for i in range(4):
    press("DOWN")
    wait(8)
s = screen(); c = s.get("cursor"); print(c)
if c and c[0] == "Volt":
    press("A")
    wait(40)
    s = screen(); print(s.get("text"), s.get("cursor"))
    a = advance(); print(a["log"])
    r = scene(900); print(r.get("outcome"), r.get("log"))
    s = screen(); print(s.get("text"), s.get("cursor"), s.get("pos"))
```

> and Volt will be sent to a Box.  
> Challenger Claude claims 2 points!  

### Turn 824 · 05:41:47

I have 3 of 5 points and Wick is in the party. I'll heal Talon, then walk through this patch for the next wild Pokémon, which I'll knock out rather than catch.

```python
u = use_item("Super Potion", "Talon")
print(u.get("outcome"), u.get("used"), u.get("reason"))
def inb(st): return bool(st.get("text")) or not st.get("pos") or st.get("pos")==[0,0,0]
st = screen(); met = inb(st)
targets = [[2150,1350],[1700,1350],[1900,1500],[2100,1250],[1600,1450],[1900,1300],[1450,2300],[1600,2550],[1500,2350]]
if not met:
    for t in targets:
        r = go(*t)
        st = screen()
        print(t, r.get("outcome"), st.get("pos"))
        if inb(st):
            met = True
            break
film(240)
if met:
    b = battle_wait()
    print(b.get("outcome"), b["state"].get("text"))
```

> Challenge the next Gym by heading to Motostoke Stadium!  
> A spray-type medicine for treating burns. It can be used to heal a single Pokémon suffering from a burn.  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> Which Pokémon will you use it on?  
> You encountered a wild Vulpix!  
> Gym Trainer Darren sent out Rolycoly!  

### Turn 825 · 05:42:25

This is the same matchup as before, and Vulpix did no direct damage last time. I'll Pluck twice, and stop if Talon falls below 45 HP.

```python
import re
def own(st):
    for t in st.get("text") or []:
        m = re.match(r"(\d+)/74$", str(t[0]))
        if m: return int(m.group(1))
    return None
for i in range(3):
    r = move("Pluck")
    st = r["state"]
    if (screen().get("cursor") or [""])[0] == "P_cursor_00":
        press("A")
        b = battle_wait()
        print(b.get("outcome"))
        if b.get("outcome") != "commands":
            break
        h = own(b["state"])
        print("hp", h)
        if h is None or h < 45:
            break
    else:
        print(r.get("outcome")); break
r = scene(600); print(r.get("outcome"), r.get("log"))
s = screen(); print(s.get("text"), s.get("pos"))
```

> Talon used Pluck!  
> The wild Vulpix used Will-O-Wisp!  
> Rolycoly was burned!  
> Rolycoly used Rapid Spin!  
> Rolycoly’s Speed rose!  
> Rolycoly was hurt by its burn!  
> The wild Vulpix fainted!  
> Your Pokémon gained Exp. Points!  
> himself four points! Just one more to victory!  

### Turn 826 · 05:43:28

That's 4 points. Pokémon seem to respawn once I leave a patch, so I'll head for the right-hand grass and fight whatever appears with the same HP guard.

```python
import re
def inb(st): return bool(st.get("text")) or not st.get("pos") or st.get("pos")==[0,0,0]
def own(st):
    for t in st.get("text") or []:
        m = re.match(r"(\d+)/74$", str(t[0]))
        if m: return int(m.group(1))
    return None
met = False
targets = [[2300,2400],[2450,2430],[2350,2150],[2250,2500],[1900,1500],[2100,1250],[1650,1420],[1450,2300],[1600,2550]]
for t in targets:
    r = go(*t)
    st = screen()
    print(t, r.get("outcome"), st.get("pos"))
    if inb(st):
        met = True
        break
if met:
    b = battle_wait()
    print(b.get("outcome"), b["state"].get("text"))
    for i in range(4):
        if b.get("outcome") != "commands": break
        h = own(b["state"]) or own(screen())
        print("hp", h)
        if h is None or h < 45: break
        move("Pluck")
        if (screen().get("cursor") or [""])[0] == "P_cursor_00":
            press("A")
            b = battle_wait()
        else: break
    print(b.get("outcome"))
    if b.get("outcome") == "field":
        r = scene(1500); print(r.get("outcome"), r.get("log"))
```

> You encountered a wild Sizzlipede!  
> Gym Trainer Elle sent out Salandit!  
> Salandit used Fake Out!  
> Talon flinched and couldn’t move!  
> The wild Sizzlipede used Bite!  
> Talon used Pluck!  
> It’s super effective!  
> The wild Sizzlipede fainted!  
> Your Pokémon gained Exp. Points!  
> Congratulations on another mission cleared!  
> Clearing Leader Kabu’s Gym mission like that...  
> You’re positively on fire!  
> Fire Gym! On you go, Challenger!  

### Turn 827 · 05:44:48

The mission is cleared and I'm in the tunnel to Kabu. Before I walk out I want to see Wick's ability, because Flash Fire would change my whole plan. I'll check the party and open the menu.

```python
p = party()
print(p.get("party"), p.get("closed"), p.get("reason"))
press("X")
wait(25)
s = screen(); print(s.get("text"), s.get("cursor"))
```

> Challenge the next Gym by heading to Motostoke Stadium!  

### Turn 828 · 05:45:01

The cursor is on Pokémon, so I'll open Wick's summary and read the ability and move pages.

```python
press("A"); wait(35)
for i in range(4):
    press("DOWN"); wait(6)
s = screen(); print(s.get("cursor"))
press("A"); wait(20)
s = screen(); print(s.get("text"), s.get("cursor"))
q = pick("Check summary"); print(q.get("outcome"))
wait(40)
s = screen(); print(s.get("text"))
press("RIGHT"); wait(30)
s = screen(); print(s.get("text"))
press("RIGHT"); wait(30)
s = screen(); print(s.get("text"))
film(200)
```

> Challenge the next Gym by heading to Motostoke Stadium!  
> Dynamax Pokémon spotted in the Wild Area!  
> Contact with the Pokémon may burn the attacker.  

### Turn 829 · 05:45:48

Wick has Flame Body, not Flash Fire, but it still resists Fire and Bug, so it makes a good wall. Here's my plan for Kabu:

- **Lead:** Ember goes first, since it can't be burned.
- **Setup:** Sage puts up Reflect before Kabu's last Pokémon.
- **Finish:** Talon Dynamaxes against Centiskorch.

I'll top up Talon and reorder the party first, then open the save screen.

```python
for i in range(3):
    if screen().get("text"):
        press("B"); wait(30)
s = screen(); print(s.get("text"), s.get("pos"))
u = use_item("Potion", "Talon")
print(u.get("outcome"), u.get("used"), u.get("reason"))
w = swap("Talon", "Ember")
print(w)
wait(10)
press("X"); wait(20)
press("R"); wait(40)
s = screen(); print(s.get("text"), s.get("cursor"))
```

> Challenge the next Gym by heading to Motostoke Stadium!  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> A medicine that can be used to revive a single Pokémon that has fainted. It also restores half of the Pokémon’s max HP.  
> A spray-type medicine for treating wounds. It can be used to restore 20 HP to a single Pokémon.  
> Which Pokémon will you use it on?  
> Which Pokémon do you want to swap with?  

### Turn 830 · 05:46:46

I'll save here, then walk out onto the pitch and follow the scene up to the first command screen.

```python
print(press("A").get("text"))
wait(120)
s = screen(); print(s.get("text"), s.get("pos"))
pad([[120,[0,1]]])
wait(60)
for i in range(3):
    r = scene(3000)
    print(r.get("outcome"), r.get("log"))
    if r.get("outcome") != "quiet": break
    st = screen()
    if st.get("pos") and st.get("pos") != [0,0,0] and not st.get("text"):
        print(st.get("pos"))
        pad([[120,[0,1]]])
        wait(60)
b = battle_wait()
print(b.get("outcome"))
s = screen(); print(s.get("text"), s.get("cursor"), s.get("pos"))
```

> Now saving your Pokémon adventure... Don’t turn off the power.  
> You saved your progress!  
> Water types, too.  
> That’s quite an accomplishment!  
> able to unleash their true potential.  

### Turn 831 · 05:47:44

The game is saved and Kabu's battle is starting. I'll go through the intro and open with Ember's Double Kick.

```python
for i in range(4):
    b = battle_wait()
    print(b.get("outcome"))
    if b.get("outcome") == "commands": break
    r = scene(900); print(r.get("outcome"), r.get("log"))
s = screen(); print(s.get("text"), s.get("cursor"))
if s.get("cursor") and s["cursor"][0] == "Fight":
    print(move("Double Kick"))
```

> You are challenged by Gym Leader Kabu!  
> Gym Leader Kabu sent out Ninetales!  
> I know you can do it!  
> The opposing Ninetales used Quick Attack!  
> Ember used Double Kick!  
> The Pokémon was hit 2 times!  

### Turn 832 · 05:48:28

Ember took only 9 and did 23%, so this matchup is safe. I'll keep using Double Kick and stop if Ember drops below 35 HP or loses more than 20 in one turn.

```python
import re
def own(st, m=74):
    for t in st.get("text") or []:
        k = re.match(r"(\d+)/%d$" % m, str(t[0]))
        if k: return int(k.group(1))
    return None
prev = own(screen())
for i in range(5):
    r = move("Double Kick")
    st = screen()
    h = own(st)
    print(r.get("outcome"), "hp", h, st.get("hp_bar_percent"), st.get("cursor"))
    if r.get("outcome") != "commands" or h is None or h < 35 or prev - h > 20:
        break
    prev = h
s = screen(); print(s.get("text"), s.get("cursor"))
```

> The opposing Ninetales used Quick Attack!  
> Ember used Double Kick!  
> The Pokémon was hit 2 times!  
> The opposing Ninetales used Ember!  
> It’s not very effective...  
> The Pokémon was hit 1 time!  
> The opposing Ninetales fainted!  
> Your Pokémon gained Exp. Points!  
> Ember grew to Lv. 27!  
> Acorn grew to Lv. 27!  
> Sage grew to Lv. 26!  
> Talon grew to Lv. 28!  
> the move Scary Face.  
> replaced with Scary Face?  

### Turn 833 · 05:50:48

Ninetales is down. Scary Face isn't worth a slot on Talon, so I'll keep its moves. Ember resists Arcanine's Fire moves, so it stays in and I'll heal it on the first turn.

```python
p = pick("Keep old moves"); print(p.get("outcome"))
for i in range(4):
    b = battle_wait()
    s = screen()
    print(b.get("outcome"), s.get("text"), s.get("cursor"))
    if b.get("outcome") == "commands": break
    t = " ".join(str(x[0]) for x in (s.get("text") or []))
    if "Keep current" in t:
        print(pick("Keep current Pokémon").get("outcome")); wait(30)
    elif s.get("next_page"):
        advance(); wait(20)
    else: break
s = screen()
if s.get("cursor") and s["cursor"][0] == "Fight":
    u = use_item("Super Potion", "Ember")
    print(u.get("outcome"), u.get("messages"), u.get("reason"))
    s = screen(); print(s.get("text"), s.get("hp_bar_percent"))
```

> Gym Leader Kabu is about to send out Arcanine.  
> Will you switch your Pokémon?  
> Gym Leader Kabu sent out Arcanine!  
> Ember’s Attack fell!  
> A spray-type medicine for treating wounds. It can be used to restore 20 HP to a single Pokémon.  
> A medicine that can be used to revive a single Pokémon that has fainted. It also restores half of the Pokémon’s max HP.  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> Which Pokémon will you use it on?  
> You used a Super Potion.  
> Ember had its HP restored.  
> The opposing Arcanine used Agility!  
> The opposing Arcanine’s Speed rose sharply!  

### Turn 834 · 05:51:55

Arcanine wasted its turn on Agility and Ember is back to full. I'll keep using Double Kick and stop below 40 HP to heal.

```python
import re
def own(st, m=77):
    for t in st.get("text") or []:
        k = re.match(r"(\d+)/%d$" % m, str(t[0]))
        if k: return int(k.group(1))
    return None
prev = 77
for i in range(5):
    r = move("Double Kick")
    st = screen()
    h = own(st)
    print(r.get("outcome"), "hp", h, st.get("hp_bar_percent"))
    if r.get("outcome") != "commands" or h is None or h < 40 or prev - h > 28:
        break
    prev = h
s = screen(); print(s.get("text"), s.get("cursor"))
```

> The opposing Arcanine used Bite!  
> Ember used Double Kick!  
> The Pokémon was hit 2 times!  
> Ember flinched and couldn’t move!  

### Turn 835 · 05:52:54

Arcanine's Bite does 17 to 19 and a critical hit could reach about 29. My rule is to use a Super Potion below 32 HP and Double Kick otherwise, so Ember is never in knockout range.

```python
import re
def own(st, m=77):
    for t in st.get("text") or []:
        k = re.match(r"(\d+)/%d$" % m, str(t[0]))
        if k: return int(k.group(1))
    return None
for i in range(9):
    st = screen(); h = own(st)
    if h is None or not st.get("cursor"): break
    if h < 32:
        r = use_item("Super Potion", "Ember")
    else:
        r = move("Double Kick")
    st = screen()
    print("heal" if h < 32 else "kick", r.get("outcome"), "hp", h, "->", own(st), (st.get("hp_bar_percent") or {}).get("opponent"))
    if r.get("outcome") != "commands": break
s = screen(); print(s.get("text"), s.get("cursor"))
```

> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> Which Pokémon will you use it on?  
> You used a Super Potion.  
> Ember had its HP restored.  
> The opposing Arcanine used Bite!  
> Ember used Double Kick!  
> The Pokémon was hit 2 times!  
> A critical hit!  
> The Pokémon was hit 1 time!  
> The opposing Arcanine fainted!  
> Your Pokémon gained Exp. Points!  
> Truffle grew to Lv. 24!  
> the move Cotton Spore.  
> replaced with Cotton Spore?  

### Turn 836 · 05:55:59

Arcanine is down with no losses. Only Centiskorch is left, so I'll use the free switch to bring in Talon at full HP.

```python
p = pick("Keep old moves"); print(p.get("outcome"))
b = battle_wait(); s = screen(); print(b.get("outcome"), s.get("text"))
if s.get("next_page"):
    advance(); wait(20)
s = screen(); print(s.get("text"), s.get("cursor"))
if any("Switch Pok" in str(t[0]) for t in s.get("text") or []):
    q = pick("Switch Pokémon"); print(q.get("outcome")); wait(35)
    for i in range(5):
        s = screen()
        if s.get("cursor") and s["cursor"][0] == "Talon": break
        press("DOWN"); wait(8)
    s = screen(); print(s.get("cursor"))
    if s.get("cursor") and s["cursor"][0] == "Talon":
        press("A"); wait(20)
        s = screen(); print(s.get("text"), s.get("cursor"))
        print(pick("Swap Pokémon").get("outcome"))
        b = battle_wait(); print(b.get("outcome"))
s = screen(); print(s.get("text"), s.get("cursor"))
```

> Gym Leader Kabu is about to send out Centiskorch.  
> Will you switch your Pokémon?  
> Powers up Fire-type moves when the Pokémon’s HP is low.  
> Boosts the Pokémon’s Speed stat in harsh sunlight.  
> Keen eyes prevent other Pokémon from lowering this Pokémon’s accuracy.  
> Ember, switch out!  
> Light that fire and get your mind moving, Kabu!  
> There still must be a path to victory!  
> Gym Leader Kabu sent out Centiskorch!  

### Turn 837 · 05:56:53

Talon is in at 77/77 against Centiskorch. I'll Dynamax now and hit it with the 2x Flying move.

```python
r = max_move("Pluck")
print(r.get("outcome"), r.get("slot"), r.get("reason"))
for i in range(2):
    s = screen()
    if s.get("cursor") and s["cursor"][0] == "Fight": break
    b = battle_wait(); print(b.get("outcome"))
s = screen(); print(s.get("text"), s.get("hp_bar_percent"), s.get("cursor"))
```

> your size and your form!  

### Turn 838 · 05:58:10

Talon's first Max Airstream took off about half, so I'll finish watching this turn and use it again if Talon still has a safe amount of HP.

```python
hp=None
s={}
for i in range(8):
    r=battle_wait()
    s=screen()
    t=" ".join(str(x[0]) for x in (s.get("text") or []))
    m=re.search(r"(\d+)\s*/\s*115",t)
    if m: hp=int(m.group(1))
    print(i,r.get("outcome"),s.get("cursor"),hp,t[:200])
    if r.get("outcome")!="quiet": break
t=" ".join(str(x[0]) for x in (s.get("text") or []))
if "Fight" in t and hp is not None and hp>=45:
    r=max_move("Pluck",1)
    print(r.get("outcome"))
    for i in range(4):
        if r.get("outcome")!="quiet": break
        r=battle_wait()
        print(r.get("outcome"))
```

> It’s super effective!  
> Talon’s Speed rose!  
> aim to go higher. You understand, don’t you?  
> The opposing Centiskorch used G-Max Centiferno!  
> A critical hit!  
> Talon is hurt by Fire Spin!  

### Turn 839 · 05:58:50

Centiferno was a critical hit and left Talon at 6 HP. Fire Spin traps Talon, so I can't switch, and its damage would finish Talon even behind Max Guard. A Super Potion probably wouldn't survive the next hit either. With the Speed boost Talon should move first, and a second Max Airstream will most likely knock Centiskorch out, so I'm attacking.

```python
r=max_move("Pluck",1)
print(r.get("outcome"),r.get("used"))
for i in range(8):
    if r.get("outcome")!="quiet": break
    r=battle_wait()
    s=screen()
    print(r.get("outcome"),s.get("hp_bar_percent"),[x[0] for x in (s.get("text") or [])][:12],s.get("cursor"))
```

> Talon used Max Airstream!  
> It’s super effective!  
> The opposing Centiskorch fainted!  
> Your Pokémon gained Exp. Points!  
> Wick grew to Lv. 26!  
> You defeated Gym Leader Kabu!  
> surprise that you won!  
> You got 4,320 for winning!  

**Fire Badge**

