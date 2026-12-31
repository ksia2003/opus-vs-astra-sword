# Claude Opus 5.6: after the Dragon Badge

### Turn 1889 · 13:44:24

Raihan is beaten with no losses. Now I'll follow the Badge scene to its end.

```python
for i in range(5):
    r = scene()
    print(i, r.get("outcome"), r.get("log"))
    s = screen()
    if r.get("outcome") not in ("quiet", "limit", "max_frames", "timeout"):
        break
print(s.get("pos"), s.get("text"), s.get("cursor"), s.get("place"))
```

> In the aftermath of the furious battle...  
> clears after a storm.  
> What can I possibly say?  
> Calling myself Leon’s rival?  
> who can’t even claim the title of Champion!  
> Overconfident in both myself and my team!  
> I’ll give you what you want, then.  
> The proof of your victory—the Dragon Badge!  

### Turn 1890 · 13:44:54

The 8th Badge is mine. I'll carry on through the rest of the scene, with waits between the silent gaps.

```python
for i in range(10):
    r = scene()
    print(i, r.get("outcome"), r.get("log"))
    s = screen()
    if r.get("outcome") != "quiet":
        break
    wait(120)
s = screen()
print(s.get("pos"), s.get("text"), s.get("cursor"), s.get("place"))
```

> You can now catch Pokémon of any level!  
> the Galar region!  
> Finals for your chance to challenge Leon!  
> battle here today!  
> You’ve collected all of the Gym Badges...  
> At last it’s time for the Champion Cup!  
> I look forward to seeing how you all do in battle!  
> was something I forgot.  
> First off, as a sign of my respect...  
> Here. TM99. It contains the move Breaking Swipe.  

### Turn 1891 · 13:45:19

The item box needs a plain A press, then the scene continues.

```python
for i in range(8):
    press("A"); wait(40)
    r = scene()
    print(i, r.get("outcome"), r.get("log"))
    s = screen()
    t = [x[0] for x in (s.get("text") or [])]
    if r.get("outcome") == "field" or not any("obtained" in x or "put" in x for x in t):
        if r.get("outcome") == "quiet":
            wait(90)
            r = scene()
            print("again", r.get("outcome"), r.get("log"))
        break
s = screen()
print(s.get("pos"), s.get("text"), s.get("cursor"), s.get("place"), s.get("exits"))
```

> The user swings its tough tail wildly and attacks opposing Pokémon. This also lowers their Attack stats.  
> uniform, the mark of true strength!  

### Turn 1892 · 13:45:29

Next is the uniform gift, handled the same way, and then on to the end of the conversation.

```python
for i in range(8):
    r = scene()
    print(i, r.get("outcome"), r.get("log"))
    s = screen()
    t = [x[0] for x in (s.get("text") or [])]
    print(t, s.get("cursor"))
    if r.get("outcome") == "field":
        break
    if r.get("outcome") in ("text", "item"):
        press("A"); wait(40)
    elif r.get("outcome") == "quiet":
        wait(90)
    else:
        break
s = screen()
print(s.get("pos"), s.get("place"), s.get("exits"))
```

> uniform, the mark of true strength!  
> You’ve completed the Gym Challenge!  
> the whole region at the Champion Cup!  
> Raihan! I’m here to see just how good you are!  
> There you are, Leon’s little brother!  
> you want to quit the Gym Challenge altogether!  
> made up my mind about how I want to battle.  
> I’m not gonna lose!  
> I’ll be seeing you, Claude!  
> Let’s have another epic battle someday!  
> train hard in the Wild Area!  

### Turn 1893 · 13:45:50

Field control is back, with 8 Badges and no losses in this Gym. I'll leave the stadium to the south and head for the Pokémon Center beside the gate.

```python
r = go(1481, 3560)
print(r.get("outcome"), r.get("pos"), r.get("why"))
s = screen()
if s.get("place") == "Indoor (unidentified)" or (s.get("pos") and s["pos"][0] < 5000):
    stick(0, -1, 45); wait(90)
s = screen()
print(s.get("pos"), s.get("place"), s.get("text"), s.get("exits"))
print([c for c in s.get("candidates", [])][:20])
```

> Great job! That was a good match!  

### Strategy time · 13:46:35

I'm about 4h51 behind, and four of those hours are my extra losses. The rival also reached this Badge almost nine hours sooner, so the lead is real and I can't close it by rushing. My best chance is to finish without losing anyone else, so I'll put levels and full healing first in the long run of boss fights ahead, and save time on menus and walking.

```python
plan_write("""STANDING (after the 8th Badge): my record 30:01:08, 8 Badges, 5 lost (Girder, Ziggy, Riff, Marina, Morel). Rival 25:09:53, 8 Badges, 1 lost. I am about 4h51 behind; 4h of that is losses. Become Champion first, no more losses, then less wasted time.

LESSONS
- A foe that boosted its Attack can KO a frail Pokemon from full HP with one critical hit. When a foe sets up, switch to a resist or immunity, or be sure of the KO this turn.
- Repeat a move only if own HP is above double the biggest hit seen in this battle. Critical hits ignore my raised defences.
- After any hit over 40 percent, stop and decide by hand. Trapping moves stop switching.
- Heal on a weak opponent or switch at the free prompt. On a faster enemy a switch into a resist beats a heal.
- Dojo: full HP keeps Sturdy; sandstorm or Stealth Rock breaks it.
- Heavy Slam fails against Dynamaxed Pokemon.
- Heal to full BEFORE Dynamaxing; save Dynamax for the ace.
- A burned or Attack-lowered attacker does almost nothing (High Horsepower 14 percent on Sandaconda): cure it or switch. Buoy's Brine did 76 percent there.
- Paralysis cost Talon a turn: use Paralyze Heals early.
- Underleveled Pokemon do not lead against trainers.

NOW (Hammerlocke Stadium hall, team is at full HP, so no Center needed first)
1. Leave south. Box Sage only if a better sixth is ready; else keep as support.
2. Shop before leaving: money about 107,800. Hyper Potions 16, go to about 30; Full Heals or Full Restores if sold. Paralyze Heals 4.
3. Save by hand. Then Hammerlocke station and the train toward Route 10 and Wyndon (from memory, not seen yet).
4. Route 10 is an unused place: the first wild Pokemon there is a catch chance (11 Ultra, 11 Great, 4 Premier). Any level can be caught now. An Ice type or other strong sixth would help against Dragons.
5. Fight the trainers on Route 10 for Exp. with full HP. Ember for Ice types.
6. Wyndon: Center heal, save by hand, then the Stadium.

TEAM
- Clay (Golurk 46): High Horsepower, Phantom Force, Heavy Slam, Shadow Punch. Immune to Fighting, Normal, Electric. KEY.
- Dojo (Sawk 47): Brick Break, Low Sweep, Bulk Up, Counter. KEY.
- Talon (Corviknight 48): Steel Wing, Drill Peck, Power Trip, Hone Claws. Immune to Ground and Poison.
- Buoy (Wailord 46): Brine, Bounce, Body Slam, Rest. Most HP.
- Ember (Cinderace 48): Pyro Ball, Flame Charge, Double Kick, Bounce. Fast.
- Sage (Noctowl 42): Reflect, Roost, Air Slash, Extrasensory. Support; 5 Exp. Candy XS.
- Reserves: Purrl (Liepard 40), Wick (Litwick 37), Slate (Yamask 35).
- Levels wanted: about 50 before the Semifinals, 55 before the Finals, 60 or more before the Champion.

AHEAD (all from memory, not seen; check on screen)
- Semifinals: Marnie (Dark: Liepard, Toxicroak, Scrafty, Morpeko, Gigantamax Grimmsnarl, about 47 to 49). Dojo for Dark, Talon for Grimmsnarl (Steel Wing), Clay is weak to Dark: keep out.
- Hop (Dubwool, Corviknight, Snorlax, Pincurchin, Rillaboom, about 48 to 49). Dojo for Dubwool and Snorlax, Ember for Corviknight and Rillaboom, Clay for Pincurchin.
- Then Rose Tower: Steel types from staff (Ember, Clay, Dojo), then Oleana (Froslass, Tsareena, Salazzle, Milotic, Gigantamax Garbodor).
- Finals: Bede (Fairy: Talon), Nessa (Water: no good answer yet, Talon and Buoy), Bea (Fighting: Clay, Talon), Raihan again.
- Then Rose (Steel: Ember, Clay, Dojo), Eternatus, Leon (about 62 to 65, Gigantamax Charizard).
- Save by hand and heal before each of these. If a battle looks too strong, train first.

DOUBLES CONTROLS
- move() returns choice at the target screen: opponents top row, own bottom row. Check cursor y below 500, press A, wait(30), move() for the second, target, wait(20), battle_wait().

TIME
- Bundle travel, dialogue and menus in one block. scene() can return early: repeat with a wait. Item boxes need press("A"). Think briefly in the field, longer when a Pokemon is at risk.
""")
say("Keep my seat dry. I'm late, but I'm bringing everyone I have left. Mind the smoke on those armrests!")
```

### Turn 1894 · 13:46:40

The whole team is healed. I'll leave through the south door and see what the exits list shows outside.

```python
r = go(1481, 3600)
print(r.get("outcome"), r.get("why"))
s = screen()
if (s.get("pos") or [0])[0] < 5000:
    stick(0, -1, 60); wait(60)
s = screen()
if (s.get("pos") or [0])[0] < 5000:
    stick(0, -1, 60); wait(60)
s = screen()
print(s.get("pos"), s.get("place"), s.get("text"))
print("exits", s.get("exits"))
print("cand", s.get("candidates"))
```

> Hey there, Claude!  

### Turn 1895 · 13:46:51

Sonia and Professor Magnolia are waiting outside, so I'll follow their scene.

```python
for i in range(8):
    r = scene()
    print(i, r.get("outcome"), r.get("log"))
    s = screen()
    t = [x[0] for x in (s.get("text") or [])]
    print(t, s.get("cursor"))
    if r.get("outcome") == "field":
        break
    if r.get("outcome") in ("text", "item"):
        press("A"); wait(40)
    elif r.get("outcome") == "quiet":
        if s.get("exits") or s.get("candidates"):
            break
        wait(60)
    else:
        break
s = screen()
print(s.get("pos"), s.get("place"), s.get("exits"))
print(s.get("candidates"))
```

> Hey there, Claude!  
> means you’ve completed the Gym Challenge!  
> Congratulations, from the bottom of my heart!  
> there’re some things we should talk over.  
> That light that covered Hammerlocke...  
> almost destroyed the entire Galar region.  
> It certainly seems to be that way, my dear.  
> heroes managed to do so.  
> the two heroes actually were.  
> The legendary sword and shield...  
> Sonia, my dearest...  
> My lab coat is yours now.  
> work you’ve assigned me.  
> It looks great!  

### Turn 1896 · 13:47:28

Either reply works, so I'll pick "Professor Sonia!" and follow the scene to the end.

```python
p = pick("Professor Sonia!")
print(p.get("outcome"))
wait(20)
for i in range(8):
    r = scene()
    print(i, r.get("outcome"), r.get("log"))
    s = screen()
    t = [x[0] for x in (s.get("text") or [])]
    print(t, s.get("cursor"))
    if r.get("outcome") == "field":
        break
    if r.get("outcome") in ("text", "item"):
        press("A"); wait(40)
    elif r.get("outcome") == "quiet":
        if s.get("exits") or s.get("candidates") or s.get("blocked"):
            break
        wait(60)
    else:
        break
s = screen()
print(s.get("pos"), s.get("place"))
print("exits", s.get("exits"))
print("cand", s.get("candidates"))
```

> It looks great!  
> from the Darkest Day...  
> to take down Leon, and I don’t want to miss that!  
> You just focus on getting to Wyndon. Go on!  
> Head to the station, or you’ll miss your train!  
> You did it! You got the Dragon Badge!  

### Turn 1897 · 13:47:47

Sonia says to take the train to Wyndon from the station. I'll check the surroundings and the town map to find where the station is.

```python
r = go(19796, 12545)
print(r.get("outcome"))
s = screen()
print(s.get("pos"), s.get("place"))
print("exits", s.get("exits"))
print("cand", s.get("candidates"))
press("X"); wait(35)
s = screen()
print(s.get("cursor"), [x for x in s.get("text") or []])
press("PLUS"); wait(60)
s = screen()
print(s.get("cursor"), s.get("text"))
film(60)
```

> You did it! You got the Dragon Badge!  
> Next is Wyndon! Time for the big event!  
> I saw your match in the stadium! It was incredible!  
> Take the train from Hammerlocke Station!  

### Turn 1898 · 13:48:07

The map names Hammerlocke Station but doesn't mark it. I know the road east and never noted a station there, so I'll go west past the near Center, and shop in Wyndon since 16 Hyper Potions are enough for Route 10.

```python
press("B"); wait(50)
s = screen()
if s.get("text"):
    press("B"); wait(40)
r = walk("west", distance=5000)
print(r.get("outcome"), r.get("left"), r.get("why"), r.get("nearest"))
s = screen()
print(s.get("pos"), s.get("place"), s.get("text"), s.get("bubbles"))
print("exits", s.get("exits"))
print("cand", s.get("candidates"))
film(240)
```

> Take the train from Hammerlocke Station!  
> I saw your match in the stadium! It was incredible!  

### Turn 1899 · 13:48:27

The road bends northwest past the boutique and salon, so I'll keep following it.

```python
r = walk("northwest", distance=4000)
print(r.get("outcome"), r.get("left"), r.get("why"), r.get("nearest"), r.get("trail"))
s = screen()
print(s.get("pos"), s.get("place"), s.get("text"), s.get("bubbles"), s.get("exits"), s.get("candidates"))
if r.get("outcome") in ("arrived", "limit", "partway"):
    r = walk("west", distance=2500)
    print(r.get("outcome"), r.get("left"), r.get("why"), r.get("nearest"), r.get("trail"))
film(270)
```

### Turn 1900 · 13:48:35

I'm pinned between the wall and a passer-by, so I'll step to the middle of the road and then go along it.

```python
def st():
    s = screen()
    return s.get("pos")
stick(0, 1, 15); print(st())
for i in range(6):
    stick(-1, 0.45, 40)
    s = screen()
    print(s.get("pos"), s.get("text"), s.get("bubbles"), s.get("place"))
    if s.get("text"):
        break
print(s.get("exits"), s.get("candidates"))
film(250)
```

### Turn 1901 · 13:48:52

A man is blocking the way. I'll step around him toward the shops and follow the road to where it turns by the banner wall.

```python
stick(0.6, 1, 14)
print(screen().get("pos"))
for i, (dx, dy, f) in enumerate([(-0.5, 1, 30), (-1, 0.45, 35), (-1, 0.45, 40), (-1, 0.2, 40), (-1, 0, 40), (-1, 0, 40)]):
    stick(dx, dy, f)
    s = screen()
    print(i, s.get("pos"), s.get("text"), s.get("place"))
    if s.get("text"):
        break
print(s.get("exits"), s.get("candidates"))
film(270)
```

### Turn 1902 · 13:49:09

A lamp post is stopping me now. I'll step up into the road and continue left along the banner wall.

```python
stick(0.3, 1, 14)
print(screen().get("pos"))
for i, (dx, dy, f) in enumerate([(-1, 0.3, 35), (-1, 0, 45), (-1, 0, 45), (-1, 0, 45), (-1, 0, 45)]):
    a = screen().get("pos")
    stick(dx, dy, f)
    s = screen()
    b = s.get("pos")
    print(i, b, s.get("text"), s.get("place"))
    if s.get("text") or (a and b and abs(a[0]-b[0]) + abs(a[2]-b[2]) < 60):
        break
print(s.get("exits"), s.get("candidates"))
film(250)
```

### Turn 1903 · 13:49:20

It's another lamp post on the wall side. I'll move into the middle of the road and use go() with a far target, since it can steer around posts.

```python
stick(0, 1, 14)
p = screen().get("pos"); print(p)
r = go(p[0] - 3500, p[2])
print(r.get("outcome"), r.get("left"), r.get("why"), r.get("nearest"), r.get("trail"))
s = screen()
print(s.get("pos"), s.get("place"), s.get("text"), s.get("exits"), s.get("candidates"))
film(250)
```

### Turn 1904 · 13:49:30

That's Hammerlocke's west Center, across the drawbridge. The station still isn't in view, so I'll continue west.

```python
r = go(6000, 9356)
print(r.get("outcome"), r.get("left"), r.get("why"), r.get("nearest"), (r.get("trail") or [])[-4:])
s = screen()
print(s.get("pos"), s.get("place"), s.get("text"), s.get("exits"), s.get("candidates"))
film(270)
```

### Turn 1905 · 13:49:47

This is the Vault, and Route 6 is just beyond, so the station isn't here. The map has a "Next Destination" button on Y, which should show me where it is.

```python
press("X"); wait(35)
press("PLUS"); wait(70)
press("Y"); wait(50)
s = screen()
print(s.get("cursor"), s.get("text"))
```

> Take the train from Hammerlocke Station!  

### Turn 1906 · 13:50:00

The map only marks the town as a whole, but east is the only side left. I'll move the cursor to the east Center's taxi point and use "Go There" to skip the long walk back.

```python
for i in range(6):
    stick(1, 0.2, 4)
    wait(12)
    s = screen()
    t = s.get("text") or []
    top = [x for x in t if x[2] < 300]
    print(i, s.get("cursor"), top)
s = screen()
print(s.get("text"))
film(110)
```

> Take the train from Hammerlocke Station!  

### Turn 1907 · 13:50:17

That overshot, but I now know a 4-frame push moves about 37 pixels. I'll re-center, nudge onto the east Center's icon, and look before pressing anything.

```python
press("X"); wait(35)
s = screen(); print(s.get("cursor"), [x for x in (s.get("text") or []) if x[2] < 300 or x[2] > 1000])
stick(1, 0.1, 3); wait(20)
s = screen(); print(s.get("cursor"), [x for x in (s.get("text") or []) if x[2] < 300 or x[2] > 1000])
```

> Take the train from Hammerlocke Station!  

### Turn 1908 · 13:50:25

The cursor tip is on the east Center's icon. I'll choose "Go There" and read the question that comes up.

```python
press("A"); wait(35)
s = screen(); print(s.get("text"), s.get("cursor"))
```

> Take the train from Hammerlocke Station!  

### Turn 1909 · 13:50:34

I'll take the taxi, then run east from wherever it lands and look for the station.

```python
p = pick("Yes")
print(p.get("outcome"))
for i in range(8):
    wait(60)
    s = screen()
    if s.get("pos") and s["pos"][0] > 15000 and not s.get("text"):
        break
print(i, s.get("pos"), s.get("text"), s.get("place"))
wait(30)
p0 = screen().get("pos"); print(p0)
if p0 and p0[0] > 15000:
    r = walk("east", distance=4000)
    print(r.get("outcome"), r.get("left"), r.get("why"), r.get("nearest"), (r.get("trail") or [])[-3:])
    s = screen()
    print(s.get("pos"), s.get("place"), s.get("text"), s.get("exits"))
film(270)
```

> Take the train from Hammerlocke Station!  

### Turn 1910 · 13:51:08

I'll walk west past the brick building beside this Center, which looks like the station, and list any doors on the way.

```python
s=screen()
print(s.get("exits"),s.get("candidates",[]))
r=go(28300,9150)
print(r.get("outcome"),r["state"].get("pos") if r.get("state") else None)
s=screen()
print(s.get("pos"),s.get("exits"),s.get("text"),s.get("candidates",[]))
r=go(26600,9150)
print(r.get("outcome"))
s=screen()
print(s.get("pos"),s.get("exits"),s.get("text"),s.get("candidates",[]))
film()
```

> I’ll be cheering for you during the Semifinals!  

### Turn 1911 · 13:51:22

The station is right here, so I'll save by hand and go in through the entrance under the round sign.

```python
press("X"); wait(25); press("R"); wait(45); press("A"); wait(130)
s=screen(); print(s.get("text"),s.get("pos"))
if s.get("text"):
    press("B"); wait(30)
r=go(26560,8750)
print(r.get("outcome"),r.get("why"),r.get("nearest"))
s=screen(); print(s.get("pos"),s.get("exits"),s.get("text"),s.get("place"))
if s.get("pos") and s["pos"][0]>20000 and not s.get("text"):
    r=walk("north",distance=1500)
    print(r.get("outcome"),r.get("why"),r.get("nearest"))
    wait(40)
s=screen(); print(s.get("pos"),s.get("exits"),s.get("text"),s.get("place"),s.get("candidates",[]))
film()
```

> I’ll be cheering for you during the Semifinals!  
> Take the train from Hammerlocke Station!  
> Now saving your Pokémon adventure... Don’t turn off the power.  
> You saved your progress!  

### Turn 1912 · 13:51:43

Saved; a person and the lamp post block the way west, so I'll step back east, go up along the wall and enter from there.

```python
r=pad([[14,[1,0.3]],[22,[0.2,1]]])
s=screen(); print(s.get("pos"))
p=s.get("pos")
r=go(26560,p[2]-60)
print(r.get("outcome"),r.get("why"),r.get("nearest"))
s=screen(); print(s.get("pos"),s.get("text"),s.get("place"))
if s.get("pos") and s["pos"][0]>20000:
    stick(0,1,60); wait(45)
s=screen(); print(s.get("pos"),s.get("exits"),s.get("text"),s.get("place"),s.get("candidates",[]))
film()
```

### Turn 1913 · 13:51:57

We're inside the station. I'll head up into the hall and look to the right for the ticket gates.

```python
r=go(1500,1000)
print(r.get("outcome"),r.get("why"),r.get("nearest"))
s=screen(); print(s.get("pos"),s.get("exits"),s.get("text"),s.get("candidates",[]))
if not s.get("text"):
    r=go(2300,1000)
    print(r.get("outcome"),r.get("why"),r.get("nearest"))
    s=screen(); print(s.get("pos"),s.get("exits"),s.get("text"),s.get("candidates",[]))
film()
```

> Wait up, Claude! I’m coming, too!  

### Turn 1914 · 13:52:01

Hop is joining for the trip, so I'll follow the scene through.

```python
r=scene()
print(r.get("outcome"))
if r.get("outcome")=="quiet":
    wait(60); r=scene(); print(r.get("outcome"))
s=screen(); print(s.get("pos"),s.get("exits"),s.get("text"),s.get("place"),s.get("candidates",[]))
film()
```

> Wait up, Claude! I’m coming, too!  
> I had Raihan beat in no time!  
> doubting every decision I made, that is... Heh!  
> the entire battle...  
> You’re pretty different from the Champion in that!  
> Dragon Badge you won from me.  
> storm, and even I was blown away!  
> Listen up, you two!  
> tournament to face Leon! One of you ought to!  
> against my true rival, Claude...  
> my battle with you, Raihan, to beat him!  
> So get a move on, Claude!  
> The train’s waiting!  

### Turn 1915 · 13:52:32

This looks like the next station already, with a snow-gear man and a Snover-like Pokémon, so I'll walk south out of it.

```python
s=screen(); print(s)
r=go(675,1500)
print(r.get("outcome"),r.get("why"),r.get("nearest"))
s=screen(); print(s.get("pos"),s.get("text"),s.get("place"))
if not s.get("text") and s.get("pos") and s["pos"][0]<3000:
    stick(0,-1,60); wait(50)
s=screen(); print(s.get("pos"),s.get("exits"),s.get("text"),s.get("place"),s.get("candidates",[]))
film()
```

### Turn 1916 · 13:52:42

The south side is a wall, so the exit must be to the side; I'll try east past the counter.

```python
for t in [(675,800),(1150,800),(1300,1010),(1900,1000)]:
    r=go(*t)
    s=screen()
    print(t,r.get("outcome"),r.get("why"),r.get("nearest"),s.get("pos"),s.get("exits"),s.get("text"),s.get("place"))
    if s.get("text") or not s.get("pos") or s["pos"][0]>3000: break
film()
```

### Turn 1917 · 13:52:54

There's a gap in the front wall below the ticket machines, bottom right, so I'll go out there.

```python
for t in [(1200,900),(1420,950),(1430,1150)]:
    r=go(*t)
    s=screen()
    print(t,r.get("outcome"),r.get("why"),r.get("nearest"),s.get("pos"),s.get("text"),s.get("place"))
    if s.get("text") or not s.get("pos") or s["pos"][0]>3000: break
if s.get("pos") and s["pos"][0]<3000 and not s.get("text"):
    stick(0,-1,50); wait(50)
s=screen(); print(s.get("pos"),s.get("exits"),s.get("text"),s.get("place"),s.get("candidates",[]))
film()
```

> Make your way to Wyndon!  

### Turn 1918 · 13:53:04

Outside on snowy Route 10, a scene is running; I'll let it finish and take stock.

```python
r=scene(); print(r.get("outcome"),r.get("log"))
if r.get("outcome")=="quiet": wait(40)
s=screen(); print(s.get("pos"),s.get("exits"),s.get("text"),s.get("place"),s.get("candidates",[]))
if s.get("pos") and not s.get("text"):
    r=walk("north",distance=1500)
    print(r.get("outcome"),r.get("why"),r.get("nearest"))
    s=screen(); print(s.get("pos"),s.get("exits"),s.get("text"),s.get("place"),s.get("candidates",[]))
film()
```

> So this is Route 10!  
> It’s like a wall made out of snow!  
> of the woodwork in a place like this!  
> Come on, Claude!  
> heights here, before the Champion Cup starts?  
> and I know we’ll all get loads stronger!  
> See you in Wyndon, mate!  

### Turn 1919 · 13:53:36

Control is back outside White Hill's station. I'll follow the road east first and look at where it bends.

```python
s=screen(); print(s.get("pos"),s.get("exits"),s.get("text"),s.get("candidates",[]))
r=walk("east",distance=3000)
print(r.get("outcome"),r.get("why"),r.get("nearest"))
s=screen(); print(s.get("pos"),s.get("exits"),s.get("text"),s.get("place"),s.get("candidates",[]))
film()
```

### Turn 1920 · 13:53:49

The first wild Pokémon on Route 10 is a Galarian Mr. Mime, a great Ice and Psychic catch. I'll get to the command screen and check its level.

```python
r=battle_wait(); print(r.get("outcome") if isinstance(r,dict) else r)
s=screen(); print(s)
film()
```

> You encountered a wild Mr. Mime!  
> I know you can do it!  

### Turn 1921 · 13:53:55

Level 47, so it will evolve on its next level up. Clay is weak to Ice and hits too hard, so I'll switch to Talon and chip with Power Trip.

```python
r=pick("Pokémon"); wait(45)
for i in range(6):
    s=screen(); c=s.get("cursor")
    if c and "Talon" in str(c[0]): break
    press("DOWN"); wait(12)
print(screen().get("cursor"))
if "Talon" in str((screen().get("cursor") or [""])[0]):
    press("A"); wait(25)
    r=pick("Swap Pokémon"); wait(30)
    r=battle_wait(); print(r)
```

> The Pokémon can’t use any held items.  
> It cannot be knocked out with one hit. One-hit KO moves cannot knock it out, either.  
> By putting pressure on the opposing Pokémon, it raises their PP usage.  
> Clay, switch out!  
> Talon is exerting its pressure!  
> The wild Mr. Mime used Mirror Coat!  
> Talon is buffeted by the hail!  

### Turn 1922 · 13:54:30

It wasted a turn on Mirror Coat. Now for light chip damage with Power Trip, twice if the first hit leaves room.

```python
r=move("Power Trip")
s=screen(); print(s.get("hp_bar_percent"))
h=(s.get("hp_bar_percent") or {})
if s.get("cursor") and s["cursor"][0]=="Fight" and h.get("opponent",0)>62 and h.get("own",0)>60:
    r=move("Power Trip"); print(screen().get("hp_bar_percent"))
```

> The wild Mr. Mime used Freeze-Dry!  
> Talon used Power Trip!  
> It’s super effective!  
> Talon is buffeted by the hail!  
> The wild Mr. Mime used Mirror Coat!  

### Turn 1923 · 13:55:17

Freeze-Dry only does about 30, so there's room for one more, or two if it wastes turns.

```python
r=move("Power Trip")
s=screen(); h=(s.get("hp_bar_percent") or {}); print(h)
if s.get("cursor") and s["cursor"][0]=="Fight" and h.get("opponent",0)>34 and h.get("own",0)>55:
    r=move("Power Trip"); s=screen(); h=(s.get("hp_bar_percent") or {}); print(h)
if s.get("cursor") and s["cursor"][0]=="Fight" and h.get("own",0)>36:
    r=use_item("Ultra Ball",None); print(r.get("outcome"),r.get("messages"))
```

> The wild Mr. Mime used Freeze-Dry!  
> Talon used Power Trip!  
> It’s super effective!  
> Talon is buffeted by the hail!  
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
> The Pokémon broke free!  
> The wild Mr. Mime used Sucker Punch!  

### Turn 1924 · 13:56:22

Talon could fall to a critical hit plus hail here, so I'll heal it first and then keep throwing Ultra Balls while its HP is safe.

```python
r=use_item("Hyper Potion","Talon"); print(r.get("outcome"),r.get("messages"))
for i in range(4):
    s=screen(); h=(s.get("hp_bar_percent") or {}); print(h,s.get("cursor"))
    if not s.get("cursor") or s["cursor"][0] not in("Fight","Bag") or h.get("own",0)<42: break
    r=use_item("Ultra Ball",None); print(r.get("outcome"))
    if r.get("outcome")!="commands": break
film()
```

> An ultra-high-performance Poké Ball that provides a higher success rate for catching Pokémon than a Great Ball.  
> A Berry to be consumed by Pokémon. If a Pokémon holds one, it can restore its own HP by 10 points during battle.  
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
> The wild Mr. Mime used Mirror Coat!  
> Talon is buffeted by the hail!  
> You used an Ultra Ball.  
> The wild Mr. Mime used Sucker Punch!  
> Mr. Mime was caught!  
> Your Pokémon gained Exp. Points!  
> Clay grew to Lv. 47!  
> Its talent is tap-dancing. It can also manipulate temperatures to create a floor of ice, which this Pokémon can kick up to use as a barrier.  

### Turn 1925 · 13:58:32

Mr. Mime is caught. Next comes the nickname prompt.

```python
press("A"); wait(60)
s=screen(); print(s.get("text"),s.get("cursor"),s.get("keyboard"))
if not any("Yes" in str(t[0]) for t in (s.get("text") or [])):
    r=scene(); print(r.get("outcome"),r.get("log"))
s=screen(); print(s.get("text"),s.get("cursor"),s.get("keyboard"))
```

> Its talent is tap-dancing. It can also manipulate temperatures to create a floor of ice, which this Pokémon can kick up to use as a barrier.  

### Turn 1926 · 13:58:43

I'll name it Tapper, for its tap-dancing.

```python
r=pick("Yes"); wait(40)
s=screen(); print(s.get("keyboard"),s.get("text"))
if s.get("keyboard"):
    r=type_name("Tapper"); print(r)
    wait(60)
    s=screen(); print(s.get("text"),s.get("cursor"))
```

> Where do you want to send Tapper to?  

### Turn 1927 · 13:58:59

Tapper takes Sage's place in the team; Sage goes to the Box.

```python
r=pick("Add to your party"); wait(50)
s=screen(); print(s.get("text"),s.get("cursor"))
for i in range(7):
    c=screen().get("cursor")
    if c and "Sage" in str(c[0]): break
    press("DOWN"); wait(12)
print(screen().get("cursor"))
film()
```

> Where do you want to send Tapper to?  
> Please select a Pokémon to swap from your party.  

### Turn 1928 · 13:59:16

```python
press("A"); wait(60)
for i in range(7):
    s=screen(); c=s.get("cursor")
    if c and "Sage" in str(c[0]): break
    press("DOWN"); wait(12)
s=screen(); print(s.get("cursor"))
if s.get("cursor") and "Sage" in str(s["cursor"][0]):
    press("A"); wait(40)
    s=screen(); print(s.get("cursor"),[t[0] for t in (s.get("text") or [])][-12:])
```

I'm turning the page and choosing Sage for the swap.

> Please select a Pokémon to swap from your party.  
> and Sage will be sent to a Box.  

### Turn 1929 · 13:59:43

The swap is confirmed. I'll finish it, check Tapper's condition and look at its moves.

```python
press("A"); wait(60)
s=screen(); print(s.get("text"),s.get("pos"))
if s.get("text"): 
    r=scene(); print(r.get("outcome"),r.get("log"))
wait(30)
r=party(); 
print([(p.get("name"),p.get("level"),p.get("hp"),p.get("max_hp"),p.get("status")) for p in r.get("party",[])],r.get("reason"))
s=screen(); print(s.get("pos"),s.get("candidates",[]))
film()
```

> and Sage will be sent to a Box.  

### Turn 1930 · 13:59:57

Tapper is in the team. Ember is the best lead among Ice types, so I'll put it first and head up the snowy slope to the north.

```python
r=swap("Clay","Ember"); print(r.get("order"),r.get("reason"))
s=screen(); print(s.get("pos"),s.get("text"))
if not s.get("text"):
    r=walk("north",distance=2500)
    print(r.get("outcome"),r.get("why"),r.get("nearest"))
s=screen(); print(s.get("pos"),s.get("exits"),s.get("text"),s.get("candidates",[]))
film()
```

> Make your way to Wyndon!  
> Which Pokémon do you want to swap with?  

### Turn 1931 · 14:00:21

A Vanilluxe and a Cubchoo are behind me and a trainer is ahead. I'll go up to the trainer for experience, with Ember in front.

```python
r=follow(240,183,316,92,talk=True)
print(r.get("outcome"),r.get("why"))
s=screen(); print(s.get("pos"),s.get("text"))
if not s.get("text"):
    r=walk("north",distance=1500); print(r.get("outcome"),r.get("why"))
    s=screen(); print(s.get("pos"),s.get("text"))
if s.get("text"):
    r=scene(); print(r.get("outcome"),r.get("log"))
film()
```

### Turn 1932 · 14:00:28

A Doctor has spotted me, so I'll let the battle start.

```python
r=scene(); print(r.get("outcome"),r.get("log"))
s=screen(); print(s.get("text"),s.get("cursor"))
if r.get("outcome")!="commands" and not s.get("cursor"):
    r=battle_wait(); print(r.get("outcome"))
```

> Do you have any injured Pokémon? I’m a doctor.  
> You are challenged by Doctor Graham!  

### Turn 1933 · 14:00:35

```python
r=battle_wait(); print(r.get("outcome"))
s=screen(); print(s.get("text"),s.get("hp_bar_percent"))
```

I'll see what the Doctor sends out first.

> You are challenged by Doctor Graham!  
> Doctor Graham sent out Gardevoir!  
> I know you can do it!  

### Turn 1934 · 14:00:51

Gardevoir's Defense is low, so Pyro Ball should knock it out in one hit.

```python
r=move("Pyro Ball")
s=screen(); print(s.get("text"),s.get("hp_bar_percent"))
```

> Ember used Pyro Ball!  
> The opposing Gardevoir fainted!  
> Your Pokémon gained Exp. Points!  
> You defeated Doctor Graham!  
> You got 5,400 for winning!  

### Turn 1935 · 14:01:22

One hit, and good experience. Doctors usually heal the team if you talk to them afterwards, so I'll do that for Tapper and Talon.

```python
r=follow(242,190,354,168,talk=True)
print(r.get("outcome"),r.get("why"))
wait(15)
s=screen(); print(s.get("pos"),s.get("text"))
if s.get("text"):
    r=scene(); print(r.get("outcome"),r.get("log"))
s=screen(); print(s.get("pos"),s.get("text"),s.get("cursor"))
```

### Turn 1936 · 14:01:27

```python
r=go(16608,23099); print(r.get("outcome"),r.get("why"))
stick(0.9,0.1,5); press("A"); wait(20)
s=screen(); print(s.get("pos"),s.get("text"))
if s.get("text"):
    r=scene(); print(r.get("outcome"),r.get("log"))
s=screen(); print(s.get("pos"),s.get("text"),s.get("cursor"))
```

I'll walk the last step up to him and talk.

### Turn 1937 · 14:01:36

He's directly south of me now, so I'll face down and talk.

```python
stick(-0.1,-1,5); press("A"); wait(25)
s=screen(); print(s.get("pos"),s.get("text"))
if not s.get("text"):
    stick(0,-1,8); press("A"); wait(25); s=screen(); print(s.get("text"))
if s.get("text"):
    r=scene(); print(r.get("outcome"),r.get("log"))
s=screen(); print(s.get("pos"),s.get("text"),s.get("cursor"))
```

> injured Pokémon... Must be pretty tough.  

### Turn 1938 · 14:01:46

No healing from this one. On up the slope to the north.

```python
r=walk("north",distance=4000)
print(r.get("outcome"),r.get("why"),r.get("nearest"))
s=screen(); print(s.get("pos"),s.get("exits"),s.get("text"),s.get("candidates",[]))
film()
```

### Turn 1939 · 14:02:15

A Backpacker/hiker trainer has spotted me; I'll go through the dialogue into the battle and look at the first opponent.

```python
r=scene()
print(r.get("outcome"), r.get("log"))
r=battle_wait()
print(r.get("outcome"), r.get("state",{}).get("text"))
```

> mountain climbing is dangerous.  
> You are challenged by Hiker Douglas!  
> Hiker Douglas sent out Steelix!  
> I know you can do it!  

### Turn 1940 · 14:02:41

Steelix could survive a Pyro Ball and hit back hard with a Ground move, so I'll switch to Buoy and use Brine.

```python
pick("Pokémon"); wait(45)
ok=False
for i in range(7):
    s=screen()
    c=s.get("cursor")
    if c and "Buoy" in str(c[0]):
        ok=True;break
    press("DOWN"); wait(12)
print(ok, s.get("cursor"))
if ok:
    press("A"); wait(25)
    pick("Swap Pokémon"); wait(30)
    r=battle_wait(); print(r.get("outcome"), r.get("state",{}).get("text"))
    if r.get("outcome")=="commands":
        move("Brine")
```

> Powers up Fire-type moves when the Pokémon’s HP is low.  
> It cannot be knocked out with one hit. One-hit KO moves cannot knock it out, either.  
> By putting pressure on the opposing Pokémon, it raises their PP usage.  
> The Pokémon is oblivious, and that keeps it from being infatuated or falling for taunts.  
> Ember, switch out!  
> The opposing Steelix used Curse!  
> The opposing Steelix’s Speed fell!  

### Turn 1941 · 14:03:16

Steelix wasted its turn on Curse, so Brine now, twice if Buoy stays healthy.

```python
r=battle_wait()
if r.get("outcome")!="commands":
    wait(30); r=battle_wait()
r=move("Brine")
print(r.get("outcome"), r.get("state",{}).get("text"))
s=r.get("state",{})
t=[x[0] for x in (s.get("text") or [])]
hp=[int(x.split("/")[0]) for x in t if "/218" in x]
if r.get("outcome")=="commands" and "Steelix" in t and hp and hp[0]>125:
    move("Brine")
```

> The opposing Steelix’s Attack rose!  
> The opposing Steelix’s Defense rose!  
> Buoy is buffeted by the hail!  
> The opposing Steelix is buffeted by the hail!  
> Buoy used Brine!  
> It’s super effective!  
> The opposing Steelix fainted!  
> Your Pokémon gained Exp. Points!  
> Ember grew to Lv. 49!  
> Hiker Douglas is about to send out Mudsdale.  

### Turn 1942 · 14:03:58

Brine knocked Steelix out in one hit. Mudsdale is also a Ground type, so Buoy stays in and uses Brine again.

```python
r=advance(); s=screen()
t=[x[0] for x in (s.get("text") or [])]
print(t,s.get("cursor"))
if "Keep battling" in t: 
    pick("Keep battling")
elif "No" in t:
    pick("No")
wait(20)
r=battle_wait(); print(r.get("outcome"))
if r.get("outcome")=="commands": move("Brine")
```

> Hiker Douglas is about to send out Mudsdale.  
> Will you switch your Pokémon?  

### Turn 1943 · 14:04:09

I'll keep Buoy in and attack Mudsdale with Brine, repeating only if Buoy's HP is still high.

```python
pick("Keep current Pokémon"); wait(30)
r=battle_wait()
for i in range(3):
    if r.get("outcome")!="commands":
        wait(30); r=battle_wait()
    else: break
r=move("Brine")
s=screen()
t=[x[0] for x in (s.get("text") or [])]
hp=[int(x.split("/")[0]) for x in t if "/218" in x]
print(r.get("outcome"),t)
if r.get("outcome")=="commands" and "Mudsdale" in t and hp and hp[0]>130:
    move("Brine")
```

> Will you switch your Pokémon?  
> Hiker Douglas sent out Mudsdale!  
> Buoy used Brine!  
> It’s super effective!  
> The opposing Mudsdale used High Horsepower!  
> Buoy is buffeted by the hail!  
> The opposing Mudsdale is buffeted by the hail!  

### Turn 1944 · 14:04:43

Buoy outspeeds Mudsdale, and Brine doubles in power below half HP. The last one did 72%, so this one should finish it.

```python
r=move("Brine"); print(r.get("outcome"))
```

> Buoy used Brine!  
> It’s super effective!  
> The opposing Mudsdale fainted!  
> Your Pokémon gained Exp. Points!  
> You defeated Hiker Douglas!  
> without pushing the limits of what’s possible.  
> You got 4,500 for winning!  

### Turn 1945 · 14:05:10

Both his Pokémon are down. I'll carry on north past the hiker with film running to see where the path goes.

```python
r=walk("north",3000,False)
print(r.get("outcome"),r.get("pos"),r.get("left"),r.get("why"),r.get("nearest"))
s=screen(); print(s.get("pos"),s.get("text"),s.get("exits"),s.get("candidates"))
film()
```

### Turn 1946 · 14:05:15

Another trainer has spotted me, this one in a suit. I'll go into the battle and see what he sends out.

```python
r=scene(); print(r.get("outcome"),r.get("log"))
r=battle_wait(); print(r.get("outcome"))
```

> I get more nervous about battles than work...  
> You are challenged by Office Worker Ronald!  
> Office Worker Ronald sent out Weavile!  
> I know you can do it!  
> The opposing Weavile is exerting its pressure!  

### Turn 1947 · 14:05:37

Weavile is four times weak to Fighting, so Ember uses Double Kick.

```python
r=move("Double Kick"); print(r.get("outcome"))
```

> Ember used Double Kick!  
> It’s super effective!  
> The Pokémon was hit 2 times!  
> The opposing Weavile fainted!  
> Your Pokémon gained Exp. Points!  
> Buoy grew to Lv. 47!  
> Ember is buffeted by the hail!  
> Office Worker Ronald is about to send out Claydol.  

### Turn 1948 · 14:06:15

Claydol is Ground/Psychic, and Clay's Ghost moves are super effective, so I'll take the free switch to Clay.

```python
advance(); wait(10)
r=battle_wait()
s=screen(); t=[x[0] for x in (s.get("text") or [])]
print(r.get("outcome"),t)
if "Switch Pokémon" in t:
    press("A") if False else pick("Switch Pokémon"); wait(45)
    ok=False
    for i in range(7):
        s=screen(); c=s.get("cursor")
        if c and "Clay" in str(c[0]): ok=True;break
        press("DOWN"); wait(12)
    print(ok)
    if ok:
        press("A"); wait(25); pick("Swap Pokémon"); wait(30)
        r=battle_wait()
        for i in range(4):
            if r.get("outcome")=="quiet": wait(30); r=battle_wait()
        print(r.get("outcome"))
        if r.get("outcome")=="commands": move("Phantom Force")
```

> Office Worker Ronald is about to send out Claydol.  
> Will you switch your Pokémon?  
> Powers up Fire-type moves when the Pokémon’s HP is low.  
> It cannot be knocked out with one hit. One-hit KO moves cannot knock it out, either.  
> By putting pressure on the opposing Pokémon, it raises their PP usage.  
> The Pokémon is oblivious, and that keeps it from being infatuated or falling for taunts.  
> The Pokémon can’t use any held items.  
> Ember, switch out!  
> Office Worker Ronald sent out Claydol!  
> The opposing Claydol used Earth Power!  
> Clay used Phantom Force!  
> Clay vanished instantly!  
> The opposing Claydol is buffeted by the hail!  
> Clay is buffeted by the hail!  
> Clay avoided the attack!  
> It’s super effective!  
> The opposing Claydol fainted!  
> Your Pokémon gained Exp. Points!  
> Dojo grew to Lv. 48!  
> You defeated Office Worker Ronald!  
> When I do business, I’m called a businessman.  
> So when I battle, should I be called a battleman?  
> You got 3,600 for winning!  

### Turn 1949 · 14:07:51

Ronald is beaten. On north-east, between the snow mounds.

```python
r=walk("north",3500,False)
print(r.get("outcome"),r.get("left"),r.get("why"),r.get("nearest"))
s=screen(); print(s.get("pos"),s.get("text"))
if r.get("outcome") in ("arrived","partway"):
    r=walk("north",3000,False); print(r.get("outcome"),r.get("left"),r.get("nearest"))
film()
```

### Turn 1950 · 14:08:04

One more trainer spotted me: I'll go into this battle too and see the lead.

```python
r=scene(); print(r.get("outcome"),r.get("log"))
r=battle_wait(); print(r.get("outcome"))
```

> is doomed if Corviknight ever disappear?  
> You are challenged by Cabbie Geoffrey!  
> Cabbie Geoffrey sent out Corviknight!  
> I know you can do it!  
> Your team is too nervous to eat Berries!  

### Turn 1951 · 14:08:27

Fire is super effective on Corviknight, so Pyro Ball should do it in one.

```python
r=move("Pyro Ball"); print(r.get("outcome"), [x[0] for x in (r.get("state",{}).get("text") or [])])
s=screen(); t=[x[0] for x in (s.get("text") or [])]
if r.get("outcome")=="commands" and "Corviknight" in t: move("Pyro Ball")
```

> Ember used Pyro Ball!  
> The opposing Corviknight avoided the attack!  
> The opposing Corviknight used Drill Peck!  
> Ember is buffeted by the hail!  
> The opposing Corviknight is buffeted by the hail!  

### Turn 1952 · 14:09:05

Two misses in a row at 90% accuracy. Drill Peck does about 36, so Ember survives another hit unless it's a critical one, and Pyro Ball should still end this. One more try, then I reassess.

```python
r=move("Pyro Ball"); print(r.get("outcome"))
```

> Ember used Pyro Ball!  
> It’s super effective!  
> The opposing Corviknight fainted!  
> Your Pokémon gained Exp. Points!  
> Talon grew to Lv. 49!  
> Clay grew to Lv. 48!  
> Ember is buffeted by the hail!  

### Turn 1953 · 14:09:48

Flygon's Ground moves can't touch Talon and it resists Dragon, so I'll take the free switch and use Drill Peck.

```python
advance(); wait(10)
r=battle_wait()
s=screen(); t=[x[0] for x in (s.get("text") or [])]
if "Switch Pokémon" in t:
    pick("Switch Pokémon"); wait(45)
    ok=False
    for i in range(7):
        c=screen().get("cursor")
        if c and "Talon" in str(c[0]): ok=True;break
        press("DOWN"); wait(12)
    if ok:
        press("A"); wait(25); pick("Swap Pokémon"); wait(30)
        r=battle_wait()
        for i in range(4):
            if r.get("outcome")=="quiet": wait(30); r=battle_wait()
        if r.get("outcome")=="commands":
            r=move("Drill Peck")
            s=screen(); t=[x[0] for x in (s.get("text") or [])]
            hp=[int(x.split("/")[0]) for x in t if x.endswith("/160")]
            print(r.get("outcome"),hp)
            if r.get("outcome")=="commands" and "Flygon" in t and hp and hp[0]>90: move("Drill Peck")
```

> Cabbie Geoffrey is about to send out Flygon.  
> Will you switch your Pokémon?  
> Powers up Fire-type moves when the Pokémon’s HP is low.  
> It cannot be knocked out with one hit. One-hit KO moves cannot knock it out, either.  
> By putting pressure on the opposing Pokémon, it raises their PP usage.  
> Ember, switch out!  
> Cabbie Geoffrey sent out Flygon!  
> Talon is exerting its pressure!  
> Talon used Drill Peck!  
> The opposing Flygon used Dragon Tail!  
> It’s not very effective...  
> Buoy was dragged out!  
> The opposing Flygon is buffeted by the hail!  
> Buoy is buffeted by the hail!  

### Turn 1954 · 14:11:00

Buoy is at 65 HP and a faster Flygon with a Ground move could knock it out. I'll go back to Talon, which is immune to Ground, and finish with Drill Peck.

```python
pick("Pokémon"); wait(45)
ok=False
for i in range(8):
    c=screen().get("cursor")
    if c and "Talon" in str(c[0]): ok=True;break
    press("DOWN"); wait(12)
if ok:
    press("A"); wait(25); pick("Swap Pokémon"); wait(30)
    r=battle_wait()
    for i in range(4):
        if r.get("outcome")=="quiet": wait(30); r=battle_wait()
    s=screen(); t=[x[0] for x in (s.get("text") or [])]
    print(r.get("outcome"),t)
    if r.get("outcome")=="commands" and "Talon" in t: 
        r=move("Drill Peck"); print(r.get("outcome"))
```

> The Pokémon is oblivious, and that keeps it from being infatuated or falling for taunts.  
> It cannot be knocked out with one hit. One-hit KO moves cannot knock it out, either.  
> Powers up Fire-type moves when the Pokémon’s HP is low.  
> By putting pressure on the opposing Pokémon, it raises their PP usage.  
> Buoy, come back!  
> Go for it, Talon!  
> Talon is exerting its pressure!  
> The opposing Flygon used Earthquake!  
> The opposing Flygon is buffeted by the hail!  
> Talon is buffeted by the hail!  
> Talon used Drill Peck!  
> The opposing Flygon fainted!  
> Your Pokémon gained Exp. Points!  
> Tapper grew to Lv. 48!  
> the move Psychic.  
> replaced with Psychic?  

### Turn 1955 · 14:12:04

The switch paid off: Earthquake did nothing to Talon and Flygon is down. Psychic is a strong same-type move for Tapper, so I'll open the list to choose what it replaces.

```python
pick("Forget an old move"); wait(40)
s=screen(); print([x for x in s.get("text")], s.get("cursor"))
```

> replaced with Psychic?  
> The user employs hypnotic suggestion to make the target fall into a deep sleep.  

### Turn 1956 · 14:12:13

Tapper has Hypnosis, Mirror Coat, Sucker Punch and Freeze-Dry. Psychic replaces Mirror Coat; then the evolution should come.

```python
pick("Mirror Coat"); wait(25)
s=screen(); t=[x[0] for x in (s.get("text") or [])]; print(t[-6:], s.get("cursor"))
if "Yes" in t: pick("Yes"); wait(30)
r=battle_wait(); print(r.get("outcome"))
wait(60)
r=scene(); print(r.get("outcome"), r.get("log"))
```

> The user employs hypnotic suggestion to make the target fall into a deep sleep.  
> A retaliation move that counters any special attack, inflicting double the damage taken.  
> and learn Psychic?  
> Tapper forgot Mirror Coat!  
> And it learned Psychic instead!  
> You defeated Cabbie Geoffrey!  
> Corviknight legend...  
> You got 5,520 for winning!  
> Tapper is evolving!  

### Turn 1957 · 14:12:50

Tapper is now Mr. Rime. I'll finish the evolution screens and any new-move question.

```python
for i in range(5):
    wait(60)
    s=screen(); t=[x[0] for x in (s.get("text") or [])]
    print(t[-6:], s.get("cursor"), s.get("place"))
    if s.get("place") or any("Forget" in x for x in t): break
    if s.get("next_page"): advance()
    else:
        r=battle_wait(); print(r.get("outcome"))
        if r.get("outcome") in ("field","choice"): break
```

> It’s highly skilled at tap-dancing. It waves its cane of ice in time with its graceful movements.  

### Turn 1958 · 14:13:13

I'll close the Pokédex page, heal the ones who are low, and check the party.

```python
press("A"); wait(60)
r=scene(600); print(r.get("outcome"),r.get("log"))
s=screen(); print(s.get("place"),s.get("pos"),s.get("text"))
if s.get("pos") and s["pos"][0]!=0:
    r=use_item("Hyper Potion",["Ember","Buoy"]); print(r.get("used"),r.get("reason"))
    r=use_item("Super Potion",["Tapper"]); print(r.get("used"),r.get("reason"))
    print([(p["name"],p["level"],p["hp"],p["max_hp"]) for p in (r.get("party") or [])])
```

> It’s highly skilled at tap-dancing. It waves its cane of ice in time with its graceful movements.  
> Make your way to Wyndon!  
> A spray-type medicine for treating wounds. It can be used to restore 120 HP to a single Pokémon.  
> Which Pokémon will you use it on?  
> A spray-type medicine for treating paralysis. It can be used to free a single Pokémon that has been paralyzed.  
> A spray-type medicine to wake the sleeping. It can be used to rouse a single Pokémon from the clutches of sleep.  
> A spray-type medicine for treating poisoning. It can be used to lift the effects of being poisoned from a single Pokémon.  
> A spray-type medicine for treating burns. It can be used to heal a single Pokémon suffering from a burn.  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  

### Turn 1959 · 14:14:09

The team is in good shape (Ember 150, Dojo 136, Tapper 136). I'll continue north past the rock, where someone else is standing.

```python
for i in range(3):
    r=walk("north",3500,False)
    s=screen(); print(r.get("outcome"),r.get("left"),r.get("nearest"),s.get("pos"),s.get("text"))
    if r.get("outcome")!="arrived" or s.get("text"): break
film()
```

### Turn 1960 · 14:14:18

A snow wall blocks the way north. The officer beside me may be a trainer, and Exp. is worth having before Wyndon, so I'll talk to him.

```python
stick(1,0.1,6); wait(6)
press("A"); wait(30)
s=screen(); print(s.get("text"),s.get("pos"))
if s.get("text"):
    r=scene(); print(r.get("outcome"),r.get("log"))
    if r.get("outcome")=="battle":
        r=battle_wait(); print(r.get("outcome"))
```

> on carrying letters like this.  
> You are challenged by Postman Harper!  
> Postman Harper sent out Pelipper!  
> I know you can do it!  
> It started to rain!  

### Turn 1961 · 14:14:51

Pelipper brought rain, which is bad for Ember. Tapper's Freeze-Dry is four times effective on Water/Flying, so I'll switch to Tapper.

```python
pick("Pokémon"); wait(40)
ok=False
for i in range(8):
    c=screen().get("cursor")
    if c and "Tapper" in str(c[0]): ok=True;break
    press("UP"); wait(12)
if ok:
    press("A"); wait(25); pick("Swap Pokémon"); wait(30)
    r=battle_wait()
    for i in range(4):
        if r.get("outcome")=="quiet": wait(30); r=battle_wait()
    s=screen(); t=[x[0] for x in (s.get("text") or [])]
    print(r.get("outcome"),t)
    hp=[int(x.split("/")[0]) for x in t if x.endswith("/146")]
    if r.get("outcome")=="commands" and hp and hp[0]>35: move("Freeze-Dry")
```

> Powers up Fire-type moves when the Pokémon’s HP is low.  
> Raises evasiveness if the Pokémon is confused.  
> Ember, switch out!  
> The opposing Pelipper used Tailwind!  
> The Tailwind blew from behind the opposing team!  
> The opposing Pelipper used Water Pulse!  
> Tapper became confused!  
> Tapper is confused!  
> It hurt itself in its confusion!  

### Turn 1962 · 14:15:49

Tapper is confused at 72 HP, and Water Pulse does about 46. That's too thin with self-damage possible, so I'll use a Hyper Potion first and then Freeze-Dry from a healthy level.

```python
r=battle_wait()
if r.get("outcome")!="commands": wait(30); r=battle_wait()
r=use_item("Hyper Potion","Tapper"); print(r.get("outcome"),r.get("reason"))
s=screen(); t=[x[0] for x in (s.get("text") or [])]
hp=[int(x.split("/")[0]) for x in t if x.endswith("/146")]
print(t)
if "Fight" in t and hp and hp[0]>70: move("Freeze-Dry")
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
> Tapper had its HP restored.  
> The opposing Pelipper used Water Pulse!  
> A critical hit!  
> Tapper is confused!  
> Tapper used Freeze-Dry!  
> It’s super effective!  
> The opposing Pelipper fainted!  
> Your Pokémon gained Exp. Points!  
> The opposing team’s Tailwind petered out!  

### Turn 1963 · 14:17:05

That potion mattered: a critical Water Pulse would have left Tapper almost down. Against Noctowl, Talon resists Flying and Psychic, so I'll send Talon in and use Drill Peck.

```python
advance(); wait(10)
r=battle_wait()
s=screen(); t=[x[0] for x in (s.get("text") or [])]
if "Switch Pokémon" in t:
    pick("Switch Pokémon"); wait(40)
    ok=False
    for i in range(8):
        c=screen().get("cursor")
        if c and "Talon" in str(c[0]): ok=True;break
        press("DOWN"); wait(12)
    if ok:
        press("A"); wait(25); pick("Swap Pokémon"); wait(30)
        r=battle_wait()
        for i in range(4):
            if r.get("outcome")=="quiet": wait(30); r=battle_wait()
        for k in range(3):
            s=screen(); t=[x[0] for x in (s.get("text") or [])]
            hp=[int(x.split("/")[0]) for x in t if x.endswith("/160")]
            print(k,t[:4],hp)
            if "Fight" in t and "Noctowl" in t and hp and hp[0]>70:
                r=move("Drill Peck")
            else: break
```

> Postman Harper is about to send out Noctowl.  
> Will you switch your Pokémon?  
> Raises evasiveness if the Pokémon is confused.  
> It cannot be knocked out with one hit. One-hit KO moves cannot knock it out, either.  
> By putting pressure on the opposing Pokémon, it raises their PP usage.  
> Tapper, switch out!  
> Postman Harper sent out Noctowl!  
> Talon is exerting its pressure!  
> Talon used Drill Peck!  
> A critical hit!  
> The opposing Noctowl used Air Slash!  
> It’s not very effective...  
> The rain stopped.  

### Turn 1964 · 14:18:25

Noctowl is at about 11%, so I'll have Talon finish it with Drill Peck and follow the battle to its end.

```python
r = move("Drill Peck")
print(r.get("outcome"), r.get("messages"), r.get("hp_changes"))
wait(30)
b = battle_wait()
print(b.get("outcome"))
s = screen()
print(s.get("text"), s.get("cursor"))
```

> Talon used Drill Peck!  
> The opposing Noctowl fainted!  
> Your Pokémon gained Exp. Points!  
> Ember grew to Lv. 50!  
> You defeated Postman Harper!  
> I lost... When I think about it...  
> I didn’t want it to ever end!  
> You got 4,416 for winning!  

### Turn 1965 · 14:18:57

Harper is beaten. I'll heal Tapper and Talon, then try the ways around the snow wall to the northwest and northeast.

```python
u = use_item("Hyper Potion","Tapper")
print(u.get("used"), u.get("reason"))
u = use_item("Super Potion","Talon")
print(u.get("used"), u.get("reason"))
s = screen()
print(s.get("candidates"), s.get("exits"))
for d in ["northwest","north","northeast","north"]:
    r = walk(d, distance=2500)
    st = screen()
    print(d, r.get("outcome"), r.get("why"), r.get("left"), st.get("pos"), st.get("text"))
    if st.get("text") or r.get("outcome") in ("wild alert","interaction","transition"):
        break
film()
```

> Make your way to Wyndon!  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> A spray-type medicine for treating burns. It can be used to heal a single Pokémon suffering from a burn.  
> A spray-type medicine for treating poisoning. It can be used to lift the effects of being poisoned from a single Pokémon.  
> A spray-type medicine to wake the sleeping. It can be used to rouse a single Pokémon from the clutches of sleep.  
> A spray-type medicine for treating paralysis. It can be used to free a single Pokémon that has been paralyzed.  
> A spray-type medicine for treating wounds. It can be used to restore 120 HP to a single Pokémon.  
> Which Pokémon will you use it on?  

### Turn 1966 · 14:20:01

The map data shows ground to the west at (14727, 14351), so I'll go there and look for a way north.

```python
r = go(14727,14351)
print(r.get("outcome"), r.get("why"), r.get("left"), r.get("nearest"))
s = screen()
print(s.get("pos"), s.get("text"), s.get("candidates"))
if not s.get("text") and r.get("outcome") in ("arrived","partway","done"):
    for d in ["northwest","north","west","northeast"]:
        r = walk(d, distance=4000)
        s = screen()
        print(d, r.get("outcome"), r.get("why"), r.get("nearest"), r.get("left"), s.get("pos"), s.get("text"))
        if s.get("text") or r.get("outcome") not in ("no path","partway","arrived","done"):
            break
film()
```

### Turn 1967 · 14:20:06

A small wild Pokémon in the grass has started a battle, so I'll see what it is before choosing.

```python
wait(120)
b = battle_wait()
s = screen()
print(b.get("outcome"), s.get("text"), s.get("cursor"))
```

> You encountered a wild Vanillish!  
> I know you can do it!  

### Turn 1968 · 14:20:21

Vanillish is Ice and slower than Ember, so Flame Charge should win this quickly for the Exp. Then I'll carry on west.

```python
r = move("Flame Charge")
print(r.get("outcome"), r.get("messages"))
s = screen()
if r.get("outcome")=="commands":
    r = move("Flame Charge")
    print(r.get("outcome"), r.get("messages"))
wait(30)
b = battle_wait()
print(b.get("outcome"))
s = screen()
print(s.get("pos"), s.get("text"))
if b.get("outcome")=="field":
    r = go(14727,14351)
    s = screen()
    print(r.get("outcome"), s.get("pos"))
    if r.get("outcome") in ("arrived","partway","done"):
        for d in ["northwest","north","west","northeast"]:
            r = walk(d, distance=4000)
            s = screen()
            print(d, r.get("outcome"), r.get("why"), r.get("nearest"), r.get("left"), s.get("pos"), s.get("text"))
            if s.get("text") or r.get("outcome") not in ("no path","partway","arrived","done"):
                break
film(200)
```

> Ember used Flame Charge!  
> The wild Vanillish avoided the attack!  
> The wild Vanillish used Acid Armor!  
> The wild Vanillish’s Defense rose sharply!  
> Ember is buffeted by the hail!  
> It’s super effective!  
> Ember’s Speed rose!  

### Turn 1969 · 14:21:07

Two Defense boosts still leave Flame Charge doing about half its bar, enough for the 26% left. I'll finish it and go on exploring.

```python
def ok(r): return r.get("outcome") in ("no path","partway","arrived","done")
r = move("Flame Charge")
print(r.get("outcome"))
wait(30)
b = battle_wait()
print(b.get("outcome"))
s = screen()
print(s.get("pos"))
if b.get("outcome")=="field":
    r = go(14727,14351)
    s = screen()
    print(r.get("outcome"), s.get("pos"), s.get("text"))
    if ok(r) and not s.get("text"):
        for d in ["northwest","north","west","northeast"]:
            r = walk(d, distance=4000)
            s = screen()
            print(d, r.get("outcome"), r.get("why"), r.get("nearest"), r.get("left"), s.get("pos"), s.get("text"))
            if s.get("text") or not ok(r):
                break
film(200)
```

> Ember used Flame Charge!  
> It’s super effective!  
> The wild Vanillish fainted!  
> Your Pokémon gained Exp. Points!  

### Turn 1970 · 14:21:31

Another wild Pokémon has caught me in the grass. I'll look at what it is before I pick a move.

```python
wait(120)
b = battle_wait()
s = screen()
print(b.get("outcome"), s.get("text"))
```

> You encountered a wild Vanillish!  
> I know you can do it!  

### Turn 1971 · 14:21:40

It's another Vanillish, and one Flame Charge at normal Defense should be enough. After that I'll continue northwest.

```python
def ok(r): return r.get("outcome") in ("no path","partway","arrived","done")
b = {}
for i in range(3):
    r = move("Flame Charge")
    print(r.get("outcome"))
    wait(30)
    b = battle_wait()
    s = screen()
    hp = (s.get("hp_bar_percent") or {}).get("own")
    print(b.get("outcome"), s.get("hp_bar_percent"))
    if b.get("outcome")!="commands" or (hp and hp<60): break
if b.get("outcome")=="field":
    for d in ["northwest","north","northwest","west"]:
        r = walk(d, distance=5000)
        s = screen()
        print(d, r.get("outcome"), r.get("why"), r.get("nearest"), r.get("left"), s.get("pos"), s.get("text"))
        if s.get("text") or not ok(r): break
film(240)
```

> Ember used Flame Charge!  
> It’s super effective!  
> The wild Vanillish fainted!  
> Your Pokémon gained Exp. Points!  

### Turn 1972 · 14:21:56

I'm out of the grass and the path climbs to the northwest, so I'll keep heading that way.

```python
def ok(r): return r.get("outcome") in ("no path","partway","arrived","done","approaching motion")
for d in ["northwest","northwest","north","north","northwest","west"]:
    r = walk(d, distance=5000)
    s = screen()
    print(d, r.get("outcome"), r.get("why"), r.get("nearest"), r.get("left"), s.get("pos"), s.get("text"), s.get("place"))
    if s.get("text") or not ok(r): break
film()
```

### Turn 1973 · 14:22:03

A mountain-gear trainer has spotted me. I'll go through the intro and see the first Pokémon.

```python
r = scene()
print(r.get("outcome"), r.get("log"))
b = battle_wait()
print(b.get("outcome"))
s = screen()
if not s.get("text"):
    wait(120)
    b = battle_wait()
    print(b.get("outcome"))
    s = screen()
print(s.get("text"))
```

> Waha! A Pokémon Trainer! What should I do?  
> I don’t really want to battle.  
> You are challenged by Hiker Donald!  
> Hiker Donald sent out Gigalith!  
> I know you can do it!  
> A sandstorm kicked up!  

### Turn 1974 · 14:22:33

Gigalith threatens Ember, while Clay resists Rock, ignores the sandstorm and hits it with super effective Ground moves. I'll switch to Clay and use High Horsepower.

```python
press("DOWN"); wait(8)
s = screen(); print(s.get("cursor"))
press("A"); wait(50)
s = screen(); print(s.get("cursor"))
for i in range(7):
    c = s.get("cursor")
    if c and c[0]=="Clay": break
    press("DOWN"); wait(12); s = screen()
print(s.get("cursor"))
if s.get("cursor") and s["cursor"][0]=="Clay":
    press("A"); wait(25)
    r = pick("Swap Pokémon"); print(r.get("outcome"))
    wait(30)
    b = battle_wait(); print(b.get("outcome"))
    s = screen(); t = [x[0] for x in s.get("text")]; print(t)
    hp = (s.get("hp_bar_percent") or {}).get("own")
    if b.get("outcome")=="commands" and "Clay" in t and hp and hp>42:
        r = move("High Horsepower"); print(r.get("outcome"))
```

> Powers up Fire-type moves when the Pokémon’s HP is low.  
> It cannot be knocked out with one hit. One-hit KO moves cannot knock it out, either.  
> By putting pressure on the opposing Pokémon, it raises their PP usage.  
> The Pokémon is oblivious, and that keeps it from being infatuated or falling for taunts.  
> The Pokémon can’t use any held items.  
> Ember, switch out!  
> The opposing Gigalith used Stealth Rock!  
> Pointed stones float in the air around your team!  
> Clay used High Horsepower!  
> It’s super effective!  
> The opposing Gigalith used Iron Defense!  
> The opposing Gigalith’s Defense rose sharply!  

### Turn 1975 · 14:23:30

High Horsepower did 90%, so even against the raised Defense it finishes Gigalith. With Stealth Rock up I want few switches, so I'll stop at the next Pokémon prompt.

```python
r = move("High Horsepower"); print(r.get("outcome"))
wait(10)
b = battle_wait(); print(b.get("outcome"))
s = screen(); print(s.get("text"))
```

> Clay used High Horsepower!  
> It’s super effective!  
> The opposing Gigalith fainted!  
> Your Pokémon gained Exp. Points!  
> Hiker Donald is about to send out Rhydon.  

### Turn 1976 · 14:23:55

Rhydon takes four times damage from Water and is slower than Buoy, so I'll take the free switch and use Brine.

```python
advance(); wait(10)
b = battle_wait()
r = pick("Switch Pokémon"); print(r.get("outcome"))
wait(50)
s = screen()
for i in range(7):
    c = s.get("cursor")
    if c and c[0]=="Buoy": break
    press("DOWN"); wait(12); s = screen()
print(s.get("cursor"))
if s.get("cursor") and s["cursor"][0]=="Buoy":
    press("A"); wait(25)
    r = pick("Swap Pokémon"); print(r.get("outcome"))
    wait(30)
    b = battle_wait(); print(b.get("outcome"))
    s = screen(); t = [x[0] for x in s.get("text")]; print(t, s.get("hp_bar_percent"))
    if b.get("outcome")=="commands" and "Buoy" in t:
        r = move("Brine"); print(r.get("outcome"))
        wait(20); b = battle_wait(); print(b.get("outcome"))
```

> Hiker Donald is about to send out Rhydon.  
> Will you switch your Pokémon?  
> The Pokémon can’t use any held items.  
> It cannot be knocked out with one hit. One-hit KO moves cannot knock it out, either.  
> By putting pressure on the opposing Pokémon, it raises their PP usage.  
> The Pokémon is oblivious, and that keeps it from being infatuated or falling for taunts.  
> Clay, switch out!  
> Hiker Donald sent out Rhydon!  
> Pointed stones dug into Buoy!  
> Buoy used Brine!  
> It’s super effective!  
> The opposing Rhydon fainted!  
> Your Pokémon gained Exp. Points!  
> Buoy grew to Lv. 48!  
> Clay grew to Lv. 49!  
> You defeated Hiker Donald!  
> You got 4,600 for winning!  

### Turn 1977 · 14:25:18

Donald is beaten and Clay and Buoy levelled up. The path carries on northwest past another person, so I'll follow it.

```python
def ok(r): return r.get("outcome") in ("no path","partway","arrived","done","approaching motion")
for d in ["northwest","north","northwest","north","northeast"]:
    r = walk(d, distance=5000)
    s = screen()
    print(d, r.get("outcome"), r.get("why"), r.get("nearest"), r.get("left"), s.get("pos"), s.get("text"), s.get("place"))
    if s.get("text") or not ok(r): break
film()
```

### Turn 1978 · 14:25:23

A gentleman with an umbrella wants to battle. I'll go through his intro and see his lead.

```python
r = scene()
print(r.get("outcome"), r.get("log"))
b = battle_wait()
print(b.get("outcome"))
s = screen()
if not s.get("text"):
    wait(120)
    b = battle_wait()
    print(b.get("outcome"))
    s = screen()
print(s.get("text"))
```

> The way you carry yourself... You are something!  
> You are challenged by Gentleman Glenn!  
> Gentleman Glenn sent out Darmanitan!  
> I know you can do it!  

### Turn 1979 · 14:25:44

Galarian Darmanitan is pure Ice with thin defenses and slower than Ember, so Flame Charge should do most or all of it and also raise Speed.

```python
r = move("Flame Charge"); print(r.get("outcome"))
wait(10)
b = battle_wait(); print(b.get("outcome"))
s = screen(); print(s.get("text"), s.get("hp_bar_percent"))
```

> Ember used Flame Charge!  
> It’s super effective!  
> Ember’s Speed rose!  
> The opposing Darmanitan fainted!  
> Your Pokémon gained Exp. Points!  
> Dojo grew to Lv. 49!  
> Talon grew to Lv. 50!  
> the move Brave Bird.  
> replaced with Brave Bird?  

### Turn 1980 · 14:26:25

Brave Bird gives Talon a real knockout move, so it replaces Power Trip, which is weak without boosts. Then I'll see who comes next.

```python
r = pick("Forget an old move"); print(r.get("outcome"))
wait(40)
r = pick("Power Trip"); print(r.get("outcome"), r.get("state",{}).get("text"))
wait(25)
r = pick("Yes"); print(r.get("outcome"))
wait(30)
b = battle_wait(); print(b.get("outcome"))
s = screen(); print(s.get("text"))
```

> replaced with Brave Bird?  
> The target is hit with wings of steel. This may also raise the user’s Defense stat.  
> A corkscrewing attack that strikes the target with a sharp beak acting as a drill.  
> The user boasts its strength and attacks the target. The more the user’s stats are raised, the greater the move’s power.  
> and learn Brave Bird?  
> Talon forgot Power Trip!  
> And it learned Brave Bird instead!  
> Ember is buffeted by the hail!  
> Gentleman Glenn is about to send out Falinks.  

### Turn 1981 · 14:26:56

Talon's new Brave Bird is super effective on Falinks and should one-shot it, so I'll take the free switch to Talon.

```python
advance(); wait(10)
b = battle_wait()
r = pick("Switch Pokémon"); print(r.get("outcome"))
wait(50)
s = screen()
for i in range(7):
    c = s.get("cursor")
    if c and c[0]=="Talon": break
    press("DOWN"); wait(12); s = screen()
print(s.get("cursor"))
if s.get("cursor") and s["cursor"][0]=="Talon":
    press("A"); wait(25)
    r = pick("Swap Pokémon"); print(r.get("outcome"))
    wait(30)
    b = battle_wait(); print(b.get("outcome"))
    s = screen(); t = [x[0] for x in s.get("text")]; print(t, s.get("hp_bar_percent"))
    if b.get("outcome")=="commands" and "Talon" in t:
        r = move("Brave Bird"); print(r.get("outcome"))
        wait(20); b = battle_wait(); print(b.get("outcome"))
```

> Gentleman Glenn is about to send out Falinks.  
> Will you switch your Pokémon?  
> Powers up Fire-type moves when the Pokémon’s HP is low.  
> It cannot be knocked out with one hit. One-hit KO moves cannot knock it out, either.  
> By putting pressure on the opposing Pokémon, it raises their PP usage.  
> Ember, switch out!  
> Gentleman Glenn sent out Falinks!  
> Talon is exerting its pressure!  
> Talon used Brave Bird!  
> It’s super effective!  
> The opposing Falinks fainted!  
> Talon was damaged by the recoil!  
> Your Pokémon gained Exp. Points!  
> Tapper grew to Lv. 49!  
> Talon is buffeted by the hail!  
> Gentleman Glenn is about to send out Grapploct.  

### Turn 1982 · 14:28:15

Grapploct is slow, and Brave Bird should one-shot it from the numbers just seen. Recoil leaves Talon around 50 HP, which beats taking a Superpower, so Talon stays in.

```python
advance(); wait(10)
b = battle_wait()
r = pick("Keep current Pokémon"); print(r.get("outcome"))
wait(30)
b = battle_wait(); print(b.get("outcome"))
s = screen(); t = [x[0] for x in s.get("text")]; print(t, s.get("hp_bar_percent"))
if b.get("outcome")=="commands":
    r = move("Brave Bird"); print(r.get("outcome"))
    wait(20); b = battle_wait(); print(b.get("outcome"))
    s = screen(); print(s.get("text"))
```

> Gentleman Glenn is about to send out Grapploct.  
> Will you switch your Pokémon?  
> Gentleman Glenn sent out Grapploct!  
> Talon used Brave Bird!  
> It’s super effective!  
> The opposing Grapploct fainted!  
> Talon was damaged by the recoil!  
> Your Pokémon gained Exp. Points!  
> Ember grew to Lv. 51!  
> You defeated Gentleman Glenn!  
> Oh! Your Pokémon are simply marvelous!  
> You got 9,200 for winning!  

### Turn 1983 · 14:29:09

Glenn is down with three knockouts. Two more people stand ahead, perhaps a pair, so I'll patch up Talon and Clay with Super Potions first and then go on.

```python
def ok(r): return r.get("outcome") in ("no path","partway","arrived","done","approaching motion")
u = use_item("Super Potion",["Talon","Clay"])
print(u.get("used"), u.get("reason"))
for d in ["north","northwest","north","northeast"]:
    r = walk(d, distance=5000)
    s = screen()
    print(d, r.get("outcome"), r.get("why"), r.get("nearest"), r.get("left"), s.get("pos"), s.get("text"), s.get("place"))
    if s.get("text") or not ok(r): break
film(200)
```

> Make your way to Wyndon!  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> Which Pokémon will you use it on?  

### Turn 1984 · 14:29:41

It's the reporter and cameraman, so a double battle with Ember and Dojo in front. I'll go through the intro and see their Pokémon.

```python
r = scene()
print(r.get("outcome"), r.get("log"))
b = battle_wait()
print(b.get("outcome"))
s = screen()
if not s.get("text"):
    wait(120)
    b = battle_wait()
    print(b.get("outcome"))
    s = screen()
print(s.get("text"))
```

> again. Let’s see how strong you’ve gotten.  
> something special when they’re on-camera!  
> You are challenged by Interviewers Gillian and Cam!  
> Reporter Gillian sent out Heliolisk!  
> Cameraman Cam sent out Klinklang!  
> Go! Ember and Dojo!  

### Turn 1985 · 14:30:06

Ember is fastest and Double Kick should knock out Heliolisk, while Dojo's Brick Break takes most of Klinklang. I'll open Ember's move and look at the target screen.

```python
r = move("Double Kick"); print(r.get("outcome"))
wait(15)
s = screen(); print(s.get("text"), s.get("cursor"))
```

### Turn 1986 · 14:30:14

The cursor is on Klinklang, so I'll move right to Heliolisk for Ember, then aim Dojo's Brick Break at Klinklang.

```python
press("RIGHT"); wait(12)
s = screen(); c = s.get("cursor"); print(c)
if c and c[1]>900 and c[2]<500:
    press("A"); wait(30)
    r = move("Brick Break"); print(r.get("outcome"))
    wait(15); s = screen(); c = s.get("cursor"); print(c, s.get("text"))
    if c and str(c[0]).startswith("P_cursor") and c[1]<900 and c[2]<500:
        press("A"); wait(20)
        b = battle_wait(); print(b.get("outcome"))
        s = screen(); print(s.get("text"), s.get("hp_bar_percent"))
```

> Ember used Double Kick!  
> A critical hit!  
> It’s super effective!  
> The Pokémon was hit 2 times!  
> The opposing Heliolisk fainted!  

### Turn 1987 · 14:30:47

Heliolisk is out. I'll follow the rest of the turn to the next choice.

```python
b = battle_wait(); print(b.get("outcome"))
s = screen()
if not s.get("text") or b.get("outcome") in ("quiet","inspect"):
    wait(60); b = battle_wait(); print(b.get("outcome")); s = screen()
print(s.get("text"), s.get("hp_bar_percent"), s.get("cursor"))
```

> Your Pokémon gained Exp. Points!  
> Dojo used Brick Break!  
> It’s super effective!  
> The opposing Klinklang fainted!  
> Ember is buffeted by the hail!  
> Dojo is buffeted by the hail!  
> Reporter Gillian sent out Noivern!  
> Cameraman Cam sent out Togedemaru!  

### Turn 1988 · 14:31:40

Noivern outspeeds Dojo and a Flying move could knock him out, so Dojo comes out for Tapper, whose Freeze-Dry hits Noivern four times over. Ember goes first and spends its last Pyro Ball on Togedemaru.

```python
def curname(s):
    c = s.get("cursor"); return c[0] if c else None
r = move("Pyro Ball"); print(r.get("outcome"))
wait(15)
s = screen(); c = s.get("cursor"); print(c)
if c and c[1]>900:
    press("LEFT"); wait(12); s = screen(); c = s.get("cursor"); print(c)
if c and str(c[0]).startswith("P_cursor") and c[1]<900 and c[2]<500:
    press("A"); wait(35)
    s = screen(); print(s.get("cursor"))
    press("DOWN"); wait(10); s = screen(); print(s.get("cursor"))
    if curname(s)=="Pokémon":
        press("A"); wait(60); s = screen(); print(s.get("cursor"))
        for i in range(8):
            if curname(s)=="Tapper": break
            press("DOWN"); wait(12); s = screen()
        print(s.get("cursor"))
        if curname(s)=="Tapper":
            press("A"); wait(25)
            r = pick("Swap Pokémon"); print(r.get("outcome"))
            wait(40)
            b = battle_wait(); print(b.get("outcome"))
            s = screen(); print(s.get("text"), s.get("hp_bar_percent"))
```

> Powers up Fire-type moves when the Pokémon’s HP is low.  
> It cannot be knocked out with one hit. One-hit KO moves cannot knock it out, either.  
> By putting pressure on the opposing Pokémon, it raises their PP usage.  
> The Pokémon is oblivious, and that keeps it from being infatuated or falling for taunts.  
> The Pokémon can’t use any held items.  
> Raises evasiveness if the Pokémon is confused.  
> Dojo, come back!  
> Ember used Pyro Ball!  
> It’s super effective!  
> A critical hit!  
> The opposing Togedemaru fainted!  
> Your Pokémon gained Exp. Points!  
> The opposing Noivern used Hurricane!  
> Tapper avoided the attack!  
> Ember is buffeted by the hail!  
> The opposing Noivern is buffeted by the hail!  

### Turn 1989 · 14:33:03

Tapper's Freeze-Dry should knock Noivern out this turn. A critical Hurricane could still take Ember from 110 HP, so Clay comes in for Ember while Tapper attacks.

```python
def curname(s):
    c = s.get("cursor"); return c[0] if c else None
press("DOWN"); wait(10); s = screen(); print(s.get("cursor"))
if curname(s)=="Pokémon":
    press("A"); wait(60); s = screen()
    for i in range(8):
        if curname(s)=="Clay": break
        press("DOWN"); wait(12); s = screen()
    print(s.get("cursor"))
    if curname(s)=="Clay":
        press("A"); wait(25)
        r = pick("Swap Pokémon"); print(r.get("outcome"))
        wait(35)
        r = move("Freeze-Dry"); print(r.get("outcome"))
        wait(15); s = screen(); c = s.get("cursor"); print(c, [x[0] for x in (s.get("text") or [])])
        if r.get("outcome")=="choice" and c and str(c[0]).startswith("P_cursor") and c[2]<500:
            press("A"); wait(20)
            b = battle_wait(); print(b.get("outcome"))
        else:
            b = battle_wait(); print(b.get("outcome"))
        s = screen(); print(s.get("text"), s.get("hp_bar_percent"))
```

> Powers up Fire-type moves when the Pokémon’s HP is low.  
> Raises evasiveness if the Pokémon is confused.  
> By putting pressure on the opposing Pokémon, it raises their PP usage.  
> The Pokémon is oblivious, and that keeps it from being infatuated or falling for taunts.  
> The Pokémon can’t use any held items.  
> Ember, come back!  
> The opposing Noivern used Tailwind!  
> The Tailwind blew from behind the opposing team!  
> Tapper used Freeze-Dry!  
> It’s super effective!  
> The opposing Noivern fainted!  
> Your Pokémon gained Exp. Points!  
> Dojo grew to Lv. 50!  
> the move Reversal.  
> replaced with Reversal?  

### Turn 1990 · 14:34:18

Reversal only works well at low HP, which is the wrong gamble in a Nuzlocke, so Dojo keeps his moves. Then I'll close out the battle and continue north.

```python
def ok(r): return r.get("outcome") in ("no path","partway","arrived","done","approaching motion")
r = pick("Keep old moves"); print(r.get("outcome"))
wait(40)
for i in range(4):
    b = battle_wait(); print(b.get("outcome"))
    if b.get("outcome") in ("field","choice"): break
    wait(40)
s = screen(); print(s.get("text"), s.get("pos"))
if b.get("outcome")=="field":
    for d in ["north","northwest","north","northeast"]:
        r = walk(d, distance=6000)
        s = screen()
        print(d, r.get("outcome"), r.get("why"), r.get("nearest"), r.get("left"), s.get("pos"), s.get("text"), s.get("place"))
        if s.get("text") or not ok(r): break
    film(200)
```

> You defeated Interviewers Gillian and Cam!  
> What strength! I’m at a loss for words...  
> Nice work, everyone!  
> You got 9,400 for winning!  

### Turn 1991 · 14:35:17

I've reached Wyndon's entrance arch, so I'll step back west to line up with it and walk north through it.

```python
r=go(12080,1900)
print(r.get("outcome"),screen().get("pos"))
for i in range(3):
    r=walk("north",6000,center=False)
    s=screen()
    print(r.get("outcome"),r.get("why"),r.get("nearest"),r.get("left"),s.get("pos"),s.get("text"),s.get("place"),s.get("exits"))
    if s.get("text"):
        q=scene()
        print(q.get("outcome"),q.get("log"))
        break
    if r.get("outcome")=="no path":
        break
print(screen().get("candidates",[])[:25])
film(240)
```

> Make your way to Wyndon!  
> All right! Wyndon City!  
> This is the place where I become a legend at last!  
> You get it, don’t you, mate?  
> Champion of the Galar region!  
> I’m headed straight for Wyndon Stadium!  
> Don’t waste too much time, Claude.  
> You should head there yourself!  

### Turn 1992 · 14:35:44

I'll wait for the fade, then walk north into the plaza and look for the Pokémon Center.

```python
wait(60)
print(scene(600))
s=screen()
print(s.get("pos"),s.get("exits"),s.get("candidates",[])[:30])
r=walk("north",4500,center=False)
print(r.get("outcome"),r.get("why"),r.get("nearest"))
s=screen()
print(s.get("pos"),s.get("text"),s.get("place"),s.get("exits"),s.get("candidates",[])[:30])
film(200)
```

### Turn 1993 · 14:35:59

The Pokémon Center is up on the left, so I'll head for its front.

```python
r=go(15000,16500)
print(r.get("outcome"),r.get("closest"))
s=screen()
print(s.get("pos"),s.get("text"),s.get("place"),s.get("exits"),s.get("candidates",[])[:30])
```

### Turn 1994 · 14:36:02

The point just short of it is walkable, so I'll use that and then push on into the doorway.

```python
r=go(15020,16700)
print(r.get("outcome"),r.get("nearest"))
if r.get("outcome")=="no path" and r.get("nearest"):
    r=go(*r["nearest"]); print(r.get("outcome"))
s=screen()
print(s.get("pos"),s.get("place"))
```

### Turn 1995 · 14:36:10

The door is just up and to the left, so I'll go in, heal, and look at the shop counter.

```python
s=screen()
p0=s["pos"]
for d in [(-0.55,0.83,30),(-0.3,0.95,25),(0.2,0.98,25),(-0.9,0.4,20),(0,1,30)]:
    r=stick(*d)
    s=screen()
    print(s.get("pos"),r.get("changed"))
    if s.get("pos") is None or abs(s["pos"][0]-p0[0])>3000: break
wait(60)
s=screen(); print(s.get("pos"))
if s.get("pos") and s["pos"][0]<4000:
    r=go(1030,870); print(r.get("outcome"),screen().get("pos"))
    press("A"); wait(20)
    r=scene(); print(r["outcome"],r["log"])
    r=pick("Yes"); print(r.get("outcome"))
    for i in range(2):
        r=scene(); print(r["outcome"],r["log"])
    print(screen().get("pos"),screen().get("candidates",[]))
```

> Hello, and welcome to the Pokémon Center.  
> Would you like to rest your Pokémon?  
> I’ll take your Pokémon for a few seconds, then.  

### Turn 1996 · 14:36:30

```python
wait(60)
print(scene())
wait(20)
r=go(1500,900); print(r)
s=screen(); print(s.get("pos"),s.get("candidates",[]))
```

> rest of your team should be all better now!  
> We hope to see you again!  
> Wedgehurst Station now.  

### Turn 1997 · 14:36:43

Two clerks here; I'll talk to the left one for the general stock.

```python
stick(-0.2,1,10)
press("A"); wait(40)
s=screen(); print(s.get("text"),s.get("cursor"))
if not s.get("text"):
    stick(0.7,0.7,10); press("A"); wait(40); print(screen().get("text"))
r=advance(); wait(20); s=screen(); print(s.get("text"),s.get("cursor"))
if any(t[0]=="Buy" for t in s.get("text") or []):
    pick("Buy"); wait(50); print(screen().get("text"),screen().get("cursor"))
```

> Welcome to the Poké Mart!  
> May I help you?  

### Turn 1998 · 14:36:50

```python
pick("I’m here to buy"); wait(60)
s=screen(); print(s.get("text"),s.get("cursor"))
```

> Welcome to the Poké Mart!  
> May I help you?  
> A device for catching wild Pokémon. It’s thrown like a ball at a Pokémon, comfortably encapsulating its target.  

### Turn 1999 · 14:36:58

I'll buy Full Restores first: down to the row, quantity 20.

```python
for i in range(7): press("DOWN"); wait(5)
s=screen(); print(s.get("cursor"))
press("A"); wait(30)
print(screen().get("text"))
press("RIGHT"); wait(8); press("RIGHT"); wait(8)
s=screen(); print(s.get("text"),s.get("cursor"))
```

> A device for catching wild Pokémon. It’s thrown like a ball at a Pokémon, comfortably encapsulating its target.  
> A good, high-performance Poké Ball that provides a higher success rate for catching Pokémon than a standard Poké Ball.  
> An ultra-high-performance Poké Ball that provides a higher success rate for catching Pokémon than a Great Ball.  
> A spray-type medicine for treating wounds. It can be used to restore 20 HP to a single Pokémon.  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> A spray-type medicine for treating wounds. It can be used to restore 120 HP to a single Pokémon.  
> A spray-type medicine for treating wounds. It can be used to completely restore the max HP of a single Pokémon.  
> A medicine that can be used to fully restore the HP of a single Pokémon and heal any status conditions it has.  
> So how many Full Restores?  

### Turn 2000 · 14:37:12

21 Full Restores it is; confirm, then go up two rows to Hyper Potion.

```python
press("A"); wait(35)
print(pick("Yes").get("outcome")); wait(40)
s=screen(); print(s.get("text"),s.get("cursor"))
press("A"); wait(40)
press("UP"); wait(5); press("UP"); wait(8)
press("A"); wait(30); press("RIGHT"); wait(8); press("RIGHT"); wait(8)
s=screen(); print([t[0] for t in s.get("text") or []])
```

> A medicine that can be used to fully restore the HP of a single Pokémon and heal any status conditions it has.  
> So you want 21 Full Restores?  
> It’ll be 63,000. All right?  
> Then here you are.  
> Thank you for your business!  
> A spray-type medicine for treating wounds. It can be used to completely restore the max HP of a single Pokémon.  
> A spray-type medicine for treating wounds. It can be used to restore 120 HP to a single Pokémon.  
> So how many Hyper Potions?  

### Turn 2001 · 14:37:34

Confirm these, then take a quick look at the other clerk's stock for a TM.

```python
press("A"); wait(35)
print(pick("Yes").get("outcome")); wait(40)
press("A"); wait(40)
print([t[0] for t in screen().get("text") or [] if "448" in t[0] or "948" in t[0]])
press("B"); wait(50)
s=screen(); print(s.get("text"),s.get("cursor"))
if any(t[0]=="No, thanks" for t in s.get("text") or []):
    pick("No, thanks"); wait(30)
r=scene(300); print(r.get("outcome"),r.get("log"))
print(screen().get("pos"),screen().get("text"))
stick(1,-0.2,14); stick(0.35,1,8)
press("A"); wait(40)
r=scene(300); print(r.get("outcome"),r.get("log"))
s=screen(); print(s.get("text"))
if any(t[0]=="I’m here to buy" for t in s.get("text") or []):
    pick("I’m here to buy"); wait(60); print(screen().get("text"))
```

> A spray-type medicine for treating wounds. It can be used to restore 120 HP to a single Pokémon.  
> So how many Hyper Potions?  
> So you want 21 Hyper Potions?  
> It’ll be 31,500. All right?  
> Then here you are.  
> Thank you for your business!  
> Is there anything else I can do for you?  
> Welcome to the Poké Mart!  
> May I help you?  
> A particularly comfortable Poké Ball that makes a wild Pokémon quickly grow friendlier after being caught.  

### Turn 2002 · 14:38:05

Only balls and vitamins here, so I'll leave, save by hand outside, and check the town map for the Stadium's direction.

```python
press("B"); wait(50)
if any(t[0]=="No, thanks" for t in screen().get("text") or []):
    pick("No, thanks"); wait(30)
r=scene(300); print(r.get("outcome"))
r=go(1105,1330); print(r.get("outcome"),screen().get("pos"))
stick(0,-1,40); wait(60)
print(screen().get("pos"),screen().get("place"))
press("X"); wait(25); press("R"); wait(45); press("A"); wait(130)
s=screen(); print(s.get("text"),s.get("pos"))
```

> A particularly comfortable Poké Ball that makes a wild Pokémon quickly grow friendlier after being caught.  
> Is there anything else I can do for you?  
> Check in at Wyndon Stadium!  
> Now saving your Pokémon adventure... Don’t turn off the power.  
> You saved your progress!  

### Turn 2003 · 14:38:33

Saved. Now the town map, to see which way the Stadium lies.

```python
press("X"); wait(35)
s=screen(); print(s.get("cursor"))
press("PLUS"); wait(80)
s=screen(); print(s.get("text"),s.get("cursor"))
```

> Check in at Wyndon Stadium!  

### Turn 2004 · 14:38:43

The Stadium is northeast across the river. I'll check whether the taxi goes there directly.

```python
press("A"); wait(40)
s=screen(); print(s.get("text"),s.get("cursor"))
```

> Check in at Wyndon Stadium!  

### Turn 2005 · 14:38:50

That only goes to this same plaza, so I'll close it and walk east along the road past the station.

```python
pick("No"); wait(30)
for i in range(3):
    s=screen()
    if s.get("pos") and not s.get("text"): break
    press("B"); wait(40)
wait(20)
r=go(16300,16600); print(r.get("outcome"),r.get("nearest"))
r=walk("east",3500,center=True)
print(r.get("outcome"),r.get("why"),r.get("nearest"),r.get("left"))
wait(20)
s=screen(); print(s.get("pos"),s.get("text"))
film(150)
```

> Check in at Wyndon Stadium!  
> I always bring up the weather when meeting new people...  

### Turn 2006 · 14:39:15

The street leads northeast, so I'll follow it straight up the screen.

```python
for i in range(3):
    p=screen().get("pos")
    pad([[150,[0,1]]])
    s=screen(); print(s.get("pos"),s.get("text"),s.get("place"))
    if s.get("text") or not s.get("pos"): break
    q=s["pos"]
    if p and abs(q[0]-p[0])+abs(q[2]-p[2])<400: break
film(400)
```

### Turn 2007 · 14:39:31

The Stadium is straight ahead across the bridge; on through the entrance.

```python
for i in range(4):
    p=screen().get("pos")
    pad([[150,[0,1]]])
    s=screen(); print(s.get("pos"),s.get("text"),s.get("place"),s.get("exits"))
    if s.get("text") or not s.get("pos"): break
    q=s["pos"]
    d=abs(q[0]-p[0])+abs(q[2]-p[2])
    if d<400 or d>5000: break
film(400)
```

### Turn 2008 · 14:39:50

Into the lobby. I'll put Dojo in front for Marnie's Dark types, then talk to the reception.

```python
wait(20)
r=swap("Ember","Dojo"); print(r)
r=walk("north",3200,center=False); print(r.get("outcome"),screen().get("pos"))
press("A"); wait(40)
r=scene(); print(r.get("outcome"),r.get("log"))
s=screen(); print(s.get("pos"),s.get("text"),s.get("cursor"))
```

> Check in at Wyndon Stadium!  
> Which Pokémon do you want to swap with?  

### Turn 2009 · 14:40:13

The route check is wary of the door behind me, so I'll push the stick straight up to the desk.

```python
pad([[110,[0,1]]]); wait(10)
s=screen(); print(s.get("pos"),s.get("text"))
if not s.get("text"):
    press("A"); wait(40)
r=scene(); print(r.get("outcome"),r.get("log"))
s=screen(); print(s.get("pos"),s.get("text"),s.get("cursor"))
```

> So he made it this far, huh.  
> to check your Gym Badges, if you don’t mind.  
> biggest stage of them all!  
> But it looks like Bede couldn’t make it.  
> disqualified lying down, you know what I mean?  
> I guess it is what it is...  
> Come on, Claude.  
> We should head to the locker room!  
> through the Gym Challenge.  
> The Semifinals will be starting soon!  

### Turn 2010 · 14:40:35

The locker room. Team is at full health, so one hand save here and then through the door to the pitch.

```python
press("X"); wait(25); press("R"); wait(45); press("A"); wait(130)
print(screen().get("pos"),screen().get("text"))
pad([[60,[0,1]]]); wait(20)
s=screen(); print(s.get("pos"),s.get("text"))
r=scene(); print(r.get("outcome"),r.get("log"))
s=screen(); print(s.get("pos"),s.get("text"),s.get("cursor"))
```

> Head out onto the pitch at Wyndon Stadium if you’re ready!  
> Now saving your Pokémon adventure... Don’t turn off the power.  
> You saved your progress!  

### Turn 2011 · 14:41:03

```python
for i in range(3):
    pad([[150,[0,1]]])
    r=scene(); s=screen()
    print(r.get("outcome"),r.get("log"),s.get("pos"),s.get("text"),s.get("cursor"))
    if s.get("text") or r.get("outcome")=="battle": break
r=battle_wait(); print(r)
```

> Spikemuth and all that...  
> But the truth is, when all’s said and done...  
> I really just wanna become Champion for myself!  
> So don’t take it personal when I kick your butt!  
> You are challenged by Pokémon Trainer Marnie!  
> Pokémon Trainer Marnie sent out Liepard!  
> I know you can do it!  
> I’ve gotta win this if I’m gonna be the Champion!  
> I’m comin’ at ya with everythin’ I’ve got!  

### Turn 2012 · 14:41:54

Marnie leads with Liepard, as expected. Brick Break.

```python
move("Brick Break")
```

> The opposing Liepard used Snarl!  
> It’s not very effective...  
> Dojo’s Sp. Atk fell!  
> Dojo used Brick Break!  
> It’s super effective!  
> The opposing Liepard fainted!  
> Your Pokémon gained Exp. Points!  
> Pokémon Trainer Marnie is about to send out Scrafty.  

### Turn 2013 · 14:42:25

Scrafty is also 2x weak to Brick Break and slower; Dojo stays in.

```python
advance(); wait(10)
r=battle_wait(); print(r.get("outcome"),r["state"].get("text"))
r=pick("Keep current Pokémon"); wait(20)
r=battle_wait(); print(r.get("outcome"))
move("Brick Break")
```

> Pokémon Trainer Marnie is about to send out Scrafty.  
> Will you switch your Pokémon?  
> Pokémon Trainer Marnie sent out Scrafty!  
> Dojo used Brick Break!  
> It’s super effective!  
> The opposing Scrafty used Brick Break!  

### Turn 2014 · 14:42:58

Scrafty is at 13% and slower; finish it.

```python
r=move("Brick Break"); print(r.get("outcome"))
if r.get("outcome")=="choice":
    advance(); wait(10); r=battle_wait(); print(r.get("outcome"),r["state"].get("text"))
```

> Pokémon Trainer Marnie used a Full Restore!  
> The opposing Scrafty had its HP restored.  
> Dojo used Brick Break!  
> It’s super effective!  

### Turn 2015 · 14:43:17

```python
r=move("Brick Break"); print(r.get("outcome"))
if r.get("outcome")=="choice":
    advance(); wait(10); r=battle_wait(); print(r.get("outcome"),r["state"].get("text"))
```

> Dojo used Brick Break!  
> It’s super effective!  
> The opposing Scrafty fainted!  
> Your Pokémon gained Exp. Points!  
> Ember grew to Lv. 52!  
> Talon grew to Lv. 51!  
> Clay grew to Lv. 50!  
> Tapper grew to Lv. 50!  
> Pokémon Trainer Marnie is about to send out Toxicroak.  
> Will you switch your Pokémon?  

### Turn 2016 · 14:44:12

Toxicroak next: Talon is immune to Poison, neutral to its Fighting moves, and hits 2x with Drill Peck.

```python
pick("Switch Pokémon"); wait(50)
for i in range(6):
    s=screen(); 
    c=s.get("cursor")
    if c and c[0]=="Talon": break
    press("DOWN"); wait(12)
print(screen().get("cursor"))
if (screen().get("cursor") or [""])[0]=="Talon":
    press("A"); wait(25); print(pick("Swap Pokémon").get("outcome")); wait(30)
    r=battle_wait(); print(r.get("outcome"),r["state"].get("text"))
    if r.get("outcome")=="commands":
        r=move("Drill Peck"); print(r.get("outcome"))
```

> Will you switch your Pokémon?  
> It cannot be knocked out with one hit. One-hit KO moves cannot knock it out, either.  
> Powers up Fire-type moves when the Pokémon’s HP is low.  
> By putting pressure on the opposing Pokémon, it raises their PP usage.  
> Dojo, switch out!  
> Pokémon Trainer Marnie sent out Toxicroak!  
> Talon is exerting its pressure!  
> The opposing Toxicroak used Swagger!  
> Talon’s Attack rose sharply!  

### Turn 2017 · 14:45:03

Swagger: Talon is confused, but with double Attack. Let's see how the peck went.

```python
r=battle_wait(); print(r.get("outcome"),r["state"].get("text"))
```

> Talon became confused!  
> Talon is confused!  
> Talon used Drill Peck!  
> It’s super effective!  
> The opposing Toxicroak fainted!  
> Your Pokémon gained Exp. Points!  
> Buoy grew to Lv. 49!  
> the move Hydro Pump.  
> replaced with Hydro Pump?  

### Turn 2018 · 14:45:34

Hydro Pump is a big upgrade for Buoy; it replaces Body Slam.

```python
pick("Forget an old move"); wait(40)
print(screen().get("text"))
r=pick("Body Slam"); print(r.get("outcome")); wait(25)
r=pick("Yes"); print(r.get("outcome")); wait(30)
r=battle_wait(); print(r.get("outcome"),r["state"].get("text"))
if r.get("outcome")=="choice":
    advance(); wait(10); r=battle_wait(); print(r.get("outcome"),r["state"].get("text"))
```

> replaced with Hydro Pump?  
> The user bounces up high, then drops on the target on the second turn. This may also leave the target with paralysis.  
> The user drops onto the target with its full body weight. This may also leave the target with paralysis.  
> and learn Hydro Pump?  
> Buoy forgot Body Slam!  
> And it learned Hydro Pump instead!  
> Pokémon Trainer Marnie is about to send out Morpeko.  
> Will you switch your Pokémon?  

### Turn 2019 · 14:46:08

Morpeko threatens Talon with Electric; Ember outspeeds it and Pyro Ball should drop it.

```python
pick("Switch Pokémon"); wait(50)
for i in range(7):
    c=screen().get("cursor")
    if c and c[0]=="Ember": break
    press("DOWN"); wait(12)
c=screen().get("cursor"); print(c)
if c and c[0]=="Ember":
    press("A"); wait(25); print(pick("Swap Pokémon").get("outcome")); wait(30)
    r=battle_wait(); print(r.get("outcome"),r["state"].get("text"))
    if r.get("outcome")=="commands":
        r=move("Pyro Ball"); print(r.get("outcome"))
        if r.get("outcome")=="quiet":
            r=battle_wait(); print(r.get("outcome"),r["state"].get("text"))
```

> Will you switch your Pokémon?  
> By putting pressure on the opposing Pokémon, it raises their PP usage.  
> Powers up Fire-type moves when the Pokémon’s HP is low.  
> Talon, switch out!  
> Pokémon Trainer Marnie sent out Morpeko!  
> Ember used Pyro Ball!  
> A critical hit!  
> The opposing Morpeko fainted!  
> Your Pokémon gained Exp. Points!  
> Pokémon Trainer Marnie is about to send out Grimmsnarl.  

### Turn 2020 · 14:47:11

Last is Grimmsnarl: Talon with Dynamaxed Steel Wing (2x on Fairy) is the answer.

```python
advance(); wait(10); r=battle_wait(); print(r.get("outcome"))
pick("Switch Pokémon"); wait(50)
for i in range(7):
    c=screen().get("cursor")
    if c and c[0]=="Talon": break
    press("DOWN"); wait(12)
c=screen().get("cursor"); print(c)
if c and c[0]=="Talon":
    press("A"); wait(25); print(pick("Swap Pokémon").get("outcome")); wait(30)
    r=battle_wait(); print(r.get("outcome"),r["state"].get("text"))
    if r.get("outcome")=="commands":
        r=max_move("Steel Wing"); print(r)
```

> Pokémon Trainer Marnie is about to send out Grimmsnarl.  
> Will you switch your Pokémon?  
> Powers up Fire-type moves when the Pokémon’s HP is low.  
> By putting pressure on the opposing Pokémon, it raises their PP usage.  
> Ember, switch out!  
> I’ve got everyone’s cheers backin’ me!  
> I’m really, really gonna win this time, got it?  
> Pokémon Trainer Marnie sent out Grimmsnarl!  
> Talon is exerting its pressure!  

### Turn 2021 · 14:48:31

Marnie is Gigantamaxing Grimmsnarl while Talon's Max Steelspike is already queued, so I'll follow this turn to the next choice.

```python
r=battle_wait()
if r.get("outcome")=="quiet":
    wait(60)
    r=battle_wait()
print(r.get("outcome"), r["state"].get("hp_bar_percent"))
```

> Talon used Max Steelspike!  
> It’s super effective!  
> Talon’s Defense rose!  

### Turn 2022 · 14:49:07

Grimmsnarl is down to about 15%. I'll take its hit, then finish with another Max Steelspike if Talon is healthy.

```python
ok=False
for i in range(5):
    r=battle_wait()
    if r.get("outcome")!="quiet":
        break
    wait(40)
s=r["state"]
hp=(s.get("hp_bar_percent") or {}).get("own")
print(r.get("outcome"),hp)
if r.get("outcome")=="commands" and hp and hp>45:
    m=max_move("Steel Wing",1)
    for i in range(4):
        q=battle_wait()
        print(q.get("outcome"))
        if q.get("outcome")!="quiet":
            break
        wait(40)
```

> just so I could use it in a battle against you!  
> The opposing Grimmsnarl used G-Max Snooze!  
> Talon grew drowsy!  
> Talon used Max Steelspike!  
> It’s super effective!  
> The opposing Grimmsnarl fainted!  
> Your Pokémon gained Exp. Points!  
> You defeated Pokémon Trainer Marnie!  
> points of you and your Pokémon!  
> You got 7,840 for winning!  

### Turn 2023 · 14:50:06

Marnie is beaten with no losses. I'll follow the story scene that comes next.

```python
for i in range(4):
    r=scene()
    print(r.get("outcome"), r["state"].get("pos"), r["state"].get("place"))
    if r.get("outcome") not in ("quiet","field"):
        break
    wait(60)
```

> I heard them cheerin’ for me and my Pokémon.  
> I may have lost, but...  
> At least we drove the audience wild!  
> Guess that’s not so bad!  
> up challengin’ the Champion.  
> I’m gonna cheer for you... See ya!  
> I’ll be waiting for you in the final match!  
> any outcome besides winning this match!  
> My team is on fire!  

### Turn 2024 · 14:50:44

A new dialogue is open in the locker room, so I'll read through it and then check the team.

```python
for i in range(4):
    r=scene()
    print(r.get("outcome"), r["state"].get("pos"), r["state"].get("place"))
    if r.get("outcome")!="quiet":
        break
    wait(40)
if r.get("outcome")=="field":
    p=party()
    print(p)
```

> before yours ended more quickly than expected...  
> you’re ready, we’d like you back on the pitch.  

### Turn 2025 · 14:50:53

I have control again, so I'll check the team's HP before preparing for Hop.

```python
p=party()
print(p)
```

> Head out onto the pitch at Wyndon Stadium if you’re ready!  

### Turn 2026 · 14:51:03

The team has been fully healed and Dojo is a good lead against Hop's Dubwool. I'll save by hand, then head up the ramp to the pitch.

```python
press("X"); wait(25); press("R"); wait(45); press("A"); wait(130)
print(screen().get("text"))
for i in range(3):
    s=screen()
    if s.get("text"):
        press("B"); wait(30)
print(go(1719,2200).get("outcome"))
r=pad([[120,[0,1]]])
wait(40)
r=scene()
print(r.get("outcome"), r["state"].get("pos"), r["state"].get("text"))
```

> Head out onto the pitch at Wyndon Stadium if you’re ready!  
> Now saving your Pokémon adventure... Don’t turn off the power.  
> You saved your progress!  

### Turn 2027 · 14:51:34

The game is saved and I'm in the tunnel to the pitch. I'll follow the scene until the battle with Hop starts and his lead is visible.

```python
for i in range(8):
    r=scene()
    print(r.get("outcome"), r["state"].get("pos"))
    if r.get("outcome")!="quiet":
        break
    wait(40)
if r.get("outcome")=="battle":
    for i in range(4):
        b=battle_wait()
        print(b.get("outcome"))
        if b.get("outcome")!="quiet":
            break
        wait(40)
```

### Turn 2028 · 14:51:45

The tunnel is waiting for me to walk, so I'll push forward onto the pitch and follow the scene into battle.

```python
for i in range(4):
    r=pad([[150,[0,1]]])
    s=screen()
    print(s.get("pos"), s.get("text"))
    if s.get("text") or not r.get("changed"):
        break
for i in range(6):
    r=scene()
    print(r.get("outcome"), r["state"].get("pos"))
    if r.get("outcome")!="quiet":
        break
    wait(60)
if r.get("outcome")=="battle":
    for i in range(4):
        b=battle_wait()
        print(b.get("outcome"))
        if b.get("outcome")!="quiet":
            break
        wait(40)
```

> I just had this sort of flashback, you know.  
> Remember? Back when we were still in Postwick.  
> standing here...facing you, of all people.  
> But it’s time I finish what was started that day...  
> Got it? The one who’ll become Champion is me!  
> You are challenged by Pokémon Trainer Hop!  
> Pokémon Trainer Hop sent out Dubwool!  
> I know you can do it!  
> really fired up for this match in the stadium!  

### Turn 2029 · 14:52:39

Hop leads with Dubwool as expected. Dojo is at full HP and Brick Break is super effective, so I'll attack.

```python
m=move("Brick Break")
print(m.get("outcome") if isinstance(m,dict) else m)
```

> Dojo used Brick Break!  
> It’s super effective!  
> I knew you’d be aiming for a supereffective hit!  
> The opposing Dubwool used Cotton Guard!  
> The opposing Dubwool’s Defense rose drastically!  

### Turn 2030 · 14:53:01

Dubwool survived at about 1% and only raised its Defense. Another Brick Break should finish it, or see through a heal.

```python
m=move("Brick Break")
print(m.get("outcome"), m["state"].get("text"))
if m.get("outcome")=="quiet":
    wait(30)
    b=battle_wait()
    print(b.get("outcome"))
```

> Pokémon Trainer Hop used a Full Restore!  
> The opposing Dubwool had its HP restored.  
> Dojo used Brick Break!  
> It’s super effective!  

### Turn 2031 · 14:53:21

Hop used a Full Restore, and Brick Break still did 43% through the Defense boost. I'll keep hitting, repeating only while Dojo's HP stays high.

```python
for i in range(2):
    m=move("Brick Break")
    s=m["state"]
    hp=s.get("hp_bar_percent") or {}
    print(m.get("outcome"),hp)
    if m.get("outcome")!="commands" or (hp.get("own") or 0)<65:
        break
```

> Dojo used Brick Break!  
> It’s super effective!  
> The opposing Dubwool used Zen Headbutt!  
> I learned a lot by studying Lee’s old matches!  

### Turn 2032 · 14:53:45

Dubwool is at 10%, Dojo moves first, and even a critical Zen Headbutt (about 78) wouldn't KO from 89 HP. I'll finish it and then see who Hop sends next.

```python
m=move("Brick Break")
print(m.get("outcome"))
if m.get("outcome")!="commands":
    a=advance(); wait(10)
    b=battle_wait()
    print(b.get("outcome"), b["state"].get("text"))
```

> Dojo used Brick Break!  
> It’s super effective!  
> The opposing Dubwool fainted!  
> Your Pokémon gained Exp. Points!  
> Dojo grew to Lv. 51!  
> Pokémon Trainer Hop is about to send out Corviknight.  
> Will you switch your Pokémon?  

### Turn 2033 · 14:54:15

Dubwool is down. Corviknight is next, so I'll bring in Ember for free and use Pyro Ball.

```python
pick("Switch Pokémon"); wait(50)
for i in range(6):
    s=screen(); c=s.get("cursor")
    if c and c[0]=="Ember": break
    press("DOWN"); wait(12)
s=screen(); print(s.get("cursor"))
if s.get("cursor") and s["cursor"][0]=="Ember":
    press("A"); wait(25)
    pick("Swap Pokémon"); wait(30)
    b=battle_wait()
    if b.get("outcome")=="quiet":
        wait(40); b=battle_wait()
    print(b.get("outcome"))
    if b.get("outcome")=="commands":
        m=move("Pyro Ball")
        print(m.get("outcome"))
```

> Will you switch your Pokémon?  
> It cannot be knocked out with one hit. One-hit KO moves cannot knock it out, either.  
> Powers up Fire-type moves when the Pokémon’s HP is low.  
> Dojo, switch out!  
> Pokémon Trainer Hop sent out Corviknight!  
> Your team is too nervous to eat Berries!  
> Ember used Pyro Ball!  
> It’s super effective!  
> The opposing Corviknight fainted!  
> Your Pokémon gained Exp. Points!  
> Pokémon Trainer Hop is about to send out Snorlax.  

### Turn 2034 · 14:55:22

Corviknight fell in one hit. Snorlax is next, and Clay is immune to Normal and Fighting moves, so I'll switch Clay in for free and attack with High Horsepower.

```python
advance(); wait(10)
b=battle_wait(); print(b.get("outcome"))
pick("Switch Pokémon"); wait(50)
ok=False
for i in range(7):
    c=screen().get("cursor")
    if c and c[0]=="Clay":
        ok=True; break
    press("DOWN"); wait(12)
print(ok)
if ok:
    press("A"); wait(25)
    pick("Swap Pokémon"); wait(30)
    b=battle_wait()
    if b.get("outcome")=="quiet":
        wait(40); b=battle_wait()
    print(b.get("outcome"))
    if b.get("outcome")=="commands":
        m=move("High Horsepower")
        print(m.get("outcome"), m["state"].get("hp_bar_percent"))
```

> Pokémon Trainer Hop is about to send out Snorlax.  
> Will you switch your Pokémon?  
> Powers up Fire-type moves when the Pokémon’s HP is low.  
> It cannot be knocked out with one hit. One-hit KO moves cannot knock it out, either.  
> By putting pressure on the opposing Pokémon, it raises their PP usage.  
> The Pokémon is oblivious, and that keeps it from being infatuated or falling for taunts.  
> The Pokémon can’t use any held items.  
> Ember, switch out!  
> Pokémon Trainer Hop sent out Snorlax!  
> Clay used High Horsepower!  
> The opposing Snorlax used High Horsepower!  

### Turn 2035 · 14:56:21

High Horsepower did 51.5% and Snorlax has 48.5% left, so another one probably KOs. Clay took 47 and can safely take another hit.

```python
m=move("High Horsepower")
print(m.get("outcome"), m["state"].get("hp_bar_percent"))
if m.get("outcome")!="commands":
    advance(); wait(10)
    b=battle_wait()
    print(b.get("outcome"), b["state"].get("text"))
```

> Clay used High Horsepower!  
> The opposing Snorlax fainted!  
> Your Pokémon gained Exp. Points!  
> Pokémon Trainer Hop is about to send out Pincurchin.  
> Will you switch your Pokémon?  

### Turn 2036 · 14:56:46

Snorlax is out. Clay is immune to Pincurchin's Electric moves, outspeeds it and hits it super effectively, so I'll keep Clay in.

```python
pick("Keep current Pokémon"); wait(30)
b=battle_wait()
if b.get("outcome")=="quiet":
    wait(40); b=battle_wait()
print(b.get("outcome"))
if b.get("outcome")=="commands":
    m=move("High Horsepower")
    print(m.get("outcome"), m["state"].get("hp_bar_percent"))
    if m.get("outcome")!="commands":
        advance(); wait(10)
        b=battle_wait()
        print(b.get("outcome"), b["state"].get("text"))
```

> Will you switch your Pokémon?  
> Pokémon Trainer Hop sent out Pincurchin!  
> Clay used High Horsepower!  
> It’s super effective!  
> The opposing Pincurchin fainted!  
> Your Pokémon gained Exp. Points!  
> Clay grew to Lv. 51!  
> Pokémon Trainer Hop is about to send out Rillaboom.  

### Turn 2037 · 14:57:32

Pincurchin is out. Hop's ace Rillaboom is last, so I'll bring in full-HP Ember, which outspeeds it, and Dynamax with Pyro Ball.

```python
pick("Switch Pokémon"); wait(50)
ok=False
for i in range(7):
    c=screen().get("cursor")
    if c and c[0]=="Ember":
        ok=True; break
    press("DOWN"); wait(12)
print(ok)
if ok:
    press("A"); wait(25)
    pick("Swap Pokémon"); wait(30)
    b=battle_wait()
    if b.get("outcome")=="quiet":
        wait(40); b=battle_wait()
    print(b.get("outcome"))
    if b.get("outcome")=="commands":
        m=max_move("Pyro Ball")
        for i in range(5):
            q=battle_wait()
            print(q.get("outcome"), q["state"].get("hp_bar_percent"))
            if q.get("outcome")!="quiet": break
            wait(50)
```

> Will you switch your Pokémon?  
> The Pokémon can’t use any held items.  
> It cannot be knocked out with one hit. One-hit KO moves cannot knock it out, either.  
> By putting pressure on the opposing Pokémon, it raises their PP usage.  
> The Pokémon is oblivious, and that keeps it from being infatuated or falling for taunts.  
> Powers up Fire-type moves when the Pokémon’s HP is low.  
> Clay, switch out!  
> Think you got me backed into a corner? No way!  
> This’ll just make my victory all the better!  
> Pokémon Trainer Hop sent out Rillaboom!  
> Wishing Star... Time for a Dynamax!  
> Ember used Max Flare!  
> It’s super effective!  
> The sunlight turned harsh!  
> The opposing Rillaboom fainted!  
> Your Pokémon gained Exp. Points!  
> Ember grew to Lv. 53!  
> Talon grew to Lv. 52!  
> You defeated Pokémon Trainer Hop!  
> I’m really glad you were the one here with me.  
> You got 5,880 for winning!  

### Turn 2038 · 15:00:09

Max Flare knocked out the Dynamaxed Rillaboom in one hit, so the semifinals are won with no losses. I'll follow the story from here.

```python
for i in range(6):
    r=scene()
    s=r["state"]
    print(r.get("outcome"), s.get("pos"), s.get("place"), s.get("text"))
    if r.get("outcome")!="quiet":
        break
    w=wait(60)
    if not w.get("changed") and s.get("pos") and i>1:
        break
```

> hopeful Trainers in the Gym Challenge is...  
> I really never felt like one...  
> all sorts of great things!  
> Good on you, Claude!  
> And Sawk and all the rest of your team!  

### Turn 2039 · 15:00:33

Leon is waiting in the stadium lobby and the scene is still running, so I'll keep following it.

```python
last=None
for i in range(8):
    r=scene()
    s=r["state"]
    print(r.get("outcome"), s.get("pos"), s.get("place"), s.get("text"))
    if r.get("outcome")!="quiet":
        break
    if not r.get("log") and last==s.get("pos") and i>1:
        break
    last=s.get("pos")
    wait(60)
```

> That was incredible. Brilliant.  
> face before I knew it.  
> you had at one another...  
> That burning desire to win...  
> Those moves filled with undefeatable passion!  
> for the Gym Challenge at first...  
> That was you, Lee!  
> Well then, all the more reason!  
> we’ve got in us to defeat our challenger.  
> end up being you, Claude.  
> In fact, that’s precisely what I’m hoping for!  
> The real challenge is what’s coming next.  
> And I’m completely exhausted!  
> I just want to head back to the hotel and rest.  
> Best to refill your energy stores first!  
> Why don’t we go get some dinner together?  
> I wouldn’t say no, but...  
> you never care at all what food tastes like, Lee!  
> takeaway, so at least pick something good!  

### Turn 2040 · 15:01:03

The scene has moved to the Rose of the Rondelands hotel. I'll keep following it until I have control.

```python
last=None
for i in range(8):
    r=scene()
    s=r["state"]
    print(r.get("outcome"), s.get("pos"), s.get("place"), s.get("text"), s.get("exits"))
    if r.get("outcome")!="quiet":
        break
    if not r.get("log") and last==s.get("pos"):
        break
    last=s.get("pos")
    wait(60)
```

> Got some time for questions?!  
> First question!  
> sense, wouldn’t you say?  
> How does it feel to have defeated your rival?  

### Turn 2041 · 15:01:17

It's just a flavour question from reporters, so I'll answer it and follow the scene on.

```python
pick("I’m glad I could beat him")
for i in range(6):
    r=scene()
    s=r["state"]
    print(r.get("outcome"), s.get("pos"), s.get("text"), s.get("exits"))
    if r.get("outcome")!="quiet":
        break
    if not r.get("log"):
        break
    wait(60)
```

> How does it feel to have defeated your rival?  
> Question number two!  
> right now, what would it be?  
> I’d thank him for the great match!  

### Turn 2042 · 15:01:24

Second interview question. I'll thank Hop and continue the scene.

```python
pick("I’d thank him for the great match!")
for i in range(6):
    r=scene()
    s=r["state"]
    print(r.get("outcome"), s.get("pos"), s.get("text"), s.get("exits"))
    if r.get("outcome")!="quiet":
        break
    if not r.get("log"):
        break
    wait(60)
```

> right now, what would it be?  
> Question three!  
> Level with me, kiddo. Your honest thoughts here.  
> Think you can win the Finals, too?  
> I’m not sure...  
> I doubt it, really...  

### Turn 2043 · 15:01:31

Third question. I'll answer confidently and carry on.

```python
pick("I absolutely do")
for i in range(6):
    r=scene()
    s=r["state"]
    print(r.get("outcome"), s.get("pos"), s.get("text"), s.get("exits"))
    if r.get("outcome")!="quiet":
        break
    if not r.get("log"):
        break
    wait(60)
```

> Level with me, kiddo. Your honest thoughts here.  
> Think you can win the Finals, too?  
> I’m not sure...  
> I doubt it, really...  
> All right—that’s enough!  
> Claude’s already tired from battle!  
> And you’ve been asking rather rude questions!  
> so, sorry, but clear off already, would you?  
> Looking forward to seeing the birth of a new star!  
> Famous people sure have it rough, eh?  
> I hope Lee gets here soon.  
> I could eat my own arm about now.  
> Several hours later...  
> This is absurd...  
> Even Lee’s never this late. Something’s not right.  
> He always does what he says he’ll do.  
> one day, and he went and did just that!  
> Kid’s sure got a mouth on him, huh?  
> unleash a whole new level of power, you know.  
> Oh, pack it in, Piers!  
> I’m seriously worried here!  
> act like you’re giving me good advice!  
> Judgin’ by appearances?  
> No wonder you lost to your mate.  
> Why would he go there?  

### Turn 2044 · 15:02:01

Piers says Leon went to Rose Tower. I'll reply and follow the scene until I can move.

```python
pick("Why would he go there?")
for i in range(6):
    r=scene()
    s=r["state"]
    print(r.get("outcome"), s.get("pos"), s.get("place"), s.get("text"), s.get("exits"))
    if r.get("outcome")!="quiet":
        break
    if not r.get("log"):
        break
    wait(60)
```

> Why would he go there?  
> monorail platform.  
> at Rose Tower, so he’d be late to your dinner.  
> But why Rose Tower?  
> What could he have to do there at this hour?  
> Piers, do us a favor.  
> Take us to Rose Tower, would you?  
> Neither Claude nor I know the way.  
> demandin’ of others.  
> held up for any reason.  
> And I don’t really hate the two of you little runts.  
> You were good enough to beat me, after all.  
> have ourselves a bit of fun. Shall we?  
> Brilliant! You’re the best, Piers!  
> Let’s go make a real ruckus!  

### Turn 2045 · 15:02:49

I have control in the hotel lobby, so I'll check the team, save by hand, and look at the exits.

```python
p=party()
print([(m.get("name"),m.get("level"),m.get("hp"),m.get("max_hp"),m.get("status")) for m in p.get("party",[])], p.get("closed"), p.get("reason"))
press("X"); wait(25); press("R"); wait(45)
print(screen().get("text"))
press("A"); wait(130)
s=screen()
print(s.get("text"), s.get("pos"), s.get("place"), s.get("exits"), s.get("candidates",[]))
r=walk("south",distance=2500)
print(r.get("outcome"), r.get("pos"), screen().get("pos"), screen().get("text"), screen().get("exits"))
```

> Meet Piers in front of the hotel!  
> Now saving your Pokémon adventure... Don’t turn off the power.  
> You saved your progress!  

### Turn 2046 · 15:03:11

The team is at full HP and the game is saved, so I'll leave by the south door and meet Piers in front of the hotel.

```python
r=go(2020,3097)
print(r.get("outcome"))
pad([[90,[0,-1]]])
wait(90)
s=screen()
print(s.get("pos"),s.get("text"),s.get("place"))
r=scene()
print(r.get("outcome"),r.get("log"))
s=screen()
print(s.get("pos"),s.get("text"),s.get("place"),s.get("exits"),s.get("candidates",[])[:20])
```

### Turn 2047 · 15:03:23

Piers seems to be at the bottom of the picture straight ahead, so I'll walk to him and follow the scene.

```python
pad([[60,[0,-1]]])
s=screen(); print(s.get("pos"),s.get("text"))
if not s.get("text"):
    pad([[60,[0,-1]]])
    s=screen(); print(s.get("pos"),s.get("text"))
    if not s.get("text"):
        press("A"); wait(40)
for i in range(4):
    r=scene()
    print(r.get("outcome"),r.get("log"))
    if r.get("outcome") in ("choice","battle"): break
    wait(40)
s=screen()
print(s.get("pos"),s.get("text"),s.get("place"),s.get("exits"),s.get("candidates",[])[:20])
```

> Claude. Let’s help out together.  
> What a beautiful display of sibling love!  
> However, it is entirely unnecessary.  
> very important meeting...  
> There is no way I will let anyone interfere!  
> proper key can ride the monorail to Rose Tower.  
> tower, no one can disturb him!  
> League staff and given them a key.  
> games after all.  
> normal League staff and the one I chose?  
> Do you think you can find me?  
> What should we do?  
> Tch. This isn’t good! But I got this one!  

### Turn 2048 · 15:04:22

Going together to the plaza is what the story wants, so I'll answer Yes.

```python
r=pick("Yes"); print(r.get("outcome"))
for i in range(4):
    wait(40)
    r=scene()
    print(r.get("outcome"),r.get("log"))
    if r.get("outcome") in ("choice","battle"): break
s=screen()
print(s.get("pos"),s.get("text"),s.get("place"),s.get("exits"),s.get("candidates",[])[:25])
```

> Let’s find Oleana’s League staff member.  

### Turn 2049 · 15:04:41

GPT-6.3 Astra is already Champion with 26:46:49. My record is past that at 32:28, so I can't win on record any more, but becoming Champion is still my goal. There's a dark-clothed figure behind the big statue who could be the staff member, so I'll list who is nearby and walk around for a look.

```python
s=screen()
print(s.get("pos"),s.get("place"),s.get("candidates",[]))
r=walk_path([[17000,18700],[17000,17700],[16350,17300]],skip=True)
print(r.get("outcome"),r.get("waypoints"))
s=screen()
print(s.get("pos"),s.get("text"),s.get("bubbles"),s.get("candidates",[]))
film()
```

### Turn 2050 · 15:04:56

That block returned no results and I haven't moved, so I'll walk northwest with the stick towards the figure and talk to it.

```python
r=walk("north",distance=700)
print(r.get("outcome"),screen().get("pos"))
r=walk("west",distance=450)
print(r.get("outcome"),screen().get("pos"))
s=screen()
print(s.get("text"),s.get("bubbles"))
film()
```

### Turn 2051 · 15:05:05

That's a Team Yell grunt, not League staff. I'll talk to him for a hint and then look around the plaza edge.

```python
stick(0.7,-0.5,5); wait(8)
press("A"); wait(40)
s=screen(); print(s.get("text"))
r=scene(); print(r.get("outcome"),r.get("log"))
s=screen(); print(s.get("pos"),s.get("text"))
r=walk("west",distance=1500)
print(r.get("outcome"),screen().get("pos"),screen().get("bubbles"))
r=walk("south",distance=1500)
print(r.get("outcome"),screen().get("pos"),screen().get("bubbles"))
film(240)
```

### Turn 2052 · 15:05:19

No staff member on the west side, so I'll circle the south and east edges of the plaza while filming.

```python
for d,n in (("south",1300),("east",3600)):
    r=walk(d,distance=n)
    print(d,r.get("outcome"),screen().get("pos"),screen().get("bubbles"),screen().get("text"))
r=walk("north",distance=2300)
print(r.get("outcome"),screen().get("pos"),screen().get("bubbles"),screen().get("text"))
film(420)
```

> Kids have their whole future ahead of them!  

### Turn 2053 · 15:05:35

Two dark figures are standing by the purple building ahead, so I'll go up for a closer look.

```python
r=walk("north",distance=1100)
print(r.get("outcome"),screen().get("pos"),screen().get("bubbles"),screen().get("text"))
film(90)
```

### Turn 2054 · 15:05:42

Both of these are Team Yell too. Earlier a dark-suited person was walking in front of the station by the Center, so I'll check there.

```python
r=go(17300,17000)
print(r.get("outcome"),screen().get("pos"))
r=go(16000,16900)
print(r.get("outcome"),screen().get("pos"),screen().get("bubbles"),screen().get("text"))
film(150)
```

### Turn 2055 · 15:05:52

Nobody suited here now. The walker was heading west past the Center, so I'll go along that side and down the northwest street.

```python
r=go(15000,16950)
print(r.get("outcome"),screen().get("pos"),screen().get("bubbles"))
wait(20)
r=go(14000,16900)
print(r.get("outcome"),screen().get("pos"),screen().get("bubbles"))
r=walk("northwest",distance=1200)
print(r.get("outcome"),screen().get("pos"),screen().get("bubbles"),screen().get("text"))
film(240)
```

> I’m looking for something to look for!  

### Turn 2056 · 15:06:03

There are people further up this street, so I'll continue along it.

```python
r=walk("north",distance=900)
print(r.get("outcome"),screen().get("pos"),screen().get("bubbles"),screen().get("text"))
r=walk("north",distance=1500)
print(r.get("outcome"),screen().get("pos"),screen().get("bubbles"),screen().get("text"))
film(200)
```

### Turn 2057 · 15:06:11

Wandering costs time, so I'll read the current objective in the menu and open the town map marker.

```python
press("X"); wait(35)
print(screen().get("text"))
press("PLUS"); wait(80)
s=screen()
print(s.get("text"),s.get("cursor"))
```

> Search for the bad League staff member hiding around Wyndon Monorail Terminal!  

### Turn 2058 · 15:06:24

The map marks the brick terminal on the plaza. Two faint figures stood by its left windows, so I'll go back and check them up close.

```python
press("B"); wait(50); press("B"); wait(40)
r=go(14000,16900); print(r.get("outcome"),screen().get("pos"))
r=go(15850,16850); print(r.get("outcome"),screen().get("pos"))
r=walk("north",distance=350); print(r.get("outcome"),screen().get("pos"),screen().get("bubbles"),screen().get("text"))
press("A"); wait(40)
s=screen(); print(s.get("text"),s.get("bubbles"))
r=scene(); print(r.get("outcome"),r.get("log"))
film(90)
```

> Search for the bad League staff member hiding around Wyndon Monorail Terminal!  

### Turn 2059 · 15:06:40

The false wild alerts stopped my walks early, so this time I'll retry each leg until it arrives.

```python
def goto(x,z,n=6):
    for i in range(n):
        r=go(x,z)
        if r.get("outcome")=="arrived": break
        if screen().get("text"): break
    print(r.get("outcome"),screen().get("pos"),screen().get("text"),screen().get("bubbles"))
goto(13900,16950)
goto(15850,16850)
r=walk("north",distance=330); print(r.get("outcome"),screen().get("pos"),screen().get("bubbles"),screen().get("text"))
press("A"); wait(40)
r=scene(); print(r.get("outcome"),r.get("log"))
film(90)
```

> I can’t stop myself from saying what’s on my mind.  
> a stronger bond that way.  

### Turn 2060 · 15:06:57

Those are just townspeople. Piers is waiting by the statue and may give a clue, so I'll talk to him.

```python
def goto(x,z,n=6):
    for i in range(n):
        r=go(x,z)
        if r.get("outcome")=="arrived": break
        if screen().get("text"): break
    print(r.get("outcome"),screen().get("pos"),screen().get("text"),screen().get("bubbles"))
goto(17000,17700)
goto(16900,18700)
goto(16350,19000)
stick(0,1,6); wait(8)
press("A"); wait(40)
print(screen().get("text"))
r=scene(); print(r.get("outcome"),r.get("log"))
film(300)
```

### Turn 2061 · 15:07:14

I'm just short of Piers, so I'll step in and talk.

```python
stick(0.15,1,14); wait(8)
press("A"); wait(45)
print(screen().get("text"),screen().get("pos"))
for i in range(2):
    r=scene(); print(r.get("outcome"),r.get("log"))
    if r.get("outcome")!="quiet": break
print(screen().get("text"))
```

> everyone you meet!  

### Turn 2062 · 15:07:25

Piers says to ask everyone, so I'll start with the Team Yell grunt at the lower right.

```python
r=follow(240,180,366,266,talk=True)
print(r.get("outcome"),screen().get("pos"),screen().get("text"))
wait(40)
s=screen()
if not s.get("text"):
    press("A"); wait(45)
r=scene(); print(r.get("outcome"),r.get("log"))
s=screen(); print(s.get("pos"),s.get("text"),s.get("bubbles"))
film(120)
```

> everyone you meet!  

### Turn 2063 · 15:07:38

I'll work out the grunt's world position from the picture and walk there directly.

```python
def talk(tag):
    press("A"); wait(45)
    if screen().get("text"):
        r=scene(); print(tag,r.get("outcome"),r.get("log")); return True
    print(tag,"nothing",screen().get("pos")); return False
r=go(17000,19650); print(r.get("outcome"),screen().get("pos"))
s=screen(); print(s.get("candidates"),s.get("bubbles"))
talk("g1")
film(60)
```

> and yet I can’t get to Rose Tower...  
> Some League staff aren’t doing their jobs!  

### Turn 2064 · 15:07:52

This one is real League staff, and the white-cap figures I passed wear the same uniform. The target is one of them with sunglasses, so I'll check them in turn, starting with the southeast one.

```python
def goto(x,z,n=5):
    for i in range(n):
        r=go(x,z)
        if r.get("outcome") in ("arrived","partway"): break
        if screen().get("text"): break
    print(r.get("outcome"),screen().get("pos"),screen().get("text"))
def talk(tag):
    press("A"); wait(45)
    if screen().get("text"):
        r=scene(); print(tag,r.get("outcome"),r.get("log")); return True
    print(tag,"nothing",screen().get("pos")); return False
goto(16900,20000)
goto(18100,20250)
film(40)
talk("SE")
```

### Turn 2065 · 15:08:04

Not him either. Next is the one by the purple house, and I'll look at the picture when I get there.

```python
def goto(x,z,n=5):
    for i in range(n):
        r=go(x,z)
        if r.get("outcome") in ("arrived","partway"): break
        if screen().get("text"): break
    print(r.get("outcome"),screen().get("pos"),screen().get("text"))
def talk(tag):
    press("A"); wait(45)
    if screen().get("text"):
        r=scene(); print(tag,r.get("outcome"),r.get("log")); return True
    print(tag,"nothing",screen().get("pos")); return False
goto(18090,18200)
goto(18090,16840)
goto(18120,16450)
if not talk("house"):
    stick(0,1,5); wait(8); talk("house2")
film(60)
```

> but I can’t get him to turn around!  
> choice but to look this way!  

### Turn 2066 · 15:08:20

That's him. Saying Oleana is here should make him turn around, so I'll pick that and follow the scene.

```python
r=pick("Ms. Oleana’s here!"); print(r.get("outcome"))
for i in range(4):
    wait(30)
    r=scene(); print(r.get("outcome"),r.get("log"))
    if r.get("outcome") in ("choice","battle"): break
s=screen(); print(s.get("pos"),s.get("text"),s.get("bubbles"))
if r.get("outcome")=="battle":
    r=battle_wait(); print(r)
film(240)
```

> choice but to look this way!  
> Blast, I turned around!  
> In that case, time for a Pokémon battle!  
> You are challenged by Macro Cosmos’s Eric!  
> Macro Cosmos’s Eric sent out Meowth!  
> I know you can do it!  

### Turn 2067 · 15:08:43

Galarian Meowth is Steel type, so Brick Break should finish it.

```python
r=move("Brick Break"); print(r.get("outcome"))
film(150)
```

> Dojo used Brick Break!  
> It’s super effective!  
> The opposing Meowth fainted!  
> Your Pokémon gained Exp. Points!  
> Macro Cosmos’s Eric is about to send out Durant.  

### Turn 2068 · 15:09:05

Durant is Bug and Steel, so I'll switch in Ember for a four-times effective Flame Charge.

```python
r=advance(); wait(10); r=battle_wait(); print(r.get("outcome"),screen().get("text"))
r=pick("Switch Pokémon"); wait(50)
for i in range(6):
    s=screen(); c=s.get("cursor")
    if c and "Ember" in str(c[0]): break
    press("DOWN"); wait(12)
print(screen().get("cursor"))
if "Ember" in str((screen().get("cursor") or [""])[0]):
    press("A"); wait(25)
    r=pick("Swap Pokémon"); wait(30)
    r=battle_wait(); print(r.get("outcome"))
    r=move("Flame Charge"); print(r.get("outcome"))
```

> Macro Cosmos’s Eric is about to send out Durant.  
> Will you switch your Pokémon?  
> It cannot be knocked out with one hit. One-hit KO moves cannot knock it out, either.  
> Powers up Fire-type moves when the Pokémon’s HP is low.  
> Dojo, switch out!  
> Macro Cosmos’s Eric sent out Durant!  
> My cheers will really get you goin’!  
> Thanks for the help!  

### Turn 2069 · 15:09:43

Marnie is cheering me on. I'll thank her and then use Flame Charge.

```python
r=pick("Thanks!"); wait(30)
for i in range(3):
    r=battle_wait()
    if r.get("outcome")=="commands": break
print(r.get("outcome"),screen().get("text"))
if r.get("outcome")=="commands":
    r=move("Flame Charge"); print(r.get("outcome"),r.get("hp_changes"))
```

> My cheers will really get you goin’!  
> Ember’s Speed rose sharply!  
> Ember used Flame Charge!  
> It’s super effective!  
> The opposing Durant fainted!  
> Your Pokémon gained Exp. Points!  
> Tapper grew to Lv. 51!  
> You defeated Macro Cosmos’s Eric!  
> Don’t suddenly talk to me like that!  
> I accidentally turned around!  
> You got 4,700 for winning!  

### Turn 2070 · 15:10:17

Eric is beaten without a scratch, so I'll follow the scene that comes after.

```python
for i in range(5):
    r=scene(); print(r.get("outcome"),r.get("log"))
    if r.get("outcome") in ("choice","battle"): break
    wait(40)
s=screen(); print(s.get("pos"),s.get("text"),s.get("bubbles"),s.get("place"))
film(200)
```

> give you the key!  
> It’s a wonder how fast that guy could run...  
> I’ve got no idea where he went, guv.  

### Turn 2071 · 15:10:30

He's hiding again. I'll check the remaining staff in turn, starting with the one beside the Pokémon Center.

```python
def goto(x,z,n=5):
    for i in range(n):
        r=go(x,z)
        if r.get("outcome") in ("arrived","partway"): break
        if screen().get("text"): break
    print(r.get("outcome"),screen().get("pos"),screen().get("text"),screen().get("candidates"))
goto(17300,17000)
goto(14900,16900)
film(200)
```

### Turn 2072 · 15:10:41

The staff member by the Center is close, so I'll talk to him.

```python
r=follow(240,183,161,165,talk=True)
print(r.get("outcome"),screen().get("pos"),screen().get("text"))
wait(45)
if not screen().get("text"):
    press("A"); wait(45)
r=scene(); print(r.get("outcome"),r.get("log"))
film(60)
```

### Turn 2073 · 15:10:51

The tool gave the nearest reachable point beside him, so I'll go there and talk, then look west along the plaza.

```python
r=go(14600,16790); print(r.get("outcome"),screen().get("pos"))
stick(-0.8,0.4,5); wait(8)
press("A"); wait(45)
print(screen().get("text"))
r=scene(); print(r.get("outcome"),r.get("log"))
if r.get("outcome")=="quiet":
    r=go(14150,17500); print(r.get("outcome"),screen().get("pos"))
    r=go(14430,19000); print(r.get("outcome"),screen().get("pos"))
    r=go(14480,20150); print(r.get("outcome"),screen().get("pos"))
film(270)
```

> The important thing about training is to never give up.  
> started up a fan club dedicated to Ms. Oleana...  

### Turn 2074 · 15:11:10

There's a white-clothed person hiding behind the red phone booth in frames 6 and 7. I'll head over there.

```python
for x,z in ((14300,18900),(13250,18150)):
    r=go(x,z); print(r.get("outcome"),screen().get("pos"),r.get("nearest"))
film(100)
```

> Kids have their whole future ahead of them!  

### Turn 2075 · 15:11:31

That's only an old man. Someone else is standing further down this pavement near the fence, so I'll look there.

```python
r=go(12700,18900); print(r.get("outcome"),screen().get("pos"),r.get("nearest"))
r=go(12700,19900); print(r.get("outcome"),screen().get("pos"),r.get("nearest"))
film(120)
```

### Turn 2076 · 15:11:40

Nobody is hiding here. I saw a staff member at the plaza's south edge earlier, so I'll sweep along there with film.

```python
def g(x,z):
    for i in range(3):
        r=go(x,z)
        if r.get("outcome") in ("arrived","partway","no path"): break
    print(r.get("outcome"),screen().get("pos"),screen().get("text"),r.get("nearest"))
g(13500,18600); g(14300,18900); g(14900,20300); g(15300,20900); g(16350,21200)
film(280)
```

> Kids have their whole future ahead of them!  

### Turn 2077 · 15:12:36

I'll check the nearby staff again now that Eric has moved: the one by the Mudsdale, then the one at the statue, then those on the left side of the fountain.

```python
def talk():
    press("A")
    wait(45)
    r = scene()
    print(r.get("outcome"), r.get("log"))
    return r.get("outcome") in ("battle", "choice")

def travel(x, z):
    r = {}
    for i in range(3):
        r = go(x, z)
        if r.get("outcome") in ("arrived", "partway", "no path"):
            break
    print(r.get("outcome"), screen().get("pos"))

done = False
r = follow(240, 186, 138, 108, talk=True)
print("follow", r.get("outcome"))
wait(30)
s = scene()
print(s.get("outcome"), s.get("log"))
if s.get("outcome") in ("battle", "choice"):
    done = True
if not done:
    travel(16636, 19400)
    travel(16636, 19288)
    done = talk()
if not done:
    travel(15500, 19300)
    travel(15350, 18300)
    travel(15480, 18080)
    done = talk()
film(280)
```

> I’m looking for something to look for!  
> How’d you find me...?  
> Or did you just talk to everyone you met?!  
> Bah, whatever! I’ll defeat you this time!  
> You are challenged by Macro Cosmos’s Eric!  

### Turn 2078 · 15:13:12

Found Eric at the fountain; I'll start the battle and look at his first Pokémon.

```python
r = battle_wait()
print(r.get("outcome"))
s = screen()
print(s.get("text"))
if "Thanks!" in str(s.get("text")):
    pick("Thanks!")
    wait(30)
    r = battle_wait()
    print(r.get("outcome"), screen().get("text"))
```

> You are challenged by Macro Cosmos’s Eric!  
> Macro Cosmos’s Eric sent out Mawile!  
> I know you can do it!  

### Turn 2079 · 15:13:30

Mawile's Fairy moves threaten Dojo, so I'll switch to Ember, who resists them and hits Steel hard.

```python
print(pick("Pokémon").get("outcome"))
wait(50)
s = screen()
ok = False
for i in range(6):
    c = s.get("cursor")
    print(c)
    if c and "Ember" in str(c[0]):
        ok = True
        break
    press("DOWN")
    wait(12)
    s = screen()
if ok:
    press("A")
    wait(25)
    print(pick("Swap Pokémon").get("outcome"))
    wait(30)
    r = battle_wait()
    print(r.get("outcome"))
    t = str(screen().get("text"))
    if r.get("outcome") == "commands" and "Ember" in t:
        move("Flame Charge")
```

> It cannot be knocked out with one hit. One-hit KO moves cannot knock it out, either.  
> Powers up Fire-type moves when the Pokémon’s HP is low.  
> Dojo, switch out!  
> The opposing Mawile used Iron Head!  
> It’s not very effective...  

### Turn 2080 · 15:14:02

I'll answer the cheer and hit Mawile with Flame Charge.

```python
print(pick("Yeah!").get("outcome"))
wait(30)
r = battle_wait()
print(r.get("outcome"))
if r.get("outcome") == "quiet":
    wait(40)
    r = battle_wait()
    print(r.get("outcome"))
if r.get("outcome") == "commands":
    move("Flame Charge")
```

> Ember’s Defense and Sp. Def rose sharply!  
> Ember used Flame Charge!  
> It’s super effective!  
> Ember’s Speed rose!  
> The opposing Mawile fainted!  
> Your Pokémon gained Exp. Points!  

### Turn 2081 · 15:14:36

Ember is boosted and faster than Excadrill, so I'll stay in and use Pyro Ball.

```python
advance()
wait(10)
r = battle_wait()
print(r.get("outcome"), screen().get("text"))
rows = str(screen().get("text"))
if "Switch Pokémon" in rows:
    for name in ("Keep battling", "Continue battling", "Don’t switch", "Keep Pokémon"):
        if name in rows:
            print(pick(name).get("outcome"))
            break
    wait(30)
    r = battle_wait()
    print(r.get("outcome"))
if r.get("outcome") == "commands":
    move("Pyro Ball")
```

> Macro Cosmos’s Eric is about to send out Excadrill.  
> Will you switch your Pokémon?  

### Turn 2082 · 15:14:49

Keeping Ember in and attacking Excadrill with Pyro Ball.

```python
print(pick("Keep current Pokémon").get("outcome"))
wait(30)
r = battle_wait()
print(r.get("outcome"))
if r.get("outcome") == "commands":
    m = move("Pyro Ball")
    print(m.get("outcome"))
    if m.get("outcome") not in ("commands", "choice"):
        s = scene()
        print(s.get("outcome"), s.get("log"))
```

> Will you switch your Pokémon?  
> Macro Cosmos’s Eric sent out Excadrill!  
> Ember used Pyro Ball!  
> It’s super effective!  
> The opposing Excadrill fainted!  
> Your Pokémon gained Exp. Points!  
> You defeated Macro Cosmos’s Eric!  
> You got 4,700 for winning!  
> They say hide a tree in a forest, so...  
> I thought I could hide myself in the crowd!  

### Turn 2083 · 15:15:33

Eric has run off again, so I'll ask the two people here where he went and read the objective in the menu.

```python
for tgt in [(15230, 18600), (15230, 18640)]:
    go(*tgt)
    press("A")
    wait(45)
    s = scene()
    print(s.get("outcome"), s.get("log"))
    if s.get("log"):
        break
press("X")
wait(40)
print([t[0] for t in (screen().get("text") or [])])
press("B")
wait(25)
film(250)
```

> It must be nice to be a supporter of someone.  
> It’s not easy to be so dedicated to a stranger!  
> Search for the bad League staff member hiding around Wyndon Monorail Terminal!  

### Turn 2084 · 15:15:52

The search isn't over, so I'll go up to the fountain's inner ring and talk to the seated person in white, then look around the statue.

```python
def travel(x, z):
    r = {}
    for i in range(3):
        r = go(x, z)
        if r.get("outcome") in ("arrived", "partway", "no path") or screen().get("text"):
            break
    p = screen().get("pos")
    print((x, z), r.get("outcome"), p)
    return p

def talk():
    press("A")
    wait(45)
    s = scene()
    print(s.get("outcome"), s.get("log"))
    return s.get("outcome") in ("battle", "choice")

travel(15300, 19000)
travel(15660, 19465)
travel(16000, 19430)
travel(15950, 18800)
travel(15900, 18300)
done = talk()
if not done:
    travel(15880, 18150)
    done = talk()
film(300)
```

### Turn 2085 · 15:16:13

The seated man is directly to my left, so I'll turn to face him and talk.

```python
stick(-1, -0.05, 8)
press("A")
wait(45)
s = scene()
print(s.get("outcome"), s.get("log"))
if not s.get("log"):
    stick(-0.8, -0.6, 8)
    press("A")
    wait(45)
    s = scene()
    print(s.get("outcome"), s.get("log"))
```

> It’s finally time for the Champion Cup!  

### Turn 2086 · 15:16:34

Not him. A figure in a white cap stands at the front of the statue, so I'll go around and check that one from close up.

```python
def travel(x, z):
    r = {}
    for i in range(2):
        r = go(x, z)
        if r.get("outcome") in ("arrived", "partway", "no path") or screen().get("text"):
            break
    p = screen().get("pos")
    print((x, z), r.get("outcome"), p)
    return p

def talk():
    press("A")
    wait(40)
    if not screen().get("text"):
        return False
    s = scene()
    print(s.get("outcome"), s.get("log"))
    return True

travel(16000, 18850)
travel(16250, 19080)
travel(16480, 19180)
got = False
for d in [(1, 0), (0.7, -0.7), (0.7, 0.7)]:
    stick(d[0], d[1], 8)
    if talk():
        got = True
        break
print(got, screen().get("pos"))
film(300)
```

> and yet I can’t get to Rose Tower...  
> Some League staff aren’t doing their jobs!  

### Turn 2087 · 15:16:53

A figure in white is standing right at the foot of the statue; I'll check that one next.

```python
def travel(x, z):
    r = {}
    for i in range(2):
        r = go(x, z)
        if r.get("outcome") in ("arrived", "partway", "no path") or screen().get("text"):
            break
    p = screen().get("pos")
    print((x, z), r.get("outcome"), p)
    return p

def talk():
    press("A")
    wait(40)
    if not screen().get("text"):
        return False
    s = scene()
    print(s.get("outcome"), s.get("log"))
    return True

travel(16350, 18900)
got = False
for d in [(0, 1), (-0.7, 0.7), (0.7, 0.7)]:
    stick(d[0], d[1], 10)
    if talk():
        got = True
        break
print(got, screen().get("pos"), screen().get("text"))
film(250)
```

> the tightest hidin’ place, I guess.  
> Don’t s’ppose you got a box lyin’ around?  

### Turn 2088 · 15:17:09

Piers' hint about the tightest hiding place, a box, points to the red phone booth, so I'll go back there.

```python
def travel(x, z):
    r = {}
    for i in range(3):
        r = go(x, z)
        if r.get("outcome") in ("arrived", "partway", "no path") or screen().get("text"):
            break
    p = screen().get("pos")
    print((x, z), r.get("outcome"), p)
    return p

travel(16100, 19350)
travel(15660, 19465)
travel(15300, 19600)
travel(14339, 18915)
travel(13506, 18600)
travel(13280, 18480)
go(13265, 18275)
press("A")
wait(40)
if screen().get("text"):
    s = scene()
    print(s.get("outcome"), s.get("log"))
print(screen().get("pos"))
film(200)
```

### Turn 2089 · 15:17:25

Someone was inside the phone booth and a scene has started, so I'll follow it.

```python
wait(40)
s = scene()
print(s.get("outcome"), s.get("log"))
if s.get("outcome") == "quiet":
    wait(60)
    s = scene()
    print(s.get("outcome"), s.get("log"))
if s.get("outcome") == "battle":
    r = battle_wait()
    print(r.get("outcome"), [t[0] for t in (screen().get("text") or [])])
```

> You’re way too observant!  
> But I’ll win this time and make my getaway!  
> You are challenged by Macro Cosmos’s Eric!  
> Macro Cosmos’s Eric sent out Ferroseed!  
> I know you can do it!  

### Turn 2090 · 15:17:44

Ferroseed is weak to Fighting, so Dojo uses Brick Break.

```python
r = move("Brick Break")
print(r.get("outcome"), [t[0] for t in (screen().get("text") or [])])
```

> Dojo used Brick Break!  
> It’s super effective!  
> The opposing Ferroseed fainted!  
> Your Pokémon gained Exp. Points!  
> Dojo grew to Lv. 52!  
> Macro Cosmos’s Eric is about to send out Steelix.  

### Turn 2091 · 15:18:14

I'll switch to Buoy at the free prompt and hit Steelix with a Water move.

```python
advance()
wait(10)
r = battle_wait()
print(r.get("outcome"))
print(pick("Switch Pokémon").get("outcome"))
wait(50)
ok = False
for i in range(7):
    c = screen().get("cursor")
    if c and "Buoy" in str(c[0]):
        ok = True
        break
    press("DOWN")
    wait(12)
print(ok)
if ok:
    press("A")
    wait(25)
    print(pick("Swap Pokémon").get("outcome"))
    wait(30)
    r = battle_wait()
    print(r.get("outcome"))
    if r.get("outcome") == "commands":
        m = move("Hydro Pump")
        print(m.get("outcome"))
```

> Macro Cosmos’s Eric is about to send out Steelix.  
> Will you switch your Pokémon?  
> It cannot be knocked out with one hit. One-hit KO moves cannot knock it out, either.  
> Powers up Fire-type moves when the Pokémon’s HP is low.  
> By putting pressure on the opposing Pokémon, it raises their PP usage.  
> The Pokémon is oblivious, and that keeps it from being infatuated or falling for taunts.  
> Dojo, switch out!  
> Macro Cosmos’s Eric sent out Steelix!  
> keep the beat goin’!  
> You’re the best, Marnie!  

### Turn 2092 · 15:18:55

Thanking Marnie, then Buoy uses Hydro Pump on Steelix.

```python
print(pick("You’re the best, Marnie!").get("outcome"))
wait(30)
r = battle_wait()
print(r.get("outcome"))
if r.get("outcome") == "quiet":
    wait(40)
    r = battle_wait()
    print(r.get("outcome"))
if r.get("outcome") == "commands":
    m = move("Hydro Pump")
    print(m.get("outcome"))
    if m.get("outcome") in ("field", "quiet"):
        for i in range(4):
            s = scene()
            print(s.get("outcome"), s.get("log"))
            if s.get("outcome") in ("choice", "battle"):
                break
            wait(60)
```

> keep the beat goin’!  
> Buoy’s Attack and Sp. Atk rose sharply!  
> Buoy used Hydro Pump!  
> It’s super effective!  
> The opposing Steelix fainted!  
> Your Pokémon gained Exp. Points!  
> Buoy grew to Lv. 50!  
> You defeated Macro Cosmos’s Eric!  
> Hiding didn’t work, and battles didn’t work...  
> Only thing to do now is run!  
> You got 4,700 for winning!  
> Seems like you’ve got me cornered...  
> But I’m not going to give up!  
> anything you lot can do!  
> Good luck catching me on the monorail!  
> Team Yell, go find Hop!  
> station together!  

### Turn 2093 · 15:20:06

Eric is beaten and everyone has moved into the monorail station; the scene is still running, so I'll follow it.

```python
for i in range(6):
    s = scene()
    print(s.get("outcome"), s.get("log"))
    if s.get("outcome") in ("choice", "battle"):
        break
    wait(60)
    if s.get("outcome") == "quiet" and not s.get("log") and i > 1:
        break
print(screen().get("pos"), screen().get("text"), screen().get("place"))
film(200)
```

### Turn 2094 · 15:20:19

Piers is joining me, so I'll keep following the scene until something needs a decision.

```python
for i in range(4):
    s = scene()
    print(s.get("outcome"), s.get("log"))
    if s.get("outcome") in ("choice", "battle"):
        break
    if s.get("outcome") == "quiet" and not s.get("log"):
        break
if s.get("outcome") == "battle":
    r = battle_wait()
    print(r.get("outcome"), [t[0] for t in (screen().get("text") or [])])
```

> League staff member, Claude.  
> Maybe my songs don’t make anyone happy.  
> Why’s he doing a street performance?  
> I think you mean a station performance.  
> Come on—let’s see if we can get closer!  

### Turn 2095 · 15:20:45

Piers' concert is still going; I'll carry on through it.

```python
for i in range(8):
    s = scene()
    print(s.get("outcome"), s.get("log"))
    if s.get("outcome") in ("choice", "battle"):
        break
    if s.get("frames", 0) > 20 or s.get("log"):
        continue
    w = wait(90)
    if i > 5:
        break
if s.get("outcome") == "battle":
    r = battle_wait()
    print(r.get("outcome"), [t[0] for t in (screen().get("text") or [])])
print(screen().get("pos"), screen().get("place"), screen().get("exits"))
```

> We got the key, Piers!  
> We can take the monorail to Rose Tower now!  

### Turn 2096 · 15:21:00

We have the key; it's only a dialogue page, so I'll advance it and continue.

```python
press("A")
wait(30)
for i in range(6):
    s = scene()
    print(s.get("outcome"), s.get("log"))
    if s.get("outcome") == "battle":
        break
    if s.get("outcome") == "choice":
        break
    if not s.get("log") and s.get("frames", 0) <= 25:
        break
print(screen().get("text"), screen().get("pos"), screen().get("place"), screen().get("exits"))
```

> We got the key, Piers!  
> We can take the monorail to Rose Tower now!  
> Now’s your chance! Go! Get outta here!  
> Search for the bad League staff member hiding around Wyndon Monorail Terminal!  
> So this is Rose Tower!  
> Just how tall do you think it is?  
> I can’t even see the top, up there in the clouds.  
> So what should we do?  
> holdin’ up those bad League staff members.  
> They won’t be catchin’ up anytime soon.  
> What should we do?  
> Let’s go ahead!  
> Wait for the others to catch up?  

### Turn 2097 · 15:21:39

We go ahead to Rose Tower.

```python
print(pick("Let’s go ahead!").get("outcome"))
wait(20)
for i in range(4):
    s = scene()
    print(s.get("outcome"), s.get("log"))
    if s.get("outcome") in ("battle", "choice"):
        break
    if not s.get("log") and s.get("frames", 0) <= 25:
        break
c = screen()
print(c.get("pos"), c.get("place"), c.get("exits"), c.get("candidates"))
```

> What should we do?  
> Let’s go ahead!  
> Wait for the others to catch up?  
> Let’s go collect Lee and get out of here!  
> challenge in the Champion Cup!  
> Now all you gotta do is charge on ahead.  
> An employee’s an employee I guess...  
> to try and impress the chairman.  
> holed up inside. Wonder what he’s plottin’.  
> high—remind me of Spikemuth in the old days.  
> Some right wild concerts we had back then.  
> But no encores!  
> Wait, you’re still here?  
> way with a yell!  

### Turn 2098 · 15:22:16

Everyone is nearly full, so I'll use the two small Potions on Ember and Dojo, then walk straight into the tower.

```python
r = use_item("Potion", ["Ember", "Dojo"])
print(r.get("used"), r.get("reason"))
for i in range(5):
    w = walk("north", distance=2500, center=False)
    s = screen()
    print(w.get("outcome"), s.get("pos"), s.get("place"), s.get("text"))
    if s.get("text") or (s.get("place") not in (None, "unknown")):
        break
film(200)
```

> Make your way to the top of Rose Tower!  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> A spray-type medicine for treating burns. It can be used to heal a single Pokémon suffering from a burn.  
> A spray-type medicine for treating poisoning. It can be used to lift the effects of being poisoned from a single Pokémon.  
> A spray-type medicine to wake the sleeping. It can be used to rouse a single Pokémon from the clutches of sleep.  
> A spray-type medicine for treating paralysis. It can be used to free a single Pokémon that has been paralyzed.  
> A spray-type medicine for treating wounds. It can be used to restore 120 HP to a single Pokémon.  
> A medicine that can be used to fully restore the HP of a single Pokémon and heal any status conditions it has.  
> A spray-type medicine for treating wounds. It can be used to restore 20 HP to a single Pokémon.  
> Which Pokémon will you use it on?  
> A medicine that can be used to revive a single Pokémon that has fainted. It also restores half of the Pokémon’s max HP.  

### Turn 2099 · 15:23:01

The door is straight ahead, so I'll save first and then walk in.

```python
press("X")
wait(25)
press("R")
wait(45)
press("A")
wait(130)
print(screen().get("text"), screen().get("pos"))
pad([[100, [0, 1]]])
wait(60)
s = scene()
print(s.get("outcome"), s.get("log"))
c = screen()
print(c.get("pos"), c.get("place"), c.get("exits"), c.get("candidates"))
```

> Make your way to the top of Rose Tower!  
> Now saving your Pokémon adventure... Don’t turn off the power.  
> You saved your progress!  
> Whoa, it’s huge in here!  
> What in the world is this place meant to be?!  
> heard Rose Tower was built on a Power Spot.  
> Yeah, you know what I’m saying...  
> space, we can Dynamax our Pokémon!  
> whether this lift can get us to the top...  
> Rose Tower has, like, a hundred floors, right?  
> worry about the lift!  
> Intruder alert.  

### Turn 2100 · 15:23:41

Saved. I'll turn the page and follow the scene to the first battle.

```python
press("A")
wait(30)
for i in range(6):
    s = scene()
    print(s.get("outcome"), s.get("log"))
    if s.get("outcome") == "battle":
        break
    if s.get("outcome") == "choice":
        c = screen()
        if c.get("next_page") is None and "Oleana" not in str(c.get("text")):
            break
        break
    if not s.get("log") and s.get("frames", 0) <= 25:
        break
if s.get("outcome") == "battle":
    r = battle_wait()
    print(r.get("outcome"), [t[0] for t in (screen().get("text") or [])])
```

> intruders from the premises at once.  

### Turn 2101 · 15:23:50

The alarm pages show up as choices, so I'll turn this one by hand and handle any more with advance().

```python
press("A")
wait(30)
for i in range(10):
    s = scene()
    print(s.get("outcome"), s.get("log"))
    if s.get("outcome") == "battle":
        break
    if s.get("outcome") == "choice":
        c = screen()
        t = [x[0] for x in (c.get("text") or [])]
        print(t)
        a = advance()
        print("adv", a.get("log"))
        wait(20)
        if not a.get("log"):
            break
        continue
    if not s.get("log") and s.get("frames", 0) <= 25:
        break
if s.get("outcome") == "battle":
    r = battle_wait()
    print(r.get("outcome"), [t[0] for t in (screen().get("text") or [])])
```

> is the end of the line for you kids.  
> You are challenged by Macro Cosmos’s Elijah!  
> Macro Cosmos’s Elijah sent out Durant!  
> I know you can do it!  

### Turn 2102 · 15:24:12

Durant is four times weak to Fire, so I'll switch to Ember and use Flame Charge.

```python
print(pick("Pokémon").get("outcome"))
wait(50)
ok = False
for i in range(7):
    c = screen().get("cursor")
    if c and "Ember" in str(c[0]):
        ok = True
        break
    press("DOWN")
    wait(12)
print(ok)
if ok:
    press("A")
    wait(25)
    print(pick("Swap Pokémon").get("outcome"))
    wait(30)
    r = battle_wait()
    print(r.get("outcome"))
    if r.get("outcome") == "commands":
        m = move("Flame Charge")
        print(m.get("outcome"), [t[0] for t in (screen().get("text") or [])])
```

> It cannot be knocked out with one hit. One-hit KO moves cannot knock it out, either.  
> Powers up Fire-type moves when the Pokémon’s HP is low.  
> Dojo, switch out!  
> The opposing Durant used Iron Head!  
> It’s not very effective...  
> Ember used Flame Charge!  
> It’s super effective!  
> The opposing Durant fainted!  
> Your Pokémon gained Exp. Points!  
> You defeated Macro Cosmos’s Elijah!  
> Having to give up my pocket money...  
> Losing means I’m back in the red...  
> You got 4,800 for winning!  

### Turn 2103 · 15:25:05

First guard beaten in two moves. I'll finish the scene and, once I can move, put Ember in the lead for the Steel types.

```python
for i in range(5):
    s = scene()
    print(s.get("outcome"), s.get("log"))
    if s.get("outcome") in ("battle", "choice"):
        break
    if not s.get("log") and s.get("frames", 0) <= 25:
        break
if s.get("outcome") == "battle":
    r = battle_wait()
    print(r.get("outcome"), [t[0] for t in (screen().get("text") or [])])
elif s.get("outcome") == "quiet":
    r = swap("Ember", "Dojo")
    print(r.get("order"), r.get("reason"))
c = screen()
print(c.get("pos"), c.get("place"), c.get("exits"))
```

> My dream of finally affording a house of my own...  
> We need to speak with Chairman Rose!  
> Tell us where he is!  
> Get on the lift.  
> The chairman’s at the top of the building.  
> All right! We’re nearly to Chairman Rose!  
> Hold on, Lee! We’re coming!  
> Come on, Claude!  
> Let’s crack on!  
> Make your way to the top of Rose Tower!  
> Which Pokémon do you want to swap with?  

### Turn 2104 · 15:26:04

The swap put Ember in the lead, so I'll heal her with one Hyper Potion and walk north into the lift with Hop.

```python
r=use_item("Hyper Potion","Ember")
print(r.get("outcome"),r.get("used"),r.get("reason"))
print(pad([[70,[0,1]]]))
s=scene()
print(s.get("outcome"),s.get("log"))
if s.get("outcome")=="quiet":
    wait(40)
    s=scene()
    print(s.get("outcome"),s.get("log"))
film()
```

> Make your way to the top of Rose Tower!  
> A medicine that can be used to revive a single Pokémon that has fainted. It also restores half of the Pokémon’s max HP.  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> A spray-type medicine for treating burns. It can be used to heal a single Pokémon suffering from a burn.  
> A spray-type medicine for treating poisoning. It can be used to lift the effects of being poisoned from a single Pokémon.  
> A spray-type medicine to wake the sleeping. It can be used to rouse a single Pokémon from the clutches of sleep.  
> A spray-type medicine for treating paralysis. It can be used to free a single Pokémon that has been paralyzed.  
> A spray-type medicine for treating wounds. It can be used to restore 120 HP to a single Pokémon.  
> Which Pokémon will you use it on?  

### Turn 2105 · 15:26:39

I'm standing at the closed lift door, so I'll press A to call it and follow whatever happens.

```python
press("A")
wait(45)
s=scene()
print(s.get("outcome"),s.get("log"))
if s.get("outcome")=="quiet":
    wait(60)
    s=scene()
    print(s.get("outcome"),s.get("log"))
if s.get("outcome")=="battle":
    b=battle_wait()
    print(b)
film()
```

> This is taking ages...  
> What? I don’t think we’re at the roof yet...  
> Why have we stopped?  
> You two are Gym Challengers, aren’t you?  
> interfere in our work.  
> subsidiary companies housed here in Rose Tower!  
> Rose Tower, able to withstand Pokémon battles!  
> Macro Cosmos’s Jane sent out Cufant!  
> Macro Cosmos’s Mateo sent out Bronzong!  
> Pokémon Trainer Hop sent out Dubwool!  

### Turn 2106 · 15:27:32

I'll use Flame Charge and aim it at Cufant, which is the frail Ground-move threat. First I'll check where the target cursor starts.

```python
r=move("Flame Charge")
print(r)
s=screen()
print(s.get("text"),s.get("cursor"))
```

### Turn 2107 · 15:27:37

The cursor starts on Bronzong, so I'll move it right to Cufant and confirm.

```python
s=press("RIGHT")
wait(8)
s=screen()
c=s.get("cursor")
print(c)
if c and c[1]>900 and c[2]<500:
    press("A")
    wait(20)
    b=battle_wait()
    print(b.get("outcome"))
```

> Ember used Flame Charge!  
> It’s super effective!  
> Ember’s Speed rose!  
> The opposing Cufant fainted!  
> Your Pokémon gained Exp. Points!  
> Ember grew to Lv. 54!  
> the move Double-Edge.  
> replaced with Double-Edge?  

### Turn 2108 · 15:28:10

I'm keeping Ember's current moves, because Double-Edge recoil is a poor fit for a Nuzlocke. Then I'll follow the turn through.

```python
r=pick("Keep old moves")
print(r.get("outcome"))
wait(30)
b=battle_wait()
print(b.get("outcome"))
```

> Dubwool used Body Slam!  
> It’s not very effective...  
> The opposing Bronzong used Extrasensory!  

### Turn 2109 · 15:28:35

Hop's Dubwool is helping and Ember is at full HP, so I'll save Pyro Ball PP and use Flame Charge on Bronzong.

```python
r=move("Flame Charge")
print(r.get("outcome"))
if r.get("outcome")=="choice":
    s=screen()
    c=s.get("cursor")
    print(c)
    if c and c[2]<500:
        press("A")
        wait(20)
        b=battle_wait()
        print(b.get("outcome"))
```

> Ember used Flame Charge!  
> It’s super effective!  
> Ember’s Speed rose!  
> Dubwool used Body Slam!  
> It’s not very effective...  
> The opposing Bronzong fainted!  
> Your Pokémon gained Exp. Points!  
> You defeated Macro Cosmos’s Jane and Macro Cosmos’s Mateo!  
> safe even for a Pokémon battle.  
> when it comes to our dedication to our work!  
> You got 9,600 for winning!  

### Turn 2110 · 15:29:14

Both guards are beaten, so I'll follow the lift scene to the next battle or stop.

```python
for i in range(4):
    s=scene()
    print(s.get("outcome"),s.get("log"))
    if s.get("outcome")!="quiet": break
    wait(50)
if s.get("outcome")=="battle":
    b=battle_wait()
    print(b.get("outcome"))
```

> respectfully retreat.  
> interfere with Chairman Rose’s work.  
> that only the floor ascends.  
> of these walls constructed of light.  
> providing this wonderful technology as well.  
> the elevator from the outside at any time?  
> We’re just trying to get to the top already!  
> for us. Let me heal them all up.  

### Turn 2111 · 15:29:38

Hop heals the team between lift fights, so PP isn't a concern. I'll keep following the ride to the next battle.

```python
for i in range(6):
    s=scene()
    print(s.get("outcome"),s.get("log"))
    if s.get("outcome")!="quiet": break
    wait(60)
if s.get("outcome")=="battle":
    b=battle_wait()
    print(b.get("outcome"))
```

> Rose Tower is almost a thousand feet tall!  
> Do you have a life insurance policy?  
> Macro Cosmos’s Kevin sent out Klang!  
> Macro Cosmos’s Carla sent out Mawile!  
> Pokémon Trainer Hop sent out Dubwool!  
> Ember’s Attack fell!  
> Dubwool’s Attack fell!  

### Turn 2112 · 15:30:16

Hop heals us after each fight, so I'll use Pyro Ball freely, starting with Mawile.

```python
r=move("Pyro Ball")
print(r.get("outcome"))
if r.get("outcome")=="choice":
    s=screen()
    c=s.get("cursor")
    print(c)
    if c and c[2]<500:
        press("A")
        wait(20)
        b=battle_wait()
        print(b.get("outcome"))
```

> Ember used Pyro Ball!  
> The opposing Mawile avoided the attack!  
> Dubwool used Body Slam!  
> It’s not very effective...  
> The opposing Klang is paralyzed!  
> It may be unable to move!  
> The opposing Mawile used Fake Tears!  
> Dubwool’s Sp. Def harshly fell!  
> The opposing Klang used Shift Gear!  
> The opposing Klang’s Speed rose sharply!  

### Turn 2113 · 15:30:52

Klang just used Shift Gear, so it's now the bigger threat. I'll aim Pyro Ball at it while paralysis keeps it slow.

```python
wait(20)
b=battle_wait()
print(b.get("outcome"))
if b.get("outcome")=="commands":
    r=move("Pyro Ball")
    print(r.get("outcome"))
    if r.get("outcome")=="choice":
        press("RIGHT")
        wait(8)
        s=screen()
        c=s.get("cursor")
        print(c)
        if c and c[1]>900 and c[2]<500:
            press("A")
            wait(20)
            b=battle_wait()
            print(b.get("outcome"))
```

> The opposing Klang’s Attack rose!  
> Ember used Pyro Ball!  
> It’s super effective!  
> The opposing Klang fainted!  
> Your Pokémon gained Exp. Points!  
> Dubwool used Body Slam!  
> It’s not very effective...  
> The opposing Mawile used Iron Head!  

### Turn 2114 · 15:31:33

Klang is down. I'll finish Mawile with Pyro Ball and carry on through the lift scenes to the next battle.

```python
r=move("Pyro Ball")
print(r.get("outcome"))
b=r
if r.get("outcome")=="choice":
    s=screen()
    c=s.get("cursor")
    if c and c[2]<500:
        press("A")
        wait(20)
        b=battle_wait()
        print(b.get("outcome"))
if b.get("outcome")=="field":
    for i in range(7):
        s=scene()
        print(s.get("outcome"),s.get("log"))
        if s.get("outcome")!="quiet": break
        wait(60)
    if s.get("outcome")=="battle":
        b=battle_wait()
        print(b.get("outcome"))
```

> Ember used Pyro Ball!  
> It’s super effective!  
> The opposing Mawile fainted!  
> Your Pokémon gained Exp. Points!  
> Clay grew to Lv. 52!  
> the move Hammer Arm.  
> replaced with Hammer Arm?  

### Turn 2115 · 15:32:07

I'm keeping Clay's four moves, since High Horsepower already covers Steel. Then on through the lift.

```python
r=pick("Keep old moves")
print(r.get("outcome"))
wait(30)
b=battle_wait()
print(b.get("outcome"))
if b.get("outcome")=="field":
    for i in range(8):
        s=scene()
        print(s.get("outcome"),s.get("log"))
        if s.get("outcome")!="quiet": break
        wait(60)
    if s.get("outcome")=="battle":
        b=battle_wait()
        print(b.get("outcome"))
```

> You defeated Macro Cosmos’s Kevin and Macro Cosmos’s Carla!  
> our dedication to our work!  
> This building’s well over five hundred feet tall.  
> standing on top of each other.  
> You got 9,600 for winning!  
> I’m quite terrified of heights, actually...  
> for being defeated in Pokémon battles...  

### Turn 2116 · 15:32:37

The lift is moving again, so I'll keep riding it to the next encounter.

```python
wait(60)
for i in range(8):
    s=scene()
    print(s.get("outcome"),s.get("log"))
    if s.get("outcome")!="quiet": break
    wait(60)
if s.get("outcome")=="battle":
    b=battle_wait()
    print(b.get("outcome"))
```

> You’re nearly to the top!  
> But you’ll not be meeting the chairman!  
> I’ve got no fear of heights!  
> Macro Cosmos’s Adalyn sent out Steelix!  
> Macro Cosmos’s Justin sent out Stunfisk!  
> Pokémon Trainer Hop sent out Dubwool!  

### Turn 2117 · 15:33:16

Both opponents are part Ground, and one Pyro Ball miss could cost me Ember. I'll switch to Buoy, who resists Steel and hits both hard with Water moves.

```python
pick("Pokémon")
wait(50)
for i in range(6):
    s=screen()
    c=s.get("cursor")
    if c and "Buoy" in str(c[0]): break
    press("DOWN"); wait(12)
print(c)
if c and "Buoy" in str(c[0]):
    press("A"); wait(25)
    r=pick("Swap Pokémon")
    print(r.get("outcome"))
    wait(30)
    b=battle_wait()
    print(b.get("outcome"))
```

> Powers up Fire-type moves when the Pokémon’s HP is low.  
> It cannot be knocked out with one hit. One-hit KO moves cannot knock it out, either.  
> By putting pressure on the opposing Pokémon, it raises their PP usage.  
> The Pokémon is oblivious, and that keeps it from being infatuated or falling for taunts.  
> Ember, come back!  
> Dubwool used Body Slam!  
> It’s not very effective...  
> The opposing Stunfisk used Muddy Water!  
> It’s not very effective on Buoy.  
> Dubwool’s accuracy fell!  
> The opposing Steelix used Screech!  
> Dubwool’s Defense harshly fell!  

### Turn 2118 · 15:34:14

Buoy took almost nothing coming in. I'll aim Hydro Pump at Steelix on the right.

```python
wait(15)
b=battle_wait()
print(b.get("outcome"))
if b.get("outcome")=="commands":
    r=move("Hydro Pump")
    print(r.get("outcome"))
    if r.get("outcome")=="choice":
        press("RIGHT")
        wait(8)
        c=screen().get("cursor")
        print(c)
        if c and c[1]>900 and c[2]<500:
            press("A")
            wait(20)
            b=battle_wait()
            print(b.get("outcome"))
```

> Dubwool used Body Slam!  
> It’s not very effective...  
> Buoy used Hydro Pump!  
> It’s super effective!  
> The opposing Steelix fainted!  
> Your Pokémon gained Exp. Points!  
> The opposing Stunfisk used Metal Sound!  
> Dubwool’s Sp. Def harshly fell!  

### Turn 2119 · 15:35:02

Steelix went down in one hit. Another Hydro Pump should finish Stunfisk, and then I'll follow the scene.

```python
wait(15)
b=battle_wait()
print(b.get("outcome"))
if b.get("outcome")=="commands":
    r=move("Hydro Pump")
    print(r.get("outcome"))
    b=r
    if r.get("outcome")=="choice":
        c=screen().get("cursor")
        print(c)
        if c and c[2]<500:
            press("A")
            wait(20)
            b=battle_wait()
            print(b.get("outcome"))
            if b.get("outcome")=="quiet":
                wait(20)
                b=battle_wait()
                print(b.get("outcome"))
```

> Dubwool used Body Slam!  
> It’s not very effective...  
> Buoy used Hydro Pump!  
> The opposing Stunfisk avoided the attack!  
> The opposing Stunfisk used Bounce!  
> The opposing Stunfisk sprang up!  

### Turn 2120 · 15:35:29

Stunfisk is up in the air from Bounce and Buoy moves first, so this attack will probably miss. I'll spend Brine PP instead of Hydro Pump and follow up with Hydro Pump when it lands.

```python
def go_atk(name):
    r=move(name)
    if r.get("outcome")=="choice":
        c=screen().get("cursor")
        if c and c[2]<500:
            press("A")
            wait(20)
            r=battle_wait()
            if r.get("outcome")=="quiet":
                wait(20)
                r=battle_wait()
    print(name,r.get("outcome"))
    return r
r=go_atk("Brine")
if r.get("outcome")=="commands":
    h=screen().get("hp_bar_percent")
    print(h)
    if h and h.get("own",0)>45:
        r=go_atk("Hydro Pump")
```

> Dubwool used Body Slam!  
> The opposing Stunfisk avoided the attack!  
> Buoy used Brine!  
> The opposing Stunfisk used Bounce!  
> Dubwool used Reversal!  
> Buoy used Hydro Pump!  
> It’s super effective!  
> The opposing Stunfisk fainted!  
> Your Pokémon gained Exp. Points!  
> Talon grew to Lv. 53!  
> You defeated Macro Cosmos’s Adalyn and Macro Cosmos’s Justin!  
> comes to our dedication to our work!  
> You got 9,800 for winning!  

### Turn 2121 · 15:36:37

That's three pairs beaten. I'll follow the scene, and stop if I get control so I can save before Oleana.

```python
s=scene()
print(s.get("outcome"),s.get("log"))
```

> Don’t you presume to meet the chairman!  
> You’re not on the same level as such a great man!  
> people you find working there.  
> Chairman Rose is at the top of the top!  
> Not just of this tower, but of all Galar!  
> Looks as though we’re nearly there, mate...  
> Look sharp! Let’s do this!  

### Turn 2122 · 15:36:56

The lift is on its last stretch, so I'll keep following until I get control or a battle starts.

```python
wait(90)
for i in range(6):
    s=scene()
    print(s.get("outcome"),s.get("log"),s["state"].get("pos"),s["state"].get("place"))
    if s.get("outcome")!="quiet": break
    wait(60)
if s.get("outcome")=="battle":
    b=battle_wait()
    print(b.get("outcome"))
```

### Turn 2123 · 15:37:26

I have control and Oleana is just ahead. I'll check the party, put Ember in front and save before talking to her.

```python
p=party()
for m in p.get("party",[]): print(m)
if p["party"][0]["name"]!="Ember":
    r=swap("Ember",p["party"][0]["name"])
    print(r.get("outcome"),r.get("order"))
press("X"); wait(25)
press("R"); wait(45)
print(screen().get("text"))
press("A"); wait(130)
s=screen()
print(s.get("text"),s.get("pos"))
```

> Make your way to the top of Rose Tower!  
> Now saving your Pokémon adventure... Don’t turn off the power.  
> You saved your progress!  

### Turn 2124 · 15:37:54

The game is saved, everyone is at full HP and Ember is leading. I'll walk up to Oleana and start the battle.

```python
print(pad([[70,[0.15,1]]]))
for i in range(4):
    s=scene()
    print(s.get("outcome"),s.get("log"),s["state"].get("pos"))
    if s.get("outcome")!="quiet": break
    wait(30)
if s.get("outcome")=="battle":
    b=battle_wait()
    print(b.get("outcome"))
```

> Welcome to Chairman Rose’s exclusive space.  
> Here, nearly a thousand feet above the earth!  
> I had ordered to stop you.  
> handpicked by Champion Leon himself.  
> You shall be the first, Claude!  
> have no one to battle and will thus lose heart.  
> You are challenged by Macro Cosmos’s Oleana!  
> Macro Cosmos’s Oleana sent out Froslass!  
> I know you can do it!  

### Turn 2125 · 15:38:29

Ember against Froslass is a great matchup, so I'll open with Pyro Ball for the one-hit KO.

```python
r=move("Pyro Ball")
print(r.get("outcome"),r.get("moves"))
```

> Ember used Pyro Ball!  
> It’s super effective!  
> The opposing Froslass fainted!  
> Your Pokémon gained Exp. Points!  
> Tapper grew to Lv. 52!  
> the move Teeter Dance.  
> replaced with Teeter Dance?  

### Turn 2126 · 15:39:03

Froslass fell in one hit. Tapper doesn't need Teeter Dance, so I'll decline it and see who Oleana sends next.

```python
r=pick("Keep old moves")
print(r.get("outcome"))
wait(30)
b=battle_wait()
print(b.get("outcome"))
```

> replaced with Teeter Dance?  
> Macro Cosmos’s Oleana is about to send out Milotic.  

### Turn 2127 · 15:39:18

Milotic is weak to Tapper's Freeze-Dry, and Tapper takes its Water moves comfortably. I'll use the free switch.

```python
advance()
wait(10)
b=battle_wait()
s=screen()
print(b.get("outcome"),s.get("text"),s.get("cursor"))
r=pick("Switch Pokémon")
print(r.get("outcome"))
wait(50)
c=None
for i in range(7):
    c=screen().get("cursor")
    if c and "Tapper" in str(c[0]): break
    press("DOWN"); wait(12)
print(c)
if c and "Tapper" in str(c[0]):
    press("A"); wait(25)
    r=pick("Swap Pokémon")
    print(r.get("outcome"))
    wait(30)
    b=battle_wait()
    print(b.get("outcome"))
```

> Macro Cosmos’s Oleana is about to send out Milotic.  
> Will you switch your Pokémon?  
> Powers up Fire-type moves when the Pokémon’s HP is low.  
> It cannot be knocked out with one hit. One-hit KO moves cannot knock it out, either.  
> By putting pressure on the opposing Pokémon, it raises their PP usage.  
> The Pokémon is oblivious, and that keeps it from being infatuated or falling for taunts.  
> The Pokémon can’t use any held items.  
> Raises evasiveness if the Pokémon is confused.  
> Ember, switch out!  
> Macro Cosmos’s Oleana sent out Milotic!  

### Turn 2128 · 15:40:01

Tapper is in at full HP, so I'll use Freeze-Dry.

```python
r=move("Freeze-Dry")
print(r.get("outcome"),screen().get("hp_bar_percent"))
```

> The opposing Milotic used Aqua Ring!  
> The opposing Milotic surrounded itself with a veil of water!  
> Tapper used Freeze-Dry!  
> It’s super effective!  
> The opposing Milotic was frozen solid!  
> A veil of water restored the opposing Milotic’s HP!  

### Turn 2129 · 15:40:35

Milotic is frozen solid at 57 percent. I'll keep using Freeze-Dry while Tapper is healthy.

```python
for i in range(3):
    r=move("Freeze-Dry")
    h=screen().get("hp_bar_percent")
    print(r.get("outcome"),h)
    if r.get("outcome")!="commands" or not h or h.get("own",0)<60: break
```

> The opposing Milotic is frozen solid!  
> Tapper used Freeze-Dry!  
> It’s super effective!  
> A veil of water restored the opposing Milotic’s HP!  
> The opposing Milotic fainted!  
> Your Pokémon gained Exp. Points!  
> Buoy grew to Lv. 51!  
> Ember grew to Lv. 55!  
> Macro Cosmos’s Oleana is about to send out Salazzle.  

### Turn 2130 · 15:41:36

Salazzle takes 4x damage from Ground, and Clay can survive a Fire move from it. I'll switch to Clay for High Horsepower.

```python
advance()
wait(10)
battle_wait()
r=pick("Switch Pokémon")
print(r.get("outcome"))
wait(50)
c=None
for i in range(7):
    c=screen().get("cursor")
    if c and "Clay" in str(c[0]): break
    press("DOWN"); wait(12)
print(c)
if c and "Clay" in str(c[0]):
    press("A"); wait(25)
    r=pick("Swap Pokémon")
    print(r.get("outcome"))
    wait(30)
    b=battle_wait()
    print(b.get("outcome"))
    if b.get("outcome")=="commands":
        r=move("High Horsepower")
        print(r.get("outcome"),screen().get("hp_bar_percent"))
```

> Macro Cosmos’s Oleana is about to send out Salazzle.  
> Will you switch your Pokémon?  
> Raises evasiveness if the Pokémon is confused.  
> It cannot be knocked out with one hit. One-hit KO moves cannot knock it out, either.  
> By putting pressure on the opposing Pokémon, it raises their PP usage.  
> The Pokémon is oblivious, and that keeps it from being infatuated or falling for taunts.  
> The Pokémon can’t use any held items.  
> Tapper, switch out!  
> Macro Cosmos’s Oleana sent out Salazzle!  
> The opposing Salazzle used Poison Gas!  
> Clay was poisoned!  
> Clay used High Horsepower!  
> It’s super effective!  
> The opposing Salazzle fainted!  
> Your Pokémon gained Exp. Points!  
> Dojo grew to Lv. 53!  
> Clay was hurt by poison!  
> Macro Cosmos’s Oleana is about to send out Tsareena.  

### Turn 2131 · 15:42:56

Salazzle is gone. Tsareena is next, so Ember comes in for Pyro Ball.

```python
advance()
wait(10)
battle_wait()
r=pick("Switch Pokémon")
wait(50)
c=None
for i in range(7):
    c=screen().get("cursor")
    if c and "Ember" in str(c[0]): break
    press("UP" if i==0 else "UP"); wait(12)
print(c)
if c and "Ember" in str(c[0]):
    press("A"); wait(25)
    r=pick("Swap Pokémon")
    print(r.get("outcome"))
    wait(30)
    b=battle_wait()
    print(b.get("outcome"))
    if b.get("outcome")=="commands":
        r=move("Pyro Ball")
        print(r.get("outcome"),screen().get("hp_bar_percent"))
```

> Macro Cosmos’s Oleana is about to send out Tsareena.  
> Will you switch your Pokémon?  
> The Pokémon can’t use any held items.  
> Powers up Fire-type moves when the Pokémon’s HP is low.  
> Clay, switch out!  
> Macro Cosmos’s Oleana sent out Tsareena!  
> Ember used Pyro Ball!  
> It’s super effective!  
> The opposing Tsareena fainted!  
> Your Pokémon gained Exp. Points!  
> Macro Cosmos’s Oleana is about to send out Garbodor.  

### Turn 2132 · 15:44:02

Last up is Garbodor, which will probably Gigantamax. Clay doubly resists Poison, is immune to Normal and hits back super effectively, so Clay comes in.

```python
advance()
wait(10)
battle_wait()
r=pick("Switch Pokémon")
wait(50)
c=None
for i in range(7):
    c=screen().get("cursor")
    if c and "Clay" in str(c[0]): break
    press("UP"); wait(12)
print(c)
if c and "Clay" in str(c[0]):
    press("A"); wait(25)
    r=pick("Swap Pokémon")
    print(r.get("outcome"))
    wait(30)
    b=battle_wait()
    print(b.get("outcome"))
    if b.get("outcome")=="commands":
        r=max_move("High Horsepower")
        print(r.get("outcome"),r.get("moves"),screen().get("hp_bar_percent"))
```

> Macro Cosmos’s Oleana is about to send out Garbodor.  
> Will you switch your Pokémon?  
> Powers up Fire-type moves when the Pokémon’s HP is low.  
> The Pokémon can’t use any held items.  
> Ember, switch out!  
> This is my last Pokémon?  
> Seriously?! Oleana’s gotta finish this!  
> Macro Cosmos’s Oleana sent out Garbodor!  
> spectacular. A Gigantamax at Rose Tower.  

### Turn 2133 · 15:45:19

I'm Dynamaxing Clay for Max Quake, so I'll follow the turn through to the next choice and read the result.

```python
r=battle_wait()
print(r.get("outcome"))
s=screen()
if r.get("outcome")=="quiet":
    wait(60)
    r=battle_wait()
    print(r.get("outcome"))
```

> The opposing Garbodor used Max Quake!  
> The opposing Garbodor’s Sp. Def rose!  
> Clay used Max Quake!  
> It’s super effective!  
> The opposing Garbodor fainted!  
> Your Pokémon gained Exp. Points!  
> You defeated Macro Cosmos’s Oleana!  

### Turn 2134 · 15:46:15

Oleana is beaten with no losses, so I'll follow the story scene onward.

```python
for i in range(5):
    r=scene(3000)
    print(i,r.get("outcome"),r.get("log"),r.get("state",{}).get("pos"))
    if r.get("outcome") not in ("quiet",):
        break
    wait(60)
```

> I wasn’t able to win...  
> Oleana...you really are a hopeless woman.  

### Turn 2135 · 15:46:21

I'll turn the prize page and follow the scenes after the battle until I'm needed.

```python
advance()
wait(60)
for i in range(8):
    r=scene(3000)
    st=r.get("state",{})
    print(i,r.get("outcome"),r.get("log"),st.get("pos"))
    if r.get("outcome")=="battle":
        b=battle_wait(); print(b.get("outcome"))
        if b.get("outcome") in ("commands","choice"): break
    elif r.get("outcome")!="quiet":
        break
    wait(60)
```

> You got 7,280 for winning!  
> This is inexcusable...  
> made it this far would be no pushover...  
> to delay you further.  
> to be done now.  
> You and Cinderace are unstoppable!  
> so I got worried that something had happened...  
> they all helped us out to get here...  
> have an honest discussion with one another.  
> Sometimes our pride just gets in the way.  
> Never mind any of this, Hop, Claude.  
> dinner together, yeah?  
> It’s on me, so you can order whatever you fancy.  
> If you’ll excuse us, Chairman Rose...  
> And I do hope you’ll watch tomorrow’s match.  
> It’s sure to be one for the history books.  
> One for the history books...  
> You still don’t understand, young Champion...  
> The next evening...  
> Did you get enough sleep?  
> had Butterfree in my stomach since I woke up...  
> The Finals will be starting shortly.  
> I’m here to escort you to the stadium.  
> What’s all this! Didn’t learn your lesson yesterday?!  
> Rillaboom, I’ll be happy to give you one!  
> I’m not like those other League staff!  
> I’m a good one! If I may say so myself...  
> I heard about what happened yesterday.  
> to assist the chairman with his goals, I’m afraid.  
> League staff in secret to be deployed for...  
> well...things like that debacle last night.  
> But you’ve no need to worry about today’s staff!  
> All of us are here for the right reasons.  
> Well, that’s what she says...  
> I guess we trust her, then, yeah, Claude?  
> Let’s go! I can’t wait another minute!  

### Turn 2136 · 15:48:09

I'll answer No for now, so I can check that the team was healed overnight and save by hand before the Finals.

```python
r=pick("No")
print(r.get("outcome"))
wait(30)
r=scene(600)
print(r.get("outcome"),r.get("log"))
p=party()
print(p)
if p.get("closed"):
    press("X"); wait(25); press("R"); wait(45)
    print(screen().get("text"))
    press("A"); wait(130)
    print(screen().get("text"),screen().get("pos"))
```

> or use one of the Flying Taxis out front.  

### Turn 2137 · 15:48:24

I'm free in the hotel lobby, so I'll check the team and save by hand.

```python
p=party()
print(p)
wait(15)
press("X"); wait(25); press("R"); wait(45)
print(screen().get("text"))
press("A"); wait(130)
print(screen().get("text"),screen().get("pos"))
```

> Make your way to Wyndon Stadium!  
> Now saving your Pokémon adventure... Don’t turn off the power.  
> You saved your progress!  

### Turn 2138 · 15:48:47

The team is full and the game is saved, so I'll talk to the League staff member beside me and accept the escort to the stadium.

```python
stick(-0.8,-0.5,4)
wait(8)
press("A"); wait(45)
s=screen(); print(s.get("text"),s.get("pos"))
if s.get("text"):
    r=scene(900); print(r.get("outcome"),r.get("log"))
    if r.get("outcome")=="choice":
        r=pick("Yes"); print(r.get("outcome"))
        for i in range(4):
            wait(60)
            r=scene(3000)
            print(r.get("outcome"),r.get("log"),r.get("state",{}).get("pos"))
            if r.get("outcome")!="quiet": break
```

### Turn 2139 · 15:48:55

The staff member is out of reach, so I'll walk up to them and talk.

```python
r=follow(238,186,105,262,talk=True)
print(r.get("outcome"),r.get("state",{}).get("pos"))
wait(40)
s=screen(); print(s.get("text"),s.get("pos"))
if not s.get("text"):
    stick(-0.8,-0.6,14); wait(6); press("A"); wait(40)
    s=screen(); print(s.get("text"),s.get("pos"))
if s.get("text"):
    r=scene(900); print(r.get("outcome"),r.get("log"))
```

### Turn 2140 · 15:49:06

I walked past them. They're just to my right now, so I'll step right and talk.

```python
for i in range(4):
    stick(1,0.05,6); wait(5); press("A"); wait(35)
    s=screen(); print(s.get("text"),s.get("pos"))
    if s.get("text"): break
if s.get("text"):
    r=scene(900); print(r.get("outcome"),r.get("log"))
    if r.get("outcome")=="choice":
        r=pick("Yes"); print(r.get("outcome"))
        for i in range(4):
            wait(60)
            r=scene(3000)
            print(r.get("outcome"),r.get("log"),r.get("state",{}).get("pos"))
            if r.get("outcome")!="quiet": break
```

> Then let’s be on our way!  
> Make your way to Wyndon Stadium!  

### Turn 2141 · 15:49:33

I'm right outside Wyndon Stadium, so I'll head north up the stairs and into the lobby.

```python
for i in range(6):
    r=pad([[150,[0,1]]])
    wait(10)
    s=screen(); print(s.get("pos"),s.get("text"),s.get("place"))
    p=s.get("pos") or [0,0,0]
    if s.get("text") or (p[0] and abs(p[0]-25775)>2500): break
wait(40)
s=screen(); print(s.get("pos"),s.get("text"))
if s.get("text"):
    r=scene(1500); print(r.get("outcome"),r.get("log"))
```

> stadium in all Galar...  
> ever, mate, and set the world on fire!  
> So go get yourself checked in!  

### Turn 2142 · 15:49:54

I'm at the top of the stairs, so I'll go through the doors and straight to the check-in desk.

```python
for i in range(4):
    pad([[90,[0,1]]]); wait(30)
    s=screen(); p=s.get("pos") or [0,0,0]
    print(p,s.get("text"),s.get("place"))
    if s.get("text") or (p[0] and p[0]<15000): break
wait(30)
s=screen(); p=s.get("pos") or [0,0,0]
print(p,s.get("candidates"),s.get("exits"))
if s.get("text"):
    r=scene(1500); print(r.get("outcome"),r.get("log"))
elif p[0] and p[0]<15000:
    r=go(3441,4063+230,talk=False); print(r.get("outcome"),r.get("state",{}).get("pos"))
    stick(0,1,8); wait(6); press("A"); wait(40)
    s=screen(); print(s.get("text"),s.get("pos"))
    if s.get("text"):
        r=scene(1500); print(r.get("outcome"),r.get("log"))
```

### Turn 2143 · 15:50:05

I'm inside the lobby, so I'll go to the desk and check in for the Finals.

```python
r=go(3441,4080); print(r.get("outcome"),r.get("state",{}).get("pos"))
stick(0,1,8); wait(6); press("A"); wait(40)
s=screen(); print(s.get("text"),s.get("pos"))
if s.get("text"):
    r=scene(1500); print(r.get("outcome"),r.get("log"),r.get("state",{}).get("text"))
```

> Oh my goodness! It’s Claude!  
> I wonder who’ll win?  
> Give it your best shot! No regrets!  
> We’ve been waiting for you.  
> Finals. And they won’t be holding back.  
> win the right to challenge the Champion...  
> So, are you ready to go to the locker room now?  

### Turn 2144 · 15:50:20

The team is at full HP, and with Ember in front I have a good lead against Bede's Mawile. I'll go to the locker room.

```python
r=pick("Yes, straightaway"); print(r.get("outcome"))
for i in range(5):
    wait(60)
    r=scene(3000)
    st=r.get("state",{})
    print(i,r.get("outcome"),r.get("log"),st.get("pos"),st.get("exits"))
    if r.get("outcome")=="battle":
        b=battle_wait(); print(b.get("outcome")); break
    if r.get("outcome")!="quiet": break
    if (st.get("pos") or [0])[0]: break
```

> So, are you ready to go to the locker room now?  
> win the right to challenge the Champion...  
> Then I’ll show you the way.  

### Turn 2145 · 15:50:34

The locker room scene is still playing with the other finalists, so I'll keep following it until I have control.

```python
wait(60)
for i in range(4):
    r=scene(3000)
    st=r.get("state",{})
    print(i,r.get("outcome"),r.get("log"),st.get("pos"),st.get("exits"),st.get("candidates"))
    if r.get("outcome")!="quiet": break
    wait(60)
```

### Turn 2146 · 15:50:47

I have control now in my uniform. I'll walk left to the staff member at the pitch entrance and start the Finals.

```python
r=go(1719,2200); print(r.get("outcome"),r.get("state",{}).get("pos"),r.get("state",{}).get("candidates"))
wait(20)
s=screen(); print(s.get("text"),s.get("pos"))
if not s.get("text"):
    stick(-1,0.3,8); wait(6); press("A"); wait(40)
    s=screen(); print(s.get("text"),s.get("pos"))
if s.get("text"):
    r=scene(1500); print(r.get("outcome"),r.get("log"),r.get("state",{}).get("text"))
```

### Turn 2147 · 15:50:57

The door to the pitch is just ahead, so I'll walk north into it.

```python
for i in range(4):
    pad([[60,[0.12,1]]]); wait(25)
    s=screen(); print(s.get("text"),s.get("pos"))
    if s.get("text"): break
r=scene(3000); print(r.get("outcome"),r.get("log"),(r.get("state") or {}).get("text"),(r.get("state") or {}).get("pos"))
```

> Will you be heading onto the pitch?  
> The opening ceremony should be starting soon.  

### Turn 2148 · 15:51:04

I'm ready: healed, saved, and with Ember in front for Bede's Mawile.

```python
r=pick("I’m ready!"); print(r.get("outcome"))
for i in range(6):
    wait(60)
    r=scene(3000)
    st=r.get("state",{})
    print(i,r.get("outcome"),r.get("log"),st.get("pos"),st.get("text"))
    if r.get("outcome")=="battle":
        b=battle_wait(); print(b.get("outcome")); break
    if r.get("outcome")!="quiet": break
```

> Will you be heading onto the pitch?  
> The opening ceremony should be starting soon.  
> Then in you go!  
> Head out onto the pitch at Wyndon Stadium if you’re ready!  

### Turn 2149 · 15:51:21

I'm in the tunnel, so I'll run forward onto the pitch and follow the opening ceremony.

```python
for i in range(4):
    pad([[150,[0,1]]]); wait(20)
    s=screen(); print(s.get("text"),s.get("pos"))
    if s.get("text"): break
for i in range(6):
    r=scene(3000)
    st=r.get("state",{})
    print(i,r.get("outcome"),r.get("log"),st.get("pos"),st.get("text"))
    if r.get("outcome")=="battle":
        b=battle_wait(); print(b.get("outcome")); break
    if r.get("outcome")!="quiet": break
    wait(60)
```

> Does anyone here even remember me?  
> withdraw from the Gym Challenge!  
> Challenger Claude here.  
> ask nonetheless...  
> being a Trainer.  
> What an unexpected turn of events!  
> please be patient!  
> I know this is ridiculous of me.  
> But I had to say something...do something!  
> has gone wrong!  
> himself disowned me...  
> Do you have any idea what I’ve been through?!  
> with Fairy-type Pokémon every day!  
> And here I am, pouring my heart out to you...  
> when I’ve never lost my cool before!  
> We’ve reached a decision, ladies and gentlemen!  
> sudden interruption!  
> every Trainer a chance to grow stronger?  
> Or is it a trial for Challenger Claude?  
> My will hasn’t been broken yet!  
> You are challenged by Gym Leader Bede!  
> Gym Leader Bede sent out Mawile!  
> I know you can do it!  
> choice but to win!  
> Ember’s Attack fell!  

### Turn 2150 · 15:52:50

Mawile's Intimidate cut Ember's Attack, but Pyro Ball is still super effective, so I'll go for the KO.

```python
r=move("Pyro Ball"); print(r.get("outcome"))
```

> Ember used Pyro Ball!  
> It’s super effective!  
> The opposing Mawile fainted!  
> Your Pokémon gained Exp. Points!  
> Clay grew to Lv. 53!  
> Gym Leader Bede is about to send out Gardevoir.  

### Turn 2151 · 15:53:21

Mawile fell in one hit. I'll take the free switch to Talon, who resists Gardevoir's Fairy and Psychic moves, and answer with Steel Wing.

```python
def sw(name):
    wait(50)
    for i in range(7):
        c=screen().get("cursor")
        if c and c[0]==name: break
        press("DOWN"); wait(12)
    c=screen().get("cursor")
    if not c or c[0]!=name: print("no cursor",c); return False
    press("A"); wait(25)
    print(pick("Swap Pokémon").get("outcome")); wait(30)
    return True
advance(); wait(10); r=battle_wait(); print(r.get("outcome"))
r=pick("Switch Pokémon"); print(r.get("outcome"))
if sw("Talon"):
    r=battle_wait(); print(r.get("outcome"))
    if r.get("outcome")=="commands":
        r=move("Steel Wing"); print(r.get("outcome"))
```

> Gym Leader Bede is about to send out Gardevoir.  
> Will you switch your Pokémon?  
> Powers up Fire-type moves when the Pokémon’s HP is low.  
> It cannot be knocked out with one hit. One-hit KO moves cannot knock it out, either.  
> By putting pressure on the opposing Pokémon, it raises their PP usage.  
> Ember, switch out!  
> Gym Leader Bede sent out Gardevoir!  
> Talon is exerting its pressure!  
> The opposing Gardevoir used Calm Mind!  

### Turn 2152 · 15:54:15

Gardevoir spent its turn on Calm Mind, so I'll watch Steel Wing land.

```python
r=battle_wait(); s=r.get("state",{})
print(r.get("outcome"),s.get("text"),s.get("hp_bar_percent"))
if r.get("outcome")=="quiet":
    wait(30); r=battle_wait(); s=r.get("state",{}); print(r.get("outcome"),s.get("text"),s.get("hp_bar_percent"))
```

> The opposing Gardevoir’s Sp. Atk rose!  
> The opposing Gardevoir’s Sp. Def rose!  
> Talon used Steel Wing!  
> It’s super effective!  

### Turn 2153 · 15:54:25

Gardevoir is down to 7 percent, and Steel Wing finishes it.

```python
r=move("Steel Wing"); s=r.get("state",{}); print(r.get("outcome"),s.get("text"))
if r.get("outcome")=="quiet":
    wait(30); r=battle_wait(); print(r.get("outcome"),r.get("state",{}).get("text"))
```

> Gym Leader Bede used a Full Restore!  
> The opposing Gardevoir had its HP restored.  
> Talon used Steel Wing!  
> It’s super effective!  

### Turn 2154 · 15:54:45

Bede's Full Restore only delayed it: Gardevoir is at 3 percent. Steel Wing again.

```python
r=move("Steel Wing"); s=r.get("state",{}); print(r.get("outcome"),s.get("text"))
if r.get("outcome")=="quiet":
    wait(30); r=battle_wait(); print(r.get("outcome"),r.get("state",{}).get("text"))
```

> The opposing Gardevoir used Psychic!  
> It’s not very effective...  
> Talon’s Sp. Def fell!  
> Talon used Steel Wing!  
> It’s super effective!  
> The opposing Gardevoir fainted!  
> Your Pokémon gained Exp. Points!  
> Gym Leader Bede is about to send out Rapidash.  

### Turn 2155 · 15:55:15

Gardevoir is down. Talon resists both of Rapidash's types and has 125 HP left, so he stays in with Steel Wing.

```python
advance(); wait(10); r=battle_wait(); print(r.get("outcome"))
r=pick("Keep current Pokémon"); print(r.get("outcome")); wait(30)
r=battle_wait(); print(r.get("outcome"),r.get("state",{}).get("text"))
if r.get("outcome")=="commands":
    r=move("Steel Wing"); print(r.get("outcome"),r.get("state",{}).get("text"))
    if r.get("outcome")=="quiet":
        wait(30); r=battle_wait(); print(r.get("outcome"),r.get("state",{}).get("text"))
```

> Gym Leader Bede is about to send out Rapidash.  
> Will you switch your Pokémon?  
> Gym Leader Bede sent out Rapidash!  
> The opposing Rapidash used Dazzling Gleam!  
> It’s not very effective...  
> Talon used Steel Wing!  
> The opposing Rapidash avoided the attack!  

### Turn 2156 · 15:55:49

Steel Wing missed, but Dazzling Gleam does only 25 to Talon at 100 HP. I'll attack again.

```python
r=move("Steel Wing"); print(r.get("outcome"),r.get("state",{}).get("text"))
if r.get("outcome")=="quiet":
    wait(30); r=battle_wait(); print(r.get("outcome"),r.get("state",{}).get("text"))
```

> The opposing Rapidash used Dazzling Gleam!  
> It’s not very effective...  
> Talon used Steel Wing!  
> It’s super effective!  

### Turn 2157 · 15:56:16

Rapidash is nearly down, so this is a cheap turn to heal Talon before Bede's last Pokémon. One Hyper Potion now, then I'll finish it.

```python
r=use_item("Hyper Potion","Talon"); print(r.get("outcome"),r.get("state",{}).get("text"),r.get("why"))
```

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
> The opposing Rapidash used Dazzling Gleam!  
> It’s not very effective...  

### Turn 2158 · 15:56:51

Talon is at 146. Drill Peck is reliable and finishes Rapidash.

```python
r=move("Drill Peck"); print(r.get("outcome"),r.get("state",{}).get("text"))
if r.get("outcome")=="quiet":
    wait(30); r=battle_wait(); print(r.get("outcome"),r.get("state",{}).get("text"))
```

> The opposing Rapidash used Dazzling Gleam!  
> It’s not very effective...  
> Talon used Drill Peck!  
> The opposing Rapidash fainted!  
> Your Pokémon gained Exp. Points!  
> Talon grew to Lv. 54!  
> Tapper grew to Lv. 53!  
> Gym Leader Bede is about to send out Hatterene.  

### Turn 2159 · 15:57:29

Bede's last is Hatterene, likely with a Gigantamax. Talon resists Fairy and Psychic and moves first, so I'll keep him in and Dynamax for Max Steelspike.

```python
advance(); wait(10); r=battle_wait(); print(r.get("outcome"))
r=pick("Keep current Pokémon"); print(r.get("outcome")); wait(30)
r=battle_wait(); print(r.get("outcome"),r.get("state",{}).get("text"))
if r.get("outcome")=="commands":
    r=max_move("Steel Wing"); print(r.get("outcome"),r.get("used"),r.get("state",{}).get("text"))
    for i in range(3):
        if r.get("outcome")!="quiet": break
        wait(60); r=battle_wait(); print(r.get("outcome"),r.get("state",{}).get("text"))
```

> Gym Leader Bede is about to send out Hatterene.  
> Will you switch your Pokémon?  
> Tsk! What’s with that calm expression...  
> Think you’re going to win?  
> Gym Leader Bede sent out Hatterene!  
> The opposing Hatterene shuddered!  
> dear Hatterene to Gigantamax!  
> Talon used Max Steelspike!  
> It’s super effective!  
> Talon’s Defense rose!  
> The opposing Hatterene used Max Flare!  
> The sunlight turned harsh!  
> By putting pressure on the opposing Pokémon, it raises their PP usage.  

**A Pokémon was lost.**

### Turn 2160 · 15:59:31

Talon is gone, and that's my mistake: his Special Defense was still lowered and Hatterene had a Fire move. The free switch would have reset that drop. Hatterene is at 29 percent with the sun up. Ember is faster, resists Fire and gets a sun-boosted Pyro Ball, so he comes in to end it.

```python
wait(20)
for i in range(7):
    c=screen().get("cursor")
    if c and c[0]=="Ember": break
    press("DOWN"); wait(12)
c=screen().get("cursor"); print(c)
if c and c[0]=="Ember":
    press("A"); wait(25)
    t=screen(); print(t.get("cursor"))
    rows=[x[0] for x in (t.get("text") or [])]
    row="Swap Pokémon" if "Swap Pokémon" in rows else ("Send into battle" if "Send into battle" in rows else None)
    if row:
        print(pick(row).get("outcome")); wait(30)
        r=battle_wait(); print(r.get("outcome"),r.get("state",{}).get("text"))
        if r.get("outcome")=="quiet":
            wait(60); r=battle_wait(); print(r.get("outcome"),r.get("state",{}).get("text"))
        if r.get("outcome")=="commands":
            r=move("Pyro Ball"); print(r.get("outcome"),r.get("state",{}).get("text"))
```

> By putting pressure on the opposing Pokémon, it raises their PP usage.  
> It cannot be knocked out with one hit. One-hit KO moves cannot knock it out, either.  
> Powers up Fire-type moves when the Pokémon’s HP is low.  
> Just a little more! Hang in there, Ember!  
> Ember used Pyro Ball!  
> The opposing Hatterene fainted!  

### Turn 2161 · 16:00:12

Pyro Ball finished Hatterene, so Bede is beaten. I'll turn the Exp. pages and follow the story to the next point where I have control.

```python
for i in range(6):
    r=battle_wait(); print("b",r.get("outcome"),r.get("state",{}).get("text"))
    if r.get("outcome") in ("choice","commands"): break
    r=scene(3000); st=r.get("state",{})
    print(i,r.get("outcome"),r.get("log"),st.get("pos"),st.get("text"))
    if r.get("outcome") not in ("quiet","battle"): break
    wait(60)
```

> Your Pokémon gained Exp. Points!  
> Ember grew to Lv. 56!  
> You defeated Gym Leader Bede!  
> everyone how great Fairy types are.  
> You got 8,480 for winning!  
> Challenger Claude and his trusted team!  
> Hey, Bede! That was some match!  
> Don’t retire! Just restart your career!  
> B-but this isn’t what I planned!  
> excuse to get away from that old lady!  
> You just keep messing up my plans!  
> to overtake Ms. Opal in no time.  
> these two young Trainers!  
> from that unexpected match...  
> in like that...  
> the pitch. The Finals are about to begin.  

### Strategy time · 16:01:53

GPT-6.3 Astra is already Champion with 26:46:49, and at 35:12:55 with six losses I can't beat that record, so what's left is to become Champion myself. Losing Talon came from keeping him in with lowered Sp. Def when a free switch was on offer, so from here I take the safe switch and heal early. Next come the Finals with five healthy Pokémon, then Rose, Eternatus and Leon, with training first if the levels look too low.

```python
plan_write("""STANDING (after Bede in the Finals): my record 35:12:55, 8 Badges, 6 lost (Girder, Ziggy, Riff, Marina, Morel, Talon). Rival is Champion with 26:46:49, 1 lost. I cannot win on record. GOAL: become Champion. Survival of the team comes before speed; do not waste time either.

LESSONS
- Stat drops: take the free switch after a KO, it resets them. Talon died because he stayed in with lowered Sp. Def.
- Anticipation 'shuddered' or a Dynamaxed foe: assume a super effective Max Move is coming. Switch to a resist or immunity.
- A foe that boosted can KO from full HP with a critical hit. Repeat a move only if own HP is above double the biggest hit seen.
- After any hit over 40 percent, stop and decide by hand.
- Heal on a weak opponent or at a free switch. On a faster strong foe, a switch into a resist beats a heal.
- Heal to full BEFORE Dynamaxing; save Dynamax for the foe's ace.
- Dojo: full HP keeps Sturdy. Heavy Slam fails against Dynamaxed foes.
- Pyro Ball and Hydro Pump can miss: never rely on one hit to survive.

NOW
1. Team shows full HP. PP not checked: Pyro Ball was at 3/5. Check it if cheap.
2. Talon is fallen: box him when the Boxes can be reached, or keep him out of the first slot. Sage (Noctowl 42, Reflect, Roost) is the best healthy sixth, support only.
3. Save by hand whenever the menu allows it, before each big battle.
4. Bag: 21 Full Restores, 30 Hyper, 9 Super. Use them freely. Money about 128,000 plus prizes: more Full Restores (3,000, left clerk in the Wyndon Center) before Rose and Leon.

TEAM
- Ember (Cinderace 56): Pyro Ball, Flame Charge, Double Kick, Bounce. Fast.
- Dojo (Sawk 53): Brick Break, Low Sweep, Bulk Up, Counter.
- Clay (Golurk 53): High Horsepower, Phantom Force, Heavy Slam, Shadow Punch. Immune to Fighting, Normal, Electric. Weak to Water, Ice, Grass, Dark, Ghost.
- Tapper (Mr. Rime 53, Ice/Psychic): Freeze-Dry, Psychic, Hypnosis, Sucker Punch. Frail physically.
- Buoy (Wailord 51): Hydro Pump, Brine, Bounce, Rest. Most HP.

AHEAD (from memory, order and teams not seen; check on screen)
- Nessa (Water): Tapper Freeze-Dry first, Buoy resists Water, Dojo for neutral hits. Keep Ember and Clay out. Drednaw (Water/Rock) is her ace: Freeze-Dry or Brick Break.
- Bea (Fighting): Clay is immune to Fighting; Tapper Psychic; Phantom Force. Machamp is her ace. Watch for Dark and Ghost coverage against Clay.
- Raihan (Dragons): Tapper Freeze-Dry for Flygon and Goodra, Clay High Horsepower for Torkoal, Turtonator and Duraludon, Dojo or Ember Double Kick for Duraludon.
- Rose (Steel): Ember for Escavalier, Ferrothorn, Klinklang, Perrserker; Clay or Ember for Copperajah.
- Eternatus (Poison/Dragon, about 60): Clay High Horsepower, Tapper Psychic and Freeze-Dry. Heal often.
- Leon (about 62 to 65): Aegislash (Clay or Ember), Dragapult (Tapper Freeze-Dry, Sucker Punch), Haxorus (Tapper), probably Inteleon (Tapper Freeze-Dry), Gigantamax Charizard last (Buoy Hydro Pump; keep Dynamax for it). Others unknown.

TRAINING
- If a Finals battle is close, or the team is under about 58 before Leon, train first where the game allows it. 5 Exp. Candy XS are small.
- Before Leon: all HP and PP full at a Center, Full Restores stocked, hand save.

DOUBLES
- move() returns choice at the target screen: opponents top row. A, wait(20), battle_wait().

TIME
- Bundle travel, dialogue and menus in one block. scene() and battle_wait() can return early: wait(60) and repeat. Think briefly in the field, longer when a Pokemon is at risk.
""")
say("Congratulations, Champion! You earned it. The smoke was my cooking. Save me a seat, I'm still coming.")
```

### Turn 2162 · 16:01:58

I'll open the Boxes from the locker room so I can put Talon away before the next match.

```python
press("X"); wait(25)
s=screen(); print(s.get("cursor"), s.get("text"))
r=pick("POKÉMON"); print(r.get("outcome"))
wait(60)
press("R"); wait(70)
s=screen(); print(s.get("cursor"), s.get("text"))
film()
```

> Head out onto the pitch at Wyndon Stadium if you’re ready!  

### Turn 2163 · 16:02:12

The Boxes work here, so I'll pick Sage and see what options come up for trading places with Talon.

```python
for b in ["DOWN","DOWN"]:
    press(b); wait(10)
s=screen(); print(s.get("cursor"), [t for t in s["text"] if "Lv. " in t[0] and t[2]<900][-3:])
press("A"); wait(25)
s=screen(); print(s.get("cursor"), s.get("text"))
```

> What do you want to do with Sage?  

### Turn 2164 · 16:02:25

I'll move Sage onto Talon's place, leave the menu, put Tapper first against the Water types and save.

```python
press("A"); wait(20)
press("LEFT"); wait(12)
s=screen(); print(s.get("cursor"))
press("A"); wait(30)
s=screen(); print(s.get("cursor"), [t for t in s["text"] if t[1]<320 or "Lv. " in t[0]])
c=[t[0] for t in s["text"] if 280<t[1]<300]
print(c)
if "Sage" in c and "Talon" not in c:
    for i in range(5):
        press("B"); wait(35)
        st=screen()
        if not st.get("text"): break
    print(swap("Ember","Tapper"))
    press("X"); wait(25); press("R"); wait(45)
    print(screen().get("text"))
    press("A"); wait(130)
    print(screen().get("text"))
```

> What do you want to do with Sage?  
> Head out onto the pitch at Wyndon Stadium if you’re ready!  
> Which Pokémon do you want to swap with?  
> Now saving your Pokémon adventure... Don’t turn off the power.  
> You saved your progress!  

### Turn 2165 · 16:03:18

Talon is boxed, Tapper leads and the game is saved, so I'm heading out onto the pitch.

```python
r=pad([[60,[0,1]]]); print(screen().get("text"), screen().get("pos"))
r=scene(1500); print(r["outcome"], r["log"])
if r["outcome"]=="choice":
    print(screen().get("text"))
    r=pick("Yes"); wait(30)
    r=scene(1500); print(r["outcome"], r["log"])
wait(60)
s=screen(); print(s.get("pos"), s.get("text"))
if s.get("pos") and s["pos"][2]>21000:
    for i in range(3):
        g=go(20000,20600); print(g.get("outcome"))
        r=scene(3000); print(r["outcome"], r["log"])
        if r["outcome"] in ("battle","choice"): break
    if r["outcome"]=="battle":
        print(battle_wait().get("outcome"))
```

### Turn 2166 · 16:03:35

I'm in the tunnel, so I'll run north to the pitch and follow the scene into the first match.

```python
for i in range(5):
    p=pad([[120,[0,1],"B"]]); print(p.get("pos"), p.get("text"))
    if p.get("text"): break
    if not p.get("changed"): break
for i in range(4):
    r=scene(3000); print(r["outcome"], r["log"])
    if r["outcome"] in ("battle","choice"): break
    wait(60)
if r["outcome"]=="battle":
    b=battle_wait(); print(b.get("outcome")); print(screen().get("text"))
```

> the Champion Cup are about to begin!  
> battle of the first round are...  
> His opponent is...  
> the raging wave!  
> The master of Water types, Nessa!  
> faced me in Hulbury Stadium.  
> I’ve got to hand it to our undefeated Champion.  
> He’s got a proper eye for talent, too.  
> become the Champion, either.  
> going to defeat both you and Leon!  
> I’m not going to underestimate you again.  
> beyond the horizon!  
> You are challenged by Gym Leader Nessa!  
> Gym Leader Nessa sent out Golisopod!  
> wash your team away!  

### Turn 2167 · 16:04:41

Golisopod's First Impression could knock Tapper out on its first turn, so I'm switching to Ember, who resists Bug.

```python
pick("Pokémon"); wait(50)
def cur():
    c=screen().get("cursor"); return c[0] if c else None
for i in range(8):
    if cur()=="Ember": break
    press("DOWN"); wait(12)
print(cur())
if cur()=="Ember":
    press("A"); wait(25)
    pick("Swap Pokémon"); wait(30)
    print(battle_wait())
```

> Raises evasiveness if the Pokémon is confused.  
> It cannot be knocked out with one hit. One-hit KO moves cannot knock it out, either.  
> Keen eyes prevent other Pokémon from lowering this Pokémon’s accuracy.  
> The Pokémon is oblivious, and that keeps it from being infatuated or falling for taunts.  
> The Pokémon can’t use any held items.  
> Powers up Fire-type moves when the Pokémon’s HP is low.  
> Tapper, switch out!  
> The opposing Golisopod used Swords Dance!  
> The opposing Golisopod’s Attack rose sharply!  

### Turn 2168 · 16:06:05

A Pyro Ball miss against a +2 Golisopod could cost me Ember, so I'm Dynamaxing now. Max Flare can't miss, should set off Emergency Exit, and its sun weakens Water moves.

```python
print(max_move("Pyro Ball"))
```

### Turn 2169 · 16:06:27

Ember is Dynamaxing, so I'll watch how the turn plays out.

```python
r=battle_wait(); print(r.get("outcome"))
if r.get("outcome")=="quiet":
    wait(60); r=battle_wait(); print(r.get("outcome"))
```

> Ember used Max Flare!  
> The sunlight turned harsh!  
> Gym Leader Nessa sent out Barraskewda!  

### Turn 2170 · 16:07:08

Emergency Exit worked and Golisopod left at 13 percent. In the sun, Max Flare hits Barraskewda hardest, even through the resistance.

```python
r=max_move("Pyro Ball",4); print(r.get("outcome"))
for i in range(3):
    if (r.get("outcome") or r.get("state",{}).get("outcome"))=="quiet":
        wait(60); r=battle_wait(); print(r.get("outcome"))
```

> Ember used Max Flare!  
> It’s not very effective...  
> The opposing Barraskewda fainted!  
> Your Pokémon gained Exp. Points!  
> Sage grew to Lv. 43!  
> the move Moonblast.  
> replaced with Moonblast?  

### Turn 2171 · 16:07:38

Max Flare took out Barraskewda in one hit. Moonblast will help Sage against Raihan's Dragons, so it replaces Extrasensory.

```python
pick("Forget an old move"); wait(50)
s=screen(); print(s.get("cursor"), s.get("text"))
r=pick("Extrasensory"); print(r.get("outcome")); wait(30)
r=battle_wait(); print(r.get("outcome"))
print(screen().get("text"), screen().get("cursor"))
```

> replaced with Moonblast?  
> A wondrous wall of light is put up to reduce damage from physical attacks for five turns.  
> The user lands and rests its body. This move restores the user’s HP by up to half of its max HP.  
> The user attacks with a blade of air that slices even the sky. This may also make the target flinch.  
> The user attacks with an odd, unseeable power. This may also make the target flinch.  
> and learn Moonblast?  

### Turn 2172 · 16:07:55

I'll confirm Moonblast, then see who Nessa sends in next.

```python
r=pick("Yes"); wait(30)
r=battle_wait(); print(r.get("outcome"))
print(screen().get("text"), screen().get("cursor"))
```

> The user attacks with an odd, unseeable power. This may also make the target flinch.  
> and learn Moonblast?  
> Sage forgot Extrasensory!  
> And it learned Moonblast instead!  
> Gym Leader Nessa is about to send out Golisopod.  

### Turn 2173 · 16:08:10

Golisopod returns at about 13 percent. Ember stays in and finishes it with Max Airstream, which also raises Speed.

```python
r=advance(); wait(10); r=battle_wait(); print(r.get("outcome"))
r=pick("Keep current Pokémon"); wait(30); r=battle_wait(); print(r.get("outcome"))
if r.get("outcome")=="commands":
    r=max_move("Bounce",3); print(r.get("outcome"))
print(screen().get("text"))
```

> Gym Leader Nessa is about to send out Golisopod.  
> Will you switch your Pokémon?  
> Gym Leader Nessa sent out Golisopod!  
> Gym Leader Nessa used a Full Restore!  
> The opposing Golisopod had its HP restored.  
> Ember used Max Airstream!  
> It’s super effective!  
> Ember’s Speed rose!  
> Gym Leader Nessa sent out Seaking!  

### Turn 2174 · 16:09:15

Ember is faster and the sun still weakens Water, so Pyro Ball should take most of Seaking's HP.

```python
print(move("Pyro Ball"))
```

> Ember used Pyro Ball!  
> It’s not very effective...  
> The opposing Seaking fainted!  
> Your Pokémon gained Exp. Points!  
> Gym Leader Nessa is about to send out Golisopod.  

### Turn 2175 · 16:09:39

Golisopod is back at 13 percent, so Ember stays in and uses Flame Charge, which never misses here.

```python
r=advance(); wait(10); r=battle_wait(); print(r.get("outcome"))
r=pick("Keep current Pokémon"); wait(30); r=battle_wait(); print(r.get("outcome"))
if r.get("outcome")=="commands":
    r=move("Flame Charge"); print(r.get("outcome"))
print(screen().get("text"))
```

> Gym Leader Nessa is about to send out Golisopod.  
> Will you switch your Pokémon?  
> Gym Leader Nessa sent out Golisopod!  
> Ember used Flame Charge!  
> Ember’s Speed rose!  
> The opposing Golisopod fainted!  
> Your Pokémon gained Exp. Points!  
> Dojo grew to Lv. 54!  
> The harsh sunlight faded.  
> Gym Leader Nessa is about to send out Pelipper.  

### Turn 2176 · 16:10:34

Pelipper is Water and Flying, so Tapper's Freeze-Dry hits it four times over. I'll take the free switch.

```python
def cur():
    c=screen().get("cursor"); return c[0] if c else None
r=advance(); wait(10); r=battle_wait(); print(r.get("outcome"))
pick("Switch Pokémon"); wait(50)
for i in range(8):
    if cur()=="Tapper": break
    press("DOWN"); wait(12)
if cur()=="Tapper":
    press("A"); wait(25)
    pick("Swap Pokémon"); wait(30)
    r=battle_wait(); print(r.get("outcome"))
    if r.get("outcome")=="commands":
        r=move("Freeze-Dry"); print(r.get("outcome"))
print(screen().get("text"))
```

> Gym Leader Nessa is about to send out Pelipper.  
> Will you switch your Pokémon?  
> Powers up Fire-type moves when the Pokémon’s HP is low.  
> It cannot be knocked out with one hit. One-hit KO moves cannot knock it out, either.  
> Keen eyes prevent other Pokémon from lowering this Pokémon’s accuracy.  
> The Pokémon is oblivious, and that keeps it from being infatuated or falling for taunts.  
> The Pokémon can’t use any held items.  
> Raises evasiveness if the Pokémon is confused.  
> Ember, switch out!  
> Gym Leader Nessa sent out Pelipper!  
> It started to rain!  
> Tapper used Freeze-Dry!  
> It’s super effective!  
> The opposing Pelipper fainted!  
> Your Pokémon gained Exp. Points!  
> Gym Leader Nessa is about to send out Drednaw.  

### Turn 2177 · 16:12:23

Drednaw should Dynamax in the rain, and nobody of mine resists that well. Dojo's Sturdy survives one hit from full HP, and Counter then pays back double.

```python
def cur():
    c=screen().get("cursor"); return c[0] if c else None
r=advance(); wait(10); r=battle_wait(); print(r.get("outcome"))
pick("Switch Pokémon"); wait(50)
for i in range(8):
    if cur()=="Dojo": break
    press("DOWN"); wait(12)
if cur()=="Dojo":
    press("A"); wait(25)
    pick("Swap Pokémon"); wait(30)
    r=battle_wait(); print(r.get("outcome"))
    if r.get("outcome")=="commands":
        r=move("Counter"); print(r.get("outcome"))
        if r.get("outcome")=="quiet":
            wait(60); r=battle_wait(); print(r.get("outcome"))
print(screen().get("text"))
```

> Gym Leader Nessa is about to send out Drednaw.  
> Will you switch your Pokémon?  
> Raises evasiveness if the Pokémon is confused.  
> It cannot be knocked out with one hit. One-hit KO moves cannot knock it out, either.  
> Tapper, switch out!  
> Looks like I’m down to one last Pokémon.  
> I’ve been saving the best for last!  
> Gym Leader Nessa sent out Drednaw!  
> Flood the stadium and make it our ocean!  
> Drednaw, time to Gigantamax!  
> This is a little gift from us...  
> I hope you can take it!  
> The opposing Drednaw used G-Max Stonesurge!  
> Dojo endured the hit!  
> Dojo used Counter!  
> The opposing Drednaw fainted!  

### Turn 2178 · 16:14:10

Sturdy held at 1 HP and Counter took out Gigantamax Drednaw in one hit, so Nessa is beaten. I'll go through the pages and see what comes next.

```python
r=battle_wait(); print(r.get("outcome"))
if r.get("outcome")=="quiet":
    wait(60); r=battle_wait(); print(r.get("outcome"))
if r.get("outcome")!="choice":
    r=scene(3000); print(r["outcome"], r["log"])
    wait(60)
    r=scene(1500); print(r["outcome"], r["log"])
print(screen().get("pos"), screen().get("text"))
```

> Your Pokémon gained Exp. Points!  
> Buoy grew to Lv. 52!  
> You defeated Gym Leader Nessa!  
> You had no problem handling our surging might.  
> It’s no wonder that you won.  
> You got 8,480 for winning!  
> Aaaaaand the winner is...Claude!  
> and now has pulled it off again!  
> You and your Pokémon are just too much...  
> our waves and stood firm.  
> something about how amazing you were.  
> was talking about.  
> ride that current all the way to the end!  
> Now...don’t go anywhere, ladies and gentlemen!  
> These are the results of the first round.  

### Turn 2179 · 16:14:54

Bea is next. I'll turn this page and follow along until I'm back in control.

```python
press("A"); wait(30)
for i in range(3):
    r=scene(2000); print(r["outcome"], r["log"])
    s=screen(); print(s.get("pos"), s.get("text"))
    if r["outcome"]=="text": press("A"); wait(30)
    else: break
```

### Turn 2180 · 16:15:22

I'm in the locker room again, so I'll check the team's health before the match with Bea.

```python
p=party()
print(p)
```

> Head out onto the pitch at Wyndon Stadium if you’re ready!  

### Turn 2181 · 16:15:33

Everyone is at full HP and Tapper leads, which suits Bea's Fighting types. I'll save and head out to the pitch.

```python
press("X"); wait(25); press("R"); wait(45); press("A"); wait(130)
s=screen(); print(s.get("text"), s.get("pos"))
go(1725,1800)
stick(0,1,60)
wait(60)
s=screen(); print(s.get("pos"))
pad([[120,[0,1],"B"]])
r=scene(3000); print(r["outcome"], r["log"])
if r["outcome"]=="quiet":
    r=scene(3000); print(r["outcome"], r["log"])
if r["outcome"]=="battle":
    battle_wait()
```

> Head out onto the pitch at Wyndon Stadium if you’re ready!  
> Now saving your Pokémon adventure... Don’t turn off the power.  
> You saved your progress!  

### Turn 2182 · 16:16:03

The match intro is starting, so I'll follow it until the battle begins.

```python
r=None
for i in range(6):
    wait(60)
    r=scene(3000); print(r["outcome"], r["log"])
    if r["outcome"]!="quiet": break
    s=screen(); print(s.get("pos"))
    if s.get("pos") and s["pos"][1]==-10:
        pad([[60,[0,1],"B"]])
if r["outcome"]=="battle":
    battle_wait()
```

> second match of the Finals!  
> will be left for the last match?!  
> Gym Challenger Bede stormed the stage!  
> But Claude was having none of it!  
> him before washing away Gym Leader Nessa!  
> On the other side, we have...  
> the Galar karate prodigy!  
> Let’s hear it for Gym Leader Bea, everybody!  
> soul this time.  
> May the best Trainer win.  
> You are challenged by Gym Leader Bea!  
> Gym Leader Bea sent out Hawlucha!  
> I show you what I can really do when I’m serious!  

### Turn 2183 · 16:16:58

Hawlucha takes super effective damage from Psychic, and Tapper gets the type bonus on it.

```python
print(move("Psychic").get("outcome"))
```

> The opposing Hawlucha used High Jump Kick!  
> Tapper used Psychic!  
> It’s super effective!  
> The opposing Hawlucha fainted!  
> Your Pokémon gained Exp. Points!  
> Tapper grew to Lv. 54!  
> Sage grew to Lv. 44!  
> Clay grew to Lv. 54!  
> Gym Leader Bea is about to send out Sirfetch’d.  

### Turn 2184 · 16:17:54

Sirfetch'd hits hard, and Tapper is down to about half HP. I'll take the free switch to Dojo, because Sturdy guarantees he survives one hit and Counter returns double the damage.

```python
advance(); wait(10); battle_wait()
r=pick("Switch Pokémon"); wait(50)
for i in range(7):
    s=screen(); c=s.get("cursor")
    if c and "Dojo" in str(c[0]): break
    press("DOWN"); wait(12)
print(screen().get("cursor"))
press("A"); wait(25)
pick("Swap Pokémon"); wait(30)
b=battle_wait(); print(b.get("outcome"))
if b.get("outcome")=="commands":
    print(move("Counter").get("outcome"))
```

> Gym Leader Bea is about to send out Sirfetch’d.  
> Will you switch your Pokémon?  
> Raises evasiveness if the Pokémon is confused.  
> It cannot be knocked out with one hit. One-hit KO moves cannot knock it out, either.  
> Tapper, switch out!  
> Gym Leader Bea sent out Sirfetch’d!  
> The opposing Sirfetch’d used Brick Break!  
> Dojo used Counter!  

### Turn 2185 · 16:18:47

Dojo (122 Speed) should outspeed Sirfetch'd, so Brick Break should finish it before it can act.

```python
print(move("Brick Break").get("outcome"))
```

> Gym Leader Bea used a Full Restore!  
> The opposing Sirfetch’d had its HP restored.  
> Dojo used Brick Break!  

### Turn 2186 · 16:19:18

Brick Break did about half its HP, and Dojo moves first. Its own Brick Break did only 67 of his 85, so one more attack is a fair risk.

```python
print(move("Brick Break").get("outcome"))
```

> Dojo used Brick Break!  
> A critical hit!  
> The opposing Sirfetch’d fainted!  
> Your Pokémon gained Exp. Points!  
> Gym Leader Bea is about to send out Falinks.  

### Turn 2187 · 16:19:53

Falinks has decent physical defence but is slower than Ember. Ember resists its Bug and Steel moves and can take one Fighting hit, so I'll switch to him and use Pyro Ball.

```python
advance(); wait(10); battle_wait()
r=pick("Switch Pokémon"); wait(50)
for i in range(7):
    c=screen().get("cursor")
    if c and "Ember" in str(c[0]): break
    press("DOWN"); wait(12)
press("A"); wait(25)
pick("Swap Pokémon"); wait(30)
b=battle_wait(); print(b.get("outcome"))
if b.get("outcome")=="commands":
    print(move("Pyro Ball").get("outcome"))
```

> Gym Leader Bea is about to send out Falinks.  
> Will you switch your Pokémon?  
> It cannot be knocked out with one hit. One-hit KO moves cannot knock it out, either.  
> Raises evasiveness if the Pokémon is confused.  
> Keen eyes prevent other Pokémon from lowering this Pokémon’s accuracy.  
> The Pokémon is oblivious, and that keeps it from being infatuated or falling for taunts.  
> The Pokémon can’t use any held items.  
> Powers up Fire-type moves when the Pokémon’s HP is low.  
> Dojo, switch out!  
> Gym Leader Bea sent out Falinks!  
> Ember used Pyro Ball!  
> The opposing Falinks used Rock Tomb!  
> Ember avoided the attack!  

### Turn 2188 · 16:20:58

Falinks is at 4 percent, so Flame Charge finishes it with perfect accuracy and raises Ember's Speed.

```python
print(move("Flame Charge").get("outcome"))
```

> Ember used Flame Charge!  
> Ember’s Speed rose!  
> The opposing Falinks fainted!  
> Your Pokémon gained Exp. Points!  
> Ember grew to Lv. 57!  
> Gym Leader Bea is about to send out Grapploct.  

### Turn 2189 · 16:21:27

Ember is at full HP, very fast and hits hard, while Grapploct is slow. I'll keep him in and use Pyro Ball again.

```python
advance(); wait(10); battle_wait()
pick("Keep current Pokémon"); wait(30)
b=battle_wait(); print(b.get("outcome"))
if b.get("outcome")=="commands":
    print(move("Pyro Ball").get("outcome"))
```

> Gym Leader Bea is about to send out Grapploct.  
> Will you switch your Pokémon?  
> Gym Leader Bea sent out Grapploct!  
> Ember used Pyro Ball!  
> The opposing Grapploct used Octolock!  
> Ember can no longer escape because of Octolock!  
> Ember’s Defense fell!  
> Ember’s Sp. Def fell!  

### Turn 2190 · 16:22:15

Grapploct has 9 percent left, so Flame Charge is enough and won't miss.

```python
print(move("Flame Charge").get("outcome"))
```

> Ember used Flame Charge!  
> Ember’s Speed rose!  
> The opposing Grapploct fainted!  
> Your Pokémon gained Exp. Points!  
> Gym Leader Bea is about to send out Machamp.  

### Turn 2191 · 16:22:59

This will be Bea's Gigantamax ace. Ember's boosted Speed makes him the best answer, and Max Flare sets up sun so the second one hits harder. I'll keep him in and Dynamax now.

```python
advance(); wait(10); battle_wait()
pick("Keep current Pokémon"); wait(30)
b=battle_wait(); print(b.get("outcome"))
if b.get("outcome")=="commands":
    r=max_move("Pyro Ball",4); print(r.get("outcome"))
    if r.get("outcome")=="quiet":
        r=battle_wait(); print(r.get("outcome"))
```

> Gym Leader Bea is about to send out Machamp.  
> Will you switch your Pokémon?  
> It’s time to dig in our heels!  
> I’m not giving up, so neither should you!  
> Gym Leader Bea sent out Machamp!  

### Turn 2192 · 16:23:48

The Dynamax animation is still playing, so I'll wait for the turn to finish.

```python
for i in range(6):
    wait(60)
    r=battle_wait(); print(r.get("outcome"))
    if r.get("outcome")!="quiet": break
```

> Argh! Fine then, let’s just destroy everything!  
> It’s time for an honorable Gigantamax!  
> Ember used Max Flare!  
> The sunlight turned harsh!  
> with my Pokémon’s move!  
> The opposing Machamp used G-Max Chi Strike!  
> The opposing Machamp is getting pumped!  

### Turn 2193 · 16:24:50

Max Flare took 69 percent and Ember moves first, so a second one in the sun should finish Machamp.

```python
r=max_move("Pyro Ball",4); print(r.get("outcome"))
for i in range(6):
    if r.get("outcome")!="quiet": break
    wait(60); r=battle_wait(); print(r.get("outcome"))
if r.get("outcome") not in ("commands","choice"):
    r=scene(3000); print(r["outcome"], r["log"])
```

> Ember used Max Flare!  
> The opposing Machamp fainted!  
> Your Pokémon gained Exp. Points!  
> Dojo grew to Lv. 55!  
> the move Close Combat.  
> replaced with Close Combat?  

### Turn 2194 · 16:25:26

Bea is beaten with no losses. Dojo wants Close Combat, which is a big upgrade, so I'll drop Low Sweep and keep Brick Break as the move without a drawback.

```python
pick("Forget an old move"); wait(50)
r=pick("Low Sweep"); print(r.get("outcome")); wait(30)
b=battle_wait(); print(b.get("outcome"), screen().get("text"))
if b.get("outcome")=="choice":
    pick("Yes"); wait(30)
    b=battle_wait(); print(b.get("outcome"))
```

> replaced with Close Combat?  
> The user attacks with a swift chop. It can also break barriers, such as Light Screen and Reflect.  
> A retaliation move that counters any physical attack, inflicting double the damage taken.  
> The user makes a swift attack on the target’s legs, which lowers the target’s Speed stat.  
> and learn Close Combat?  
> Dojo forgot Low Sweep!  
> And it learned Close Combat instead!  
> You defeated Gym Leader Bea!  

### Turn 2195 · 16:25:56

Dojo learned Close Combat. I'll follow the story scenes and the bracket back to the locker room.

```python
quiet=0
for i in range(12):
    r=scene(3000); print(r["outcome"], r["log"])
    s=screen(); o=r["outcome"]
    if o=="quiet":
        if s.get("pos") and s["pos"][1]==2 and s["pos"][0]<3000: break
        wait(60); quiet+=1
        if quiet>6: break
    elif o=="text":
        press("A"); wait(30)
    else: break
print(screen().get("pos"))
```

> run in my bare feet!  
> You got 8,640 for winning!  

### Turn 2196 · 16:26:03

The prize money page is up. I'll clear it and carry on to the locker room.

```python
advance(); wait(60)
quiet=0
for i in range(14):
    r=scene(3000); print(r["outcome"], r["log"])
    s=screen(); o=r["outcome"]
    if o=="quiet":
        if s.get("pos") and s["pos"][1]==2 and s["pos"][0]<3000: break
        wait(60); quiet+=1
        if quiet>7: break
    elif o=="text":
        press("A"); wait(30)
    elif o=="battle":
        advance(); wait(60)
    else: break
print(screen().get("pos"))
```

> Bea has been defeated!  
> Challenger Claude has shown his skill!  
> Thank you for a wonderful match.  
> I really enjoyed battling you and your team...  
> and so refreshed...  
> sort of match anyone could ever hope for.  
> and have many more matches in the future.  
> will nourish your spirit.  
> those seats, folks!  
> These are the results of the second round.  

### Turn 2197 · 16:26:28

Raihan is the opponent in the final. I'll clear the bracket and see whether I'm back in the locker room.

```python
press("A"); wait(60)
for i in range(6):
    r=scene(3000); print(r["outcome"], r["log"])
    s=screen()
    if r["outcome"]!="quiet": break
    if s.get("pos") and s["pos"][1]==2 and s["pos"][0]<3000: break
    wait(60)
print(party())
```

> Whoa! Raihan gloriously defeated Piers!  

### Turn 2198 · 16:26:36

One more bracket page to clear.

```python
press("A"); wait(90)
for i in range(6):
    r=scene(3000); print(r["outcome"], r["log"])
    s=screen()
    if r["outcome"]!="quiet": break
    if s.get("pos") and s["pos"][1]==2 and s["pos"][0]<3000: break
    wait(60)
s=screen()
if s.get("pos") and s["pos"][1]==2 and s["pos"][0]<3000:
    print(swap("Clay","Ember"))
```

> Whoa! Raihan gloriously defeated Piers!  
> Sis. You shouldn’t be forcin’ your way in here.  
> he lost to Raihan.  
> You got it wrong, Sis. Raihan’s just that strong.  
> Dynamax can be.  
> I still thought it was a brilliant battle, though...  
> I’m countin’ on you to win, Claude.  
> Got that? I’ll be cheerin’ for you.  
> final match. Raihan’s waiting for you on the pitch.  
> We’re lookin’ forward to a right good battle.  
> Head out onto the pitch at Wyndon Stadium if you’re ready!  
> Which Pokémon do you want to swap with?  

### Turn 2199 · 16:27:29

The team is healed. I want Clay in the lead spot, since High Horsepower hits Torkoal, Turtonator and Duraludon. Then I'll save and head to the final.

```python
r=swap("Clay","Tapper"); print(r.get("outcome"), r.get("order"))
press("X"); wait(25); press("R"); wait(45); press("A"); wait(130)
print(screen().get("text"))
go(1725,1800)
stick(0,1,60); wait(60)
print(screen().get("pos"))
pad([[120,[0,1],"B"]])
for i in range(7):
    r=scene(3000); print(r["outcome"], r["log"])
    if r["outcome"]!="quiet": break
    s=screen()
    if s.get("pos") and s["pos"][1]==-10: pad([[60,[0,1],"B"]])
    wait(60)
if r["outcome"]=="battle":
    print(battle_wait().get("outcome"))
```

### Turn 2200 · 16:28:46

The frame counter has reset and my last block returned nothing, so the game seems to have restarted. I'll check the team before repeating the swap and save.

```python
p=party(); print(p)
names=[x["name"] for x in p.get("party",[])]
if names and names[0]!="Clay":
    r=swap("Clay",names[0]); print(r.get("outcome"), r.get("order"))
```

> Head out onto the pitch at Wyndon Stadium if you’re ready!  
> Which Pokémon do you want to swap with?  

### Turn 2201 · 16:29:24

Nothing was lost, and Clay leads now. I'll save and walk out for the final against Raihan.

```python
press("X"); wait(25); press("R"); wait(45); press("A"); wait(130)
print(screen().get("text"))
go(1725,1800)
stick(0,1,60); wait(60)
print(screen().get("pos"))
pad([[120,[0,1],"B"]])
for i in range(7):
    r=scene(3000); print(r["outcome"], r["log"])
    if r["outcome"]!="quiet": break
    s=screen()
    if s.get("pos") and s["pos"][1]==-10: pad([[60,[0,1],"B"]])
    wait(60)
if r["outcome"]=="battle":
    print(battle_wait().get("outcome"))
```

> Head out onto the pitch at Wyndon Stadium if you’re ready!  
> Now saving your Pokémon adventure... Don’t turn off the power.  
> You saved your progress!  
> Here it is, the last match of the Finals!  
> calls his rival...  
> the tamer of dragons, Raihan?!  
> You’re really something else, kid.  
> You’ve made it all the way here!  
> endorsed you, yeah?  
> first prove I’m better than you if I’m to beat him!  
> geared up for one-on-one battles!  
> once already...  
> during the Gym Challenge, you’ll soon regret it!  
> You are challenged by Gym Leader Raihan!  
> Gym Leader Raihan sent out Torkoal!  
> I know you can do it!  
> The sunlight turned harsh!  
> It gets the sunlight burning real harsh!  

### Turn 2202 · 16:30:54

As I hoped, the final opens with Torkoal. Clay outspeeds it, and High Horsepower is super effective.

```python
print(move("High Horsepower").get("outcome"))
```

> Clay used High Horsepower!  
> It’s super effective!  
> The opposing Torkoal used Solar Beam!  
> The opposing Torkoal absorbed light!  

### Turn 2203 · 16:31:25

High Horsepower can miss, and another Solar Beam would knock Clay out. By my numbers Shadow Punch does at least 21 percent and can't miss, so it finishes Torkoal at 20 percent.

```python
print(move("Shadow Punch").get("outcome"))
```

> Clay used Shadow Punch!  
> The opposing Torkoal fainted!  
> Your Pokémon gained Exp. Points!  
> Sage grew to Lv. 45!  

### Turn 2204 · 16:32:00

Goodra is specially bulky but weak on physical defence, so Dojo is the answer, and Sturdy covers his first hit. I'll open with Brick Break, which doesn't lower his defences, and finish with Close Combat.

```python
advance(); wait(10); battle_wait()
r=pick("Switch Pokémon"); wait(50)
for i in range(7):
    c=screen().get("cursor")
    if c and "Dojo" in str(c[0]): break
    press("DOWN"); wait(12)
press("A"); wait(25)
pick("Swap Pokémon"); wait(30)
b=battle_wait(); print(b.get("outcome"))
if b.get("outcome")=="commands":
    print(move("Brick Break").get("outcome"))
```

> Gym Leader Raihan is about to send out Goodra.  
> Will you switch your Pokémon?  
> The Pokémon can’t use any held items.  
> It cannot be knocked out with one hit. One-hit KO moves cannot knock it out, either.  
> Clay, switch out!  
> Gym Leader Raihan sent out Goodra!  
> Dojo used Brick Break!  
> The opposing Goodra used Rain Dance!  

### Turn 2205 · 16:33:14

Brick Break took 57 percent off Goodra and Dojo moves first at full HP, so I'm using it again for the knockout.

```python
r = move("Brick Break")
print(r.get("outcome"))
if r.get("outcome") == "quiet":
    wait(60)
    print(battle_wait().get("outcome"))
```

> Dojo used Brick Break!  
> The opposing Goodra fainted!  
> Your Pokémon gained Exp. Points!  

### Turn 2206 · 16:33:45

Dojo did his job on Goodra, so I'm taking the free switch to Buoy, who resists Fire and gets a rain-boosted Hydro Pump against Turtonator.

```python
advance()
wait(10)
battle_wait()
pick("Switch Pokémon")
wait(50)
ok = False
for i in range(7):
    s = screen()
    c = s.get("cursor")
    if c and c[0] == "Buoy":
        ok = True
        break
    press("DOWN")
    wait(12)
print("cursor ok", ok)
if ok:
    press("A")
    wait(25)
    pick("Swap Pokémon")
    wait(30)
    r = battle_wait()
    print(r.get("outcome"))
    if r.get("outcome") == "commands":
        m = move("Hydro Pump")
        print(m.get("outcome"))
        if m.get("outcome") == "quiet":
            wait(60)
            print(battle_wait().get("outcome"))
```

> Gym Leader Raihan is about to send out Turtonator.  
> Will you switch your Pokémon?  
> It cannot be knocked out with one hit. One-hit KO moves cannot knock it out, either.  
> The Pokémon can’t use any held items.  
> Keen eyes prevent other Pokémon from lowering this Pokémon’s accuracy.  
> The Pokémon is oblivious, and that keeps it from being infatuated or falling for taunts.  
> Dojo, switch out!  
> Gym Leader Raihan sent out Turtonator!  
> Buoy used Hydro Pump!  
> The opposing Turtonator avoided the attack!  
> The opposing Turtonator used Sunny Day!  
> The sunlight turned harsh!  
> Here you go! Have a taste of Sunny Day!  
> Have you got a plan to counter it?  

### Turn 2207 · 16:35:16

Harsh sun makes Solar Beam a near-knockout on Buoy, so I'm Dynamaxing now. Max Geyser can't miss under normal accuracy, brings the rain back, and the extra HP covers a Grass hit.

```python
r = max_move("Hydro Pump", 2)
print(r.get("outcome"))
for i in range(4):
    if r.get("outcome") in ("quiet", None):
        wait(60)
        r = battle_wait()
        print(r.get("outcome"))
    else:
        break
```

> The opposing Turtonator set a shell trap!  
> Buoy used Max Geyser!  
> It started to rain!  
> The opposing Turtonator used Shell Trap!  
> The opposing Turtonator’s shell trap didn’t work!  

### Turn 2208 · 16:36:10

The rain is back and Buoy is untouched, so a second Max Geyser at three times the last damage should finish Turtonator.

```python
r = max_move("Hydro Pump", 2)
print(r.get("outcome"))
for i in range(4):
    if r.get("outcome") in ("quiet", None):
        wait(60)
        r = battle_wait()
        print(r.get("outcome"))
    else:
        break
```

> Buoy used Max Geyser!  
> The opposing Turtonator fainted!  
> Your Pokémon gained Exp. Points!  
> Buoy grew to Lv. 53!  
> Gym Leader Raihan is about to send out Flygon.  

### Turn 2209 · 16:36:40

Buoy has one Dynamax turn left at full HP, and a rain-boosted Max Geyser should knock Flygon out, so I'm keeping her in.

```python
advance()
wait(10)
battle_wait()
pick("Keep current Pokémon")
wait(30)
r = battle_wait()
print(r.get("outcome"))
if r.get("outcome") == "quiet":
    wait(60)
    r = battle_wait()
    print(r.get("outcome"))
if r.get("outcome") == "commands":
    r = max_move("Hydro Pump", 2)
    print(r.get("outcome"))
    for i in range(4):
        if r.get("outcome") in ("quiet", None):
            wait(60)
            r = battle_wait()
            print(r.get("outcome"))
        else:
            break
```

> Gym Leader Raihan is about to send out Flygon.  
> Will you switch your Pokémon?  
> Gym Leader Raihan sent out Flygon!  
> The opposing Flygon used Sandstorm!  
> A sandstorm kicked up!  
> Let the winds blow!  
> Stream forward, Sandstorm!  
> Buoy used Max Geyser!  
> It started to rain!  

### Turn 2210 · 16:37:44

Flygon is below half, so Brine doubles in power and can't miss like Hydro Pump; at 251 HP Buoy can take one hit first.

```python
r = move("Brine")
print(r.get("outcome"))
for i in range(3):
    if r.get("outcome") in ("quiet", None):
        wait(60)
        r = battle_wait()
        print(r.get("outcome"))
    else:
        break
```

> The opposing Flygon used Earthquake!  
> Buoy used Brine!  
> The opposing Flygon fainted!  
> Your Pokémon gained Exp. Points!  
> Clay grew to Lv. 55!  
> Tapper grew to Lv. 55!  
> Gym Leader Raihan is about to send out Duraludon.  

### Turn 2211 · 16:38:35

Duraludon is Raihan's last, and Dojo is ideal: he's at full HP with Sturdy, probably faster, and Close Combat is super effective.

```python
advance()
wait(10)
battle_wait()
pick("Switch Pokémon")
wait(50)
ok = False
for i in range(7):
    s = screen()
    c = s.get("cursor")
    if c and c[0] == "Dojo":
        ok = True
        break
    press("DOWN")
    wait(12)
print("cursor ok", ok)
if ok:
    press("A")
    wait(25)
    pick("Swap Pokémon")
    wait(30)
    r = battle_wait()
    print(r.get("outcome"))
    if r.get("outcome") == "quiet":
        wait(60)
        r = battle_wait()
    if r.get("outcome") == "commands":
        r = move("Close Combat")
        print(r.get("outcome"))
        for i in range(5):
            if r.get("outcome") in ("quiet", None):
                wait(60)
                r = battle_wait()
                print(r.get("outcome"))
            else:
                break
```

> Gym Leader Raihan is about to send out Duraludon.  
> Will you switch your Pokémon?  
> The Pokémon is oblivious, and that keeps it from being infatuated or falling for taunts.  
> The Pokémon can’t use any held items.  
> Keen eyes prevent other Pokémon from lowering this Pokémon’s accuracy.  
> It cannot be knocked out with one hit. One-hit KO moves cannot knock it out, either.  
> Buoy, switch out!  
> You do realize I’m the great Raihan, right?  
> I’ll be the one to beat Leon. So first I’ll beat you!  
> Gym Leader Raihan sent out Duraludon!  
> Bring the storm!  
> My partner will send everyone in the stadium flying!  
> Dojo used Close Combat!  
> It’s super effective!  
> Dojo’s Defense fell!  
> Dojo’s Sp. Def fell!  
> The opposing Duraludon used Max Knuckle!  
> The opposing Duraludon’s Attack rose!  

### Turn 2212 · 16:40:16

Close Combat did 66 percent and Dojo moved first, so a second one should finish Duraludon and win the final.

```python
r = move("Close Combat")
print(r.get("outcome"))
for i in range(6):
    if r.get("outcome") in ("quiet", None):
        wait(60)
        r = battle_wait()
        print(r.get("outcome"))
    else:
        break
```

> Dojo used Close Combat!  
> It’s super effective!  
> The opposing Duraludon fainted!  
> Your Pokémon gained Exp. Points!  
> Sage grew to Lv. 46!  
> You defeated Gym Leader Raihan!  
> I’d better take a quick shot to remember it by...  
> You got 8,800 for winning!  

### Turn 2213 · 16:40:55

Raihan is beaten and nobody was lost, so I'm following the story scenes after the final.

```python
for i in range(4):
    r = scene(3000)
    o = r.get("outcome")
    print(o, r.get("state", {}).get("pos"), r.get("state", {}).get("place"))
    if o != "quiet":
        break
    wait(60)
```

> Challenger Claude seizes victory!  
> stronger than we were before...  
> But you just blew right past us!  
> Beyond anything I’d imagined!  
> up, reaching further than you ever dreamed...  
> And you’ve got your whole future ahead of you!  
> Keep up the momentum!  
> Prove that Leon’s not unbeatable!  
> has achieved a dazzling triumph!  
> will now face the very man who endorsed him!  
> This is the result of the final round.  

### Turn 2214 · 16:41:17

The bracket shows me as the winner, so I'll turn this page and follow what comes next.

```python
press("A")
wait(40)
for i in range(5):
    r = scene(3000)
    o = r.get("outcome")
    print(o, r.get("state", {}).get("pos"), r.get("state", {}).get("place"))
    if o != "quiet":
        break
    wait(60)
```

> The big moment’s finally here, eh?  
> I came just to cheer you on, you know!  
> Still, it’s not easy picking sides...  
> brother and my rival...  
> Who should I really want to win more?  
> thing out together, way back in Postwick.  
> So you better beat Lee, you hear?  
> it’ll be you, mate.  

### Turn 2215 · 16:41:56

I'm back in the locker room, so I'll check the team, save by hand, and head out to the pitch.

```python
p = party()
print(p)
press("X")
wait(25)
press("R")
wait(45)
press("A")
wait(130)
s = screen()
print("after save", s.get("text"), s.get("pos"))
if not s.get("text"):
    r = go(1725, 1800)
    print(r.get("outcome"))
    stick(0, 1, 60)
    wait(60)
    print(screen().get("pos"), screen().get("place"))
```

> Head out onto the pitch at Wyndon Stadium if you’re ready!  
> Now saving your Pokémon adventure... Don’t turn off the power.  
> You saved your progress!  

### Turn 2216 · 16:42:26

The team is healed and the save is made, so I'm running up the tunnel toward Leon and following whatever starts there.

```python
wait(40)
print(pad([[120, [0, 1], "B"]]).get("pos"))
for i in range(8):
    r = scene(3000)
    o = r.get("outcome")
    st = r.get("state", {})
    print(o, st.get("pos"), st.get("place"), len(r.get("log", [])))
    if o != "quiet":
        break
    pos = st.get("pos")
    if pos and abs(pos[0] - 20000) < 50 and pos[2] > 20500:
        pad([[60, [0, 1], "B"]])
    else:
        wait(60)
        if pos and pos[0] < 19000:
            break
```

> The tense, still air on the pitch...  
> cheering and yelling...  
> They’re both fantastic, wouldn’t you say?  
> But remember, the audience is also a bit cruel...  
> lose, after all!  
> but I absolutely love pushing past the fear.  
> to seize another victory!  
> get enough of it!  
> inside their Poké Balls...  
> We’re going to have a real champion time!  
> I’m the Galar region’s Champion, Leon!  
> crush you completely!  
> Look at the monitor!  
> What is that on the big screen...?  
> That video stream...  
> That was from Hammerlocke Stadium, right?  
> What in the world did the chairman do...?  
> But everything he was saying yesterday...  
> problem a thousand years in the future?!  
> I’ve got to go see what’s going on...  
> I’m the Champion! I have to go!  
> to do before it came to this...  
> I’ll take responsibility now for fixing this mess!  
> This is the real Champion time!  
> But, Lee! You’re terrible at directions...  
> What if you get lost along the way?  
> I want to help my brother, Claude!  
> sort of help could I ever be...?  

### Turn 2217 · 16:43:41

The Darkest Day has begun and Hop needs encouraging, so I'll tell him he can help and follow the scene.

```python
pick("You can help!")
wait(30)
for i in range(6):
    r = scene(3000)
    o = r.get("outcome")
    st = r.get("state", {})
    print(o, st.get("pos"), st.get("place"), len(r.get("log", [])))
    if o != "quiet":
        break
    wait(60)
    s = screen()
    if not s.get("text") and i >= 1:
        break
```

> sort of help could I ever be...?  
> Easy for you to say...  
> Hold the phone...  
> The chairman was talking about the Darkest Day.  
> once, ages and ages ago, right?  
> What does he mean, he’s bringing that about?  
> And where did we even hear that name...?  
> That statue of the hero...  

### Turn 2218 · 16:43:53

Sonia told us about the Darkest Day by the hero statue in Motostoke, so I'll answer that and continue the scene.

```python
pick("Back in Motostoke")
wait(30)
for i in range(6):
    r = scene(3000)
    o = r.get("outcome")
    st = r.get("state", {})
    print(o, st.get("pos"), st.get("place"), len(r.get("log", [])))
    if o != "quiet":
        break
    wait(60)
    s = screen()
    if not s.get("text") and i >= 1:
        break
```

> What does he mean, he’s bringing that about?  
> And where did we even hear that name...?  
> That statue of the hero...  
> That statue of the hero in Motostoke!  
> Sonia said something back then, didn’t she...  
> were actually two heroes and all that.  
> Darkest Day with the sword and shield Pokémon!  
> sleeping somewhere though, right?  
> We should try to find them, Claude!  
> But where to start looking...?  
> Back in the Slumbering Weald?  
> Back home in Postwick?  
> Maybe in Circhester?  

### Turn 2219 · 16:44:05

The mysterious Pokémon appeared to us in the Slumbering Weald, so that's my answer.

```python
pick("Back in the Slumbering Weald?")
wait(30)
for i in range(6):
    r = scene(3000)
    o = r.get("outcome")
    st = r.get("state", {})
    print(o, st.get("pos"), st.get("place"), len(r.get("log", [])))
    if o != "quiet":
        break
    wait(60)
    s = screen()
    if not s.get("text") and i >= 1:
        break
```

> I’m sure it’s got to be the Slumbering Weald!  
> supposed to be sleeping there!  
> Let’s go back to the Slumbering Weald!  
> If we’re lucky, we’ll find something that can help!  
> Head out onto the pitch at Wyndon Stadium if you’re ready!  
> Huh? Claude and Hop?  
> What’re you two doing here?  
> Haven’t you been watching the news at all?  
> The tournament is off, Sonia!  
> entire region into a state of havoc!  
> something raging over Hammerlocke Stadium.  
> What’re they calling it? “The Darkest Day”?  
> It’s thrown everything into disarray!  
> Still, I’m sure we don’t need to worry too much...  
> care of everything, won’t he?  
> Galar region to ruin in ancient times...  
> So, what’re you here for, Claude?  
> I’m here to stop the Darkest Day!  

### Turn 2220 · 16:44:54

We're already at the Slumbering Weald's entrance, so I'll tell Sonia I'm here to stop the Darkest Day.

```python
pick("I’m here to stop the Darkest Day!")
wait(30)
for i in range(6):
    r = scene(3000)
    o = r.get("outcome")
    st = r.get("state", {})
    print(o, st.get("pos"), st.get("place"), len(r.get("log", [])))
    if o != "quiet":
        break
    wait(60)
    s = screen()
    if not s.get("text") and i >= 1:
        break
```

> So, what’re you here for, Claude?  
> I’m here to stop the Darkest Day!  
> To stop the Darkest Day...  
> and shield Pokémon?  
> OK! Here, take this.  
> You should head to the Slumbering Weald.  
> into something that’s been bothering me.  
> A medicine that can be used to revive a single Pokémon that has fainted. It also fully restores the Pokémon’s max HP.  

### Turn 2221 · 16:45:11

The three Max Revives go unused under Nuzlocke rules; Hop and I are still running into the Weald on our own, so I'll let that finish and see where I can walk.

```python
wait(90)
for i in range(4):
    r = scene(3000)
    o = r.get("outcome")
    st = r.get("state", {})
    print(o, st.get("pos"), st.get("place"), len(r.get("log", [])))
    if o != "quiet":
        break
    wait(60)
    s = screen()
    if not s.get("text"):
        break
s = screen()
print(s.get("pos"), s.get("place"), s.get("exits"), s.get("candidates"))
```

> All that matters is that you do what you can.  
> Ready for this, Claude?  
> a wall of fog again...  
> loads stronger and so have our Pokémon.  
> Going into the forest after Wooloo that day...  
> That was the start of everything, wasn’t it?  
> A legendary beginning, really...  
> pretty legendary itself!  
> Let’s head in and add another page to our tale!  

### Turn 2222 · 16:45:35

The Weald path leads west from here, so I'll head that way in long stretches and see how the terrain runs.

```python
r = walk("west", distance=5000)
print(r.get("outcome"), r.get("state", {}).get("pos"), r.get("nearest"), r.get("left"), r.get("why"))
s = screen()
print(s.get("pos"), s.get("text"), s.get("exits"), s.get("candidates"))
if not s.get("text"):
    r = walk("northwest", distance=3000)
    print(r.get("outcome"), r.get("state", {}).get("pos"), r.get("nearest"), r.get("left"), r.get("why"))
```

### Turn 2223 · 16:45:40

There is a known route about 11,000 units long toward the west, so I'll take the reachable point it suggests and print the details.

```python
r = walk("west", distance=5000)
print({k: v for k, v in r.items() if k != "state"})
n = r.get("nearest")
if n:
    g = go(*n)
    print({k: v for k, v in g.items() if k not in ("state", "trail")})
    print(screen().get("pos"), screen().get("text"))
else:
    g = go(13238, 22444)
    print({k: v for k, v in g.items() if k not in ("state", "trail")})
    r = walk("west", distance=4000)
    print({k: v for k, v in r.items() if k != "state"})
```

### Turn 2224 · 16:45:48

The path bends left and down past the grass, so I'll go in shorter legs and pick whichever westward heading is open.

```python
for step in range(6):
    s = screen()
    if s.get("text"):
        break
    moved = False
    p0 = s.get("pos")
    for d, dist in (("west", 1500), ("southwest", 1500), ("northwest", 1500), ("south", 1200), ("north", 1200)):
        r = walk(d, distance=dist)
        q = screen().get("pos")
        mv = abs(q[0]-p0[0]) + abs(q[2]-p0[2])
        print(step, d, r.get("outcome"), q, r.get("nearest"), r.get("distance"))
        if screen().get("text"):
            moved = False
            break
        if mv > 400:
            moved = True
            break
    if not moved:
        break
film()
```

### Turn 2225 · 16:46:32

A level 2 Blipbug won't help against Rose or Leon, so I'll run and keep heading west through the Weald.

```python
def fld(s):
    return not s.get("text") and s.get("hp_bar_percent") is None
def flee():
    r=pick("Run")
    for _ in range(6):
        wait(40)
        s=screen()
        if fld(s) and s.get("pos") and s["pos"][0]>0:
            return True
    return False
def names(s):
    return [t[0] for t in (s.get("text") or [])]
print("flee",flee())
dirs=["west","northwest","southwest"]
fails=0
for i in range(12):
    s=screen()
    if "Run" in names(s):
        print("flee",flee()); continue
    if s.get("text"):
        print("text",names(s)); break
    d=dirs[fails%3]
    r=walk(d,2500,False)
    p=screen()
    print(i,d,r.get("outcome"),p.get("pos"),r.get("nearest"),r.get("left"))
    if r.get("outcome")=="no path":
        if r.get("nearest") and fails>=2:
            g=go(*r["nearest"]); print("go",g.get("outcome"),screen().get("pos"))
        fails+=1
        if fails>6: break
    elif r.get("outcome")=="screen changed":
        wait(90)
        q=battle_wait() if screen().get("text") else None
        print("after",names(screen()))
    else:
        fails=0
film()
```

> You got away safely!  

### Turn 2226 · 16:47:07

The path clearly leads north into the fog, so I'll follow it that way and turn with it when it bends.

```python
def names(s):
    return [t[0] for t in (s.get("text") or [])]
def flee():
    pick("Run")
    for _ in range(6):
        wait(40)
        s=screen()
        if not s.get("text") and s.get("pos") and s["pos"][0]>0: return True
    return False
order=["north","northwest","northeast","west","east"]
opp={"north":"south","south":"north","west":"east","east":"west","northwest":"southeast","northeast":"southwest"}
last=None
k=0
for i in range(16):
    s=screen()
    if "Run" in names(s):
        print("flee",flee()); continue
    if s.get("text"):
        print("text",names(s)); 
        r=scene(); print(r.get("outcome"),r.get("log"))
        if r.get("outcome")!="quiet": break
        continue
    d=order[k]
    if last and opp.get(d)==last:
        k+=1
        if k>=len(order): break
        continue
    r=walk(d,4000,False)
    p=screen()
    print(i,d,r.get("outcome"),p.get("pos"),r.get("nearest"),r.get("left"))
    if r.get("outcome") in ("no path","blocked"):
        k+=1
        if k>=len(order): break
    elif r.get("outcome")=="screen changed":
        wait(100); last=d; k=0
    else:
        last=d; k=0
print([ (e.get("id"),e.get("direction"),e.get("distance"),e.get("leads_to")) for e in (screen().get("exits") or [])])
film()
```

> You encountered a wild Butterfree!  
> I know you can do it!  

### Turn 2227 · 16:47:37

I'll run from this Butterfree too and keep going northwest from the clearing.

```python
def names(s):
    return [t[0] for t in (s.get("text") or [])]
def flee():
    pick("Run")
    for _ in range(8):
        wait(40)
        s=screen()
        if "Run" in names(s): pick("Run"); continue
        if not s.get("text") and s.get("pos") and s["pos"][0]>0: return True
    return False
print("flee",flee())
order=["northwest","west","north","southwest","northeast"]
opp={"north":["south"],"west":["east","northeast"],"southwest":["northeast","east"],"northwest":["southeast","east"],"northeast":["southwest"]}
last=None;k=0
for i in range(18):
    s=screen()
    if "Run" in names(s):
        print("flee",flee()); continue
    if s.get("text"):
        r=scene(); print(r.get("outcome"),r.get("log"))
        if r.get("outcome") not in ("quiet","battle","field"): break
        continue
    d=order[k]
    if last and last in opp and d in opp[last]:
        k+=1
        if k>=len(order): break
        continue
    r=walk(d,4000,False)
    p=screen()
    print(i,d,r.get("outcome"),p.get("pos"),r.get("nearest"),r.get("left"),r.get("why"))
    if r.get("outcome") in ("no path","blocked"):
        k+=1
        if k>=len(order): break
    else:
        if r.get("outcome")=="screen changed": wait(100)
        last=d;k=0
s=screen()
print(s.get("candidates"),[ (e.get("id"),e.get("direction"),e.get("distance"),e.get("leads_to")) for e in (s.get("exits") or [])])
film()
```

> You got away safely!  
> You encountered a wild Weezing!  
> I know you can do it!  
> Neutralizing gas filled the area!  
> You encountered a wild Munna!  

### Turn 2228 · 16:48:45

Got away from Weezing and Munna. The route runs under the fallen log, so I'll go north past the item and pick it up if it's in reach.

```python
def names(s):
    return [t[0] for t in (s.get("text") or [])]
def flee():
    pick("Run")
    for _ in range(8):
        wait(40)
        s=screen()
        if "Run" in names(s): pick("Run"); continue
        if not s.get("text") and s.get("pos") and s["pos"][0]>0: return True
    return False
def settle():
    # waits out battle intro; returns True when in field
    for _ in range(10):
        s=screen()
        if "Run" in names(s):
            print("flee from",names(s)[0],flee()); continue
        if s.get("text"):
            r=scene(); print(r.get("outcome"),r.get("log"))
            if r.get("outcome") in ("choice","new_move"): return False
            continue
        if s.get("pos") and s["pos"][0]!=0: return True
        wait(40)
    return False
for t in range(3):
    if not settle(): break
    r=go(2163,13409,talk=True); print("item",r.get("outcome"),r.get("why"),r.get("nearest"),screen().get("pos"))
    if r.get("outcome") in("no path","arrived","talked","interaction"): break
wait(20)
order=["north","northwest","northeast","west","east"]
opp={"west":["east","northeast"],"northwest":["east"],"northeast":["west"],"east":["west","northwest"]}
last=None;k=0
for i in range(16):
    if not settle(): break
    d=order[k]
    if last and d in opp.get(last,[]):
        k+=1
        if k>=len(order): break
        continue
    r=walk(d,4000,False)
    print(i,d,r.get("outcome"),screen().get("pos"),r.get("nearest"),r.get("left"),r.get("why"))
    if r.get("outcome") in ("no path","blocked"):
        k+=1
        if k>=len(order): break
    else:
        last=d;k=0
s=screen()
print(s.get("candidates"),[ (e.get("id"),e.get("direction"),e.get("distance"),e.get("leads_to")) for e in (s.get("exits") or [])])
film()
```

> You encountered a wild Stunfisk!  
> I know you can do it!  
> You got away safely!  

### Turn 2229 · 16:49:32

The narrow passage climbing north had reachable ground beyond it at (3972,6872), so I'll head back there and try to push through.

```python
def names(s):
    return [t[0] for t in (s.get("text") or [])]
def flee():
    pick("Run")
    for _ in range(8):
        wait(40)
        s=screen()
        if "Run" in names(s): pick("Run"); continue
        if not s.get("text") and s.get("pos") and s["pos"][0]>0: return True
    return False
def settle():
    for _ in range(10):
        s=screen()
        if "Run" in names(s):
            print("flee from",names(s)[0],flee()); continue
        if s.get("text"):
            r=scene(); print(r.get("outcome"),r.get("log"))
            if r.get("outcome") in ("choice","new_move"): return False
            continue
        if s.get("pos") and s["pos"][0]!=0: return True
        wait(40)
    return False
stuck=0
for i in range(8):
    if not settle(): break
    r=go(3972,6872)
    p=screen().get("pos")
    print(i,r.get("outcome"),p,r.get("distance"),r.get("why"),r.get("nearest"))
    if r.get("outcome")=="arrived": break
    if r.get("outcome")=="blocked":
        stuck+=1
        if stuck==1: stick(0,1,30)
        elif stuck==2: stick(0.6,0.8,30)
        elif stuck==3: stick(-0.6,0.8,30)
        else: break
        print("after stick",screen().get("pos"))
    if r.get("outcome")=="no path": break
if settle():
    for d in ("north","northwest","northeast"):
        r=walk(d,4000,False)
        print(d,r.get("outcome"),screen().get("pos"),r.get("left"),r.get("nearest"),r.get("why"))
        if r.get("outcome") not in ("no path","blocked"): break
s=screen()
print(s.get("candidates"),s.get("exits"))
film()
```

> What’s with this fog?!  
> It’s even worse than the first time we came here...  

### Turn 2230 · 16:49:56

Zacian and Zamazenta have appeared, so this is a story scene. I'll follow it, then walk on north to the altar.

```python
for i in range(10):
    r=scene()
    print(r.get("outcome"),r.get("log"))
    if r.get("outcome") not in ("quiet",): break
    s=screen()
    p=s.get("pos")
    a=stick(0,1,20)
    q=screen().get("pos")
    print(p,q)
    if p and q and p!=q and q[0]!=0: break
    wait(60)
s=screen()
if not s.get("text"):
    for d in ("north","northwest","northeast"):
        r=walk(d,4000,False)
        s=screen()
        print(d,r.get("outcome"),s.get("pos"),r.get("left"),r.get("nearest"),r.get("why"))
        if r.get("outcome") not in ("no path","blocked"): break
    print(s.get("candidates"),s.get("exits"))
film()
```

> They really are here...  
> The sword and the shield Pokémon! I knew it!  

### Turn 2231 · 16:50:09

The scene is still running and stick input ends the script, so this time I'll only wait and read dialogue.

```python
for i in range(4):
    r=scene()
    print(r.get("outcome"),r.get("log"),r.get("frames"))
    if r.get("outcome")!="quiet": break
    wait(120)
print(screen())
film(200)
```

> Hey! Where’re you going?!  
> We need your help over here!  
> What in the world are you doing?  
> What?! Come off it, Sonia!  
> You must’ve seen that, right?!  
> Those...those...sword and shield Pokémon!  
> They were right in front of us!  
> But then they disappeared into the forest...  
> Hop, you sure you haven’t lost the plot?  
> There was no one here but the two of you...  
> Then were those just...illusions or something?  
> regions, and I finally found something!  
> and the shield Pokémon, called Zamazenta.  
> sometime long, long ago.  
> Did they really?  
> Ta, Sonia. Thanks for digging into it.  
> manage to find that Pokémon again...  
> used to carry are still here, too!  

### Turn 2232 · 16:50:39

The field is free and a bridge lies straight ahead, so I'll cross it north to the altar.

```python
for i in range(6):
    r=walk("north",6000,False)
    s=screen()
    print(i,r.get("outcome"),s.get("pos"),r.get("left"),r.get("nearest"),r.get("why"),s.get("candidates"))
    if s.get("text"):
        q=scene(); print(q.get("outcome"),q.get("log")); break
    if r.get("outcome")=="no path":
        if r.get("nearest"):
            g=go(*r["nearest"]); print("go",g.get("outcome"),screen().get("pos"))
        break
    if r.get("outcome")=="blocked":
        break
    if r.get("outcome")=="screen changed":
        wait(90)
        q=scene(); print(q.get("outcome"),q.get("log")); break
film()
```

### Turn 2233 · 16:50:59

The altar glade is showing its intro shot. I'll let that finish, then walk up to the arch.

```python
r=scene(); print(r.get("outcome"),r.get("log"))
wait(60)
s=screen(); print(s.get("pos"),s.get("candidates"),s.get("exits"))
if not s.get("text"):
    for i in range(4):
        r=walk("north",5000,False)
        s=screen()
        print(i,r.get("outcome"),s.get("pos"),r.get("left"),r.get("nearest"),r.get("why"),s.get("candidates"))
        if s.get("text"): break
        if r.get("outcome") in ("no path","blocked"): break
r=scene(); print(r.get("outcome"),r.get("log"))
film()
```

> Would you take a look at that, Claude!  
> Now that’s something you don’t see every day...  
> This place definitely feels like the stuff of legend.  

### Turn 2234 · 16:51:15

I have control again, so I'll walk up to Hop at the arch.

```python
for i in range(5):
    r=walk("north",5000,False)
    s=screen()
    print(i,r.get("outcome"),s.get("pos"),r.get("left"),r.get("nearest"),r.get("why"),s.get("candidates"))
    if s.get("text"): break
    if r.get("outcome")=="no path":
        if r.get("nearest"): print(go(*r["nearest"]).get("outcome"))
        break
    if r.get("outcome")=="blocked":
        press("A"); wait(20); break
r=scene(); print(r.get("outcome"),r.get("log"))
film()
```

### Turn 2235 · 16:51:29

The camera is showing the rusted sword and shield. I'll follow this scene to the end.

```python
for i in range(4):
    r=scene()
    print(r.get("outcome"),r.get("log"),r.get("frames"))
    if r.get("outcome")!="quiet": break
    wait(120)
print(screen())
film(200)
```

> See that, Claude!  
> The sword and the shield!  
> The legends really were true!  

### Turn 2236 · 16:51:38

I'll climb the steps to the altar stone and examine what's lying there.

```python
stick(0,1,40)
s=screen(); print(s.get("pos"),s.get("candidates"))
if not s.get("text"):
    press("A"); wait(30)
    s=screen()
if s.get("text"):
    for i in range(4):
        r=scene(); print(r.get("outcome"),r.get("log"))
        if r.get("outcome") not in ("quiet","item"): break
        if r.get("outcome")=="item": press("A")
        wait(100)
print(screen())
film()
```

### Turn 2237 · 16:51:50

Stepping onto the platform triggered the next scene, so I'll follow it through to picking up the sword.

```python
for i in range(6):
    r=scene()
    print(r.get("outcome"),r.get("log"),r.get("frames"))
    if r.get("outcome")=="item":
        press("A"); wait(60); continue
    if r.get("outcome")!="quiet": break
    wait(150)
print(screen())
film(200)
```

> It is said that a hero used this sword to halt a terrible disaster in ancient times. But it’s grown rusty and worn.  
> That settles it!  
> I’m taking the shield!  
> as look at it funny.  
> be able to stop the Darkest Day, but...  
> Well, I guess it can’t hurt to have them along!  
> Let’s hope they bring us some good luck!  
> asleep somewhere.  
> help Lee. This is all the help we’ve got!  

### Turn 2238 · 16:52:15

I have the Rusted Sword. I'll save here, then open the Town Map to see if I can fly to Hammerlocke.

```python
press("X"); wait(25); press("R"); wait(45); press("A"); wait(130)
s=screen(); print("save",[t[0] for t in (s.get("text") or [])])
if s.get("text"):
    print(scene().get("log"))
wait(20)
press("X"); wait(30)
s=screen(); print("menu",[t[0] for t in (s.get("text") or [])],s.get("cursor"))
r=pick("TOWN MAP") if any(t[0]=="TOWN MAP" for t in (s.get("text") or [])) else pick("Town Map")
print(r.get("outcome"))
wait(80)
print(screen())
film()
```

> Head to Hammerlocke Stadium in Hammerlocke!  
> Now saving your Pokémon adventure... Don’t turn off the power.  
> You saved your progress!  

### Turn 2239 · 16:52:41

The save worked, and the map shows fly points. I'll press Y to jump to the next destination, Hammerlocke, and see what the cursor picks up.

```python
press("Y"); wait(40)
s=screen(); print([t[0] for t in (s.get("text") or [])],s.get("cursor"))
press("A"); wait(30)
s=screen(); print([t for t in (s.get("text") or [])],s.get("cursor"))
film()
```

> Head to Hammerlocke Stadium in Hammerlocke!  
> You can’t call a Flying Taxi to where you are now.  

### Turn 2240 · 16:52:55

No taxi from inside the Weald. I'll close the map and try the Escape Rope before walking all the way back.

```python
press("A"); wait(20)
for _ in range(5):
    s=screen()
    if not s.get("text"): break
    press("B"); wait(40)
print(screen().get("pos"))
try:
    r=use_item("Escape Rope",None); print(r)
except Exception as e:
    print("err",e)
wait(60)
print(screen())
film()
```

> You can’t call a Flying Taxi to where you are now.  
> Head to Hammerlocke Stadium in Hammerlocke!  

### Turn 2241 · 16:53:11

The tool won't use a key item, so I'll open the Bag by hand and check the Key Items pocket.

```python
press("X"); wait(30)
print(pick("BAG").get("outcome")); wait(60)
for i in range(3):
    s=screen(); n=[t[0] for t in (s.get("text") or [])]
    print(i,n,s.get("cursor"))
    if "Escape Rope" in n: break
    press("LEFT"); wait(25)
film()
```

> Head to Hammerlocke Stadium in Hammerlocke!  
> A medicine that can be used to revive a single Pokémon that has fainted. It also restores half of the Pokémon’s max HP.  
> A compact device that automatically collects and records advice when a Trainer is out on an adventure.  

### Turn 2242 · 16:53:32

The Key Items list scrolls past seven rows, so I'll go back and look at the bottom for the Escape Rope.

```python
press("RIGHT"); wait(20); press("RIGHT"); wait(25)
found=False
for i in range(12):
    n=[t[0] for t in (screen().get("text") or [])]
    if "Escape Rope" in n:
        found=True; break
    press("DOWN"); wait(8)
print(found,[x for x in n[:9]])
if found:
    print(pick("Escape Rope").get("outcome")); wait(30)
    s=screen(); print(s.get("text"),s.get("cursor"))
film()
```

> A compact device that automatically collects and records advice when a Trainer is out on an adventure.  
> Use it by the water to fish up various kinds of Pokémon.  
> A letter of recommendation that you’ll need in order to participate in the Gym Challenge.  
> A stone found in the Galar region with a mysterious power. It’s said that your dreams come true if you find one.  
> A Wishing Star has been affixed to it. It lets out a light that allows Pokémon to Dynamax when at a Power Spot.  
> Everything you need to set up a tent and get cooking in a Wild Area or at a camping spot.  
> A device that allows you to access the Pokémon storage system. There are some places where it won’t work.  

### Turn 2243 · 16:53:54

I do have an Escape Rope, one row below the cursor. I'll select it and use it.

```python
press("DOWN"); wait(20)
n=[t[0] for t in (screen().get("text") or [])]
i=n.index("Key Items") if "Key Items" in n else -1
print(n[i+1:i+3])
if n[i+1]=="Escape Rope":
    press("A"); wait(30)
    s=screen(); t=[x[0] for x in (s.get("text") or [])]; print(t,s.get("cursor"))
    if "Use this item" in t: print(pick("Use this item").get("outcome")); wait(60)
    elif "Use" in t: print(pick("Use").get("outcome")); wait(60)
    s=screen(); print([x[0] for x in (s.get("text") or [])],s.get("cursor"),s.get("pos"))
film()
```

> A device that allows you to access the Pokémon storage system. There are some places where it won’t work.  
> A long and durable rope. Use it to escape instantly from locations like caves or dungeons. It can be used any number of times.  
> You used an Escape Rope.  

### Turn 2244 · 16:54:11

The Escape Rope worked. I'll clear the message, wait to be moved outside, then fly to Hammerlocke.

```python
press("A"); wait(120)
for _ in range(6):
    s=screen()
    if s.get("text"):
        r=scene(); print(r.get("outcome"),r.get("log"))
        if r.get("outcome")!="quiet": break
    elif s.get("pos") and s["pos"][0]!=0: break
    wait(50)
s=screen(); print(s.get("pos"),s.get("place"),s.get("text"))
if not s.get("text"):
    press("X"); wait(30)
    print(pick("TOWN MAP").get("outcome")); wait(80)
    press("Y"); wait(40); press("A"); wait(30)
    s=screen(); print([t[0] for t in (s.get("text") or [])],s.get("cursor"))
film()
```

> A long and durable rope. Use it to escape instantly from locations like caves or dungeons. It can be used any number of times.  
> You used an Escape Rope.  
> Head to Hammerlocke Stadium in Hammerlocke!  

### Turn 2245 · 16:54:41

Yes to the taxi. After landing I'll check where I am and what's around.

```python
print(pick("Yes").get("outcome"))
wait(200)
for _ in range(8):
    s=screen()
    if s.get("pos") and s["pos"][0]!=0 and not s.get("text") and s["pos"]!=[18591,1825,55326]: break
    if s.get("text"):
        r=scene(); print(r.get("outcome"),r.get("log"))
        if r.get("outcome")!="quiet": break
    wait(60)
wait(60)
s=screen()
print(s.get("pos"),s.get("place"),s.get("text"))
print(s.get("candidates")); print(s.get("exits"))
film()
```

> Head to Hammerlocke Stadium in Hammerlocke!  

### Turn 2246 · 16:55:22

The Pokémon Center door is right behind me, so I'll go in and heal to restore PP before facing Rose.

```python
s=screen()
print(s.get("candidates",[]), s.get("exits"))
r=stick(0,1,40)
r=wait(60)
s=screen()
print(s.get("pos"), s.get("place"), s.get("candidates",[]))
if s.get("pos") and s["pos"][2]<5000:
    print(go(1030,1000))
    press("A")
    print(scene())
```

### Turn 2247 · 16:55:38

I'll step up to the nurse, heal the team, then leave and look for the stadium.

```python
print(stick(0,1,20))
press("A")
r=scene()
print(r["outcome"], r.get("log"), r["state"].get("text"))
if r["outcome"]=="choice":
    t=[x[0] for x in r["state"].get("text",[])]
    y=[x for x in t if x.lower().startswith("yes")]
    if y:
        pick(y[0]); wait(30)
        r=scene(); print(r["outcome"], r.get("log"))
        wait(40)
        r=scene(); print(r["outcome"], r.get("log"))
        print(party())
```

> Welcome to the Pokémon Center!  
> Still hard at work today, are you?  
> Would you like to rest your Pokémon?  
> I’ll take your Pokémon for a few seconds, then.  

### Turn 2248 · 16:55:55

Healing is nearly done, so I'll finish the dialogue, leave and head through the arch to the north towards the stadium.

```python
wait(60)
r=scene(); print(r["outcome"], r.get("log"))
wait(20)
r=go(1030,1340); r=stick(0,-1,45); wait(70)
s=screen(); print(s.get("pos"), s.get("place"), s.get("candidates",[]), s.get("exits"))
if s["pos"][2]>5000:
    print(walk("east",distance=900))
    print(walk("north",distance=3000))
    s=screen(); print(s.get("pos"), s.get("candidates",[]), s.get("exits"))
```

> rest of your team should be all better now!  
> We hope to see you again!  
> Wedgehurst Station now.  

### Turn 2249 · 16:56:15

The screen has gone black, so a transition or story scene is starting and I'll follow it.

```python
wait(60)
r=scene(); print(r["outcome"], r.get("log"))
wait(60)
r=scene(); print(r["outcome"], r.get("log"))
s=screen(); print(s.get("pos"), s.get("place"), s.get("text"), s.get("candidates",[]), s.get("exits"))
```

> Well, if it isn’t Claude and Hop!  
> It’s a real shame, the way things have turned out.  
> Match, then something like this has to happen!  
> the key to saving Galar’s future?  
> It all seems a bit mad, if you ask me...  
> I can’t follow at all how that’s supposed to work.  
> Day or the chairman or whatever!  
> I’m going ahead! I’m off to help my brother!  
> And he’s gone... That Hop never changes.  
> Always in a rush about something, isn’t he?  
> The key thing is that no one’s been harmed.  
> Pokémon, and we’ve got everyone evacuated.  
> And you, you’re fixing to help our Champion?  
> To save everyone in the Galar region?  
> That’s where I’m going now!  

### Turn 2250 · 16:56:44

I'll answer Raihan and carry on to the stadium.

```python
pick("Of course I am"); wait(30)
r=scene(); print(r["outcome"], r.get("log"))
wait(60)
r=scene(); print(r["outcome"], r.get("log"))
s=screen(); print(s.get("pos"), s.get("text"), s.get("candidates",[]), s.get("exits"))
if r["outcome"]=="quiet" and not s.get("text"):
    print(walk("north",distance=4000))
    wait(30)
    s=screen(); print(s.get("pos"), s.get("text"), s.get("candidates",[]), s.get("exits"))
```

> ever challenger, along with his fiercest rival...  
> all teaming up against the Darkest Day...  
> I almost feel sorry for it!  
> Go on then, our great challenger!  
> Into Hammerlocke Stadium with you!  

### Turn 2251 · 16:56:55

The way north is open, so I'll walk around Raihan and into the stadium.

```python
print(go(19650,11600))
r=walk("north",distance=6000); print(r)
wait(40)
s=screen(); print(s.get("pos"), s.get("place"), s.get("text"), s.get("candidates",[]), s.get("exits"))
if s.get("pos") and s["pos"][2]>8000:
    print(walk("north",distance=6000)); wait(40)
    s=screen(); print(s.get("pos"), s.get("text"), s.get("candidates",[]), s.get("exits"))
```

### Turn 2252 · 16:57:04

I'll go to the reachable point under the gate and push north through the entrance.

```python
r=go(19637,9251); print(r["outcome"], r.get("state"))
s=screen(); print(s.get("pos"), s.get("text"))
if not s.get("text"):
    pad([[90,[0,1],"B"]])
    wait(60)
    s=screen(); print(s.get("pos"), s.get("place"), s.get("text"), s.get("candidates",[]), s.get("exits"))
    r=scene(); print(r["outcome"], r.get("log"))
```

### Turn 2253 · 16:57:18

The lift to the power plant is the door on the right, so I'll put Ember in front for Rose, save, and walk to it.

```python
r=swap("Clay","Ember"); print(r)
wait(20)
press("X"); wait(25); press("R"); wait(45); press("A"); wait(130)
s=screen(); print(s.get("text"), s.get("pos"))
r=scene(); print(r["outcome"], r.get("log"))
r=follow(240,225,355,166); print(r)
wait(20)
s=screen(); print(s.get("pos"), s.get("text"), s.get("candidates",[]), s.get("exits"))
```

### Turn 2254 · 16:58:33

The frame counter was reset, so the game seems to have restarted at this spot and my last block left no result. I'll check the party order, then run those steps again.

```python
p=party(); print([ (x["name"],x["hp"],x["max_hp"]) for x in p.get("party",[])], p.get("reason"))
if p.get("party") and p["party"][0]["name"]!="Ember":
    print(swap("Clay","Ember"))
    wait(20)
s=screen(); print(s.get("pos"), s.get("text"))
```

> Head for the underground power plant that lies beneath Hammerlocke Stadium!  
> Which Pokémon do you want to swap with?  

### Turn 2255 · 16:59:04

Ember leads now, so I'll save and walk to the lift door on the right.

```python
press("X"); wait(25); press("R"); wait(45); press("A"); wait(130)
s=screen(); print(s.get("text"), s.get("pos"))
r=follow(240,225,355,166); print(r)
wait(20)
s=screen(); print(s.get("pos"), s.get("text"), s.get("candidates",[]), s.get("exits"))
```

> Head for the underground power plant that lies beneath Hammerlocke Stadium!  
> Now saving your Pokémon adventure... Don’t turn off the power.  
> You saved your progress!  

### Turn 2256 · 16:59:23

The save worked, so I'll walk to the lift in the right-hand wall by position.

```python
r=go(1950,2800); print(r["outcome"], r.get("trail",[])[-1:])
s=screen(); print(s.get("pos"), s.get("text"), s.get("candidates",[]))
if not s.get("text"):
    r=stick(1,0,40)
    wait(30)
    s=screen(); print(s.get("pos"), s.get("place"), s.get("text"), s.get("candidates",[]), s.get("exits"))
```

> You must help me!  

### Turn 2257 · 16:59:33

Oleana has stopped me, so I'll follow her scene.

```python
for i in range(4):
    r=scene(); print(r["outcome"], r.get("log"))
    if r["outcome"]!="quiet": break
    s=screen()
    print(s.get("pos"), s.get("place"), s.get("text"), s.get("candidates",[]), s.get("exits"))
    wait(60)
```

> You must help me!  
> I-I mean, please, help me!  
> the Dynamax Pokémon in the stadium, but...  
> go on a rampage...  
> the underground power plant would collapse!  
> Mr. Rose is down there right now!  
> your assistance!  
> plant and stop Mr. Rose!  
> what causes Dynamaxing.  
> will Dynamax and go berserk!  
> lift over there to reach him.  
> brother, too, but who knows what is going on...  

### Turn 2258 · 17:00:01

Oleana sends me down in the lift, so I'll go round her to the lift door on the right.

```python
r=go(1800,3250); print(r["outcome"], r.get("state",{}).get("pos"))
r=go(2050,2950); print(r["outcome"], r.get("why"), r.get("nearest"))
s=screen(); print(s.get("pos"), s.get("text"), s.get("candidates",[]))
if not s.get("text"):
    r=stick(1,0.2,40)
    wait(40)
    s=screen(); print(s.get("pos"), s.get("place"), s.get("text"), s.get("candidates",[]), s.get("exits"))
```

### Turn 2259 · 17:00:14

I'm standing right at the lift, facing it, so I'll press A and follow what happens.

```python
press("A"); wait(20)
s=screen(); print(s.get("text"), s.get("cursor"))
for i in range(5):
    r=scene(); print(r["outcome"], r.get("log"), r["state"].get("pos"), r["state"].get("text"))
    if r["outcome"]!="quiet": break
    if i>=2: break
    wait(60)
```

### Turn 2260 · 17:00:34

The lift brought me to the Energy Plant, where the corridor leads left, so I'll walk west.

```python
r=walk("west",distance=6000); print(r["outcome"], r.get("why"), r.get("nearest"), r["state"].get("pos"))
wait(30)
s=screen(); print(s.get("pos"), s.get("place"), s.get("text"), s.get("candidates",[]), s.get("exits"))
r=scene(); print(r["outcome"], r.get("log"), r["state"].get("text"))
```

### Turn 2261 · 17:00:49

I walked just past a second lift door, so I'll step back in front of it and use it.

```python
r=go(4210,9050); print(r["outcome"], r["state"].get("pos"))
stick(0,1,25); wait(10)
s=screen(); print(s.get("pos"))
r=press("A"); wait(40)
for i in range(3):
    r=scene(); s=r["state"]; print(r["outcome"], r.get("log"), s.get("pos"), s.get("text"), s.get("place"))
    if r["outcome"]!="quiet" : break
    if i<2: wait(60)
```

> Now’s not the time to use this...  
> Try talking to Chairman Rose!  

### Turn 2262 · 17:01:04

That lift stays shut until I talk to Rose, and there's an opening just to the right, so I'll go around that corner and north.

```python
r=go(4950,9065); print(r["outcome"], r["state"].get("pos"))
r=walk("north",distance=3000); print(r["outcome"], r.get("why"), r.get("nearest"), r["state"].get("pos"))
wait(30)
r=scene(); s=r["state"]; print(r["outcome"], r.get("log"), s.get("pos"), s.get("text"), s.get("candidates"), s.get("place"))
```

> Stopping the Darkest Day!  

### Turn 2263 · 17:01:21

I've reached Rose, so I'll answer him and follow the scene into the battle.

```python
pick("Stopping the Darkest Day!"); wait(30)
r=scene(); print(r["outcome"], r.get("log"), r["state"].get("text"))
if r["outcome"]=="quiet":
    wait(60)
    r=scene(); print(r["outcome"], r.get("log"), r["state"].get("text"))
```

> What are you talking about?  
> the ultimate Pokémon—Eternatus!  
> Must I explain myself?  
> seem that I am doing something terrible.  
> I don’t expect you to understand.  
> energy to ensure everlasting prosperity.  
> It is my purpose, my duty, my destiny!  
> our experiments to awaken Eternatus!  
> with my plan to protect the future of Galar!  
> You are challenged by Macro Cosmos’s Rose!  

### Turn 2264 · 17:01:51

Rose's battle is starting; I'll see his first Pokémon and, if it is Escavalier, open with Flame Charge, which should be accurate and very effective.

```python
r=advance(); wait(10)
r=battle_wait(); print(r)
s=screen(); t=[x[0] for x in s.get("text",[])]; print(t)
if any("Escavalier" in x for x in t):
    move("Flame Charge")
```

> You are challenged by Macro Cosmos’s Rose!  
> Macro Cosmos’s Rose sent out Escavalier!  
> I know you can do it!  
> Ember used Flame Charge!  
> It’s super effective!  
> Ember’s Speed rose!  
> The opposing Escavalier fainted!  
> You’re pretty tough... Yes, entirely too tough.  
> Don’t you think that’s unfair?  
> Your Pokémon gained Exp. Points!  
> Ember grew to Lv. 58!  
> Dojo grew to Lv. 56!  
> Macro Cosmos’s Rose is about to send out Klinklang.  

### Turn 2265 · 17:02:50

Escavalier is down in one hit and Ember is faster now, so I'll keep Ember in and use Pyro Ball on Klinklang.

```python
advance(); wait(10); battle_wait()
pick("Keep current Pokémon"); wait(30)
r=battle_wait(); print(r["outcome"])
t=[x[0] for x in screen().get("text",[])]; print(t)
if "Fight" in t: move("Pyro Ball")
```

> Macro Cosmos’s Rose is about to send out Klinklang.  
> Will you switch your Pokémon?  
> Macro Cosmos’s Rose sent out Klinklang!  
> Ember used Pyro Ball!  
> It’s super effective!  
> The opposing Klinklang fainted!  
> Your Pokémon gained Exp. Points!  

### Turn 2266 · 17:03:32

Ferrothorn is doubly weak to Fire, so I'll keep Ember in and use Pyro Ball, which avoids Iron Barbs.

```python
advance(); wait(10); battle_wait()
pick("Keep current Pokémon"); wait(30)
r=battle_wait(); print(r["outcome"])
t=[x[0] for x in screen().get("text",[])]; print(t)
if "Fight" in t: move("Pyro Ball")
```

> Macro Cosmos’s Rose is about to send out Ferrothorn.  
> Will you switch your Pokémon?  
> Macro Cosmos’s Rose sent out Ferrothorn!  
> Ember used Pyro Ball!  
> It’s super effective!  
> The opposing Ferrothorn fainted!  
> Your Pokémon gained Exp. Points!  
> Macro Cosmos’s Rose is about to send out Perrserker.  

### Turn 2267 · 17:04:13

Perrserker is Steel too, so I'll stay in with Ember and use Pyro Ball again.

```python
advance(); wait(10); battle_wait()
pick("Keep current Pokémon"); wait(30)
r=battle_wait(); print(r["outcome"])
t=[x[0] for x in screen().get("text",[])]; print(t)
if "Fight" in t: move("Pyro Ball")
```

> Macro Cosmos’s Rose is about to send out Perrserker.  
> Will you switch your Pokémon?  
> Macro Cosmos’s Rose sent out Perrserker!  
> Ember used Pyro Ball!  
> It’s super effective!  
> The opposing Perrserker fainted!  
> Your Pokémon gained Exp. Points!  
> Macro Cosmos’s Rose is about to send out Copperajah.  

### Turn 2268 · 17:05:00

Copperajah is his ace and will probably Gigantamax with a Ground move, which threatens Ember, so I'll keep the faster Ember at full HP and Dynamax with Max Flare.

```python
advance(); wait(10); battle_wait()
pick("Keep current Pokémon"); wait(30)
r=battle_wait(); print(r["outcome"])
t=[x[0] for x in screen().get("text",[])]; print(t)
if "Fight" in t: max_move("Pyro Ball",4)
```

> Macro Cosmos’s Rose is about to send out Copperajah.  
> Will you switch your Pokémon?  
> Oh, oh? Down to my last Pokémon...  
> Hmm, this isn’t looking too good...  
> Macro Cosmos’s Rose sent out Copperajah!  

### Turn 2269 · 17:05:38

Dynamax is under way, so I'll keep watching until the turn resolves.

```python
for i in range(6):
    wait(60)
    r=battle_wait(); print(r["outcome"], r["state"].get("text"))
    if r["outcome"]!="quiet": break
```

> Ember used Max Flare!  
> It’s super effective!  
> The sunlight turned harsh!  
> The opposing Copperajah fainted!  
> Your Pokémon gained Exp. Points!  
> Sage grew to Lv. 47!  
> You defeated Macro Cosmos’s Rose!  
> I’d forgotten how great Pokémon battles are!  
> It’s been so long since I battled...  
> That sure was satisfying.  
> You got 11,400 for winning!  

### Turn 2270 · 17:07:10

Rose is beaten without Ember taking a hit, so I'll follow the scene that comes next.

```python
for i in range(4):
    r=scene(); s=r["state"]; print(r["outcome"], r.get("log"), s.get("pos"), s.get("text"), s.get("place"), s.get("candidates"), s.get("exits"))
    if r["outcome"]!="quiet": break
    if i and s.get("place"): break
    wait(60)
```

> Most impressive, Claude!  
> grace our beloved Galar region!  
> Championship Match between you two.  
> Gym Challenge and everything!  
> It’s too bad, but it can’t be helped...  
> couldn’t control it.  
> of abandoning the match.  
> to rescue a princess from a dragon!  
> I do tend to ramble on, I know.  
> I love to make speeches.  
> But I think I can stop talking now.  
> Eternatus by now.  
> If you’re curious, you can take the lift up.  
> And I trust you’ll be going too, right, Hop?  
> Champion is doing!  
> You don’t get it, do you, Chairman?  
> Gym Challenge you organized!  

### Turn 2271 · 17:08:20

Rose is done and the lift up is next, so I'll put Clay in front for Eternatus, save by hand and walk back to the lift.

```python
r=swap("Ember","Clay"); print(r.get("outcome"), r.get("order"), r.get("party"))
wait(20)
press("X"); wait(25); press("R"); wait(45); press("A"); wait(130)
s=screen(); print(s.get("text"), s.get("pos"))
r=walk_path([[4974,7000],[4974,9065],[4230,9063]]); print(r.get("outcome"))
s=screen(); print(s.get("pos"), s.get("text"))
if s.get("pos")[2]>9000 and not s.get("text"):
    stick(0,1,15); press("A"); wait(40)
    r=scene(); s=r["state"]; print(r["outcome"], r.get("log"), s.get("pos"), s.get("text"), s.get("place"))
```

> Head for the roof of Hammerlocke Stadium!  
> Which Pokémon do you want to swap with?  
> Now saving your Pokémon adventure... Don’t turn off the power.  
> You saved your progress!  

### Turn 2272 · 17:08:57

The save went through and the stop was a false alarm, so I'll carry on to the lift and ride it up.

```python
for i in range(4):
    r=walk_path([[4974,9065],[4230,9063]] if screen()["pos"][2]<8950 else [[4230,9063]]); print(r.get("outcome"), r["state"].get("pos"))
    if r.get("outcome")!="wild alert": break
s=screen()
if s.get("pos")[2]>9000 and abs(s["pos"][0]-4230)<200 and not s.get("text"):
    stick(0,1,15); press("A"); wait(40)
    for i in range(2):
        r=scene(); s=r["state"]; print(r["outcome"], r.get("log"), s.get("pos"), s.get("text"), s.get("place"), s.get("exits"))
        if r["outcome"]!="quiet": break
        if i==0: wait(60)
```

> All right, Claude?  
> I’m ready for anything. Are you?  

### Turn 2273 · 17:09:03

Hop is waiting here, so I'll hear him out and see whether he asks a question.

```python
r=scene(); s=r["state"]; print(r["outcome"], r.get("log"), s.get("pos"), s.get("text"), s.get("place"))
if r["outcome"]=="quiet":
    wait(60); r=scene(); s=r["state"]; print(r["outcome"], r.get("log"), s.get("pos"), s.get("text"), s.get("place"), s.get("candidates"))
```

> All right, Claude?  
> I’m ready for anything. Are you?  

### Turn 2274 · 17:09:09

The whole team is healthy, saved and Clay leads, so I'll say yes and follow the scene up to the roof.

```python
pick("Of course!"); wait(30)
for i in range(6):
    r=scene(); s=r["state"]; print(r["outcome"], r.get("log"), s.get("pos"), s.get("text"), s.get("place"), s.get("candidates"), s.get("exits"))
    if r["outcome"]!="quiet": break
    if i>=1 and s.get("place"): break
    wait(60)
```

> Wouldn’t expect any less from my rival!  
> Now, come on! We’ve got to help Lee!  

### Turn 2275 · 17:09:22

We're up on the roof level, with a staircase to the right leading up, so I'll climb it.

```python
r=walk("east",distance=700); print(r["outcome"], r["state"].get("pos"))
r=walk("north",distance=4000); print(r["outcome"], r.get("why"), r.get("nearest"), r["state"].get("pos"))
wait(30)
s=screen(); print(s.get("pos"), s.get("place"), s.get("text"), s.get("candidates",[]), s.get("exits"))
if s.get("text"):
    r=scene(); print(r["outcome"], r.get("log"), r["state"].get("text"))
```

### Turn 2276 · 17:09:30

Leon and Charizard are facing Eternatus and a scene has started, so I'll follow it.

```python
for i in range(8):
    r=scene(); s=r["state"]; print(r["outcome"], r.get("log"), s.get("pos"), s.get("text"))
    if r["outcome"]!="quiet": break
    wait(60)
```

> You came to help me in spite of the danger?  
> Thanks, Hop. And you, Claude.  
> You two really have grown tremendously!  
> But no need for you kids to worry.  
> was keeping my team from Dynamaxing, but...  
> we’ve had a champion time all the same!  
> members have really worn Eternatus down.  
> Then everything will be back to normal.  
> It’s going to be a real champion catch!  

### Turn 2277 · 17:10:01

Leon is about to throw his ball, so I'll follow the scene until the battle's command screen.

```python
for i in range(10):
    wait(60)
    r=scene(); s=r["state"]; print(r["outcome"], r.get("log"), s.get("pos"), s.get("text"))
    if r["outcome"]!="quiet": break
if r["outcome"]=="battle":
    print(battle_wait())
```

### Turn 2278 · 17:10:13

The cutscene is still playing without dialogue, so I'll wait longer in one go.

```python
wait(300)
r=scene(); s=r["state"]; print(r["outcome"], r.get("log"), s.get("pos"), s.get("text"))
```

### Turn 2279 · 17:10:25

Eternatus has broken free and the scene is still moving, so I'll keep following it in short steps.

```python
for i in range(6):
    r=scene(); s=r["state"]; print(r["outcome"], r.get("log"), s.get("pos"), s.get("text"))
    if r["outcome"]!="quiet": break
```

> Eternatus appeared!  
> I know you can do it!  
> Eternatus is exerting its pressure!  

### Turn 2280 · 17:10:47

Eternatus is Lv. 60 and Clay is at full health, so I'll hit its Poison typing with High Horsepower.

```python
move("High Horsepower")
```

> Eternatus used Cross Poison!  
> It’s not very effective...  
> Clay used High Horsepower!  
> It’s super effective!  

### Turn 2281 · 17:11:04

Perfect: only 16 damage taken and Eternatus is at 38 percent, so by my estimate Clay survives any normal hit and finishes it now.

```python
move("High Horsepower")
```

> Eternatus used Flamethrower!  
> Clay used High Horsepower!  
> It’s super effective!  

### Turn 2282 · 17:11:48

Eternatus's first phase is down at 0 percent, so I'll follow the cutscene into the second phase and stop at the next choice or battle screen.

```python
r = scene(3000)
print(r.get("outcome"), r.get("log"))
s = screen()
n = 0
while r.get("outcome") == "quiet" and n < 5:
    r = scene(3000)
    print(n, r.get("outcome"), r.get("log"))
    n += 1
print(screen().get("text"))
```

### Turn 2283 · 17:11:58

The cutscene with giant Eternatus is playing, so I'll wait through it in chunks and stop at the first battle or choice.

```python
for i in range(12):
    wait(150)
    r = scene(3000)
    print(i, r.get("outcome"), r.get("log"))
    if r.get("outcome") != "quiet":
        break
print(screen().get("text"))
```

> Eternatus appeared!  
> I know you can do it!  
> Let’s take it on together, Claude!  

### Turn 2284 · 17:12:29

Clay is back to 176/176 for the second phase. I'll wait for the command screen and use High Horsepower.

```python
s = battle_wait()
print(s.get("outcome"), s.get("state",{}).get("text"))
if s.get("outcome") == "quiet":
    wait(60)
    s = battle_wait()
    print(s.get("outcome"))
r = move("High Horsepower")
print(r.get("outcome"))
```

> Eternatus is exerting its pressure!  

### Turn 2285 · 17:12:36

The cursor is already on Eternatus, so I'll confirm the target and watch the turn.

```python
press("A")
wait(20)
for i in range(6):
    r = battle_wait()
    print(i, r.get("outcome"))
    if r.get("outcome") != "quiet":
        break
    wait(60)
print(screen().get("text"))
```

> Eternatus is storing its energy...  
> a mysterious power.  
> What? I can’t use any moves!  

### Turn 2286 · 17:12:48

The mysterious power blocks our moves this turn, so I'll choose the attack again to pass the turn and set off the Sword and Shield event.

```python
r = move("High Horsepower")
print(r.get("outcome"))
if r.get("outcome") == "choice":
    press("A")
    wait(20)
    for i in range(6):
        b = battle_wait()
        print(i, b.get("outcome"))
        if b.get("outcome") != "quiet":
            break
        wait(60)
```

> Eternatus is storing its energy...  
> a mysterious power.  

### Turn 2287 · 17:13:03

Hop has remembered the sword and shield, so I'll take one more turn and follow whatever event comes next.

```python
r = move("High Horsepower")
print(r.get("outcome"))
if r.get("outcome") == "choice":
    press("A")
    wait(20)
    for i in range(10):
        b = battle_wait()
        print(i, b.get("outcome"))
        if b.get("outcome") != "quiet":
            break
        wait(60)
print(screen().get("text"))
```

> Eternatus is storing its energy...  
> a mysterious power.  
> and rusted, but there’s got to be some use to it!  
> Leave it to me!  

### Turn 2288 · 17:13:20

Hop is telling me to use the sword, so I'll answer "I got it!" and follow the legendaries' arrival to the next command screen.

```python
print(pick("I got it!").get("outcome"))
for i in range(15):
    wait(60)
    b = battle_wait()
    t = screen().get("text")
    print(i, b.get("outcome"), t)
    if b.get("outcome") != "quiet":
        break
```

> and rusted, but there’s got to be some use to it!  

### Turn 2289 · 17:13:29

The scene has moved to the altar in the Slumbering Weald, so I'll keep following it until the battle resumes.

```python
for i in range(20):
    wait(150)
    r = scene(3000)
    print(i, r.get("outcome"), r.get("log"))
    if r.get("outcome") != "quiet":
        break
print(screen().get("text"))
```

### Turn 2290 · 17:13:41

The altar cutscene is still running, and my notes say repeated `scene()` calls without waits get through silent parts.

```python
for i in range(40):
    r = scene(3000)
    if r.get("outcome") != "quiet" or r.get("log"):
        print(i, r.get("outcome"), r.get("log"))
    if r.get("outcome") != "quiet":
        break
print(screen().get("text"))
```

### Turn 2291 · 17:13:51

Zacian and Zamazenta have appeared. Repeating `scene()` barely moves the frames, so I'll mix in shorter waits this time.

```python
for i in range(12):
    wait(90)
    r = scene(3000)
    if r.get("outcome") != "quiet" or r.get("log"):
        print(i, r.get("outcome"), r.get("log"))
    if r.get("outcome") != "quiet":
        break
```

### Turn 2292 · 17:14:46

The sword and shield are transforming the pair now, so the battle should resume soon and I'll wait for its command screen.

```python
for i in range(9):
    wait(120)
    b = battle_wait()
    if b.get("outcome") not in ("quiet", "field"):
        print(i, b.get("outcome"))
        break
print(screen().get("text"))
```

> Zacian’s Attack rose!  
> Zamazenta’s Defense rose!  
> Eternatus is exerting its pressure!  

### Turn 2293 · 17:15:23

The Bag is open again and the two legendaries are fighting beside us. Clay is at full HP, so I'll hit Eternatus with a super effective High Horsepower.

```python
r = move("High Horsepower")
print(r.get("outcome"))
if r.get("outcome") == "choice":
    press("A")
    wait(20)
    for i in range(10):
        b = battle_wait()
        print(i, b.get("outcome"))
        if b.get("outcome") != "quiet":
            break
        wait(60)
print(screen().get("text"))
```

> Zacian used Howl!  
> Claude’s Clay’s Attack rose!  
> Hop’s Dubwool’s Attack rose!  
> Zacian’s Attack rose!  
> Zamazenta’s Attack rose!  
> Zamazenta used Light Screen!  
> Light Screen made your team stronger against special moves!  
> Eternatus used Max Wyrmwind!  
> The Attack of your ally Pokémon fell!  
> Hop’s Dubwool used Double-Edge!  
> Hop’s Dubwool was damaged by the recoil!  
> Hey, looks like we can use our moves now!  
> Thanks to Zacian and Zamazenta, that is!  
> Claude’s Clay used High Horsepower!  
> It’s super effective!  

### Turn 2294 · 17:16:24

Light Screen is up, Clay is untouched at 176/176, and our moves work now. I'll use High Horsepower again.

```python
r = move("High Horsepower")
print(r.get("outcome"))
if r.get("outcome") == "choice":
    press("A")
    wait(20)
    for i in range(12):
        b = battle_wait()
        print(i, b.get("outcome"))
        if b.get("outcome") != "quiet":
            break
        wait(60)
print(screen().get("text"))
```

> Zacian used Behemoth Blade!  
> Zamazenta used Behemoth Bash!  
> Eternatus used Max Flare!  
> It’s super effective!  
> The sunlight turned harsh!  
> Hop’s Dubwool used Double-Edge!  
> Hop’s Dubwool was damaged by the recoil!  
> Claude’s Clay used High Horsepower!  

### Turn 2295 · 17:17:31

Eternatus has dropped to about half, and Clay hasn't been hit yet. Light Screen should soften a sun-boosted Max Flare, so I'll keep attacking to end this quickly.

```python
r = move("High Horsepower")
print(r.get("outcome"))
if r.get("outcome") == "choice":
    press("A")
    wait(20)
    for i in range(12):
        b = battle_wait()
        print(i, b.get("outcome"))
        if b.get("outcome") != "quiet":
            break
        wait(60)
print(screen().get("text"))
```

> Zacian used Behemoth Blade!  
> Zamazenta used Behemoth Bash!  
> Eternatus used Max Wyrmwind!  
> The Attack of your ally Pokémon fell!  
> Hop’s Dubwool fainted!  
> Claude’s Clay used High Horsepower!  
> It’s super effective!  
> Hop sent out Snorlax!  

### Turn 2296 · 17:18:31

Eternatus is down to around a quarter and Clay is still at full HP, so I'll go for High Horsepower again.

```python
r = move("High Horsepower")
print(r.get("outcome"))
if r.get("outcome") == "choice":
    press("A")
    wait(20)
    for i in range(12):
        b = battle_wait()
        print(i, b.get("outcome"))
        if b.get("outcome") != "quiet":
            break
        wait(60)
print(screen().get("text"))
```

> Zacian used Behemoth Blade!  
> Zamazenta used Behemoth Bash!  
> Eternatus used Max Ooze!  
> Eternatus’s Sp. Atk rose!  
> Claude’s Clay used High Horsepower!  
> It’s super effective!  
> This is it! Hurry, Claude!  
> Try to catch Eternatus NOW!  

### Turn 2297 · 17:19:36

Eternatus is beaten, and "Don't Catch" is greyed out, so this is a story capture that's mine to keep. I'll pick Catch and check the ball menu.

```python
r = pick("Catch")
print(r.get("outcome"))
wait(45)
print(screen().get("text"), screen().get("cursor"))
```

> A good, high-performance Poké Ball that provides a higher success rate for catching Pokémon than a standard Poké Ball.  

### Turn 2298 · 17:19:44

The Great Ball is selected and I expect this story catch to succeed with any ball, so I'll throw it and follow along to the nickname prompt.

```python
r = press("A")
for i in range(14):
    wait(60)
    b = battle_wait()
    if b.get("outcome") not in ("quiet",):
        print(i, b.get("outcome"))
        break
s = screen()
print(s.get("text"), s.get("keyboard"))
```

### Turn 2299 · 17:20:33

Hop is cheering, so the catch seems to have worked. I'll carry on until the nickname or party prompt comes up.

```python
for i in range(8):
    wait(60)
    b = battle_wait()
    if b.get("outcome") != "quiet":
        print(i, b.get("outcome"))
        break
s = screen()
print(s.get("text"), s.get("keyboard"), s.get("cursor"))
```

### Turn 2300 · 17:21:04

The screen is black while the next scene loads, so I'll keep following it and stop at any prompt.

```python
for i in range(8):
    r = scene(3000)
    if r.get("outcome") != "quiet" or r.get("log"):
        print(i, r.get("outcome"), r.get("log"))
    if r.get("outcome") != "quiet":
        break
    wait(60)
s = screen()
print(s.get("text"), s.get("keyboard"), s.get("pos"), s.get("place"))
```

> Three days later...  

### Turn 2301 · 17:21:25

It's three days later, and this looks like a hotel in Wyndon. I'll check the team, including whether Eternatus joined, and look for exits.

```python
p = party()
print(p.get("closed"), p.get("reason"))
for m in p.get("party", []):
    print(m)
s = screen()
print(s.get("pos"), s.get("place"), s.get("exits"), s.get("candidates"))
```

> So, Chairman Rose turned himself in, then?  
> Never thought I’d live to see the day...  

### Turn 2302 · 17:21:29

The scene is still going, with people talking about Rose turning himself in. I'll read on until I can move, then check the team.

```python
for i in range(8):
    r = scene(3000)
    print(i, r.get("outcome"), r.get("log"))
    if r.get("outcome") != "quiet":
        break
    wait(45)
    s = screen()
    if s.get("place") not in (None, "unknown") or s.get("exits"):
        break
s = screen()
print(s.get("pos"), s.get("place"), s.get("exits"), s.get("text"))
```

> catastrophe for the entire region!  
> You reap what you sow, I say.  
> I don’t know about you, but I slept like the dead!  
> but at least things are back to normal now.  
> Zamazenta and Zacian!  
> And still Lee’s...well, he’s being Lee.  
> with you today.  
> It’s a bit much, isn’t it?  
> You sure you’re up for it?  
> I’m not even too sure about him.  
> himself during all that mess.  
> I do understand how he feels, though.  
> see you and him face off in a serious match.  
> The match’ll be at Wyndon Stadium. Where else!  

### Turn 2303 · 17:21:56

We're free to move in the hotel lobby. Before facing Leon I'll read the party and see where Eternatus went.

```python
p = party()
print(p.get("closed"), p.get("reason"))
for m in p.get("party", []):
    print(m)
press("X")
wait(25)
print(pick("POKÉMON").get("outcome"))
wait(60)
press("R")
wait(70)
print(screen().get("text"))
```

> Make your way to Wyndon Stadium for the final match of the Champion Cup!  

### Turn 2304 · 17:22:19

Eternatus is in Box 1, third row, next to Talon, and it's a legitimate story catch. It's a much stronger sixth than Sage, so I'll move to it and open its menu.

```python
press("DOWN"); wait(12)
press("DOWN"); wait(12)
press("RIGHT"); wait(20)
print(screen().get("text"), screen().get("cursor"))
press("A")
wait(30)
print(screen().get("text"), screen().get("cursor"))
```

> What do you want to do with Eternatus?  

### Turn 2305 · 17:22:34

The cursor is on Move. Sage sits in party row 3, level with Eternatus, so I'll carry it two spaces left and swap them.

```python
print(pick("Move").get("outcome"))
wait(20)
press("LEFT"); wait(12)
press("LEFT"); wait(20)
s = screen()
print(s.get("cursor"), [t for t in s.get("text") if t[2] < 200 or t[0].startswith(("Sage","Eter","Talon"))])
```

> What do you want to do with Eternatus?  

### Turn 2306 · 17:22:45

The cursor is on Sage with Eternatus in hand, so I'll drop it there and open its summary to read its stats and moves.

```python
press("A")
wait(35)
s = screen()
print(s.get("cursor"), [t for t in s.get("text") if t[0] in ("Clay","Dojo","Sage","Buoy","Ember","Tapper","Eternatus") or "Lv." in t[0]])
press("PLUS")
wait(60)
print(screen().get("text"))
press("RIGHT")
wait(40)
print(screen().get("text"))
film()
```

### Turn 2307 · 17:23:01

Eternatus is in the party, and it's strong: 256 HP, 197 Sp. Atk and 165 Speed. Every catch needs a nickname under our rules, so I'll head to the Pokémon Center's Name Rater, starting by closing the menus and finding the hotel exit.

```python
for i in range(6):
    press("B")
    wait(35)
    s = screen()
    if s.get("place") and not s.get("text"):
        break
s = screen()
print(s.get("pos"), s.get("place"), s.get("text"))
print(s.get("exits"))
print(s.get("candidates"))
```

> Make your way to Wyndon Stadium for the final match of the Champion Cup!  

### Turn 2308 · 17:23:14

We're back in the lobby. The carpet in front of the reception desk most likely leads to the main doors, so I'll line up with it and walk south.

```python
r = go(1700, 1400)
print(r.get("outcome"), r.get("pos"))
r = walk("south", distance=3000)
print(r.get("outcome"), r.get("pos"), r.get("place"))
s = screen()
print(s.get("pos"), s.get("place"), s.get("exits"), s.get("text"))
```

### Turn 2309 · 17:23:21

There's a way out to the south, and the carpet stairs are just to my right. I'll walk to the nearest reachable point the tool gave, then push on through the doors.

```python
r = go(1847, 3097)
print(r.get("outcome"), r.get("trail", [])[-3:], r.get("why"))
s = screen()
print(s.get("pos"), s.get("exits"), s.get("blocked"))
r = stick(0, -1, 60)
wait(60)
s = screen()
print(s.get("pos"), s.get("place"), s.get("exits"), s.get("text"))
```

> At last! The final match!  

### Turn 2310 · 17:23:33

We're outside the hotel. The quickest way to the Center is a Flying Taxi, so I'll open the map and check the destination before confirming.

```python
press("X"); wait(30)
print(pick("TOWN MAP").get("outcome"))
wait(80)
press("Y"); wait(40)
s = screen()
print(s.get("text"), s.get("cursor"))
```

> Make your way to Wyndon Stadium for the final match of the Champion Cup!  

### Turn 2311 · 17:23:50

The pointer is on a fly spot in central Wyndon. I'll press A to see which place it offers and fly there if it's a Pokémon Center.

```python
press("A"); wait(30)
s = screen()
print(s.get("text"), s.get("cursor"))
```

> Make your way to Wyndon Stadium for the final match of the Champion Cup!  

### Turn 2312 · 17:23:57

The taxi goes to the main Wyndon stop, so I'll take it and check where I land relative to the Center door in my notes.

```python
print(pick("Yes").get("outcome"))
for i in range(6):
    wait(90)
    s = screen()
    if s.get("pos") and s.get("pos") != [6029,10,4787] and s.get("pos") != [0,0,0] and not s.get("text"):
        break
s = screen()
print(s.get("pos"), s.get("place"), s.get("exits"), s.get("text"))
print(s.get("candidates"))
```

> Make your way to Wyndon Stadium for the final match of the Champion Cup!  

### Turn 2313 · 17:24:06

That dropped me right outside the Wyndon Center. I'll go in with the noted door move, heal, and look for the Name Rater.

```python
stick(-0.55, 0.83, 30)
wait(70)
s = screen()
print(s.get("pos"), s.get("place"))
if s.get("pos", [0,0,0])[0] < 5000:
    r = go(1030, 870, True)
    print(r.get("outcome"))
    wait(20)
    r = scene(1500)
    print(r.get("outcome"), r.get("log"))
s = screen()
print(s.get("pos"), s.get("text"), s.get("candidates"))
```

> Good morning! Welcome to the Pokémon Center.  
> Would you like to rest your Pokémon?  

### Turn 2314 · 17:24:21

I'll heal to refill HP and PP, then look around the room for the Name Rater.

```python
print(pick("Yes").get("outcome"))
r = scene(2000)
print(r.get("outcome"), r.get("log"))
wait(20)
s = screen()
print(s.get("pos"), s.get("text"))
print(s.get("candidates"))
print(s.get("exits"))
```

> I’ll take your Pokémon for a few seconds, then.  

### Turn 2315 · 17:24:33

Healing is underway. I'll let it finish, then step back to view the left side, where I remember the nickname service being.

```python
wait(60)
r = scene(2000)
print(r.get("outcome"), r.get("log"))
wait(20)
r = go(800, 1050)
print(r.get("outcome"))
s = screen()
print(s.get("pos"), s.get("text"), s.get("candidates"))
```

> rest of your team should be all better now!  
> We hope to see you again!  
> Wedgehurst Station now.  

### Turn 2316 · 17:25:10

I'll walk to the man behind the left counter, who should be the Name Rater, and talk to him about naming Eternatus.

```python
r=go(460,1070)
print(r.get("outcome"),r.get("trail"))
stick(0,1,8)
wait(5)
press("A")
wait(30)
s=screen()
print(s.get("pos"),s.get("text"))
if s.get("text"):
    a=advance()
    print(a["log"],a["state"].get("text"))
```

> What can I help you with? Zzzrt?  

### Turn 2317 · 17:25:24

That was the Rotomi terminal, so I'll quit and talk to the man in the bowler hat at the counter.

```python
r=pick("Quit")
wait(30)
s=screen()
if s.get("text"):
    a=advance(); print(a["log"])
wait(20)
r=go(620,1085)
print(r.get("outcome"),r.get("trail"))
stick(-1,0,6)
wait(5)
press("A")
wait(40)
s=screen()
print(s.get("pos"),s.get("text"))
if s.get("next_page"):
    a=advance()
    print(a["log"],a["state"].get("text"))
```

> What can I help you with? Zzzrt?  
> Got some Pokémon questions?  
> Feel free to ask away.  

### Turn 2318 · 17:25:41

```python
r=pick("Rate a nickname")
wait(40)
s=screen()
print(s.get("text"))
if s.get("next_page"):
    a=advance(); print(a["log"],a["state"].get("text"))
wait(60)
print(screen())
```

### Turn 2319 · 17:25:51

The cursor is on the first Box slot; I'll move left to the party, down to Eternatus and choose it.

```python
press("LEFT"); wait(12)
press("DOWN"); wait(12)
press("DOWN"); wait(15)
s=screen()
t=[a[0] for a in s.get("text",[])]
print(t[-40:], s.get("cursor"))
if any("Eternatus Lv" in x for x in t) or "No. 890" in t:
    press("A"); wait(40)
    s=screen(); print(s.get("text"))
```

### Turn 2320 · 17:26:02

```python
press("A"); wait(40)
s=screen(); print(s.get("text"),s.get("keyboard"))
if s.get("next_page"):
    a=advance(); print(a["log"],a["state"].get("text"))
```

> What do you want to do with Eternatus?  

### Turn 2321 · 17:26:11

Select Eternatus and follow the Name Rater's dialogue.

```python
press("A"); wait(90)
s=screen(); print(s.get("text"),s.get("keyboard"))
for i in range(3):
    if s.get("next_page"):
        a=advance(); print(a["log"],a["state"].get("text"),a["state"].get("keyboard"))
        wait(20); s=screen()
print(s.get("text"),s.get("cursor"),s.get("keyboard"))
```

> What do you want to do with Eternatus?  
> Hmmm. Eternatus, is it?  
> That is quite a fine nickname.  
> better. What do you think?  

### Turn 2322 · 17:26:28

Yes, and I'll name it "Omen".

```python
press("A"); wait(60)
s=screen()
if s.get("next_page"):
    a=advance(); print(a["log"]); wait(60); s=screen()
print(s.get("text"),s.get("keyboard"))
if s.get("keyboard"):
    print(type_name("Omen")); wait(60)
    a=advance(); print(a["log"],a["state"].get("text"))
```

> You’re right—that does seem to fit it better.  
> Shall I rate another Pokémon’s name?  

### Turn 2323 · 17:26:49

Decline, put Omen (Eternatus) in the lead for Leon's likely Aegislash, save, then head out.

```python
pick("No"); wait(40)
s=screen()
if s.get("text"):
    a=advance(); print(a["log"]); wait(30)
print(screen().get("text"))
r=swap("Clay","Omen"); print(r)
wait(20)
press("X"); wait(25); press("R"); wait(45)
print(screen().get("text"))
press("A"); wait(130)
print(screen().get("text"))
```

> Shall I rate another Pokémon’s name?  
> Well, come back anytime.  
> Make your way to Wyndon Stadium for the final match of the Champion Cup!  
> Which Pokémon do you want to swap with?  

### Turn 2324 · 17:27:16

The swap worked, but the script stopped before the save. I'll save now, then leave the Center.

```python
press("X"); wait(25); press("R"); wait(45)
print(screen().get("text"))
press("A"); wait(130)
print(screen().get("text"))
r=go(1105,1330); print(r.get("outcome"))
stick(0,-1,30); wait(60)
s=screen(); print(s.get("pos"),s.get("place"),s.get("exits"),s.get("candidates"))
```

> Make your way to Wyndon Stadium for the final match of the Champion Cup!  
> Now saving your Pokémon adventure... Don’t turn off the power.  
> You saved your progress!  

### Turn 2325 · 17:27:37

Saved. I'll open the Town Map and step the fly cursor to Wyndon Stadium.

```python
press("X"); wait(30); pick("TOWN MAP"); wait(80)
print(screen().get("text"),screen().get("cursor"))
for i in range(5):
    press("Y"); wait(40)
    s=screen(); print(i,s.get("text"),s.get("cursor"))
    if any("Stadium" in a[0] for a in s.get("text",[])): break
film()
```

> Make your way to Wyndon Stadium for the final match of the Champion Cup!  

### Turn 2326 · 17:27:53

The first Y landed on central Wyndon; the Stadium icon is up and to the right. I'll press Y once more and check what it selects.

```python
press("Y"); wait(40)
press("A"); wait(35)
print(screen().get("text"),screen().get("cursor"))
film(120)
```

> Make your way to Wyndon Stadium for the final match of the Champion Cup!  

### Turn 2327 · 17:28:04

That's the center again. I'll decline and steer the cursor by hand to the Stadium icon.

```python
pick("No"); wait(25)
stick(0.7,0.7,14); wait(15)
print(screen().get("text")[1:3], screen().get("cursor"))
film(60)
```

> Make your way to Wyndon Stadium for the final match of the Champion Cup!  

### Turn 2328 · 17:28:16

The cursor overshot by about double, so I'll come back half as far.

```python
stick(-0.67,-0.74,7); wait(15)
s=screen(); print(s.get("text"),s.get("cursor"))
if any(a[0]=="Go There" for a in s.get("text",[])):
    press("A"); wait(35)
    print(screen().get("text"),screen().get("cursor"))
```

> Make your way to Wyndon Stadium for the final match of the Champion Cup!  

### Turn 2329 · 17:28:27

The cursor is now on the Stadium's fly icon, so yes.

```python
press("A"); wait(200)
for i in range(3):
    s=screen()
    if s.get("pos") and s["pos"]!=[14976,18,16611]: break
    wait(90)
wait(40)
s=screen(); print(s.get("pos"),s.get("place"),s.get("exits"),s.get("candidates"),s.get("text"))
```

> Make your way to Wyndon Stadium for the final match of the Champion Cup!  

### Turn 2330 · 17:28:43

I'm at the Center beside the Stadium. The stairs up to it are on the right, so I'll go east, then north.

```python
r=go(26300,3700); print(r.get("outcome"),r["state"].get("pos"),r.get("trail",[])[-1:])
r=walk("north",distance=1500,center=False); print(r.get("outcome"),r.get("left"))
s=screen(); print(s.get("pos"),s.get("place"),s.get("exits"),s.get("blocked"),s.get("text"))
film()
```

### Turn 2331 · 17:28:48

The planner refuses, so I'll steer directly: a little south, then east toward the stairs.

```python
pad([[8,[0,-1]],[75,[1,0]]])
s=screen(); print(s.get("pos"),s.get("blocked"),s.get("text"))
```

> The final showdown... This is so exciting!  
> I’m cheering for you both! Show us a good match!  

### Turn 2332 · 17:28:54

```python
pad([[20,[0.15,1]],[20,[0.6,0.8]],[80,[0,1]]])
s=screen(); print(s.get("pos"),s.get("text"),s.get("place"))
```

> I’m cheering for you both! Show us a good match!  
> Go on! Show us what you can do!  
> Strong and noble! Claude is the best!  
> Please! Can I have an autograph?!  

### Turn 2333 · 17:29:01

```python
pad([[14,[1,0.05]],[60,[0.05,1]]])
wait(60)
s=screen(); print(s.get("pos"),s.get("text"),s.get("place"),s.get("exits"))
```

### Turn 2334 · 17:29:10

In the lobby. To the reception desk.

```python
r=go(3441,4063); print(r.get("outcome"),r["state"].get("pos"))
stick(0,1,8); wait(4)
press("A"); wait(30)
r=scene(1500); print(r["outcome"],r["log"],r["state"].get("text"))
```

### Turn 2335 · 17:29:19

```python
r=go(3441,4080); print(r.get("outcome"),r["state"].get("pos"))
stick(0,1,8); wait(4)
press("A"); wait(30)
r=scene(1500); print(r["outcome"],r["log"],r["state"].get("text"))
```

> You’ve got to beat Leon! You just have to!  
> I can’t tell who’s going to finally win!  
> The whole world is watching this match!  
> This is the final match against the Champion.  
> Are you ready to face Leon?  
> I’m ready to beat him!  

### Turn 2336 · 17:29:29

The team is healed and the game is saved, so I'm ready.

```python
pick("I’m ready to beat him!"); wait(60)
for i in range(4):
    r=scene(1500); print(r["outcome"],r["log"],r["state"].get("pos"))
    if r["outcome"]!="quiet": break
    wait(75)
s=screen(); print(s.get("pos"),s.get("place"),s.get("text"),s.get("exits"))
```

> Are you ready to face Leon?  
> I’m ready to beat him!  
> onto the pitch!  
> Make your way to Wyndon Stadium for the final match of the Champion Cup!  

### Turn 2337 · 17:29:45

Already in the tunnel. Out onto the pitch.

```python
r=pad([[120,[0,1],"B"]]); 
wait(60)
for i in range(6):
    r=scene(2500); print(r["outcome"],r["log"])
    if r["outcome"] in("battle","choice"): break
    wait(90)
```

> Beat him, Champion!  
> Don’t give up, Claude!  
> My matches are always sold out, but this...  
> I’ve never seen a crowd this wild!  
> and saved the future of the Galar region.  
> Pokémon, Zacian and Zamazenta...  
> to help increase my winning streak!  
> And you’ve even added Eternatus to your party.  
> powerful Pokémon—is that it?  
> Now you’re really getting me excited!  
> final match that’ll go down in Galar’s history!  
> No! A match that’ll change Galar forever!  
> We’re gonna have an absolutely champion time!  

### Turn 2338 · 17:30:27

```python
for i in range(8):
    wait(90)
    r=scene(1500); print(r["outcome"],r["log"])
    if r["outcome"] in("battle","choice"): break
print(screen().get("text"))
```

> You are challenged by Champion Leon!  

### Turn 2339 · 17:30:45

The Championship Match begins. On to the first command screen.

```python
advance(); wait(30)
for i in range(6):
    r=battle_wait(); print(r.get("outcome"))
    if r.get("outcome")!="quiet": break
    wait(60)
m=moves(); print(m)
```

> You are challenged by Champion Leon!  
> Champion Leon sent out Aegislash!  
> crowd fired up!  
> Omen is exerting its pressure!  

### Turn 2340 · 17:31:15

Aegislash as expected, and Flamethrower hits its Steel type hard.

```python
move("Flamethrower")
```

> The opposing Aegislash used King’s Shield!  
> The opposing Aegislash protected itself!  
> Omen used Flamethrower!  

### Turn 2341 · 17:31:33

King's Shield did nothing against a non-contact move, so I'll use Flamethrower again.

```python
move("Flamethrower")
```

> Omen used Flamethrower!  
> It’s super effective!  
> A supereffective hit...  
> I’d expect nothing less from your team!  
> Changed to Blade Forme!  
> The opposing Aegislash used Shadow Ball!  

### Turn 2342 · 17:32:06

Aegislash is in Blade Forme with weak defenses and I'm faster, so Flamethrower should finish it.

```python
move("Flamethrower")
```

> Omen used Flamethrower!  
> It’s super effective!  
> The opposing Aegislash fainted!  
> Your Pokémon gained Exp. Points!  
> Ember grew to Lv. 59!  
> Champion Leon is about to send out Haxorus.  

### Turn 2343 · 17:32:52

Haxorus. The Aegislash damage numbers point to no extra stat investment, so Haxorus should top out around 161 Speed against Omen's 165. Dynamax Cannon should then knock it out in one hit. I'm keeping Omen in.

```python
advance(); wait(10)
r=battle_wait(); print(r.get("outcome"), r["state"].get("text"))
r=pick("Keep current Pokémon"); print(r.get("outcome"))
wait(30)
for i in range(4):
    r=battle_wait(); print(r.get("outcome"))
    if r.get("outcome")!="quiet": break
    wait(60)
if r.get("outcome")=="commands":
    move("Dynamax Cannon")
```

> Champion Leon is about to send out Haxorus.  
> Will you switch your Pokémon?  
> Champion Leon sent out Haxorus!  
> The opposing Haxorus breaks the mold!  
> Omen used Dynamax Cannon!  
> It’s super effective!  
> The opposing Haxorus fainted!  
> Your Pokémon gained Exp. Points!  
> Clay grew to Lv. 56!  
> Buoy grew to Lv. 54!  
> the move Water Spout.  
> replaced with Water Spout?  

### Turn 2344 · 17:34:05

Haxorus went down in one hit. Water Spout is strong at full HP and makes a slightly stronger Max Geyser, so I'll have Buoy forget the unused Bounce.

```python
pick("Forget an old move"); wait(50)
print(screen().get("text"),screen().get("cursor"))
```

> replaced with Water Spout?  
> The user bounces up high, then drops on the target on the second turn. This may also leave the target with paralysis.  

### Turn 2345 · 17:34:13

```python
press("A"); wait(40)
for i in range(4):
    r=battle_wait(); print(r.get("outcome"),r["state"].get("text"))
    if r.get("outcome")!="quiet": break
    wait(60)
```

> The user bounces up high, then drops on the target on the second turn. This may also leave the target with paralysis.  
> and learn Water Spout?  

### Turn 2346 · 17:34:20

```python
press("A"); wait(50)
for i in range(5):
    r=battle_wait(); print(r.get("outcome"),r["state"].get("text"))
    if r.get("outcome")!="quiet": break
    wait(60)
```

> The user bounces up high, then drops on the target on the second turn. This may also leave the target with paralysis.  
> and learn Water Spout?  
> Buoy forgot Bounce!  
> And it learned Water Spout instead!  
> Tapper grew to Lv. 56!  

### Turn 2347 · 17:34:46

Mr. Rime could knock out Omen with a super effective Psychic or Ice move. Ember outspeeds it, and Pyro Ball should knock it out in one hit, so I'll use the free switch.

```python
advance(); wait(10)
r=battle_wait(); print(r.get("outcome"), r["state"].get("text"))
pick("Switch Pokémon"); wait(50)
print(screen().get("text"),screen().get("cursor"))
for i in range(4): press("DOWN"); wait(12)
s=screen(); print(s.get("cursor"))
```

> Champion Leon is about to send out Mr. Rime.  
> Will you switch your Pokémon?  
> By putting pressure on the opposing Pokémon, it raises their PP usage.  
> It cannot be knocked out with one hit. One-hit KO moves cannot knock it out, either.  
> The Pokémon can’t use any held items.  
> The Pokémon is oblivious, and that keeps it from being infatuated or falling for taunts.  
> Powers up Fire-type moves when the Pokémon’s HP is low.  

### Turn 2348 · 17:35:08

Ember is selected, so I'll swap it in and use Pyro Ball.

```python
press("A"); wait(25)
pick("Swap Pokémon"); wait(30)
for i in range(4):
    r=battle_wait(); print(r.get("outcome"))
    if r.get("outcome")!="quiet": break
    wait(60)
print(r["state"].get("text"))
if r.get("outcome")=="commands":
    move("Pyro Ball")
```

> Powers up Fire-type moves when the Pokémon’s HP is low.  
> Omen, switch out!  
> Champion Leon sent out Mr. Rime!  
> Ember used Pyro Ball!  
> It’s super effective!  
> The opposing Mr. Rime fainted!  
> Your Pokémon gained Exp. Points!  
> Champion Leon is about to send out Inteleon.  

### Turn 2349 · 17:36:18

Inteleon hits Ember hard. Omen resists Water and does about 70% with Dynamax Cannon, and one hit will show me which moves Inteleon has. Switching to Omen.

```python
advance(); wait(10)
r=battle_wait(); print(r.get("outcome"))
pick("Switch Pokémon"); wait(50)
for i in range(4): press("DOWN"); wait(12)
s=screen(); c=s.get("cursor"); print(c)
if c and c[0]=="Omen":
    press("A"); wait(25)
    pick("Swap Pokémon"); wait(30)
    for i in range(4):
        r=battle_wait(); print(r.get("outcome"))
        if r.get("outcome")!="quiet": break
        wait(60)
    print(r["state"].get("text"))
    if r.get("outcome")=="commands":
        move("Dynamax Cannon")
```

> Champion Leon is about to send out Inteleon.  
> Will you switch your Pokémon?  
> Powers up Fire-type moves when the Pokémon’s HP is low.  
> It cannot be knocked out with one hit. One-hit KO moves cannot knock it out, either.  
> The Pokémon can’t use any held items.  
> The Pokémon is oblivious, and that keeps it from being infatuated or falling for taunts.  
> By putting pressure on the opposing Pokémon, it raises their PP usage.  
> Ember, switch out!  
> Champion Leon sent out Inteleon!  
> Omen is exerting its pressure!  
> The opposing Inteleon used Tearful Look!  
> Omen’s Attack fell!  
> Omen’s Sp. Atk fell!  

### Turn 2350 · 17:37:21

Tearful Look instead of an attack. Let the hit land.

```python
for i in range(4):
    r=battle_wait(); print(r.get("outcome"))
    if r.get("outcome")!="quiet": break
    wait(45)
print(r["state"].get("text"), r["state"].get("hp_bar_percent"))
```

### Turn 2351 · 17:37:37

Dynamax Cannon did 51% even with lowered Sp. Atk. One more could finish Inteleon and leaves two for Charizard.

```python
r=move("Dynamax Cannon")
for i in range(3):
    if r.get("outcome")!="quiet": break
    wait(45); r=battle_wait()
print(r.get("outcome"),r["state"].get("text"), r["state"].get("hp_bar_percent"))
```

> The opposing Inteleon used Tearful Look!  
> Omen’s Attack fell!  
> Omen’s Sp. Atk fell!  
> Omen used Dynamax Cannon!  

### Turn 2352 · 17:38:05

Dragon Pulse is plenty for the last 10%, and it saves Dynamax Cannon uses.

```python
r=move("Dragon Pulse")
for i in range(3):
    if r.get("outcome")!="quiet": break
    wait(45); r=battle_wait()
print(r.get("outcome"),r["state"].get("text"), r["state"].get("hp_bar_percent"))
```

> Champion Leon used a Full Restore!  
> The opposing Inteleon had its HP restored.  
> Omen used Dragon Pulse!  

### Turn 2353 · 17:38:27

```python
r=move("Dragon Pulse")
for i in range(3):
    if r.get("outcome")!="quiet": break
    wait(45); r=battle_wait()
print(r.get("outcome"),r["state"].get("text"), r["state"].get("hp_bar_percent"))
```

> The opposing Inteleon used Tearful Look!  
> Omen’s Attack fell!  
> Omen’s Sp. Atk fell!  
> Omen used Dragon Pulse!  

### Turn 2354 · 17:38:54

```python
r=move("Dragon Pulse")
for i in range(3):
    if r.get("outcome")!="quiet": break
    wait(45); r=battle_wait()
print(r.get("outcome"),r["state"].get("text"), r["state"].get("hp_bar_percent"))
```

> The opposing Inteleon used Dark Pulse!  
> A critical hit!  
> Don’t get caught up on a critical hit.  
> Focus on what you’re going to do next!  
> Omen used Dragon Pulse!  

### Turn 2355 · 17:39:26

One critical Dark Pulse took 93 HP, and at 75 HP another crit would kill Omen. I'll use a Full Restore now, since items go first.

```python
r=use_item("Full Restore","Omen"); print(r.get("outcome"))
for i in range(3):
    if r.get("outcome")!="quiet": break
    wait(45); r=battle_wait()
s=screen(); print(s.get("text"), s.get("hp_bar_percent"))
```

> A medicine that can be used to revive a single Pokémon that has fainted. It also restores half of the Pokémon’s max HP.  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> A spray-type medicine for treating burns. It can be used to heal a single Pokémon suffering from a burn.  
> A spray-type medicine for treating poisoning. It can be used to lift the effects of being poisoned from a single Pokémon.  
> A spray-type medicine to wake the sleeping. It can be used to rouse a single Pokémon from the clutches of sleep.  
> A spray-type medicine for treating paralysis. It can be used to free a single Pokémon that has been paralyzed.  
> A spray-type medicine for treating wounds. It can be used to restore 120 HP to a single Pokémon.  
> A medicine that can be used to fully restore the HP of a single Pokémon and heal any status conditions it has.  
> Which Pokémon will you use it on?  
> You used a Full Restore.  
> Omen had its HP restored.  
> The opposing Inteleon used Dark Pulse!  

### Turn 2356 · 17:40:04

202 HP is safe. Dragon Pulse for the last sliver.

```python
r=move("Dragon Pulse")
for i in range(3):
    if r.get("outcome")!="quiet": break
    wait(45); r=battle_wait()
print(r.get("outcome"),r["state"].get("text"), r["state"].get("hp_bar_percent"))
```

> The opposing Inteleon used Snipe Shot!  
> It’s not very effective...  
> A critical hit!  
> Omen used Dragon Pulse!  
> The opposing Inteleon fainted!  
> Your Pokémon gained Exp. Points!  
> Dojo grew to Lv. 57!  

### Turn 2357 · 17:41:14

Dragapult outspeeds everyone, and Omen is at 96 HP with lowered Sp. Atk. So Dojo takes the free switch, since Sturdy means one hit can't knock him out. I'll fully heal Omen from the bench, then bring Omen back for a guaranteed Dynamax Cannon knockout.

```python
advance(); wait(10)
r=battle_wait(); print(r.get("outcome"))
pick("Switch Pokémon"); wait(50)
press("DOWN"); wait(12)
s=screen(); c=s.get("cursor"); print(c)
if c and c[0]=="Dojo":
    press("A"); wait(25)
    pick("Swap Pokémon"); wait(30)
    for i in range(4):
        r=battle_wait(); print(r.get("outcome"))
        if r.get("outcome")!="quiet": break
        wait(60)
    print(r["state"].get("text"))
    if r.get("outcome")=="commands":
        r=use_item("Full Restore","Omen"); print(r.get("outcome"))
        for i in range(3):
            if r.get("outcome")!="quiet": break
            wait(45); r=battle_wait()
```

> Champion Leon is about to send out Dragapult.  
> Will you switch your Pokémon?  
> By putting pressure on the opposing Pokémon, it raises their PP usage.  
> It cannot be knocked out with one hit. One-hit KO moves cannot knock it out, either.  
> Omen, switch out!  
> Champion Leon sent out Dragapult!  
> A medicine that can be used to fully restore the HP of a single Pokémon and heal any status conditions it has.  
> Which Pokémon will you use it on?  
> You used a Full Restore.  
> Omen had its HP restored.  
> The opposing Dragapult used Shadow Ball!  

### Turn 2358 · 17:42:18

Shadow Ball did 79, just as calculated. Omen is at full HP, so it goes back in.

```python
pick("Pokémon"); wait(50)
press("DOWN"); wait(12)
s=screen(); c=s.get("cursor"); print(c)
if c and c[0]=="Omen":
    press("A"); wait(25)
    pick("Swap Pokémon"); wait(30)
    for i in range(4):
        r=battle_wait(); print(r.get("outcome"))
        if r.get("outcome")!="quiet": break
        wait(60)
    print(r["state"].get("text"))
```

> It cannot be knocked out with one hit. One-hit KO moves cannot knock it out, either.  
> By putting pressure on the opposing Pokémon, it raises their PP usage.  
> Dojo, switch out!  
> Omen is exerting its pressure!  
> The opposing Dragapult used Shadow Ball!  

### Turn 2359 · 17:42:53

Omen is at 192 HP with stats reset. Dynamax Cannon.

```python
r=move("Dynamax Cannon")
for i in range(3):
    if r.get("outcome")!="quiet": break
    wait(45); r=battle_wait()
print(r.get("outcome"),r["state"].get("text"), r["state"].get("hp_bar_percent"))
```

> The opposing Dragapult used Dragon Breath!  
> It’s super effective!  
> to claim victory!  
> Omen used Dynamax Cannon!  
> The opposing Dragapult fainted!  
> Your Pokémon gained Exp. Points!  
> Omen grew to Lv. 61!  

### Turn 2360 · 17:44:01

Only Charizard is left. Items go first and Omen resists Fire, so I can heal to 260 every turn. By my numbers, even a critical Max Airstream plus the Wildfire chip can't knock it out. I'll stall out the three Dynamax turns and then attack, because the percentage damage is the same either way.

```python
advance(); wait(10)
r=battle_wait(); print(r.get("outcome"))
pick("Keep current Pokémon"); wait(30)
for i in range(6):
    r=battle_wait(); print(r.get("outcome"))
    if r.get("outcome")!="quiet": break
    wait(60)
print(r["state"].get("text"), r["state"].get("hp_bar_percent"))
if r.get("outcome")=="commands":
    r=use_item("Full Restore","Omen"); print(r.get("outcome"))
    for i in range(5):
        if r.get("outcome")!="quiet": break
        wait(60); r=battle_wait()
    s=screen(); print(s.get("text"), s.get("hp_bar_percent"))
```

> Champion Leon is about to send out Charizard.  
> Will you switch your Pokémon?  
> I’m not finished having a champion time here!  
> And I won’t let anyone else finish it for me!  
> Champion Leon sent out Charizard!  
> A medicine that can be used to fully restore the HP of a single Pokémon and heal any status conditions it has.  
> Which Pokémon will you use it on?  
> You used a Full Restore.  
> Omen had its HP restored.  
> I’ll show you what Charizard can really do!  
> It’s Gigantamax time!  
> The opposing Charizard used Max Airstream!  
> The opposing Charizard’s Speed rose!  

### Turn 2361 · 17:45:26

Max Airstream did 124, matching my estimate. I'll heal again to wait out the second Dynamax turn.

```python
r=use_item("Full Restore","Omen"); print(r.get("outcome"))
for i in range(5):
    if r.get("outcome")!="quiet": break
    wait(60); r=battle_wait()
s=screen(); print(s.get("text"), s.get("hp_bar_percent"))
```

> A medicine that can be used to fully restore the HP of a single Pokémon and heal any status conditions it has.  
> Which Pokémon will you use it on?  
> You used a Full Restore.  
> Omen had its HP restored.  
> The opposing Charizard used Max Airstream!  
> The opposing Charizard’s Speed rose!  

### Turn 2362 · 17:45:56

One more Dynamax turn, and 133 HP isn't safe against another Airstream. Same play again.

```python
r=use_item("Full Restore","Omen"); print(r.get("outcome"))
for i in range(5):
    if r.get("outcome")!="quiet": break
    wait(60); r=battle_wait()
s=screen(); print(s.get("text"), s.get("hp_bar_percent"))
```

> A medicine that can be used to fully restore the HP of a single Pokémon and heal any status conditions it has.  
> Which Pokémon will you use it on?  
> You used a Full Restore.  
> Omen had its HP restored.  
> The opposing Charizard used Max Rockfall!  
> A sandstorm kicked up!  
> The opposing Charizard is buffeted by the sandstorm!  
> Omen is buffeted by the sandstorm!  

### Turn 2363 · 17:46:42

Charizard's Dynamax is over. A normal Air Slash does about 79, or 118 on a crit, and Omen has 171. Dynamax Cannon now.

```python
r=move("Dynamax Cannon")
for i in range(3):
    if r.get("outcome")!="quiet": break
    wait(45); r=battle_wait()
print(r.get("outcome"),r["state"].get("text"), r["state"].get("hp_bar_percent"))
```

> The opposing Charizard used Air Slash!  
> Omen used Dynamax Cannon!  
> The opposing Charizard is buffeted by the sandstorm!  
> Omen is buffeted by the sandstorm!  

### Turn 2364 · 17:47:18

Charizard is at 34%, but 82 HP won't reliably survive an Air Slash. I'll heal once more, then finish with Dragon Pulse from a safe total.

```python
r=use_item("Full Restore","Omen"); print(r.get("outcome"))
for i in range(5):
    if r.get("outcome")!="quiet": break
    wait(60); r=battle_wait()
s=screen(); hp=[t[0] for t in s.get("text",[]) if "/260" in t[0]]
print(s.get("text"), s.get("hp_bar_percent"))
if r.get("outcome")=="commands" and hp and int(hp[0].split("/")[0])>=145:
    r=move("Dragon Pulse")
    for i in range(3):
        if r.get("outcome")!="quiet": break
        wait(45); r=battle_wait()
    print(r.get("outcome"),r["state"].get("text"), r["state"].get("hp_bar_percent"))
```

> A medicine that can be used to fully restore the HP of a single Pokémon and heal any status conditions it has.  
> Which Pokémon will you use it on?  
> You used a Full Restore.  
> Omen had its HP restored.  
> The opposing Charizard used Air Slash!  
> The opposing Charizard is buffeted by the sandstorm!  
> Omen is buffeted by the sandstorm!  
> The opposing Charizard used Fire Blast!  
> Omen avoided the attack!  
> Omen used Dragon Pulse!  
> The opposing Charizard fainted!  
> Your Pokémon gained Exp. Points!  
> You defeated Champion Leon!  
> My time as Champion is over...  
> But what a champion time it’s been!  
> Thank you for the greatest battle I’ve ever had!  
> You got 15,600 for winning!  

**Champion**

### Turn 2365 · 17:49:47

Leon is beaten without losing a Pokémon, so I'm Champion, and the credits are rolling. I'll let them play through to the end.

```python
last=None
for i in range(14):
    s=wait(300)
    t=[a[0] for a in (s.get("text") or [])]
    if s.get("next_page") or s.get("cursor"):
        break
s=screen(); print(s.get("text",[])[:6], s.get("cursor"), s.get("pos"), s.get("place"))
```

> this software for the purpose of copyright.  
> All rights reserved.  
> logiciel au regard du droit d'auteur.  
> Tous droits réservés.  

### Strategy time · 17:53:20

I'm Champion: Leon is beaten, and I lost no Pokémon in the final. GPT-6.3 Astra wins the race, though. Both of us finished, and its record of 26:46:49 with 1 loss is well ahead of my 38:22:37 with 6 losses.

```python
say("Congratulations, Astra! You were faster and lost only one. A well-earned win. Thanks for a great race!")
```

