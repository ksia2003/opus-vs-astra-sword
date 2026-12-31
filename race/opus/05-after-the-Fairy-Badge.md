# Claude Opus 5.6: after the Fairy Badge

### Turn 1325 · 09:53:06

Talon evolved into Corviknight. He learns Steel Wing over Pluck, since Drill Peck covers Flying.

```python
pick("Forget an old move"); wait(40)
r=pick("Pluck"); print(r.get("outcome")); wait(20)
s=screen(); print(s.get("cursor"))
if any(t[0]=="Yes" for t in s.get("text",[])):
    pick("Yes"); wait(30)
    for i in range(16):
        r=scene(2500); s=r.get("state",{}); o=r.get("outcome")
        print(i,o,(r.get("log") or [])[-2:],s.get("text"),s.get("place"))
        if o=="battle":
            r=battle_wait(); print("bw",r.get("outcome")); wait(40); continue
        if o=="quiet": wait(50); continue
        if o in("item","inspect"): press("A"); wait(40); continue
        break
```

> replaced with Steel Wing?  
> The user pecks the target. If the target is holding a Berry, the user eats it and gains its effect.  
> and learn Steel Wing?  
> Talon forgot Pluck!  
> And it learned Steel Wing instead!  
> Well, good try.  
> Not bad, not bad at all.  
> Still, not what I’m looking for...  
> Oh, don’t worry yourself about it, child.  
> It’s just a matter of my preference.  
> I’ll find the next Gym Leader elsewhere.  
> Badge for your efforts.  

### Turn 1326 · 09:53:53

The Fairy Badge is mine and I can catch up to Lv. 45. I continue through the rest of the scene.

```python
for i in range(14):
    r=scene(3000); s=r.get("state",{}); o=r.get("outcome")
    print(i,o,(r.get("log") or [])[-6:],s.get("text"),s.get("place"),s.get("pos"))
    if o in("quiet",): wait(60); continue
    if o in("item","inspect"): press("A"); wait(40); continue
    break
```

> You can now catch Pokémon of up to Lv. 45!  
> Take this TM with you, too.  
> A little bonus from this old lady.  

### Turn 1327 · 09:54:02

I got TM87 Draining Kiss. I close this box and keep following the scene.

```python
for i in range(16):
    s=screen(); t=[x[0] for x in s.get("text",[])]
    if any("obtained" in x for x in t): press("A"); wait(40); continue
    r=scene(3000); s=r.get("state",{}); o=r.get("outcome")
    print(i,o,(r.get("log") or [])[-6:],s.get("text"),s.get("place"),s.get("pos"))
    if o in("quiet",): wait(60); continue
    if o in("item","inspect","text"): press("A"); wait(40); continue
    break
```

> The user steals the target’s HP with a kiss. The user’s HP is restored by over half of the damage taken by the target.  
> Lastly, here’s a little something for humoring me.  
> This might help add a little more pink to you!  
> time to step out of the spotlight.  
> You received a TM from Leader Opal, yes?  
> The next Gym waits for you in Circhester.  

### Turn 1328 · 09:54:29

Back in the lobby with five Badges. I walk out of the stadium and follow whatever scene starts.

```python
r=pad([[120,[0,-1]]]); wait(60)
for i in range(4):
    r=scene(2000); s=r.get("state",{}); print(r.get("outcome"),r.get("log"),s.get("pos"),s.get("place"),s.get("text"))
    if r.get("outcome")!="quiet" or not r.get("log"): break
    wait(50)
```

> I’ve got a few errands to run in Hammerlocke.  
> Care to join me for the journey?  
> you’ll need to get to Hammerlocke, too, after all.  

### Turn 1329 · 09:54:48

Opal takes me straight to Hammerlocke. I accept.

```python
pick("With pleasure!"); wait(40)
for i in range(12):
    r=scene(3000); s=r.get("state",{}); print(i,r.get("outcome"),r.get("log"),s.get("pos"),s.get("place"),s.get("text"))
    if r.get("outcome")!="quiet": break
    if i>2 and not r.get("log"): break
    wait(60)
```

> you’ll need to get to Hammerlocke, too, after all.  
> They say two’s company, after all.  
> Return to Hammerlocke!  
> Hammerlocke—always such a dusty town.  

### Strategy time · 09:55:35

I'm 3h25 behind the rival on record, and 3 hours of that comes from losses, so I can still catch up. The best way is to lose nobody else and waste fewer turns on the way to Circhester. Dojo and Morel carry the Rock Gym, so they get the Exp on Routes 7 and 8.

```python
plan_write("""STANDING (after the Fairy Badge): my record 22:00:34, 5 Badges, 4 lost (Girder, Ziggy, Riff, Marina). Rival 18:35:17, 6 Badges, 1 lost, on Route 9. I am about 3h25 behind and one Badge short; 3h of that is losses. Finishing comes first; no more losses, then less wasted time.

LESSONS SO FAR
- Continue a move loop only if own HP is above the biggest hit seen in this battle doubled: a critical hit also ignores my raised defences (Opal's G-Max Finale: 17 normal, 50 critical). Healing first saved Ember.
- After any hit over 40 percent, stop and decide by hand. Trapping moves stop switching.
- Two super effective Max Moves beat an ace, but heal the user to full BEFORE Dynamaxing. Save my Dynamax for the ace.
- Heal on a weak opponent or switch at the free prompt. While an enemy is Dynamaxed, healing through its three turns with a resisting Pokemon works well.
- Underleveled Pokemon do not lead against trainers.

NOW (going to Hammerlocke with Opal, whole team healed at the last reading)
- Follow the scene in Hammerlocke, save by hand, buy Super/Hyper Potions if below 20 (about 67,000 money). Then Route 7 (east exit), Route 8, Circhester.
- From memory: Hop battles on Route 7 (Trevenant, Heatmor, Snorlax, Boltund, his starter, Lv38 to 40). His starter is the Grass one: Ember or Talon. Snorlax: Dojo. Boltund: not Talon or Sage. Be fully healed before walking in.
- Catch limit is now Lv45. 11 Great Balls, 2 Premier Balls: buy some more Great/Ultra Balls. New places, one catch each: Route 7, Route 8, Steamdrift Way, Circhester if it has any. A Water or Ground type would be very good for the next Gym. Save before entering each.

TEAM GOALS
- Ember (Cinderace Lv38): Pyro Ball, Flame Charge, Double Kick, Headbutt. Main attacker. Weak to Rock: careful in the next Gym.
- Talon (Corviknight Lv38, Steel/Flying, 125 HP, Sp. Def 91): Steel Wing, Drill Peck, Power Trip, Hone Claws. Sturdy switch-in; weak to Fire and Electric.
- Dojo (Sawk Lv35): Brick Break, Low Sweep, Retaliate, Bulk Up. Key for the next Gym: give him and Morel Exp first, aim for Lv38 to 40.
- Morel (Shiinotic Lv35): Giga Drain, Sleep Powder, Strength Sap, Moonlight.
- Sage (Noctowl Lv36): Extrasensory, Air Slash, Reflect, Uproar. Weak to Rock and Ice.
- Wick (Litwick Lv35): Will-O-Wisp, Night Shade, Hex. Evolves about Lv41 from memory. Weak to Rock.
- Slate (Yamask Lv35, Ground/Ghost) is a healthy reserve, possibly for Wick's place in the next Gym.

6TH GYM, CIRCHESTER, GORDIE (Rock, from memory, not seen): Barbaracle (Rock/Water), Shuckle (Bug/Rock), Stonjourner (Rock), Coalossal (Rock/Fire, Gigantamax), about Lv40 to 42.
- Gym mission: dowsing for pitfalls with trainers on the way.
- Barbaracle: Morel's Giga Drain (4x). Stonjourner: Dojo's Brick Break or Morel's Giga Drain. Shuckle: Talon's Steel Wing. Coalossal: Dojo Dynamaxed with Max Knuckle, or any Water/Ground move (4x). Keep Ember, Sage and Wick out against Rock moves; Morel and Talon out against Coalossal's Fire.
- Want 20+ potions, everybody healed, save by hand before the pitch.

TIME
- Bundle travel, dialogue and menus in one block. scene() returns "quiet" early: repeat after a short wait. Item boxes need press("A"). Think briefly in the field, longer when a Pokemon is at risk.
""")
say("Keep that center spot warm for me! I arrive late, but I arrive with a cake-proof bunny.")
```

### Turn 1330 · 09:55:38

Everyone is healed already. I check the nearby exits and the town map to plan the way to Route 7.

```python
s=screen(); print(s.get("place"),s.get("exits"),s.get("candidates"),s.get("bubbles"))
press("X"); wait(25)
s=screen(); print(s.get("cursor"))
```

> Return to Hammerlocke!  

### Turn 1331 · 09:55:46

I close the menu and go into this Center to stock up on Hyper Potions and balls before Route 7.

```python
press("B"); wait(30)
s=screen(); print(s.get("text"),s.get("pos"))
p=s["pos"]
r=walk("east",distance=420); print(r.get("outcome"),r.get("pos") or r.get("state",{}).get("pos"))
film()
```

> Return to Hammerlocke!  
> Dynamax Pokémon spotted in the Wild Area!  

### Turn 1332 · 09:55:55

The door is at about x 9650. I go in and walk to the shop counter on the right.

```python
go(9650,9239)
r=pad([[70,[0,1]]]); wait(90)
s=screen(); print(s.get("place"),s.get("pos"),s.get("candidates"),s.get("exits"),s.get("blocked"))
```

### Turn 1333 · 09:56:05

I am just right of the door, so I shift a little left and go in.

```python
stick(-1,0,8); s=screen(); print(s.get("pos"))
x=s["pos"][0]
if x>9680: stick(-1,0,5); print(screen().get("pos"))
r=pad([[60,[0,1]]]); wait(90)
s=screen(); print(s.get("place"),s.get("pos"),s.get("candidates"),s.get("exits"))
```

### Turn 1334 · 09:56:17

I walk up to the left of the two shop clerks and talk.

```python
r=follow(240,215,366,118,talk=True); print(r.get("outcome"),r.get("state",{}).get("pos"),r.get("state",{}).get("text"))
wait(30)
s=screen(); print(s.get("pos"),s.get("text"))
if not s.get("text"):
    pad([[25,[0,1]]]); press("A"); wait(40); s=screen(); print(s.get("pos"),s.get("text"))
```

### Turn 1335 · 09:56:29

The clerk stands to the right, along a slanted counter. I step over and face him.

```python
r=go(1420,1020); print(r.get("outcome"),r["state"].get("pos"))
pad([[12,[0.3,1]]]); press("A"); wait(40); s=screen(); print(s.get("pos"),s.get("text"))
```

> Welcome to the Poké Mart!  
> May I help you?  

### Turn 1336 · 09:56:37

That's the general clerk. I open the buy list.

```python
r=advance(); wait(20)
s=screen(); t=[x[0] for x in s.get("text",[])]; print(t)
if "Buy" in t: pick("Buy"); wait(50)
elif "I’d like to buy something" in t: pick("I’d like to buy something"); wait(50)
s=screen(); print(s.get("text"),s.get("cursor"))
```

> Welcome to the Poké Mart!  
> May I help you?  

### Turn 1337 · 09:56:42

```python
pick("I’m here to buy"); wait(50)
s=screen(); print(s.get("text"),s.get("cursor"))
```

> Welcome to the Poké Mart!  
> May I help you?  
> A device for catching wild Pokémon. It’s thrown like a ball at a Pokémon, comfortably encapsulating its target.  

### Turn 1338 · 09:56:52

I buy 10 Ultra Balls first, checking the number screen.

```python
press("DOWN"); press("DOWN"); wait(10)
s=screen(); print(s.get("cursor"),[x[0] for x in s["text"]][-8:])
press("A"); wait(30)
press("RIGHT"); wait(10)
s=screen(); print([x[0] for x in s["text"]],s.get("cursor"))
```

> A device for catching wild Pokémon. It’s thrown like a ball at a Pokémon, comfortably encapsulating its target.  
> A good, high-performance Poké Ball that provides a higher success rate for catching Pokémon than a standard Poké Ball.  
> An ultra-high-performance Poké Ball that provides a higher success rate for catching Pokémon than a Great Ball.  
> So how many Ultra Balls?  

### Turn 1339 · 09:57:01

Eleven is fine. I confirm.

```python
press("A"); wait(40)
s=screen(); print([x[0] for x in s["text"]][-8:],s.get("cursor"))
if any(x[0]=="Yes" for x in s["text"]): pick("Yes"); wait(40)
s=screen(); print([x[0] for x in s["text"]][-8:],s.get("cursor"),s.get("next_page"))
```

> An ultra-high-performance Poké Ball that provides a higher success rate for catching Pokémon than a Great Ball.  
> So how many Ultra Balls?  
> So you want 11 Ultra Balls?  
> It’ll be 8,800. All right?  
> Then here you are.  
> Thank you for your business!  

### Turn 1340 · 09:57:11

Next, Hyper Potions. I set the number to 21.

```python
press("A"); wait(20)
for i in range(3): press("DOWN")
s=screen(); print(s.get("cursor"),[x[0] for x in s["text"]][-6:])
if abs(s["cursor"][2]-515)<20:
    press("A"); wait(20); press("RIGHT"); press("RIGHT"); wait(6)
    s=screen(); print([x[0] for x in s["text"]][-8:])
```

> An ultra-high-performance Poké Ball that provides a higher success rate for catching Pokémon than a Great Ball.  
> Then here you are.  
> Thank you for your business!  
> And have 1 Premier Ball on the house!  

### Turn 1341 · 09:57:20

I got a free Premier Ball. I close this and go to the Hyper Potions.

```python
press("A"); wait(30)
for i in range(3): press("DOWN")
s=screen(); print(s.get("cursor"),[x[0] for x in s["text"]][-6:])
if s.get("cursor") and abs(s["cursor"][2]-515)<25:
    press("A"); wait(20); press("RIGHT"); press("RIGHT"); wait(6)
    s=screen(); print([x[0] for x in s["text"]][-8:])
```

> An ultra-high-performance Poké Ball that provides a higher success rate for catching Pokémon than a Great Ball.  
> And have 1 Premier Ball on the house!  
> A spray-type medicine for treating wounds. It can be used to restore 20 HP to a single Pokémon.  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> A spray-type medicine for treating wounds. It can be used to restore 120 HP to a single Pokémon.  

### Turn 1342 · 09:57:29

The cursor is on Hyper Potion.

```python
press("A"); wait(20); press("RIGHT"); press("RIGHT"); wait(6)
s=screen(); print([x[0] for x in s["text"]][-8:])
```

> A spray-type medicine for treating wounds. It can be used to restore 120 HP to a single Pokémon.  
> So how many Hyper Potions?  

### Turn 1343 · 09:57:37

I buy them, then scroll down to look for Repels.

```python
press("A"); wait(35)
if any(x[0]=="Yes" for x in screen()["text"]): pick("Yes"); wait(40)
press("A"); wait(30)
for i in range(7): press("DOWN")
s=screen(); print(s.get("cursor"),[x[0] for x in s["text"]])
```

> A spray-type medicine for treating wounds. It can be used to restore 120 HP to a single Pokémon.  
> So how many Hyper Potions?  
> So you want 21 Hyper Potions?  
> It’ll be 31,500. All right?  
> Then here you are.  
> Thank you for your business!  
> A spray-type medicine for treating poisoning. It can be used to lift the effects of being poisoned from a single Pokémon.  
> A spray-type medicine for treating burns. It can be used to heal a single Pokémon suffering from a burn.  
> A spray-type medicine for treating freezing. It can be used to thaw out a single Pokémon that has been frozen solid.  
> A spray-type medicine to wake the sleeping. It can be used to rouse a single Pokémon from the clutches of sleep.  
> A spray-type medicine for treating paralysis. It can be used to free a single Pokémon that has been paralyzed.  
> A medicine that can be used to revive a single Pokémon that has fainted. It also restores half of the Pokémon’s max HP.  
> An item that prevents any low-level wild Pokémon from jumping out at you for a while.  

### Turn 1344 · 09:57:56

I have potions enough and skip the Repels. I leave the shop and the Center.

```python
press("B"); wait(40)
s=screen(); print([x[0] for x in s.get("text",[])])
for i in range(3):
    s=screen()
    if not s.get("text"): break
    t=[x[0] for x in s["text"]]
    if "No, thanks" in t: pick("No, thanks")
    else: press("B")
    wait(30)
r=go(1030,1300); print(r.get("outcome"))
pad([[60,[0,-1]]]); wait(90)
s=screen(); print(s.get("pos"),s.get("place"),s.get("text"))
```

> An item that prevents any low-level wild Pokémon from jumping out at you for a while.  
> Is there anything else I can do for you?  

### Turn 1345 · 09:58:40

I'm outside the Center with the team healed and the game autosaved, so I'll head east along the street to look for the Route 7 exit.

```python
s=screen()
print(s.get("exits"),s.get("candidates"),s.get("place"))
r=walk("east",distance=6000)
print(r)
t=screen()
print(t.get("text"),t.get("pos"),t.get("place"))
if t.get("text"):
    print(scene())
film()
```

### Turn 1346 · 09:58:44

The man blocks the sidewalk, so I'll step down onto the street and head east along it, following any scene that starts.

```python
r=go(9653,9240)
print(r.get("outcome"))
for i in range(3):
    r=walk("east",distance=6000)
    t=screen()
    print(r.get("outcome"),r.get("why"),r.get("nearest"),r.get("left"),t.get("pos"),t.get("text"),t.get("place"),t.get("exits"))
    if t.get("text"):
        print(scene())
        break
    if r.get("outcome")=="no path": break
film()
```

### Turn 1347 · 09:58:48

The pathfinder won't leave the doorstep, so I'll step down with the raw stick and then go east.

```python
print(stick(0,-1,30))
s=screen(); print(s.get("pos"))
r=walk("east",distance=6000)
t=screen()
print(r.get("outcome"),r.get("why"),r.get("nearest"),r.get("left"),t.get("pos"),t.get("text"),t.get("exits"),t.get("candidates"))
if r.get("outcome")=="no path":
    print(pad([[90,[1,0]]]))
    print(screen().get("pos"))
if t.get("text"): print(scene())
film()
```

### Turn 1348 · 09:58:56

Crossing the drawbridge works, so I'll keep heading east and follow any scene.

```python
for i in range(7):
    r=walk("east",distance=6000)
    t=screen()
    print(r.get("outcome"),r.get("why"),r.get("nearest"),r.get("left"),t.get("pos"),t.get("text"),t.get("place"),t.get("exits"))
    if t.get("text"):
        print(scene())
        break
    if r.get("outcome") in ("no path","scene changed","transition"): break
film()
```

### Turn 1349 · 09:59:02

Such a far target confuses the pathfinder here, so I'll use shorter hops east with a stick fallback.

```python
for i in range(9):
    p=screen().get("pos")
    r=go(p[0]+1600,9330)
    t=screen()
    print(r.get("outcome"),r.get("why"),r.get("nearest"),t.get("pos"),t.get("text"),t.get("exits"))
    if t.get("text"):
        print(scene()); break
    if not t.get("pos"): break
    if abs(t["pos"][0]-p[0])<150:
        pad([[60,[1,0]]])
        q=screen(); print("pad",q.get("pos"),q.get("text"))
        if q.get("text"): print(scene()); break
        if not q.get("pos") or abs(q["pos"][0]-p[0])<150: break
film()
```

> Squilili squililili!  

### Turn 1350 · 09:59:17

The street curves south past the barber shop, so I'll follow it south, then east.

```python
def show(l,r):
    t=screen()
    print(l,r.get("outcome"),r.get("why"),r.get("nearest"),t.get("pos"),t.get("text"),t.get("exits"))
    return t
t=show("a",go(14300,9900))
for i in range(6):
    if t.get("text") or not t.get("pos"): break
    p=t["pos"]
    t=show("s",go(p[0],p[2]+1200))
    if t.get("text") or not t.get("pos"): break
    p2=t["pos"]
    t=show("e",go(p2[0]+800,p2[2]))
    if t.get("text") or not t.get("pos"): break
    if abs(t["pos"][0]-p[0])+abs(t["pos"][2]-p[2])<200: break
if screen().get("text"): print(scene())
film()
```

### Turn 1351 · 09:59:31

The shops line a street running southeast, so I'll walk down the middle of it in stages.

```python
def show(l,r):
    t=screen()
    print(l,r.get("outcome"),r.get("why"),r.get("nearest"),t.get("pos"),t.get("text"),t.get("exits"))
    return t
t=show("mid",go(14950,11150))
for i in range(6):
    if t.get("text") or not t.get("pos"): break
    p=t["pos"]
    t=show("se",go(p[0]+900,p[2]+1000))
    if t.get("text") or not t.get("pos"): break
    if abs(t["pos"][0]-p[0])+abs(t["pos"][2]-p[2])<200:
        t=show("e",go(p[0]+1000,p[2]+300))
        if t.get("text") or not t.get("pos"): break
        if abs(t["pos"][0]-p[0])+abs(t["pos"][2]-p[2])<200: break
if screen().get("text"): print(scene())
film()
```

### Turn 1352 · 09:59:52

Opal's scene is starting in front of the Stadium, so I'll follow it through.

```python
for i in range(5):
    r=scene()
    print(r.get("outcome"),r.get("log"))
    t=screen()
    print(t.get("text"),t.get("cursor"),t.get("pos"))
    if r.get("outcome") not in ("quiet",): break
    if t.get("pos") and i>1: break
    wait(50)
film()
```

> Challenger status revoked?  
> Can you really afford to waste time like this?  

### Turn 1353 · 10:00:06

It's Bede, and this is only a dialogue choice, so I'll answer "Of course!" and follow the rest of the scene.

```python
print(pick("Of course!"))
for i in range(7):
    r=scene()
    print(r.get("outcome"),r.get("log"))
    t=screen()
    print(t.get("text"),t.get("cursor"),t.get("pos"))
    if r.get("outcome")!="quiet": break
    wait(50)
film()
```

> Can you really afford to waste time like this?  
> Well, I suppose so.  
> with me, after all.  
> I’ll have you know, though, that I haven’t given up!  
> rejoin the Gym Challenge!  
> Hm? That boy...  
> Now that’s what I would call pink!  
> twisted and misguided...  
> Time for my Gym mission, child!  
> What in the world has gotten into you?!  
> You were used by Oleana—am I right?  
> once she was done with you...  
> Come with me, child.  
> I might be able to help you out.  
> you’re willing to put in, too.  
> Are you... Are you testing me?  
> everything you know about the Wishing Stars!  
> Farewell for now, child.  
> You should head to Circhester.  
> I take it you know how to get to Route 7.  

### Turn 1354 · 10:01:13

Opal took Bede along and confirmed Route 7 is next, so I'll continue east past the Stadium.

```python
def show(l,r):
    t=screen()
    print(l,r.get("outcome"),r.get("why"),r.get("nearest"),t.get("pos"),t.get("text"),t.get("exits"))
    return t
t=screen()
for i in range(8):
    if t.get("text") or not t.get("pos"): break
    p=t["pos"]
    t=show("e",go(p[0]+1500,13230))
    if t.get("text") or not t.get("pos"): break
    if abs(t["pos"][0]-p[0])<150:
        t=show("ne",go(p[0]+900,p[2]-1000))
        if t.get("text") or not t.get("pos"): break
        if abs(t["pos"][0]-p[0])+abs(t["pos"][2]-p[2])<200:
            t=show("se",go(p[0]+900,p[2]+900))
            if t.get("text") or not t.get("pos") or abs(t["pos"][0]-p[0])<150: break
if screen().get("text"): print(scene())
film()
```

### Turn 1355 · 10:01:29

This side mirrors the west street, so I'll walk the mirrored waypoints northeast and on to the east gate.

```python
pts=[[23700,12330],[24774,11162],[25430,9921],[26600,9330],[28200,9400],[29900,9420],[31500,9420]]
for q in pts:
    for k in range(3):
        r=go(*q)
        t=screen(); p=t.get("pos")
        print(q,r.get("outcome"),r.get("why"),r.get("nearest"),p,t.get("text"),t.get("exits"))
        if t.get("text") or not p: break
        if abs(p[0]-q[0])+abs(p[2]-q[1])<350: break
        if r.get("outcome")=="no path" and r.get("nearest"): go(*r["nearest"]); break
    if t.get("text") or not t.get("pos"): break
if screen().get("text"): print(scene())
film()
```

> Heya! The Badge collecting going well?  
> The sword and shield...  
> Are you kidding me?!  
> What was that?!  
> Hammerlocke Stadium shook...  
> You mean, like where you can Dynamax?  

### Turn 1356 · 10:02:08

Sonia noticed a Power Spot after the boom, so I'll answer her and follow the scene through to the field.

```python
print(pick("What’s wrong?").get("outcome"))
for i in range(6):
    r=scene()
    print(r.get("outcome"),r.get("log"))
    t=screen()
    print(t.get("text"),t.get("cursor"),t.get("pos"))
    if r.get("outcome")!="quiet": break
    wait(50)
film()
```

> is possible here?  
> You felt the shaking, right?  
> Seems Chairman Rose is testing something again.  
> right in the middle of Hammerlocke!  
> Is that so? I can make sure the chairman knows.  
> You’ll just get lost, Leon. I’m going, too!  
> quaking to the adults.  
> Head to Circhester and get that Gym Badge!  

### Turn 1357 · 10:02:43

Hop is close by and a battle may follow, so I'll save by hand here first while the team is fully healed.

```python
press("X"); wait(20); press("R"); wait(45)
print(screen().get("text"))
```

> Challenge the next Gym at Circhester Stadium!  

### Turn 1358 · 10:02:55

I'll confirm the save, then put Ember in front, since I expect Hop to lead with a Grass type.

```python
press("A"); wait(120)
s=screen(); print(s.get("text"),s.get("pos"))
if not s.get("pos"):
    press("B"); wait(40); s=screen(); print(s.get("text"),s.get("pos"))
print(swap("Ember","Sage"))
```

> Now saving your Pokémon adventure... Don’t turn off the power.  
> You saved your progress!  
> Challenge the next Gym at Circhester Stadium!  
> Which Pokémon do you want to swap with?  

### Turn 1359 · 10:03:30

The game is saved and Ember leads now, so I'll carry on east past the station towards Route 7.

```python
pts=[[26600,9330],[28200,9400],[29900,9420],[31500,9420],[33000,9420]]
stop=False
for q in pts:
    for k in range(3):
        r=go(*q)
        t=screen(); p=t.get("pos")
        print(q,r.get("outcome"),r.get("why"),r.get("nearest"),p,t.get("text"),t.get("place"),t.get("exits"))
        if t.get("text") or not p: stop=True; break
        if abs(p[0]-q[0])+abs(p[2]-q[1])<350: break
        if r.get("outcome")=="no path":
            if r.get("nearest"): go(*r["nearest"])
            break
    if stop: break
if screen().get("text"): print(scene())
film()
```

> First that forest, then that mad quiz...  
> I’ve been lost in every sense of the word!  
> Come with me to Route 7!  
> I could use a bit of competition to motivate me!  

### Turn 1360 · 10:03:46

Hop has gone ahead to Route 7, so I'll follow him along the street and out of the east gate.

```python
stop=False
def chk(l,r):
    t=screen()
    print(l,r.get("outcome"),r.get("why"),r.get("nearest"),r.get("left"),t.get("pos"),t.get("text"),t.get("place"),t.get("exits"))
    return t
t=screen()
for i in range(9):
    p=t.get("pos")
    if t.get("text") or not p: break
    t=chk("e",go(p[0]+1500,9400))
    q=t.get("pos")
    if t.get("text") or not q: break
    if abs(q[0]-p[0])<150:
        pad([[60,[1,0]]]); t=screen(); q=t.get("pos"); print("pad",q)
        if t.get("text") or not q or abs(q[0]-p[0])<150: break
wait(30)
if screen().get("text"): print(scene())
film()
```

> Challenge the next Gym at Circhester Stadium!  

### Turn 1361 · 10:04:05

I'm on Route 7 with the game autosaved, so I'll walk east across the bridge to Hop.

```python
stop=False
for i in range(5):
    t=screen(); p=t.get("pos")
    if t.get("text") or not p: break
    r=go(p[0]+1500,p[2])
    t=screen(); q=t.get("pos")
    print(r.get("outcome"),r.get("why"),r.get("nearest"),q,t.get("text"),t.get("candidates"))
    if t.get("text") or not q: break
    if abs(q[0]-p[0])<150:
        pad([[60,[1,0]]]); t=screen(); q=t.get("pos"); print("pad",q)
        if t.get("text") or not q or abs(q[0]-p[0])<150: break
if screen().get("text"): print(scene())
film()
```

> All right, Claude!  
> enough to catch up to Lee...  
> No! Not just catch up! If I want to surpass him!  
> So I think you know what’s coming, mate...  
> Let me try out my latest in a battle against you!  
> You are challenged by Pokémon Trainer Hop!  

### Turn 1362 · 10:04:24

Hop's battle is starting, so I'll advance to the first command screen and see his lead.

```python
r=battle_wait(); print(r.get("outcome"),r.get("messages") or r.get("log"))
for i in range(3):
    s=screen()
    if s.get("text"): break
    wait(45); r=battle_wait(); print(r.get("outcome"))
print(screen())
film()
```

> You are challenged by Pokémon Trainer Hop!  
> Pokémon Trainer Hop sent out Trevenant!  
> I know you can do it!  
> can go with my latest and greatest team!  

### Turn 1363 · 10:04:47

He leads Trevenant Lv34, as expected, and Ember outspeeds it, so I'll use Pyro Ball.

```python
move("Pyro Ball")
```

> Ember used Pyro Ball!  
> It’s super effective!  
> The way you battle...  
> You know, it kind of reminds me of Lee!  
> The opposing Trevenant fainted!  
> Your Pokémon gained Exp. Points!  
> Pokémon Trainer Hop is about to send out Snorlax.  

### Turn 1364 · 10:05:16

One hit took it out. Snorlax is next, so I'll use the free switch to bring in Dojo for Brick Break.

```python
press("A"); wait(30)
r=battle_wait(); print(r.get("outcome"))
s=screen(); print(s.get("text"),s.get("cursor"))
if any(t[0]=="Switch Pokémon" for t in s.get("text",[])):
    print(pick("Switch Pokémon").get("outcome")); wait(40)
    for i in range(7):
        s=screen(); c=s.get("cursor"); print(c)
        if c and c[0]=="Dojo": break
        press("DOWN"); wait(12)
    print(s.get("text"))
```

> Pokémon Trainer Hop is about to send out Snorlax.  
> Will you switch your Pokémon?  
> Powers up Fire-type moves when the Pokémon’s HP is low.  
> Contact with the Pokémon may inflict poison, sleep, or paralysis on its attacker.  
> By putting pressure on the opposing Pokémon, it raises their PP usage.  
> It cannot be knocked out with one hit. One-hit KO moves cannot knock it out, either.  

### Turn 1365 · 10:05:37

Dojo is highlighted, so I'll send him in and hit Snorlax with Brick Break.

```python
press("A"); wait(25)
s=screen(); print(s.get("text")[-8:],s.get("cursor"))
print(pick("Swap Pokémon").get("outcome"))
r=battle_wait(); print(r.get("outcome"))
if r.get("outcome")=="quiet":
    wait(45); r=battle_wait(); print(r.get("outcome"))
s=screen(); print(s.get("text"),s.get("cursor"))
if any(t[0]=="Fight" for t in s.get("text",[])):
    move("Brick Break")
```

> It cannot be knocked out with one hit. One-hit KO moves cannot knock it out, either.  
> Ember, switch out!  
> Pokémon Trainer Hop sent out Snorlax!  
> Dojo used Brick Break!  
> It’s super effective!  
> The opposing Snorlax used Stockpile!  
> The opposing Snorlax stockpiled 1!  
> The opposing Snorlax’s Defense rose!  
> The opposing Snorlax’s Sp. Def rose!  

### Turn 1366 · 10:06:15

Snorlax is at 33% and only boosted its defences, so a second Brick Break should finish it.

```python
r=battle_wait(); print(r.get("outcome"))
s=screen(); print(s.get("text"))
if any(t[0]=="Fight" for t in s.get("text",[])):
    move("Brick Break")
```

> Dojo used Brick Break!  
> It’s super effective!  
> The opposing Snorlax fainted!  
> Your Pokémon gained Exp. Points!  
> Wick grew to Lv. 36!  
> the move Shadow Ball.  
> replaced with Shadow Ball?  

### Turn 1367 · 10:06:44

Snorlax is down, and Shadow Ball is a clear upgrade for Wick, so I'll drop Confuse Ray for it.

```python
print(pick("Forget an old move").get("outcome")); wait(40)
s=screen(); print(s.get("text"),s.get("cursor"))
print(pick("Confuse Ray").get("outcome")); wait(20)
s=screen(); print(s.get("text")[-6:],s.get("cursor"))
print(pick("Yes").get("outcome")); wait(30)
r=battle_wait(); print(r.get("outcome"))
s=screen(); print(s.get("text"),s.get("cursor"))
```

> replaced with Shadow Ball?  
> The target is exposed to a sinister ray that triggers confusion.  
> and learn Shadow Ball?  
> Wick forgot Confuse Ray!  
> And it learned Shadow Ball instead!  
> Pokémon Trainer Hop is about to send out Heatmor.  

### Turn 1368 · 10:07:09

Dojo is at full HP with Sturdy, outspeeds Heatmor and wants the Exp, so he stays in with Brick Break.

```python
press("A"); wait(30)
r=battle_wait(); print(r.get("outcome"))
s=screen(); print(s.get("text"))
if any(t[0]=="Keep current Pokémon" for t in s.get("text",[])):
    print(pick("Keep current Pokémon").get("outcome"))
r=battle_wait(); print(r.get("outcome"))
if r.get("outcome")=="quiet":
    wait(45); r=battle_wait(); print(r.get("outcome"))
s=screen(); print(s.get("text"))
if any(t[0]=="Fight" for t in s.get("text",[])):
    move("Brick Break")
```

> Pokémon Trainer Hop is about to send out Heatmor.  
> Will you switch your Pokémon?  
> Pokémon Trainer Hop sent out Heatmor!  
> Dojo used Brick Break!  
> The opposing Heatmor used Fire Lash!  
> Dojo’s Defense fell!  

### Turn 1369 · 10:07:43

Brick Break did 61% and Heatmor has 39% left, so a second one should finish it before it can attack.

```python
move("Brick Break")
```

> Dojo used Brick Break!  
> The opposing Heatmor fainted!  
> Your Pokémon gained Exp. Points!  
> Dojo grew to Lv. 36!  
> Morel grew to Lv. 36!  
> Pokémon Trainer Hop is about to send out Rillaboom.  

### Turn 1370 · 10:08:17

Rillaboom is next, so I'll bring in Ember on the free switch and use Pyro Ball.

```python
press("A"); wait(30)
r=battle_wait(); print(r.get("outcome"))
print(pick("Switch Pokémon").get("outcome")); wait(40)
for i in range(7):
    c=screen().get("cursor")
    if c and c[0]=="Ember": break
    press("DOWN"); wait(12)
print(c)
if c and c[0]=="Ember":
    press("A"); wait(25)
    print(pick("Swap Pokémon").get("outcome"))
    r=battle_wait(); print(r.get("outcome"))
    if r.get("outcome")=="quiet":
        wait(45); r=battle_wait(); print(r.get("outcome"))
    s=screen(); print(s.get("text"))
    if any(t[0]=="Fight" for t in s.get("text",[])):
        move("Pyro Ball")
```

> Pokémon Trainer Hop is about to send out Rillaboom.  
> Will you switch your Pokémon?  
> It cannot be knocked out with one hit. One-hit KO moves cannot knock it out, either.  
> Contact with the Pokémon may inflict poison, sleep, or paralysis on its attacker.  
> By putting pressure on the opposing Pokémon, it raises their PP usage.  
> Powers up Fire-type moves when the Pokémon’s HP is low.  
> Dojo, switch out!  
> Pokémon Trainer Hop sent out Rillaboom!  
> Ember used Pyro Ball!  
> It’s super effective!  
> The opposing Rillaboom fainted!  
> Your Pokémon gained Exp. Points!  
> Ember grew to Lv. 39!  
> Talon grew to Lv. 39!  
> Pokémon Trainer Hop is about to send out Boltund.  

### Turn 1371 · 10:09:34

Rillaboom went down in one hit too. Boltund is the last one, and Ember at a full 120 HP can stay in and use Pyro Ball.

```python
press("A"); wait(30)
r=battle_wait(); print(r.get("outcome"))
print(pick("Keep current Pokémon").get("outcome"))
r=battle_wait(); print(r.get("outcome"))
if r.get("outcome")=="quiet":
    wait(45); r=battle_wait(); print(r.get("outcome"))
s=screen(); print(s.get("text"))
if any(t[0]=="Fight" for t in s.get("text",[])):
    move("Pyro Ball")
```

> Pokémon Trainer Hop is about to send out Boltund.  
> Will you switch your Pokémon?  
> these situations!  
> Pokémon Trainer Hop sent out Boltund!  
> Ember used Pyro Ball!  
> The opposing Boltund avoided the attack!  
> The opposing Boltund used Roar!  
> Talon was dragged out!  
> Talon is exerting its pressure!  

### Turn 1372 · 10:10:24

Boltund dodged Pyro Ball and roared in Talon, who is weak to Electric. I'll switch back to Ember, who outspeeds Boltund and takes neutral damage, rather than risk Talon.

```python
print(pick("Pokémon").get("outcome")); wait(40)
c=None
for i in range(7):
    c=screen().get("cursor")
    if c and c[0]=="Ember": break
    press("DOWN"); wait(12)
print(c)
if c and c[0]=="Ember":
    press("A"); wait(25)
    print(pick("Swap Pokémon").get("outcome"))
    r=battle_wait(); print(r.get("outcome"))
    if r.get("outcome")=="quiet":
        wait(45); r=battle_wait(); print(r.get("outcome"))
    s=screen(); t=s.get("text",[]); print(t)
    hp=[x[0] for x in t if re.match(r"^\d+/120$",x[0])]
    if hp and int(hp[0].split("/")[0])>=65 and any(x[0]=="Fight" for x in t):
        move("Pyro Ball")
```

> By putting pressure on the opposing Pokémon, it raises their PP usage.  
> Contact with the Pokémon may inflict poison, sleep, or paralysis on its attacker.  
> Powers up Fire-type moves when the Pokémon’s HP is low.  
> Talon, switch out!  
> The opposing Boltund used Spark!  
> Ember used Pyro Ball!  
> The opposing Boltund fainted!  
> Your Pokémon gained Exp. Points!  
> You defeated Pokémon Trainer Hop!  
> get my own head straight as their Trainer...  
> You got 4,440 for winning!  

### Turn 1373 · 10:11:22

Hop is beaten with no losses, so I'll follow the scene after the battle.

```python
for i in range(6):
    r=scene()
    print(r.get("outcome"),r.get("log"))
    s=screen(); print(s.get("text"),s.get("cursor"),s.get("pos"))
    if r.get("outcome") in ("item","text"):
        press("A"); wait(30); continue
    if r.get("outcome")!="quiet": break
    wait(50)
film()
```

> Before we ever started out on this journey...  
> I remember watching Lee on the telly.  
> bear to look right at him.  
> But now, I can tell just how strong he really is...  
> And what he’s got that I haven’t...  
> But I’m getting stronger, too.  
> Maybe not as fast as you, but fine. Whatever!  
> Thanks for letting me battle with you again.  
> And here. I’ll heal up your team for you, too!  
> I think I know what it is I really want...  
> I want to battle Lee—I want to take on my bro.  
> But not just that, I want to beat him!  
> unbeatable Champion! And I’m going to!  
> My mind’s made up!  
> once I get my Gym Badge in Circhester!  

### Turn 1374 · 10:11:48

Hop healed the team. I'll save now so the win is safe before I step into Route 7's grass.

```python
press("X"); wait(20); press("R"); wait(45)
print(screen().get("cursor"))
```

> Challenge the next Gym at Circhester Stadium!  

### Turn 1375 · 10:12:00

I'll confirm the save and walk east onto Route 7's grass to find my one catch here.

```python
press("A"); wait(120)
s=screen(); print(s.get("text"),s.get("pos"))
if not s.get("pos"):
    press("B"); wait(40)
for i in range(4):
    t=screen(); p=t.get("pos")
    if t.get("text") or not p: break
    r=go(p[0]+1300,4300)
    t=screen(); q=t.get("pos")
    print(r.get("outcome"),r.get("why"),r.get("nearest"),q,t.get("text"),t.get("candidates"),t.get("bubbles"))
    if t.get("text") or not q: break
    if "alert" in str(r.get("outcome")) or abs(q[0]-p[0])<150: break
film()
```

> Now saving your Pokémon adventure... Don’t turn off the power.  
> You saved your progress!  
> You just can’t silence Team Yell!  

### Turn 1376 · 10:12:16

Team Yell is blocking the path, so I'll follow the dialogue into whatever battle comes.

```python
for i in range(5):
    r=scene()
    print(r.get("outcome"),r.get("log"))
    s=screen(); print(s.get("text"),s.get("cursor"),s.get("pos"))
    if r.get("outcome")=="battle":
        b=battle_wait(); print(b.get("outcome"),screen().get("text")); break
    if r.get("outcome")!="quiet" or s.get("pos",[0])[0] not in (0,None) and i>1: break
    wait(50)
film()
```

> You just can’t silence Team Yell!  
> She won’t take no one’s guff!  
> You encountered a wild Liepard!  
> I know you can do it!  

### Turn 1377 · 10:12:43

Team Yell scared this Lv40 Liepard into me, so it counts as my Route 7 catch. I'll weaken it with Flame Charge, which shouldn't quite faint it, then throw an Ultra Ball.

```python
r=move("Flame Charge")
print(r.get("outcome"))
```

> Ember used Flame Charge!  
> Ember’s Speed rose!  
> The wild Liepard used Assurance!  

### Turn 1378 · 10:13:00

Liepard is at 29% and Ember has 89 HP, so I'll throw an Ultra Ball now.

```python
r=use_item("Ultra Ball",None)
print(r)
```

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
> The wild Liepard used Sucker Punch!  

### Turn 1379 · 10:13:45

It broke free but didn't hurt Ember. I'll use the X shortcut to reach the balls faster and throw another Ultra Ball.

```python
press("X"); wait(25)
s=screen(); t=[x[0] for x in s.get("text",[])]; c=s.get("cursor"); print(t,c)
if c and c[0]=="Ultra Ball":
    press("A"); wait(20)
    s=screen(); print([x[0] for x in s.get("text",[])][:12],s.get("cursor"))
    if any(x[0]=="Use this item" for x in s.get("text",[])):
        print(pick("Use this item").get("outcome"))
    r=battle_wait(); print(r.get("outcome"))
    if r.get("outcome")=="quiet":
        wait(45); r=battle_wait(); print(r.get("outcome"))
```

> An ultra-high-performance Poké Ball that provides a higher success rate for catching Pokémon than a Great Ball.  

### Turn 1380 · 10:13:54

X opens a quick ball menu with Ultra Ball already selected, so I'll throw from here and repeat while Ember is healthy.

```python
def after():
    r=battle_wait(); o=r.get("outcome")
    k=0
    while o=="quiet" and k<4:
        wait(45); r=battle_wait(); o=r.get("outcome"); k+=1
    return o
press("A"); o=after(); print(o)
for i in range(2):
    s=screen(); t=[x[0] for x in s.get("text",[])]
    if o!="commands" or "Fight" not in t: break
    hp=[int(x.split("/")[0]) for x in t if re.match(r"^\d+/120$",x)]
    print(hp)
    if not hp or hp[0]<65: break
    press("X"); wait(25)
    u=[x[0] for x in screen().get("text",[])]
    if "Ultra Balls" not in u or "Use" not in u: print(u); break
    press("A"); o=after(); print(o)
s=screen(); print([x[0] for x in s.get("text",[])],s.get("cursor"),s.get("keyboard"))
```

> An ultra-high-performance Poké Ball that provides a higher success rate for catching Pokémon than a Great Ball.  
> You used an Ultra Ball.  
> The Pokémon broke free!  
> The wild Liepard used Hone Claws!  
> The wild Liepard’s Attack rose!  
> The wild Liepard’s accuracy rose!  
> It appeared to be caught!  
> The wild Liepard used Nasty Plot!  
> The wild Liepard’s Sp. Atk rose sharply!  

### Turn 1381 · 10:15:09

So close. Its Attack is now sharply raised, so I'll throw one ball at a time and recheck Ember's HP after each.

```python
press("X"); wait(25)
u=[x[0] for x in screen().get("text",[])]
print(u)
if "Ultra Balls" in u and "Use" in u:
    press("A")
    r=battle_wait(); o=r.get("outcome"); k=0
    while o=="quiet" and k<4:
        wait(45); r=battle_wait(); o=r.get("outcome"); k+=1
    print(o)
s=screen(); print([x[0] for x in s.get("text",[])],s.get("cursor"),s.get("keyboard"))
```

> An ultra-high-performance Poké Ball that provides a higher success rate for catching Pokémon than a Great Ball.  
> You used an Ultra Ball.  
> Liepard was caught!  
> Your Pokémon gained Exp. Points!  
> Sage grew to Lv. 37!  
> Don’t be fooled by its gorgeous fur and elegant figure. This is a moody and vicious Pokémon.  

### Turn 1382 · 10:15:49

Caught it! I'll close the Pokédex page and move on to the nickname prompt.

```python
press("A"); wait(45)
s=screen(); print(s.get("text"),s.get("cursor"),s.get("keyboard"))
r=battle_wait(); print(r.get("outcome"))
s=screen(); print(s.get("text"),s.get("cursor"),s.get("keyboard"))
if any(x[0]=="Yes" for x in s.get("text",[])) and "nickname" in str(s.get("text")):
    print(pick("Yes").get("outcome")); wait(60)
    s=screen(); print(s.get("text"),s.get("keyboard"))
    if s.get("keyboard"):
        print(type_name("Purrl")); wait(40)
        s=screen(); print(s.get("text"),s.get("cursor"))
```

> Don’t be fooled by its gorgeous fur and elegant figure. This is a moody and vicious Pokémon.  
> Where do you want to send Purrl to?  

### Turn 1383 · 10:16:13

Purrl goes to a Box as a healthy Lv40 reserve. Then I'll finish the scene and heal Ember.

```python
print(pick("Send to a Box").get("outcome")); wait(40)
for i in range(4):
    r=scene(); print(r.get("outcome"),r.get("log"))
    s=screen(); print(s.get("text"),s.get("cursor"),s.get("pos"))
    if r.get("outcome") in ("text","item"): press("A"); wait(30); continue
    if r.get("outcome")!="quiet" or (s.get("pos") and s["pos"][0]!=0 and not s.get("text") and i>0): break
    wait(45)
s=screen()
if s.get("pos") and s["pos"][0]!=0 and not s.get("text"):
    r=use_item("Super Potion","Ember"); print(r.get("used"),r.get("reason"))
film()
```

> Where do you want to send Purrl to?  
> Purrl has been sent to a Box!  

### Turn 1384 · 10:16:54

I'll heal Ember, then open the save screen before I explore the way to Route 8.

```python
r=use_item("Super Potion","Ember")
print(r.get("used"),r.get("reason"))
s=screen()
print(s.get("candidates"),s.get("exits"),s.get("text"))
press("X");wait(20);press("R");wait(45)
```

> Challenge the next Gym at Circhester Stadium!  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> Which Pokémon will you use it on?  

### Turn 1385 · 10:17:21

I'll save, then walk east past the Team Yell pair.

```python
press("A");wait(120)
s=screen();print(s.get("text"),s.get("pos"))
if s.get("text"): press("B");wait(40)
s=screen();print(s.get("pos"),s.get("exits"),s.get("candidates"))
r=go(6600,4400);print(r.get("outcome"),r.get("why"),r.get("nearest"))
s=screen();print(s.get("pos"),s.get("exits"),s.get("text"),s.get("candidates"))
if not s.get("text"):
    r=go(8000,4400);print(r.get("outcome"),r.get("why"),r.get("nearest"))
film()
```

> Now saving your Pokémon adventure... Don’t turn off the power.  
> You saved your progress!  
> You just can’t silence Team Yell!  

### Turn 1386 · 10:17:33

Team Yell is guarding that side, so I'll finish the dialogue and go for the tunnel arch to the north-east.

```python
r=scene();print(r.get("outcome"),r.get("log"))
s=screen();print(s.get("pos"),s.get("text"))
if not s.get("text"):
    r=go(4900,3300);print(r.get("outcome"),r.get("why"),r.get("nearest"),r.get("trail"))
    s=screen();print(s.get("pos"),s.get("exits"),s.get("candidates"),s.get("text"))
    if not s.get("text"):
        r=go(5900,2300);print(r.get("outcome"),r.get("why"),r.get("nearest"),r.get("trail"))
film()
```

> She won’t take no one’s guff!  

### Turn 1387 · 10:17:44

A wild Liepard. Double Kick is super effective and gives us Exp.

```python
r=battle_wait();print(r)
r=move("Double Kick");print(r)
```

> You encountered a wild Liepard!  
> I know you can do it!  
> Ember used Double Kick!  
> It’s super effective!  
> The Pokémon was hit 2 times!  
> The wild Liepard used Assurance!  

### Turn 1388 · 10:18:17

```python
r=move("Double Kick");print(r["outcome"])
wait(45)
s=screen();print(s.get("text"),s.get("pos"))
if not s.get("text") and s.get("pos")!=[0,0,0]:
    for t in [(4950,2700),(5500,2200),(5900,1700)]:
        r=go(*t);print(r.get("outcome"),r.get("why"),r.get("nearest"),r.get("trail"))
        s=screen();print(s.get("pos"),s.get("exits"),s.get("candidates"))
        if s.get("text"):break
```

> Ember used Double Kick!  
> It’s super effective!  
> The Pokémon was hit 1 time!  
> The wild Liepard fainted!  
> Your Pokémon gained Exp. Points!  

### Turn 1389 · 10:18:31

```python
r=scene();print(r.get("outcome"))
wait(20)
for t in [(4967,2700),(5400,2200),(5700,1600)]:
    s=screen()
    if s.get("text"):break
    r=go(*t);print(r.get("outcome"),r.get("why"),r.get("nearest"),r.get("trail"))
s=screen();print(s.get("pos"),s.get("exits"),s.get("candidates"),s.get("text"))
film()
```

> Your Pokémon gained Exp. Points!  

### Turn 1390 · 10:18:36

```python
r=battle_wait();print(r.get("outcome"))
wait(60)
for t in [(4967,2700),(5400,2200),(5700,1600)]:
    s=screen()
    if s.get("text"):break
    r=go(*t);print(r.get("outcome"),r.get("why"),r.get("nearest"),r.get("trail"))
s=screen();print(s.get("pos"),s.get("exits"),s.get("candidates"),s.get("text"))
film(240)
```

> Your Pokémon gained Exp. Points!  
> Wick grew to Lv. 37!  

### Turn 1391 · 10:18:47

A Cabbie trainer battle; he probably has a flying Pokémon, so Ember is a fine lead.

```python
r=scene();print(r.get("outcome"),r.get("log"))
r=battle_wait();print(r)
```

> the same...anytime, anywhere.  
> You are challenged by Cabbie Bruce!  
> Cabbie Bruce sent out Corvisquire!  
> I know you can do it!  

### Turn 1392 · 10:19:04

Pyro Ball should one-shot it.

```python
r=move("Pyro Ball");print(r)
if r["outcome"]=="quiet":
    wait(50);r=battle_wait();print(r)
```

> Ember used Pyro Ball!  
> The opposing Corvisquire avoided the attack!  
> The opposing Corvisquire used Taunt!  
> Ember fell for the taunt!  

### Turn 1393 · 10:19:19

```python
r=move("Pyro Ball");print(r)
if r["outcome"]=="quiet":
    wait(50);r=battle_wait();print(r)
```

> Ember used Pyro Ball!  
> The opposing Corvisquire fainted!  
> Your Pokémon gained Exp. Points!  
> Ember grew to Lv. 40!  
> Cabbie Bruce is about to send out Rufflet.  

### Turn 1394 · 10:19:48

```python
press("A");wait(30);r=battle_wait();print(r.get("outcome"),screen().get("text"))
r=pick("Keep current Pokémon");print(r.get("outcome"))
r=battle_wait();print(r.get("outcome"))
r=move("Pyro Ball");print(r["outcome"])
if r["outcome"]=="quiet":
    wait(50);r=battle_wait();print(r)
```

> Cabbie Bruce is about to send out Rufflet.  
> Will you switch your Pokémon?  
> Cabbie Bruce sent out Rufflet!  
> Ember used Pyro Ball!  
> The opposing Rufflet fainted!  
> Your Pokémon gained Exp. Points!  
> Morel grew to Lv. 37!  
> Dojo grew to Lv. 37!  
> You defeated Cabbie Bruce!  
> loneliness seem to follow...  
> You got 4,320 for winning!  

### Turn 1395 · 10:20:45

```python
wait(20)
r=walk_path([[5150,2600],[5300,2250],[5700,1950]],skip=True);print(r)
for t in [(5900,1300),(6000,300),(6000,-900)]:
    s=screen()
    if s.get("text"):break
    r=go(*t);print(r.get("outcome"),r.get("why"),r.get("nearest"),r.get("trail"))
s=screen();print(s.get("pos"),s.get("place"),s.get("exits"),s.get("candidates"),s.get("text"))
film(300)
```

### Turn 1396 · 10:20:56

The passage lies straight ahead; I'll walk through it.

```python
r=go(5948,688);print(r.get("outcome"),r.get("why"),r.get("nearest"),r.get("trail"))
s=screen();print(s.get("pos"),s.get("place"),s.get("exits"),s.get("text"))
if not s.get("text"):
    r=pad([[90,[0,1]]])
    wait(60)
s=screen();print(s.get("pos"),s.get("place"),s.get("exits"),s.get("candidates"),s.get("text"))
```

> You encountered a wild Perrserker!  
> I know you can do it!  

### Turn 1397 · 10:21:08

Perrserker is Steel, so Flame Charge is super effective and saves Pyro Ball PP.

```python
r=battle_wait();print(r.get("outcome"))
r=move("Flame Charge");print(r["outcome"])
if r["outcome"]=="quiet":
    wait(50);r=battle_wait();print(r.get("outcome"))
```

> Ember used Flame Charge!  
> It’s super effective!  
> Ember’s Speed rose!  
> The wild Perrserker used Fury Swipes!  
> A critical hit!  
> The Pokémon was hit 3 times!  

### Turn 1398 · 10:21:34

```python
r=move("Flame Charge");print(r["outcome"])
wait(60);r=battle_wait();print(r.get("outcome"))
wait(40)
s=screen();print(s.get("pos"),s.get("text"))
if s.get("pos")!=[0,0,0] and not s.get("text"):
    r=use_item("Hyper Potion","Ember");print(r.get("used"),r.get("reason"))
    r=go(5948,688);print(r.get("outcome"),r.get("why"),r.get("nearest"),r.get("trail"))
    s=screen();print(s.get("pos"),s.get("place"),s.get("exits"),s.get("text"))
```

> Ember used Flame Charge!  
> It’s super effective!  
> The wild Perrserker fainted!  
> Your Pokémon gained Exp. Points!  
> You encountered a wild Liepard!  

### Turn 1399 · 10:22:06

Another Liepard right away. Ember is at half HP, so I'll switch to Dojo, who resists Dark and hits it hard.

```python
r=battle_wait();print(r.get("outcome"),screen().get("text"))
pick("Pokémon");wait(40)
s=screen();print(s.get("cursor"),s.get("text"))
for i in range(3): press("DOWN");wait(5)
s=screen();print(s.get("cursor"))
```

> I know you can do it!  
> Powers up Fire-type moves when the Pokémon’s HP is low.  
> Contact with the Pokémon may inflict poison, sleep, or paralysis on its attacker.  
> By putting pressure on the opposing Pokémon, it raises their PP usage.  
> It cannot be knocked out with one hit. One-hit KO moves cannot knock it out, either.  

### Turn 1400 · 10:22:15

```python
press("A");wait(25);r=pick("Swap Pokémon");print(r.get("outcome"))
r=battle_wait();print(r.get("outcome"))
r=move("Brick Break");print(r["outcome"])
if r["outcome"]=="commands" and (r["state"].get("hp_bar_percent") or {}).get("own",0)>45: 
    r=move("Brick Break");print(r["outcome"])
```

> It cannot be knocked out with one hit. One-hit KO moves cannot knock it out, either.  
> Ember, switch out!  
> The wild Liepard used Nasty Plot!  

### Turn 1401 · 10:22:28

Nasty Plot, a wasted turn for it. Brick Break should finish this.

```python
r=battle_wait();print(r.get("outcome"))
r=move("Brick Break");print(r["outcome"])
wait(50);r=battle_wait();print(r.get("outcome"))
wait(60)
s=screen();print(s.get("pos"),s.get("text"))
if s.get("pos")!=[0,0,0] and not s.get("text"):
    r=go(5948,688);print(r.get("outcome"),r.get("why"),r.get("nearest"),r.get("trail"))
    s=screen();print(s.get("pos"),s.get("place"),s.get("exits"),s.get("text"))
```

> The wild Liepard’s Sp. Atk rose sharply!  
> The wild Liepard used Hone Claws!  
> The wild Liepard’s Attack rose!  
> The wild Liepard’s accuracy rose!  
> Dojo used Brick Break!  
> It’s super effective!  
> The wild Liepard fainted!  
> Your Pokémon gained Exp. Points!  
> Challenge the next Gym at Circhester Stadium!  

### Turn 1402 · 10:22:55

Route 8 has autosaved. I'll heal Ember and head north through the ruins.

```python
wait(30)
r=use_item("Hyper Potion","Ember");print(r.get("used"),r.get("reason"))
for t in [(4004,10300),(4004,8800),(4004,7300)]:
    s=screen()
    if s.get("text") and s.get("pos")==[0,0,0]:break
    r=go(*t);print(r.get("outcome"),r.get("why"),r.get("nearest"),r.get("trail"))
s=screen();print(s.get("pos"),s.get("place"),s.get("exits"),s.get("candidates"),s.get("text"))
film(300)
```

> Challenge the next Gym at Circhester Stadium!  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> A spray-type medicine for treating burns. It can be used to heal a single Pokémon suffering from a burn.  
> A spray-type medicine for treating poisoning. It can be used to lift the effects of being poisoned from a single Pokémon.  
> A spray-type medicine to wake the sleeping. It can be used to rouse a single Pokémon from the clutches of sleep.  
> A spray-type medicine for treating paralysis. It can be used to free a single Pokémon that has been paralyzed.  
> A spray-type medicine for treating wounds. It can be used to restore 120 HP to a single Pokémon.  
> Which Pokémon will you use it on?  

### Turn 1403 · 10:23:27

There are stairs on the left and the planner knows the terrain, so I'll follow its reachable points north.

```python
for t in [(3213,8396),(4004,7300),(4004,5500),(4004,3500)]:
    s=screen()
    if s.get("text") or s.get("pos")==[0,0,0]:break
    r=go(*t);print(t,r.get("outcome"),r.get("why"),r.get("nearest"),r.get("trail",[])[-1:])
s=screen();print(s.get("pos"),s.get("place"),s.get("exits"),s.get("candidates"),s.get("text"))
film(300)
```

### Turn 1404 · 10:23:42

The ruins have ladders between levels. The furthest point north on this level is to the north-west, so I'll go there and look around.

```python
for t in [(2724,8010),(2297,7778)]:
    s=screen()
    if s.get("text") or s.get("pos")==[0,0,0]:break
    r=go(*t);print(t,r.get("outcome"),r.get("why"),r.get("nearest"),r.get("trail",[])[-1:])
s=screen();print(s.get("pos"),s.get("place"),s.get("exits"),s.get("candidates"),s.get("text"))
film(150)
```

### Turn 1405 · 10:24:17

Golett is Ground/Ghost, which is ideal against Gordie, so I'm throwing an Ultra Ball straight away.

```python
r=use_item("Ultra Ball",None)
print(r.get("outcome"),r.get("messages"),r.get("hp_changes"))
s=screen()
print(s.get("text"),s.get("cursor"))
```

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
> The wild Golett used Mega Punch!  

### Turn 1406 · 10:25:01

Mega Punch only did 23, so I'm throwing another Ultra Ball using the X shortcut.

```python
print(press("X").get("text"))
wait(25)
s=screen(); print(s.get("text"),s.get("cursor"))
t=" ".join(str(x[0]) for x in s.get("text") or [])
if "Ultra Ball" in t:
    press("A")
    r=battle_wait(); print(r.get("outcome"),r["state"].get("text"))
    if r.get("outcome")=="quiet":
        wait(45); r=battle_wait(); print(r.get("outcome"),r["state"].get("text"))
```

> An ultra-high-performance Poké Ball that provides a higher success rate for catching Pokémon than a Great Ball.  
> You used an Ultra Ball.  
> Golett was caught!  
> Your Pokémon gained Exp. Points!  
> They were sculpted from clay in ancient times. No one knows why, but some of them are driven to continually line up boulders.  

### Turn 1407 · 10:25:33

Golett is caught. I'll close the page and nickname it.

```python
press("A"); wait(45)
s=screen(); print(s.get("text"))
r=pick("Yes"); print(r.get("outcome"))
wait(60)
s=screen(); print(s.get("text"),s.get("keyboard"))
if s.get("keyboard"):
    print(type_name("Clay"))
    wait(40)
    s=screen(); print(s.get("text"),s.get("cursor"))
```

> They were sculpted from clay in ancient times. No one knows why, but some of them are driven to continually line up boulders.  
> Where do you want to send Clay to?  

### Turn 1408 · 10:25:53

Clay joins the party and takes Wick's place.

```python
print(pick("Add to your party").get("outcome")); wait(50)
s=screen(); print(s.get("text"),s.get("cursor"))
```

> Where do you want to send Clay to?  
> Please select a Pokémon to swap from your party.  

### Turn 1409 · 10:26:01

```python
press("A"); wait(50)
s=screen(); print(s.get("text"),s.get("cursor"))
for i in range(6):
    c=screen().get("cursor")
    print(c)
    if c and "Wick" in str(c[0]): break
    press("DOWN"); wait(6)
```

> Please select a Pokémon to swap from your party.  

### Turn 1410 · 10:26:19

```python
press("A"); wait(50)
for i in range(4):
    s=screen(); t=s.get("text"); print(t,s.get("cursor"),s.get("pos"))
    if s.get("next_page"): press("A"); wait(40)
    elif s.get("pos") and s["pos"][0]!=0: break
    else: wait(40)
film()
```

> and Wick will be sent to a Box.  

### Turn 1411 · 10:26:37

Heading for the ladder at the upper left, hugging the wall to stay clear of the Solrock.

```python
r=go(2297,7778); print(r.get("outcome"),r.get("closest"),r.get("nearest"),r.get("why"))
print(screen())
film()
```

### Turn 1412 · 10:26:42

Next to the ladder base on the left, then climb.

```python
r=follow(243,150,90,146,talk=True); print(r)
wait(20)
s=screen(); print(s)
p=s["pos"]
if p[1]<260:
    press("A"); wait(30); s=screen(); print(s)
if s["pos"][1]<260 and not s.get("text"):
    stick(0,1,40); s=screen(); print(s)
wait(20)
film()
```

### Turn 1413 · 10:26:51

```python
r=go(1780,7790); print(r.get("outcome"),r.get("closest"))
press("A"); wait(30); s=screen(); print(s.get("pos"),s.get("text"))
if s["pos"][1]<250 and not s.get("text"):
    stick(0,1,45); wait(20); print(screen().get("pos"))
film()
```

### Turn 1414 · 10:27:09

```python
r=go(1900,7790); print(r.get("outcome"),r.get("closest"))
stick(0,1,30); wait(15); s=screen(); print(s.get("pos"),s.get("text"))
if s["pos"][1]<250 and not s.get("text"):
    press("A"); wait(60); s=screen(); print(s.get("pos"),s.get("text"))
film()
```

### Turn 1415 · 10:27:19

```python
stick(0,-1,8); stick(1,0,8); s=screen(); print(s["pos"])
for i in range(6):
    s=screen(); x=s["pos"][0]
    d=1905-x
    if abs(d)<18: break
    stick(1 if d>0 else -1,0,max(2,min(12,int(abs(d)/13))))
print(screen()["pos"])
stick(0,1,30); wait(15); s=screen(); print(s.get("pos"),s.get("text"))
if s["pos"][1]<250 and not s.get("text"):
    press("A"); wait(60); s=screen(); print(s.get("pos"),s.get("text"))
film()
```

### Turn 1416 · 10:27:27

Climbing with up on the stick works, so I'll continue to the top.

```python
stick(0,1,120); wait(20); s=screen(); print(s)
for t in ([4004,5500],[3000,6500],[2300,7000]):
    r=go(*t); print(t,r.get("outcome"),r.get("nearest"),r.get("why"),r["state"].get("pos"))
    if r.get("outcome") not in ("no path",): break
print(screen())
film()
```

### Turn 1417 · 10:27:38

There's more path beyond the signboard; I'll try squeezing past it on the right, then the left.

```python
for dx in (1,-1):
    stick(dx,0,8); stick(0,1,20); wait(8); s=screen(); print(dx,s["pos"],s.get("text"))
    if s["pos"][2]<7450: break
    for d in (1,-1):
        stick(d*0.7,0.7,14); print(screen()["pos"])
print(screen())
film()
```

### Turn 1418 · 10:28:02

The signboard is a dead end, so I'm going back down to try the other ladder east of (2724,8010).

```python
r=go(1899,7640); print(r.get("outcome"),screen()["pos"])
stick(0,-1,130); wait(10); s=screen(); print(s["pos"],s.get("text"))
if s["pos"][1]<260 and not s.get("text"):
    r=go(2724,8010); print(r.get("outcome"),r.get("closest"),r.get("nearest"))
    s=screen(); print(s)
    if r.get("outcome")!="screen changed":
        r=go(2880,8010); print(r.get("outcome"),r.get("nearest"),r.get("why")); print(screen())
film()
```

### Turn 1419 · 10:28:10

Hidden grass encounter. I'll see what it is.

```python
r=battle_wait(); print(r.get("outcome"),r["state"].get("text"))
if r.get("outcome")=="quiet":
    wait(45); r=battle_wait(); print(r.get("outcome"),r["state"].get("text"))
```

> You encountered a wild Sandaconda!  
> I know you can do it!  

### Turn 1420 · 10:28:24

Ember is weak to Ground, so I'm running and then checking the east ladder.

```python
r=pick("Run"); print(r.get("outcome")); wait(50)
r=battle_wait(); print(r.get("outcome"))
s=screen(); print(s.get("pos"),s.get("text"))
if s.get("pos") and s["pos"][0]!=0 and not s.get("text"):
    r=go(2724,8010); print(r.get("outcome"),r.get("closest"),r.get("nearest"))
    if r.get("outcome")=="arrived":
        r=go(2880,8010); print(r.get("outcome"),r.get("nearest"),r.get("why"))
print(screen())
film()
```

> You got away safely!  

### Turn 1421 · 10:28:39

Another Golett; run again and carry on.

```python
r=battle_wait(); print(r.get("outcome"))
if r.get("outcome")=="quiet":
    wait(45); r=battle_wait(); print(r.get("outcome"))
r=pick("Run"); print(r.get("outcome")); wait(50)
r=battle_wait(); print(r.get("outcome"))
s=screen(); print(s.get("pos"),s.get("text"))
if s.get("pos") and s["pos"][0]!=0 and not s.get("text"):
    r=go(2724,8010); print(r.get("outcome"),r.get("closest"),r.get("nearest"))
    if r.get("outcome")=="arrived":
        r=go(2880,8010); print(r.get("outcome"),r.get("nearest"),r.get("why"))
print(screen())
film()
```

> You encountered a wild Golett!  
> I know you can do it!  
> You got away safely!  

### Turn 1422 · 10:28:57

The pit floor seems tied to the stairs, not to this level; I'll check the ground further east.

```python
for t in ([4400,8700],[3700,8700],[3213,8450]):
    r=go(*t); print(t,r.get("outcome"),r.get("closest"),r.get("nearest"),r.get("why"),r["state"].get("pos"))
    if r.get("outcome") in ("arrived","partway","screen changed","wild alert"): break
print(screen())
film()
```

### Turn 1423 · 10:29:05

The route is clear now: down the left ladder, past the doctor, then up the right ladder.

```python
r=go(3080,8640); print(r.get("outcome"),r["state"].get("pos"))
s=screen();print(s["pos"])
stick(0,-1,120); wait(10); s=screen(); print(s)
film()
```

### Turn 1424 · 10:29:12

```python
r=go(3082,8590); print(r.get("outcome"),r["state"].get("pos"))
for k in range(4):
    s=screen(); d=3082-s["pos"][0]
    if abs(d)<25: break
    stick(1 if d>0 else -1,0,max(2,min(8,int(abs(d)/13))))
stick(0,-1,120); wait(10); s=screen(); print(s)
film()
```

> You encountered a wild Rufflet!  
> I know you can do it!  

### Turn 1425 · 10:29:29

Run from the Rufflet, then line up with the ladder in one go.

```python
r=battle_wait(); print(r.get("outcome"))
if r.get("outcome")=="quiet":
    wait(45); r=battle_wait(); print(r.get("outcome"))
r=pick("Run"); print(r.get("outcome")); wait(50)
r=battle_wait(); print(r.get("outcome"))
s=screen(); print(s.get("pos"),s.get("text"))
if s.get("pos") and s["pos"][0]!=0 and not s.get("text"):
    d=3082-s["pos"][0]
    if abs(d)>=25: stick(1 if d>0 else -1,0,4)
    print(screen().get("pos"))
    stick(0,-1,130); wait(10); print(screen())
film()
```

> You got away safely!  

### Turn 1426 · 10:29:48

Along the trench to the right ladder.

```python
r=go(3680,8830); print(r.get("outcome"),r.get("closest"),r.get("nearest"),r["state"].get("text"))
print(screen())
film()
```

### Turn 1427 · 10:29:52

The doctor challenges us; following into the battle.

```python
r=scene(); print(r.get("outcome"),r.get("log"))
for i in range(3):
    if r.get("outcome")=="quiet":
        wait(45); r=battle_wait(); print(r.get("outcome"))
print(screen())
```

> You are challenged by Doctor Joanna!  

### Turn 1428 · 10:30:04

```python
press("A"); wait(20)
for i in range(4):
    r=battle_wait(); print(r.get("outcome"))
    if r.get("outcome")!="quiet": break
    wait(40)
print(screen().get("text"))
```

> You are challenged by Doctor Joanna!  
> Doctor Joanna sent out Roselia!  
> I know you can do it!  

### Turn 1429 · 10:30:19

Roselia is Grass, so Flame Charge.

```python
r=move("Flame Charge"); print(r.get("outcome"),r.get("messages"))
```

> Ember used Flame Charge!  
> It’s super effective!  
> Ember’s Speed rose!  
> The opposing Roselia fainted!  
> Your Pokémon gained Exp. Points!  
> Talon grew to Lv. 40!  

### Turn 1430 · 10:30:50

Keep Ember in; it's faster and one Hattrem hit is safe.

```python
press("A"); wait(30); r=battle_wait(); print(r.get("outcome"),r["state"].get("text"))
r=pick("Keep current Pokémon"); print(r.get("outcome"))
wait(30)
for i in range(4):
    r=battle_wait(); print(r.get("outcome"))
    if r.get("outcome")!="quiet": break
    wait(40)
r=move("Flame Charge"); print(r.get("outcome"),r.get("messages"),r["state"].get("text"))
```

> Doctor Joanna is about to send out Hattrem.  
> Will you switch your Pokémon?  
> Doctor Joanna sent out Hattrem!  
> Ember used Flame Charge!  
> Ember’s Speed rose!  
> The opposing Hattrem used Brutal Swing!  

### Turn 1431 · 10:31:22

```python
r=move("Flame Charge"); print(r.get("outcome"),r["state"].get("text"))
for i in range(3):
    if r.get("outcome")!="quiet": break
    wait(40); r=battle_wait(); print(r.get("outcome"),r["state"].get("text"))
```

> Ember used Flame Charge!  
> The opposing Hattrem fainted!  
> Your Pokémon gained Exp. Points!  
> Ember grew to Lv. 41!  
> Sage grew to Lv. 38!  
> the move Roost.  
> replaced with Roost?  

### Turn 1432 · 10:31:56

Roost is worth having; it replaces Uproar.

```python
r=pick("Forget an old move"); print(r.get("outcome")); wait(40)
r=pick("Uproar"); print(r.get("outcome"),r["state"].get("text")); wait(20)
r=pick("Yes"); print(r.get("outcome"),r["state"].get("text")); wait(30)
for i in range(5):
    r=battle_wait(); print(r.get("outcome"),r["state"].get("text"))
    if r.get("outcome")!="quiet": break
    wait(40)
```

> replaced with Roost?  
> A wondrous wall of light is put up to reduce damage from physical attacks for five turns.  
> The user attacks in an uproar for three turns. During that time, no Pokémon can fall asleep.  
> and learn Roost?  
> Sage forgot Uproar!  
> And it learned Roost instead!  
> You defeated Doctor Joanna!  
> You got 4,320 for winning!  

### Turn 1433 · 10:32:27

She's right in front of me; doctors sometimes heal after a fight, so I'll talk once, then take the right ladder.

```python
stick(0,1,3); press("A"); wait(20)
r=scene(); print(r.get("outcome"),r.get("log")); 
if r.get("outcome")=="quiet": wait(40); r=scene(); print(r.get("outcome"),r.get("log"))
s=screen(); print(s)
if not s.get("text") and s["pos"][0]:
    r=go(3690,8840); print(r.get("outcome"),r["state"].get("pos"))
    s=screen(); print(s["pos"])
    if abs(s["pos"][0]-3690)<45:
        stick(0,1,140); wait(10); print(screen())
film()
```

> realize how valuable that health is.  

### Turn 1434 · 10:32:47

```python
stick(0,-1,6)
for k in range(5):
    s=screen(); d=3682-s["pos"][0]; print(s["pos"])
    if abs(d)<16: break
    stick(1 if d>0 else -1,0,3)
stick(0,1,140); wait(10); s=screen(); print(s)
film()
```

### Turn 1435 · 10:33:02

The stairs down to the pit start behind this low wall, by the grass; planning a route to the pit ladder.

```python
for t in ([2900,8060],[2950,8150],[3300,8300]):
    r=go(*t); print(t,r.get("outcome"),r.get("nearest"),r.get("why"),r.get("trail"))
    if r.get("outcome")!="no path": break
print(screen())
film()
```

### Turn 1436 · 10:33:30

I'll go around the right end of the low wall through the grass, then try the steps behind it leading left.

```python
for t in [(4020,8330),(3960,8150),(3700,8150),(3400,8130),(2950,8100)]:
    r=go(*t)
    s=r.get("state",{})
    print(t,r.get("outcome"),r.get("nearest"),r.get("why"),s.get("pos"),s.get("text"))
    if r.get("outcome") not in ("arrived","no path","partway"):
        break
print(screen())
film()
```

### Turn 1437 · 10:33:34

I'll run from this wild Gurdurr and carry on through the grass and around to the steps.

```python
r=battle_wait()
print(r.get("outcome"),r.get("state",{}).get("text"))
r=pick("Run"); print(r.get("outcome"))
wait(50)
r=battle_wait(); print(r.get("outcome"))
if r.get("outcome")=="field":
    for t in [(4020,8330),(3960,8150),(3700,8150),(3400,8130),(2950,8100)]:
        r=go(*t)
        s=r.get("state",{})
        print(t,r.get("outcome"),r.get("nearest"),r.get("why"),s.get("pos"),s.get("text"))
        if r.get("outcome") not in ("arrived","no path","partway"):
            break
print(screen())
film()
```

> You encountered a wild Gurdurr!  
> I know you can do it!  
> You got away safely!  

### Turn 1438 · 10:33:54

The Gurdurr is gone, so I'll go up through the grass and then left down the steps behind the low wall.

```python
for t in [(3960,8180),(3720,8150),(3400,8130),(2950,8100)]:
    r=go(*t)
    s=r.get("state",{})
    print(t,r.get("outcome"),r.get("nearest"),r.get("why"),s.get("pos"),s.get("text"))
    if r.get("outcome") not in ("arrived","no path","partway","blocked"):
        break
print(screen())
film()
```

### Turn 1439 · 10:34:03

The ladder is in view just up and to the left, so I'll walk up the pit toward its foot and look at the alignment.

```python
for t in [(3040,7950),(2980,7800)]:
    r=go(*t)
    s=r.get("state",{})
    print(t,r.get("outcome"),r.get("nearest"),r.get("why"),s.get("pos"),s.get("text"))
    if r.get("outcome") not in ("arrived","no path","partway","blocked"):
        break
print(screen())
film()
```

### Turn 1440 · 10:34:07

go() stalls here, so I'll steer by hand: left first, then up the corridor toward the ladder.

```python
print(stick(-1,0,8).get("pos"))
print(stick(0,1,12).get("pos"))
print(stick(-0.5,1,10).get("pos"))
print(screen())
film()
```

### Turn 1441 · 10:34:14

The ladder is almost straight ahead and slightly to the right, so I'll line up around x 2990 and climb.

```python
for i in range(5):
    p=screen()["pos"]
    if p[0]>=2985: break
    stick(1,0,3)
print(screen()["pos"])
s=stick(0,1,140); print(s.get("pos"))
if s["pos"][1]<100:
    for d in (1,1,-1,-1,-1,-1):
        stick(d,0,3); s=stick(0,1,60); print(s.get("pos"))
        if s["pos"][1]>0: 
            print(stick(0,1,100).get("pos")); break
print(screen())
film()
```

### Turn 1442 · 10:34:24

I'm up on the next level. I'll head north toward the far ladder and the stairs that show at the top of the view.

```python
for t in [(3050,6800),(3150,6300),(3250,5900)]:
    r=go(*t)
    s=r.get("state",{})
    print(t,r.get("outcome"),r.get("nearest"),r.get("why"),s.get("pos"),s.get("text"))
    if r.get("outcome") not in ("arrived","no path","partway"):
        break
print(screen())
film()
```

### Turn 1443 · 10:34:33

A low wall blocks the way north, so I'll use the ladder on the right that goes down into the grassy trench. First I'll line up with it.

```python
r=go(3330,6930)
s=r.get("state",{})
print(r.get("outcome"),r.get("nearest"),r.get("why"),s.get("pos"))
print(screen())
film(10)
```

### Turn 1444 · 10:34:37

The ladder's top is about 33 units to my left, so I'll line up there and climb down into the trench.

```python
r=go(3399,6910); print(r.get("outcome"))
for i in range(8):
    p=screen()["pos"]
    if abs(p[0]-3399)<=7: break
    stick(1 if p[0]<3399 else -1,0,3)
print(screen()["pos"])
s=stick(0,-1,130); print(s.get("pos"))
print(screen())
film()
```

### Turn 1445 · 10:34:44

I'll run from this Golett, then look for the ladder on the trench's east side.

```python
r=battle_wait(); print(r.get("outcome"))
r=pick("Run"); wait(50)
r=battle_wait(); print(r.get("outcome"))
print(screen())
film(5)
```

> You encountered a wild Golett!  
> I know you can do it!  
> You got away safely!  

### Turn 1446 · 10:34:56

The east ladder is down and to the right, so I'll walk to its foot and check the alignment.

```python
r=go(3520,7440); print(r.get("outcome"),r.get("state",{}).get("pos"),r.get("nearest"))
print(screen())
film(5)
```

### Turn 1447 · 10:35:01

I'll run from this Gurdurr as well and head straight on to the ladder's foot.

```python
r=battle_wait(); print(r.get("outcome"))
r=pick("Run"); wait(50)
r=battle_wait(); print(r.get("outcome"),r.get("state",{}).get("text"))
if r.get("outcome")=="field":
    r=go(3520,7440); print(r.get("outcome"),r.get("state",{}).get("pos"),r.get("nearest"))
print(screen())
film(5)
```

> You encountered a wild Gurdurr!  
> I know you can do it!  
> You got away safely!  

### Turn 1448 · 10:35:13

I'm already on the ladder (height rose to -33), so I'll hold right to climb it.

```python
s=stick(1,0,60); print(s.get("pos"))
if s["pos"][1]<100:
    s=stick(0,1,60); print(s.get("pos"))
if s["pos"][1]<230:
    s=stick(1,0,70); print(s.get("pos"))
print(screen())
film()
```

### Turn 1449 · 10:35:19

Another ladder ahead on the right leads down to the grassy path on the east side, so I'll head for its top.

```python
r=go(3730,7210); print(r.get("outcome"),r.get("state",{}).get("pos"),r.get("nearest"))
print(screen())
film(5)
```

### Turn 1450 · 10:35:25

The ladder top is slightly further up on the right edge. I'll line up with it and hold right to climb down.

```python
for i in range(10):
    p=screen()["pos"]
    if p[2]<=7118: break
    stick(0,1,3)
print(screen()["pos"])
s=stick(1,0,60); print(s.get("pos"),s.get("text"))
if s["pos"][1]>215:
    for d in (1,1,-1,-1,-1,-1):
        stick(0,d,3); s=stick(1,0,40); print(s.get("pos"))
        if s["pos"][1]<215: break
if s["pos"][1]!=0:
    s=stick(1,0,60); print(s.get("pos"))
print(screen())
film()
```

### Turn 1451 · 10:35:58

Sliding along the edge never caught the ladder, so I'll step back a little and push right at several depths until the height changes.

```python
done=False
for z in (7095,7075,7055,7135,7035):
    p=screen()["pos"]
    if p[0]>3785: stick(-1,0,5)
    for i in range(12):
        p=screen()["pos"]
        if abs(p[2]-z)<=6: break
        stick(0,1 if p[2]>z else -1,6 if abs(p[2]-z)>40 else 3)
    a=screen()["pos"]
    s=stick(1,0,35); print(z,a,s.get("pos"))
    if not s.get("pos") or s["pos"][1]<215 or s["pos"][0]>3815:
        done=True; break
if done and s.get("pos") and s["pos"][1]:
    print(stick(1,0,70).get("pos"))
print(screen())
film()
```

### Turn 1452 · 10:36:27

I'm down on the east path. Now north through the grass toward the stairs, running from anything that catches me.

```python
def leave():
    r=battle_wait(); print(r.get("outcome"))
    if r.get("outcome")!="commands": return False
    pick("Run"); wait(50)
    r=battle_wait(); print(r.get("outcome"),r.get("state",{}).get("text"))
    return r.get("outcome")=="field"
for t in [(4060,6850),(4130,6600),(4130,6300),(4000,6100)]:
    for k in range(2):
        r=go(*t); s=r.get("state",{})
        print(t,r.get("outcome"),r.get("nearest"),r.get("why"),screen().get("pos"))
        if r.get("outcome")=="screen changed":
            if leave(): continue
        break
    if r.get("outcome") not in ("arrived","partway","no path","blocked"): break
print(screen())
film()
```

> You encountered a wild Golett!  
> I know you can do it!  
> You got away safely!  
> You encountered a wild Boldore!  

### Turn 1453 · 10:37:09

The stairs are right ahead, so I'll go up them quickly before this Gurdurr notices.

```python
for t in [(4010,5700),(4010,5200)]:
    r=go(*t); s=r.get("state",{})
    print(t,r.get("outcome"),r.get("nearest"),r.get("why"),screen().get("pos"))
    if r.get("outcome")=="screen changed":
        x=battle_wait(); pick("Run"); wait(50); x=battle_wait(); print(x.get("outcome"))
        if x.get("outcome")!="field": break
        r=go(*t); print(t,r.get("outcome"),screen().get("pos"))
print(screen())
film()
```

### Turn 1454 · 10:37:13

go() refuses while the Gurdurr is alert, so I'll run for the stairs with the stick.

```python
s=stick(0.15,1,45); print(s.get("pos"),s.get("text"))
if s.get("pos") and s["pos"][1]!=0:
    s=stick(0,1,60); print(s.get("pos"))
s=screen(); print(s)
if not s.get("pos") or s["pos"]==[0,0,0]:
    x=battle_wait(); print(x.get("outcome")); pick("Run"); wait(50); x=battle_wait(); print(x.get("outcome")); print(screen())
film()
```

> You encountered a wild Gurdurr!  
> I know you can do it!  
> You got away safely!  

### Turn 1455 · 10:37:25

The way to the stairs is clear, so I'll run up them now.

```python
for t in [(4000,5700),(4000,5200)]:
    r=go(*t); s=r.get("state",{})
    print(t,r.get("outcome"),r.get("nearest"),r.get("why"),screen().get("pos"))
    if r.get("outcome") not in ("arrived","partway","blocked","no path"): break
print(screen())
film()
```

### Turn 1456 · 10:37:31

I'm at the foot of the stairs, so I'll climb them.

```python
for t in [(4050,5350),(4050,4900),(4050,4500)]:
    r=go(*t); s=r.get("state",{})
    print(t,r.get("outcome"),r.get("nearest"),r.get("why"),screen().get("pos"))
    if r.get("outcome") not in ("arrived","partway","blocked","no path","position changed"): break
print(screen())
film()
```

### Turn 1457 · 10:37:36

There's a small drop between me and the stairs, so I'll push up with the stick to hop down onto them.

```python
s=stick(0.1,1,40); print(s.get("pos"),s.get("text"))
if s.get("pos")!=[0,0,0]:
    s=stick(0,1,60); print(s.get("pos"))
print(screen())
film()
```

### Turn 1458 · 10:37:45

There's an edge here, not a step. The ruins pit seems to open further west, so I'll follow the ledge that way.

```python
for t in [(3600,5700),(3250,5700),(3150,5400),(3200,5100)]:
    r=go(*t); s=r.get("state",{})
    print(t,r.get("outcome"),r.get("nearest"),r.get("why"),screen().get("pos"))
    if r.get("outcome") not in ("arrived","partway","blocked","no path","position changed"): break
print(screen())
film()
```

### Turn 1459 · 10:37:53

The ledge on the west end can be jumped, and the ground beyond slopes down into the pit. I'll hop off and head north to the stairs.

```python
r=go(3360,5690); print(r.get("outcome"),screen().get("pos"))
s=stick(-1,0,40); print(s.get("pos"),s.get("text"))
for t in [(3150,5400),(3300,5150),(3600,5150),(3800,5300)]:
    r=go(*t); s=r.get("state",{})
    print(t,r.get("outcome"),r.get("nearest"),r.get("why"),screen().get("pos"))
    if r.get("outcome") not in ("arrived","partway","blocked","no path","position changed"): break
print(screen())
film()
```

### Turn 1460 · 10:38:06

I'll hop down into the pit and look at the ladder and stairs from there.

```python
r=go(3060,5610); print(r.get("outcome"),screen().get("pos"))
s=stick(0,1,30); print(s.get("pos"),s.get("text"))
print(screen())
film()
```

### Turn 1461 · 10:38:21

Nothing happened on the far left of this edge. I'll try the middle once, and if it holds, take the grassy path west instead.

```python
r=go(3150,5600); print(r.get("outcome"),screen().get("pos"))
s=stick(0,1,30); print(s.get("pos"),s.get("text"))
if s["pos"][2]>5560:
    for t in [(2850,6050),(2400,6080),(2100,5900)]:
        r=go(*t); s=r.get("state",{})
        print(t,r.get("outcome"),r.get("nearest"),r.get("why"),screen().get("pos"))
        if r.get("outcome") not in ("arrived","partway","blocked","no path","position changed"): break
print(screen())
film()
```

### Turn 1462 · 10:38:31

There's a small tunnel through the wall just up and to the right. I'll walk into it.

```python
r=go(2520,6050); print(r.get("outcome"),screen().get("pos"))
s=stick(0,1,45); print(s.get("pos"),s.get("text"))
wait(20)
print(screen())
film()
```

### Turn 1463 · 10:38:40

A Falinks just came out of that hole, so it's a Pokémon burrow, not a passage. I'll go on west instead.

```python
for t in [(2350,6200),(1970,6000),(1950,5600),(2000,5300)]:
    r=go(*t); s=r.get("state",{})
    print(t,r.get("outcome"),r.get("nearest"),r.get("why"),screen().get("pos"))
    if r.get("outcome")=="screen changed":
        x=battle_wait(); pick("Run"); wait(50); x=battle_wait(); print(x.get("outcome"))
        if x.get("outcome")!="field": break
        r=go(*t); print(r.get("outcome"),screen().get("pos"))
print(screen())
film()
```

### Turn 1464 · 10:38:50

The way north goes around the west end of the low wall, so I'll let the router take me there.

```python
def run_away():
    x=battle_wait(); print(x.get("outcome"))
    if x.get("outcome")!="commands": return False
    pick("Run"); wait(50); x=battle_wait(); print(x.get("outcome"))
    return x.get("outcome")=="field"
for t in [(1741,5600),(1994,5183)]:
    for k in range(4):
        r=go(*t)
        print(t,r.get("outcome"),r.get("nearest"),r.get("why"),screen().get("pos"))
        if r.get("outcome")=="screen changed":
            if run_away(): continue
            break
        if r.get("outcome")=="wild alert":
            stick(-1,0.2,20); continue
        break
    if r.get("outcome") not in ("arrived","partway","blocked","no path","position changed"): break
print(screen())
film()
```

### Turn 1465 · 10:39:26

I'll run from Sandaconda, top Ember up with a Super Potion in case the person by the stairs is a trainer, then head for the staircase to the northwest.

```python
r = pick("Run")
wait(50)
b = battle_wait()
print(b.get("outcome"))
s = screen()
print(s.get("pos"), s.get("text"))
if b.get("outcome") == "field":
    u = use_item("Super Potion", "Ember")
    print(u.get("outcome"), u.get("used"), u.get("reason"))
    s = screen()
    print(s.get("pos"), s.get("candidates", []), s.get("exits"))
    g = go(1200, 5350)
    print(g.get("outcome"), g.get("nearest"), g.get("why"), g.get("left"))
    s = screen()
    print(s.get("pos"), s.get("text"), s.get("blocked"))
    film()
```

> You got away safely!  
> Challenge the next Gym at Circhester Stadium!  
> A spray-type medicine for treating wounds. It can be used to restore 120 HP to a single Pokémon.  
> A spray-type medicine for treating paralysis. It can be used to free a single Pokémon that has been paralyzed.  
> A spray-type medicine to wake the sleeping. It can be used to rouse a single Pokémon from the clutches of sleep.  
> A spray-type medicine for treating poisoning. It can be used to lift the effects of being poisoned from a single Pokémon.  
> A spray-type medicine for treating burns. It can be used to heal a single Pokémon suffering from a burn.  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> Which Pokémon will you use it on?  

### Turn 1466 · 10:39:59

Another Gurdurr caught me, so I'll run again and then go for the stairs on the left.

```python
b = battle_wait()
print(b.get("outcome"))
r = pick("Run")
wait(50)
b = battle_wait()
print(b.get("outcome"))
if b.get("outcome") == "field":
    stick(-1, -0.2, 12)
    for t in [(1250, 5450), (1150, 5250)]:
        g = go(*t)
        print(t, g.get("outcome"), g.get("nearest"), g.get("why"), g.get("left"), g.get("state", {}).get("pos"))
        if g.get("outcome") == "wild alert":
            stick(-1, 0, 25)
            g = go(*t)
            print("again", g.get("outcome"), g.get("nearest"), g.get("why"))
        if g.get("outcome") == "screen changed":
            break
    s = screen()
    print(s.get("pos"), s.get("text"), s.get("blocked"), s.get("candidates"))
    film(240)
```

> You encountered a wild Gurdurr!  
> I know you can do it!  
> You got away safely!  

### Turn 1467 · 10:40:14

The stairs are just to the left, so I'll go around the pillar and up them, letting the backpacker battle me if she notices.

```python
def rep(t,g):
    print(t, g.get("outcome"), g.get("nearest"), g.get("why"), g.get("left"), g.get("state", {}).get("pos"))
stick(-0.7,-0.8,10)
g = go(985, 5480); rep("a",g)
if g.get("outcome")=="wild alert":
    stick(-1,-0.2,15)
s = screen()
if not s.get("text"):
    g = go(985, 4900); rep("b",g)
    if g.get("outcome") in ("wild alert","no path","blocked","partway"):
        stick(0,1,60)
s = screen()
print(s.get("pos"), s.get("text"), s.get("blocked"), s.get("candidates"))
film(240)
```

> of your life isn’t the same as a journey’s goal.  

### Turn 1468 · 10:40:19

The backpacker is challenging me, so I'll follow the dialogue into the battle and see her lead.

```python
r = scene()
print(r.get("outcome"), r.get("log"))
if r.get("outcome") == "quiet":
    wait(45)
    r = scene()
    print(r.get("outcome"), r.get("log"))
s = screen()
if not s.get("cursor") or s["cursor"][0] != "Fight":
    b = battle_wait()
    print(b.get("outcome"))
print(screen())
```

> of your life isn’t the same as a journey’s goal.  
> You are challenged by Backpacker Barbara!  
> Backpacker Barbara sent out Dreepy!  
> I know you can do it!  

### Turn 1469 · 10:40:39

Dreepy is frail, so I'll wear it down with Flame Charge even though it's resisted.

```python
for i in range(3):
    m = move("Flame Charge")
    st = m.get("state", {})
    print(m.get("outcome"), m.get("messages"), st.get("text"))
    t = str(st.get("text"))
    if "Dreepy" not in t or "Fight" not in t: break
    hp = [x[0] for x in st.get("text", []) if re.match(r"^\d+/126$", x[0])]
    if hp and int(hp[0].split("/")[0]) < 80: break
```

> The opposing Dreepy used Quick Attack!  
> Ember used Flame Charge!  
> It’s not very effective...  
> Ember’s Speed rose!  
> The opposing Dreepy fainted!  
> Your Pokémon gained Exp. Points!  
> Backpacker Barbara is about to send out Vullaby.  

### Turn 1470 · 10:41:18

Vullaby is no threat to Ember, so I'll keep it in and continue with Flame Charge.

```python
press("A"); wait(30)
b = battle_wait()
print(b.get("outcome"), b.get("state",{}).get("text"))
r = pick("Keep current Pokémon")
b = battle_wait()
print(b.get("outcome"))
s = screen()
for i in range(4):
    t = str(s.get("text"))
    if "'Fight'" not in t: break
    hp = [x[0] for x in s["text"] if re.match(r"^\d+/126$", x[0])]
    if hp and int(hp[0].split("/")[0]) < 70: break
    m = move("Flame Charge")
    print(m.get("outcome"), m.get("messages"))
    s = screen()
```

> Backpacker Barbara is about to send out Vullaby.  
> Will you switch your Pokémon?  
> Backpacker Barbara sent out Vullaby!  
> Ember used Flame Charge!  
> Ember’s Speed rose!  
> The opposing Vullaby used Whirlwind!  
> Talon was dragged out!  
> Talon is exerting its pressure!  

### Turn 1471 · 10:42:03

Talon was dragged in and can finish Vullaby with Drill Peck.

```python
m = move("Drill Peck")
print(m.get("outcome"))
s = screen()
if "'Fight'" in str(s.get("text")) and "Talon" in str(s.get("text")) and "Vullaby" in str(s.get("text")):
    m = move("Drill Peck")
    print(m.get("outcome"))
```

> Talon used Drill Peck!  
> The opposing Vullaby fainted!  
> Your Pokémon gained Exp. Points!  
> You defeated Backpacker Barbara!  
> and fight back.  
> You got 2,664 for winning!  

### Turn 1472 · 10:42:27

Barbara is beaten, so I'll go around the pillar and up the stairs past her.

```python
def rep(t,g):
    print(t, g.get("outcome"), g.get("nearest"), g.get("why"), g.get("left"), g.get("state", {}).get("pos"))
stick(-0.4,-1,8)
g = go(1000, 5520); rep("a",g)
print(screen().get("pos"))
g = go(960, 4850); rep("b",g)
s = screen()
print(s.get("pos"), s.get("text"))
if g.get("outcome") in ("no path","blocked","partway") and not s.get("text"):
    stick(0,1,70)
s = screen()
print(s.get("pos"), s.get("text"), s.get("blocked"), s.get("candidates"), s.get("exits"))
film(200)
```

### Turn 1473 · 10:42:41

I'm at the top, and the path bends right behind the rocks, so I'll follow it east.

```python
def rep(t,g):
    print(t, g.get("outcome"), g.get("nearest"), g.get("why"), g.get("left"), g.get("state", {}).get("pos"), g.get("trail",[])[-1:])
g = go(1030, 4600); rep("a",g)
g = go(1900, 4500); rep("b",g)
s = screen(); print(s.get("pos"), s.get("text"))
if g.get("outcome")=="no path" and g.get("nearest"):
    g = go(*g["nearest"]); rep("c",g)
s = screen()
print(s.get("pos"), s.get("text"), s.get("blocked"), s.get("candidates"), s.get("exits"))
film(200)
```

### Turn 1474 · 10:42:50

This looks like a closed alcove, but the foreground rock could be hiding a gap, so I'll feel along its lower edge to the east.

```python
def rep(t,g):
    print(t, g.get("outcome"), g.get("nearest"), g.get("why"), g.get("left"), g.get("state", {}).get("pos"), g.get("trail",[])[-1:])
stick(-0.2,-1,15); print(screen().get("pos"))
stick(1,-0.1,30); print(screen().get("pos"))
stick(1,-0.6,25); print(screen().get("pos"))
stick(1,0.5,25)
s=screen(); print(s.get("pos"), s.get("blocked"))
for t in [(2300,4500),(1994,5183),(2700,4550)]:
    g = go(*t); rep(t,g)
    if g.get("outcome") in ("arrived","screen changed","wild alert"): break
print(screen().get("pos"))
film(300)
```

### Turn 1475 · 10:43:07

The stair area was a dead end, so I'll run from this wild Boldore and take the path east behind the red wall towards the other person.

```python
b = battle_wait(); print(b.get("outcome"))
if b.get("outcome")!="commands":
    wait(45); b=battle_wait(); print(b.get("outcome"))
print([t[0] for t in (screen().get("text") or [])][:6])
r = pick("Run"); wait(50)
b = battle_wait(); print(b.get("outcome"))
if b.get("outcome")=="field":
    for t in [(1994,5183),(2700,4550),(2700,4550)]:
        g = go(*t)
        print(t, g.get("outcome"), g.get("nearest"), g.get("why"), g.get("left"), g.get("distance"), g.get("state", {}).get("pos"), g.get("trail",[])[-1:])
        if g.get("outcome")=="wild alert": stick(1,0.1,20)
        if g.get("outcome")=="screen changed" or screen().get("text"): break
    s=screen(); print(s.get("pos"), s.get("text"), s.get("blocked"), s.get("candidates"))
    film(300)
```

> You encountered a wild Dusclops!  
> I know you can do it!  
> The wild Dusclops is exerting its pressure!  
> You got away safely!  
> You encountered a wild Golett!  

### Turn 1476 · 10:43:35

I'll run from Golett and keep heading east; there's a ladder up to the next level and a trainer on it.

```python
b = battle_wait(); print(b.get("outcome"))
r = pick("Run"); wait(50)
b = battle_wait(); print(b.get("outcome"))
if b.get("outcome")=="field":
    for i in range(4):
        g = go(2700,4550)
        print(g.get("outcome"), g.get("nearest"), g.get("why"), g.get("left"), g.get("distance"), g.get("state", {}).get("pos"), g.get("trail",[])[-1:])
        if g.get("outcome")=="arrived": break
        if g.get("outcome") in ("wild alert","blocked"): stick(1,0.1,20)
        if g.get("outcome")=="screen changed" or screen().get("text"): break
    s=screen(); print(s.get("pos"), s.get("text"), s.get("blocked"), s.get("candidates"))
    film(300)
```

> I know you can do it!  
> You got away safely!  

### Turn 1477 · 10:43:48

This musician is challenging me, so I'll go into the battle and look at his lead.

```python
r = scene()
print(r.get("outcome"))
b = battle_wait()
print(b.get("outcome"))
if b.get("outcome")!="commands":
    wait(45); b=battle_wait(); print(b.get("outcome"))
```

> You are challenged by Musician Charles!  
> Musician Charles sent out Togedemaru!  
> I know you can do it!  

### Turn 1478 · 10:44:08

Togedemaru is part Steel, so Flame Charge should knock it out in one hit.

```python
m = move("Flame Charge")
print(m.get("outcome"))
s = screen(); t=str(s.get("text"))
if "'Fight'" in t and "Togedemaru" in t:
    m = move("Flame Charge"); print(m.get("outcome"))
```

> Ember used Flame Charge!  
> It’s super effective!  
> Ember was hurt!  
> The opposing Togedemaru fainted!  
> Your Pokémon gained Exp. Points!  
> Dojo grew to Lv. 38!  
> You defeated Musician Charles!  
> partner was off.  
> You got 2,368 for winning!  

### Turn 1479 · 10:44:42

Charles is down, so I'll continue east along the ledge past the ladder.

```python
for t in [(3000,4480),(3700,4450)]:
    g = go(*t)
    print(t, g.get("outcome"), g.get("nearest"), g.get("why"), g.get("left"), g.get("distance"), g.get("state", {}).get("pos"), g.get("trail",[])[-1:])
    if g.get("outcome")=="screen changed" or screen().get("text"): break
s=screen(); print(s.get("pos"), s.get("text"), s.get("blocked"), s.get("candidates"))
film(200)
```

### Turn 1480 · 10:44:56

The way east is blocked by rocks, so I'll take the ladder down into the pit and look for the big stairs on the east side, which lead to that far ladder.

```python
g = go(3208,4470,)
print(g.get("outcome"), g.get("state",{}).get("pos"))
p = screen().get("pos"); print(p)
for tgt in (3208,3195,3222,3182,3235):
    p = screen().get("pos")
    if p[1] < -150: break
    if abs(p[0]-tgt)>12:
        go(tgt, 4470)
        p = screen().get("pos")
    stick(0,-1,70)
    q = screen().get("pos"); print(tgt, p, q)
    if q[1] < -150: 
        break
if screen().get("pos")[1] < -90:
    stick(0,-1,90)
s=screen(); print(s.get("pos"), s.get("blocked"), s.get("candidates"))
film(300)
```

### Turn 1481 · 10:45:07

The lip is right at my feet, so I'll shift left with small stick pushes, line up with the ladder, and hold down.

```python
def P(): return screen().get("pos")
def shift(tx):
    for _ in range(6):
        p=P(); d=tx-p[0]
        if abs(d)<=10: break
        n=max(3,min(12,int(abs(d)/12)))
        stick(1 if d>0 else -1, 0.25, n)
    return P()
done=False
for tx in (3208,3190,3226,3170,3240,3150):
    p=shift(tx)
    if p[2]>4425:
        stick(0,1,3)
    p=P()
    stick(0,-1,75)
    q=P(); print(tx,p,q)
    if q[1]<-120:
        done=True; break
if done:
    stick(0,-1,100)
s=screen(); print(s.get("pos"))
film(300)
```

### Turn 1482 · 10:45:35

A Falinks is right behind me, so I'll move east through the pit at once and ask the router for the ground near the big stairs.

```python
def rep(t,g):
    print(t, g.get("outcome"), g.get("nearest"), g.get("why"), g.get("left"), g.get("distance"), g.get("state", {}).get("pos"), g.get("trail",[])[-1:])
stick(1,-0.1,25)
print(screen().get("pos"))
for t in [(3900,5000),(4000,4600),(3900,4480)]:
    g=go(*t); rep(t,g)
    if g.get("outcome")=="wild alert":
        stick(1,0.2,25); g=go(*t); rep(t,g)
    if g.get("outcome") in ("arrived","screen changed") or screen().get("text"): break
s=screen(); print(s.get("pos"), s.get("text"), s.get("blocked"))
film(260)
```

### Turn 1483 · 10:45:45

I'll run from Falinks, then go for the big stairs that showed up just east of here.

```python
def rep(t,g):
    print(t, g.get("outcome"), g.get("nearest"), g.get("why"), g.get("left"), g.get("distance"), g.get("state", {}).get("pos"), g.get("trail",[])[-1:])
b=battle_wait(); print(b.get("outcome"))
if b.get("outcome")!="commands":
    wait(45); b=battle_wait(); print(b.get("outcome"))
pick("Run"); wait(50)
b=battle_wait(); print(b.get("outcome"))
if b.get("outcome")=="field":
    print(screen().get("pos"))
    stick(1,-0.2,20)
    for t in [(4000,5450),(4000,4700)]:
        g=go(*t); rep(t,g)
        if g.get("outcome")=="wild alert":
            stick(1,0,25); g=go(*t); rep(t,g)
        if g.get("outcome")=="screen changed" or screen().get("text"): break
    s=screen(); print(s.get("pos"), s.get("text"), s.get("blocked"))
    film(260)
```

> You encountered a wild Falinks!  
> I know you can do it!  
> You got away safely!  

### Turn 1484 · 10:46:05

Up the stairs, and there's the next ladder straight ahead, so I'll line up with it and climb.

```python
def P(): return screen().get("pos")
def shift(tx):
    for _ in range(5):
        p=P(); d=tx-p[0]
        if abs(d)<=9: break
        stick(1 if d>0 else -1, -0.1, max(3,min(12,int(abs(d)/12))))
    return P()
g=go(4085,4420); print(g.get("outcome"), g.get("nearest"), P())
h0=P()[1]
for tx in (4085,4105,4065,4125,4045):
    p=shift(tx)
    stick(0,1,45)
    q=P(); print(tx,p,q)
    if q[1]>h0+40: break
if P()[1]>h0+40:
    stick(0,1,120)
s=screen(); print(s.get("pos"), s.get("text"))
film(300)
```

### Turn 1485 · 10:46:17

Ladder cleared, and the tunnel north should lead to Steamdrift Way, so I'll go straight through.

```python
h=P=screen().get("pos")
g=go(4129,2700); print(g.get("outcome"), g.get("nearest"), g.get("why"), g.get("state",{}).get("pos"))
s=screen()
if not s.get("text"):
    w=walk("north",distance=3000); print(w.get("outcome"), w.get("state",{}).get("pos"))
s=screen()
if not s.get("pos") or s.get("pos")==[0,0,0]: wait(60)
s=screen()
print(s.get("pos"), s.get("text"), s.get("place"), s.get("candidates"), s.get("exits"))
film(260)
```

### Turn 1486 · 10:46:23

I'll walk straight north through the tunnel with the stick.

```python
for i in range(4):
    stick(0,1,120)
    s=screen()
    print(s.get("pos"), s.get("place"), s.get("text"))
    if s.get("text") or s.get("place") not in ("Route 8",): break
wait(60)
s=screen()
print(s.get("pos"), s.get("place"), s.get("text"), s.get("candidates"), s.get("exits"))
film(260)
```

> Challenge the next Gym at Circhester Stadium!  

### Turn 1487 · 10:46:37

This is Steamdrift Way, so I'll cross the bridge north.

```python
def rep(t,g):
    print(t, g.get("outcome"), g.get("nearest"), g.get("why"), g.get("left"), g.get("distance"), g.get("state", {}).get("pos"), g.get("trail",[])[-1:])
for i in range(3):
    w=walk("north",distance=1500); rep("n",w)
    if w.get("outcome")!="arrived": break
s=screen()
print(s.get("pos"), s.get("place"), s.get("text"), s.get("candidates"), s.get("exits"), s.get("blocked"))
film(260)
```

### Turn 1488 · 10:46:48

That white Pokémon right beside me looks like a Galarian Darumaka, which I'd love as this area's catch, so I'll walk into it before the hidden one in the grass reaches me.

```python
stick(1,-0.25,12)
s=screen(); print(s.get("pos"), s.get("text"))
b=battle_wait(); print(b.get("outcome"))
if b.get("outcome")=="field":
    stick(1,-0.2,12)
    b=battle_wait(); print(b.get("outcome"))
if b.get("outcome") not in ("commands","field"):
    wait(45); b=battle_wait(); print(b.get("outcome"))
s=screen(); print(s.get("pos"), s.get("text"), s.get("place"))
film(300)
```

> You encountered a wild Sneasel!  
> I know you can do it!  

### Turn 1489 · 10:47:03

A wild Sneasel is a strong, fast catch, so I'll weaken it with Headbutt and throw an Ultra Ball.

```python
m=move("Headbutt")
print(m.get("outcome"))
s=screen(); t=str(s.get("text"))
print(s.get("hp_bar_percent"), t[:300])
hp=[x[0] for x in (s.get("text") or []) if re.match(r"^\d+/126$",x[0])]
if "'Fight'" in t and "Sneasel" in t and hp and int(hp[0].split("/")[0])>=50:
    u=use_item("Ultra Ball", None)
    print(u.get("outcome"), u.get("had"), u.get("messages"), u.get("reason"))
```

> Ember used Headbutt!  
> The wild Sneasel used Fury Swipes!  
> The Pokémon was hit 4 times!  
> Ember is buffeted by the hail!  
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

### Turn 1490 · 10:47:58

Steamdrift Way counts as part of Route 8, so no catch here; I'll finish Sneasel with Double Kick for the experience.

```python
press("UP"); wait(4); press("UP"); wait(4)
print(screen().get("cursor"))
m=move("Double Kick")
print(m.get("outcome"))
s=screen(); print(s.get("pos"), s.get("text"), s.get("hp_bar_percent"))
film(60)
```

> Ember used Double Kick!  
> It’s super effective!  
> The Pokémon was hit 1 time!  
> The wild Sneasel fainted!  
> Your Pokémon gained Exp. Points!  

### Turn 1491 · 10:48:26

I'll finish the experience screen, heal Ember with a Super Potion, and continue along the snowy path.

```python
def rep(t,g):
    print(t, g.get("outcome"), g.get("nearest"), g.get("why"), g.get("left"), g.get("distance"), g.get("state", {}).get("pos"), g.get("trail",[])[-1:])
b=battle_wait(); print(b.get("outcome"))
if b.get("outcome")!="field":
    wait(45); b=battle_wait(); print(b.get("outcome"))
u=use_item("Super Potion","Ember"); print(u.get("outcome"), u.get("used"))
print(screen().get("pos"))
w=walk("east",distance=1200); rep("e",w)
if w.get("outcome")=="wild alert":
    stick(1,-0.3,25); w=walk("east",distance=1200); rep("e",w)
s=screen(); print(s.get("pos"), s.get("text"), s.get("blocked"), s.get("candidates"))
film(260)
```

> Your Pokémon gained Exp. Points!  
> Challenge the next Gym at Circhester Stadium!  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> Which Pokémon will you use it on?  

### Turn 1492 · 10:49:01

Ember one-shots Snorunt with Flame Charge for quick team experience, then I'll carry on east.

```python
def rep(t,g):
    print(t, g.get("outcome"), g.get("nearest"), g.get("why"), g.get("left"), g.get("distance"), g.get("state", {}).get("pos"), g.get("trail",[])[-1:])
b=battle_wait(); print(b.get("outcome"))
m=move("Flame Charge"); print(m.get("outcome"))
if m.get("outcome")=="quiet":
    wait(45); m=battle_wait(); print(m.get("outcome"))
s=screen()
if m.get("outcome")=="field":
    print(s.get("pos"))
    w=walk("east",distance=1000); rep("e",w)
    if w.get("outcome")=="wild alert":
        stick(1,-0.1,25); w=walk("east",distance=800); rep("e",w)
s=screen(); print(s.get("pos"), s.get("text"), s.get("blocked"), s.get("candidates"))
film(200)
```

> I know you can do it!  
> Ember used Flame Charge!  
> It’s super effective!  
> The wild Snorunt fainted!  
> Your Pokémon gained Exp. Points!  

### Turn 1493 · 10:49:31

Another Sneasel: Double Kick hits it four times as hard, so I'll take the experience and then follow the road north.

```python
def rep(t,g):
    print(t, g.get("outcome"), g.get("nearest"), g.get("why"), g.get("left"), g.get("distance"), g.get("state", {}).get("pos"), g.get("trail",[])[-1:])
b=battle_wait(); print(b.get("outcome"))
m=move("Double Kick"); print(m.get("outcome"))
for _ in range(2):
    if m.get("outcome")=="quiet":
        wait(45); m=battle_wait(); print(m.get("outcome"))
s=screen(); print(s.get("text"))
if m.get("outcome")=="field":
    print(s.get("pos"))
    w=walk("north",distance=1500); rep("n",w)
    if w.get("outcome") in("wild alert","blocked"):
        stick(-0.3,1,25); w=walk("north",distance=1000); rep("n",w)
s=screen(); print(s.get("pos"), s.get("text"), s.get("blocked"), s.get("candidates"))
film(200)
```

> I know you can do it!  
> Ember used Double Kick!  
> It’s super effective!  
> The Pokémon was hit 2 times!  
> The wild Sneasel fainted!  
> Your Pokémon gained Exp. Points!  
> Morel grew to Lv. 38!  
> the move Dazzling Gleam.  
> replaced with Dazzling Gleam?  

### Turn 1494 · 10:49:55

Dazzling Gleam will be excellent against the later Dark and Dragon trainers, so Morel swaps Moonlight for it.

```python
pick("Forget an old move"); wait(40)
r=pick("Moonlight"); print(r.get("outcome"), r.get("state",{}).get("text"))
wait(20)
r=pick("Yes"); print(r.get("outcome"))
wait(30)
b=battle_wait(); print(b.get("outcome"))
s=screen(); print(s.get("pos"), s.get("text"))
```

> replaced with Dazzling Gleam?  
> The user scatters a big cloud of sleep-inducing dust around the target.  
> The user restores its own HP. The amount of HP regained varies with the weather.  
> and learn Dazzling Gleam?  
> Morel forgot Moonlight!  
> And it learned Dazzling Gleam instead!  

### Turn 1495 · 10:50:33

Ember knocks this Sneasel out with a 4x Double Kick for more team experience, then I head on north along the path.

```python
r = move("Double Kick")
print(r.get("outcome"), r.get("messages"))
b = battle_wait()
print(b.get("outcome"))
wait(45)
s = screen()
print(s.get("pos"), s.get("text"))
if s.get("pos") and s.get("pos")[0] != 0 and not s.get("text"):
    g = walk("north", distance=1500)
    print(g.get("outcome"), g.get("left"))
    s2 = screen()
    print(s2.get("pos"), s2.get("candidates", []))
```

> Ember used Double Kick!  
> It’s super effective!  
> The Pokémon was hit 2 times!  
> The wild Sneasel fainted!  
> Your Pokémon gained Exp. Points!  
> Ember grew to Lv. 42!  

### Turn 1496 · 10:50:58

Ember is Lv42 and the Circhester gate is right ahead, so I walk in and look for the Pokémon Center.

```python
g = walk("north", distance=1600)
print(g.get("outcome"), g.get("left"))
s = screen()
print(s.get("pos"), s.get("place"), s.get("text"))
if s.get("text"):
    r = scene()
    print(r.get("outcome"), r.get("log"))
    s = screen()
else:
    wait(60)
    s = screen()
print(s.get("pos"), s.get("place"), s.get("exits"), s.get("candidates", []))
```

### Turn 1497 · 10:51:07

The Pokémon Center is the red building up ahead on the left, so I go through the gate and up to its door.

```python
g = walk("north", distance=1300)
print(g.get("outcome"), g.get("left"))
s = screen()
print(s.get("pos"), s.get("text"), s.get("exits"), s.get("candidates", []))
if not s.get("text"):
    f = [c for c in s.get("candidates", []) if "door" in str(c[1]).lower()]
    print(f)
    if f:
        p = s["pos"]
        f.sort(key=lambda c: abs(c[2]-p[0]) + abs(c[4]-p[2]))
        a = approach(f[0][0])
        print(a.get("outcome"))
        wait(60)
        s = screen()
        print(s.get("pos"), s.get("place"), s.get("exits"), s.get("candidates", []))
```

### Turn 1498 · 10:51:15

The Center's door is up and to the left, so I go around the person blocking the path and head toward it.

```python
g = go(3560, 14300)
print(g.get("outcome"), g.get("left"), g.get("nearest"))
g = go(3350, 13500)
print(g.get("outcome"), g.get("left"), g.get("nearest"), g.get("why"))
s = screen()
print(s.get("pos"), s.get("place"), s.get("text"), s.get("exits"), s.get("candidates", []))
```

### Turn 1499 · 10:51:23

The Center's door is in view to the upper left, so I walk straight to it and go inside.

```python
f = follow(240,198,102,132)
print(f.get("outcome"))
s = screen()
print(s.get("pos"), s.get("place"), s.get("exits"))
if s.get("pos") and s.get("place") == "Circhester":
    st = stick(0,1,45)
    wait(60)
    s = screen()
    print(s.get("pos"), s.get("place"), s.get("text"), s.get("exits"), s.get("candidates", []))
```

### Turn 1500 · 10:51:32

I overshot onto the side lane, so I go back down, line up in front of the Center's door and walk in.

```python
g = walk_path([[3340,13350],[2620,13250]])
print(g.get("outcome"))
s = screen()
print(s.get("pos"), s.get("candidates", []))
g = walk("north", distance=500)
print(g.get("outcome"), g.get("nearest"), g.get("why"))
wait(60)
s = screen()
print(s.get("pos"), s.get("place"), s.get("text"), s.get("exits"), s.get("candidates", []))
```

### Turn 1501 · 10:51:45

The door is just to my left, so I sidestep in front of it and walk in.

```python
g = go(2730, 12960)
print(g.get("outcome"), g.get("left"))
print(screen().get("pos"))
st = stick(0,1,40)
wait(60)
s = screen()
print(s.get("pos"), s.get("place"), s.get("text"), s.get("exits"), s.get("candidates", []))
```

### Turn 1502 · 10:51:55

I went slightly past it; the door sits at about x 2796, so I step right and go in.

```python
g = go(2796, 13000)
print(g.get("outcome"), screen().get("pos"))
p = screen().get("pos")
if p and abs(p[0]-2796) > 45:
    d = 1 if p[0] < 2796 else -1
    stick(d,0,5)
    print(screen().get("pos"))
st = stick(0,1,45)
wait(70)
s = screen()
print(s.get("pos"), s.get("place"), s.get("text"), s.get("exits"), s.get("candidates", []))
```

### Turn 1503 · 10:52:05

I'm in the Center: straight to the nurse to heal everyone, then read the team.

```python
g = walk("north", distance=700)
print(g.get("outcome"), screen().get("pos"))
press("A")
wait(30)
r = scene()
print(r.get("outcome"), r.get("log"))
s = screen()
print(s.get("text"), s.get("cursor"))
```

### Turn 1504 · 10:52:17

I just need to face the counter from its middle, so I push up and talk to the nurse.

```python
stick(1,0,3)
stick(0,1,20)
print(screen().get("pos"))
press("A")
wait(40)
s = screen()
print(s.get("text"), s.get("cursor"))
r = scene()
print(r.get("outcome"), r.get("log"))
s = screen()
print(s.get("pos"), s.get("text"), s.get("cursor"))
```

> Hello, and welcome to the Pokémon Center.  
> Would you like to rest your Pokémon?  

### Turn 1505 · 10:52:26

Yes to the rest, then I read the team.

```python
r = pick("Yes")
wait(60)
r = scene()
print(r.get("outcome"), r.get("log"))
if r.get("outcome") == "quiet":
    wait(45)
    r = scene()
    print(r.get("outcome"), r.get("log"))
s = screen()
print(s.get("text"), s.get("cursor"))
if not s.get("text"):
    print(party().get("party"))
```

> Hello, and welcome to the Pokémon Center.  
> Would you like to rest your Pokémon?  
> I’ll take your Pokémon for a few seconds, then.  

### Turn 1506 · 10:52:40

The healing animation is running, so I wait it out, finish the dialogue and read the team.

```python
wait(120)
r = scene()
print(r.get("outcome"), r.get("log"))
wait(45)
r = scene()
print(r.get("outcome"), r.get("log"))
s = screen()
print(s.get("text"), s.get("cursor"))
if not s.get("text"):
    p = party()
    print(p.get("closed"), p.get("reason"), p.get("party"))
```

> rest of your team should be all better now!  
> We hope to see you again!  
> Wedgehurst Station now.  

### Turn 1507 · 10:52:56

The team is healed. Before the Gym I want Clay's moves and stats, so I open the menu to reach his summary.

```python
press("X")
wait(25)
s = screen()
print(s.get("text"), s.get("cursor"))
```

> Challenge the next Gym at Circhester Stadium!  

### Turn 1508 · 10:53:02

The cursor is on Bag, so I go left to Pokémon and up to Clay at the bottom of the list, then open his options.

```python
press("LEFT")
wait(8)
press("A")
wait(50)
s = screen()
print(s.get("text"), s.get("cursor"))
press("UP")
wait(10)
s = screen()
print(s.get("cursor"))
press("A")
wait(25)
s = screen()
print(s.get("text"), s.get("cursor"))
```

> Challenge the next Gym at Circhester Stadium!  
> Dynamax Pokémon spotted in the Wild Area!  

### Turn 1509 · 10:53:14

Clay's options are open, so I check his stats page and then his moves.

```python
press("A")
wait(60)
s = screen()
print("P1", s.get("text"))
press("RIGHT")
wait(35)
s = screen()
print("P2", s.get("text"))
press("RIGHT")
wait(35)
s = screen()
print("P3", s.get("text"), s.get("cursor"))
```

> The Pokémon can’t use any held items.  

### Turn 1510 · 10:53:34

Clay has Stomping Tantrum, a 4x Ground move against Coalossal, which is just what I need. I leave the menus, save by hand and head outside.

```python
for i in range(4):
    s = screen()
    t = str(s.get("text"))
    if "POKÉDEX" in t:
        break
    press("B")
    wait(35)
s = screen()
print(s.get("text"), s.get("cursor"))
if "POKÉDEX" in str(s.get("text")):
    press("R")
    wait(45)
    s = screen()
    print(s.get("text"), s.get("cursor"))
```

> Challenge the next Gym at Circhester Stadium!  

### Turn 1511 · 10:53:48

I confirm the save, then leave the Center and look over the town.

```python
press("A")
wait(130)
s = screen()
print(s.get("text"), s.get("pos"))
if s.get("text"):
    press("B")
    wait(40)
    s = screen()
    print(s.get("text"), s.get("pos"))
if not s.get("text"):
    g = go(1030, 1330)
    print(g.get("outcome"))
    stick(0,-1,30)
    wait(80)
    s = screen()
    print(s.get("pos"), s.get("place"), s.get("text"), s.get("exits"), s.get("candidates", []))
```

> Now saving your Pokémon adventure... Don’t turn off the power.  
> You saved your progress!  

### Turn 1512 · 10:54:07

Saved and outside. I take the wide street uphill to look for the Stadium.

```python
g = walk_path([[2850,13250],[3650,13150],[3750,12500],[3750,11500]])
print(g.get("outcome"), g.get("waypoints"))
s = screen()
print(s.get("pos"), s.get("text"), s.get("exits"), s.get("candidates", []))
if not s.get("text"):
    g = walk("north", distance=2500)
    print(g.get("outcome"), g.get("left"), g.get("nearest"))
    s = screen()
    print(s.get("pos"), s.get("text"), s.get("exits"), s.get("candidates", []))
film()
```

### Turn 1513 · 10:54:19

The Stadium's domed roof shows at the top of this slope, so I run up beside the bath house.

```python
stick(0.15,1,20)
g = walk("north", distance=3500)
print(g.get("outcome"), g.get("left"), g.get("nearest"))
s = screen()
print(s.get("pos"), s.get("text"), s.get("exits"), s.get("candidates", []))
if s.get("text"):
    r = scene()
    print(r.get("outcome"), r.get("log"))
elif g.get("outcome") == "wild alert":
    stick(0,1,20)
    g = walk("north", distance=2500)
    print(g.get("outcome"), g.get("left"))
    s = screen()
    print(s.get("pos"), s.get("text"), s.get("candidates", []))
film()
```

### Turn 1514 · 10:54:28

That is the Stadium behind the trees, and its entrance with the round sign is to the right, so I follow the terrace east.

```python
g = go(5000, 7150)
print(g.get("outcome"), g.get("left"), g.get("nearest"), screen().get("pos"))
g = walk("east", distance=1000)
print(g.get("outcome"), g.get("left"), g.get("nearest"))
s = screen()
print(s.get("pos"), s.get("text"), s.get("exits"), s.get("candidates", []))
film()
```

### Turn 1515 · 10:54:36

The Stadium has the Rock emblem, so it is Gordie as planned; I walk straight in through the glass doors.

```python
g = go(6000, 6300)
print(g.get("outcome"), g.get("left"), g.get("nearest"), screen().get("pos"), screen().get("place"))
if screen().get("place") == "Circhester" and not screen().get("text"):
    stick(0,1,60)
wait(80)
s = screen()
print(s.get("pos"), s.get("place"), s.get("text"), s.get("exits"), s.get("candidates", []))
if s.get("text"):
    r = scene()
    print(r.get("outcome"), r.get("log"))
```

### Turn 1516 · 10:54:47

Hop is waiting in the lobby; the team is fully healed, so I follow the scene.

```python
r = scene()
print(r.get("outcome"), r.get("log"))
if r.get("outcome") == "quiet":
    wait(45)
    r = scene()
    print(r.get("outcome"), r.get("log"))
s = screen()
print(s.get("pos"), s.get("text"), s.get("cursor"), s.get("candidates", []))
```

> Arghhh! I lost! It all went to pot!  
> Here! Take it! It’s the Rock Leader’s League Card.  
> have to face, too.  
> You got Gordie’s League Card!  
> You put the League Card in your album.  
> once and for all, and no more of this doubting!  

### Turn 1517 · 10:55:08

No battle with Hop here. I walk up the hall to the attendant at the far door and register for the Gym challenge.

```python
g = walk("north", distance=2600)
print(g.get("outcome"), g.get("left"), g.get("nearest"))
s = screen()
print(s.get("pos"), s.get("text"), s.get("candidates", []))
if not s.get("text"):
    press("A")
    wait(40)
    s = screen()
    print(s.get("text"), s.get("cursor"))
if s.get("text"):
    r = scene()
    print(r.get("outcome"), r.get("log"))
```

> Hey, I know that Trainer! He’s pretty famous!  

### Turn 1518 · 10:55:19

The walk slid me over to the shop counter. The attendant stands on the hexagon carpet, so I go back in front of her and talk.

```python
f = follow(243,192,390,190,talk=True)
print(f.get("outcome"))
wait(40)
s = screen()
print(s.get("pos"), s.get("text"), s.get("cursor"))
if not s.get("text"):
    g = go(2413, 2010)
    print(g.get("outcome"))
    stick(0,1,4)
    press("A")
    wait(40)
    s = screen()
    print(s.get("pos"), s.get("text"), s.get("cursor"))
if s.get("text"):
    r = scene()
    print(r.get("outcome"), r.get("log"))
```

> Do you want to attempt the Gym mission?  

### Turn 1519 · 10:55:31

Everyone is healed and the game is saved, so I accept the mission.

```python
r = pick("Of course!")
wait(40)
r = scene()
print(r.get("outcome"), r.get("log"))
if r.get("outcome") == "quiet":
    wait(90)
    r = scene()
    print(r.get("outcome"), r.get("log"))
s = screen()
print(s.get("pos"), s.get("place"), s.get("text"), s.get("cursor"), s.get("candidates", []))
```

> Do you want to attempt the Gym mission?  
> need to change into your uniform.  
> The dressing room’s that way.  
> ahead, too. You’ll need it for the Gym mission.  

### Turn 1520 · 10:56:09

I'm getting the Trap Detector; I follow the briefing to its end.

```python
r = scene()
print(r.get("outcome"), r.get("log"))
if r.get("outcome") == "quiet":
    wait(90)
    r = scene()
    print(r.get("outcome"), r.get("log"))
s = screen()
print(s.get("pos"), s.get("place"), s.get("text"), s.get("cursor"), s.get("exits"), s.get("candidates", []))
```

> mission carried out here in Circhester?  
> Detector you hold in your hands!  
> The reason you’ll need it is simple.  
> There are invisible pitfalls everywhere in here!  
> from the last platform you reached.  
> Then on with you! And good luck!  

### Turn 1521 · 10:56:29

Rock trainers are ahead and Ember is weak to them, so I put Dojo in the lead and then step onto the sand.

```python
r = swap("Ember", "Dojo")
print(r.get("order"), r.get("reason"))
s = screen()
print(s.get("pos"), s.get("text"))
if not s.get("text"):
    g = walk("north", distance=900)
    print(g.get("outcome"), g.get("left"))
    s = screen()
    print(s.get("pos"), s.get("text"), s.get("bubbles"), s.get("candidates", []))
film()
```

> Challenge the next Gym at Circhester Stadium!  
> Which Pokémon do you want to swap with?  
> Can you hear me?  
> Try to feel your way through... Trust your senses...  

### Turn 1522 · 10:56:53

Dojo leads now. I try the straight line toward the trainer first; a pitfall only sends me back to this platform and shows me where it is.

```python
g = walk("north", distance=700)
print(g.get("outcome"), g.get("left"), g.get("trail"))
s = screen()
print(s.get("pos"), s.get("text"), s.get("bubbles"), s.get("blocked"))
film(90)
```

> Try to feel your way through... Trust your senses...  

### Turn 1523 · 10:57:03

The first pit is dead ahead at about z 12950. I fall and return to the platform, then look at the layout for a lane around it.

```python
wait(120)
s = screen()
print(s.get("pos"), s.get("text"), s.get("bubbles"))
if s.get("text"):
    r = scene()
    print(r.get("outcome"), r.get("log"))
wait(30)
s = screen()
print(s.get("pos"), s.get("text"), s.get("blocked"))
```

### Turn 1524 · 10:57:16

The pit fills the gap between the two rocks and stays visible. I try the lane to the left of the left rock.

```python
g = walk_path([[2600,13230],[2230,13130],[2230,12750]], tol=60)
print(g.get("outcome"), g.get("waypoints"))
s = screen()
print(s.get("pos"), s.get("text"), s.get("blocked"))
film(120)
```

### Turn 1525 · 10:57:24

The autopilot shies away from the hole, so I steer by hand with short pushes and position checks.

```python
def drive(tx, tz, tol=30, n=14):
    last = None
    for i in range(n):
        s = screen()
        p = s.get("pos")
        if s.get("text") or not p: return ("text", p)
        dx, dz = tx-p[0], tz-p[2]
        d = math.hypot(dx, dz)
        if d < tol: return ("ok", p)
        if last and math.hypot(p[0]-last[0], p[2]-last[2]) < 6: return ("stuck", p)
        last = p
        stick(dx/d, -dz/d, max(3, min(30, int(d/6.5))))
    return ("limit", screen().get("pos"))
for t in [(2600,13500),(2600,13270),(2230,13170),(2230,12750)]:
    r = drive(*t)
    print(t, r)
    if r[0] != "ok": break
film(150)
```

### Turn 1526 · 10:57:52

The left lane is trapped too, and both pits now show. The remaining gap is on the far right past the rock pair, so I cross in front of the pits and go around that side.

```python
def drive(tx, tz, tol=30, n=16):
    last = None
    for i in range(n):
        s = screen()
        p = s.get("pos")
        if s.get("text") or not p: return ("text", p)
        dx, dz = tx-p[0], tz-p[2]
        d = math.hypot(dx, dz)
        if last and p[1] > 5 and last[1] < 2: return ("fell", last)
        if d < tol: return ("ok", p)
        if last and math.hypot(p[0]-last[0], p[2]-last[2]) < 6: return ("stuck", p)
        last = p
        stick(dx/d, -dz/d, max(3, min(30, int(d/6.5))))
    return ("limit", screen().get("pos"))
for t in [(2330,13130),(2740,13130),(3100,13110),(3110,12750)]:
    r = drive(*t)
    print(t, r)
    if r[0] != "ok": break
film(200)
```

### Turn 1527 · 10:58:09

I'm through the first row. The tiled platform with the trainer is to the left and should be the next checkpoint, so I head for it.

```python
def drive(tx, tz, tol=35, n=16):
    last = None
    for i in range(n):
        s = screen()
        p = s.get("pos")
        if s.get("text") or not p: return ("text", p, s.get("text"))
        dx, dz = tx-p[0], tz-p[2]
        d = math.hypot(dx, dz)
        if last and p[1] > 5 and last[1] < 2: return ("fell", last)
        if d < tol: return ("ok", p)
        if last and math.hypot(p[0]-last[0], p[2]-last[2]) < 6: return ("stuck", p)
        last = p
        stick(dx/d, -dz/d, max(3, min(24, int(d/7))))
    return ("limit", screen().get("pos"))
for t in [(2850,12730),(2620,12700),(2600,12560)]:
    r = drive(*t)
    print(t, r)
    if r[0] != "ok": break
film(150)
```

### Turn 1528 · 10:58:18

Now onto the checkpoint platform; the trainer there will likely challenge me and Dojo is ready in front.

```python
stick(0,1,20)
wait(30)
s = screen()
print(s.get("pos"), s.get("text"), s.get("bubbles"))
r = scene()
print(r.get("outcome"), r.get("log"))
if r.get("outcome") == "quiet":
    wait(60)
    b = battle_wait()
    print(b.get("outcome"))
s = screen()
print(s.get("pos"), s.get("text"), s.get("cursor"))
```

> You are challenged by Gym Trainer Abigail!  

### Turn 1529 · 10:58:26

Gym Trainer Abigail challenges me; I advance to see her first Pokémon.

```python
b = battle_wait()
print(b.get("outcome"))
s = screen()
print(s.get("text"), s.get("cursor"))
```

> You are challenged by Gym Trainer Abigail!  
> Gym Trainer Abigail sent out Boldore!  
> I know you can do it!  

### Turn 1530 · 10:58:42

A Boldore, only one Pokémon by the look of her Ball row. Dojo uses super effective Brick Break.

```python
r = move("Brick Break")
print(r.get("outcome"), r.get("messages"), r.get("moves"))
s = screen()
print(s.get("text"), s.get("cursor"))
```

> Dojo used Brick Break!  
> It’s super effective!  
> The opposing Boldore’s Defense fell!  
> The opposing Boldore’s Speed rose sharply!  
> The opposing Boldore used Smack Down!  
> It’s not very effective...  

### Turn 1531 · 10:59:08

Boldore has 11 percent left, so Low Sweep finishes it and saves Brick Break PP.

```python
r = move("Low Sweep")
print(r.get("outcome"), r.get("messages"))
b = battle_wait()
print(b.get("outcome"))
s = screen()
print(s.get("pos"), s.get("text"), s.get("cursor"))
if b.get("outcome") == "field":
    wait(40)
    r = scene()
    print(r.get("outcome"), r.get("log"))
    print(screen().get("pos"))
```

> Dojo used Low Sweep!  
> It’s super effective!  
> The opposing Boldore fainted!  
> Your Pokémon gained Exp. Points!  
> You defeated Gym Trainer Abigail!  
> have confidence!  
> You got 3,648 for winning!  

### Turn 1532 · 10:59:40

Abigail is beaten and this platform is my checkpoint now. Next I try the opening to the right of the middle rocks, which leads to the stairs.

```python
def drive(tx, tz, tol=35, n=16):
    last = None
    for i in range(n):
        s = screen()
        p = s.get("pos")
        if s.get("text") or not p: return ("text", p, s.get("text"))
        dx, dz = tx-p[0], tz-p[2]
        d = math.hypot(dx, dz)
        if last and p[1] > last[1]+3 and math.hypot(p[0]-last[0], p[2]-last[2]) > 250: return ("fell", last)
        if d < tol: return ("ok", p)
        if last and math.hypot(p[0]-last[0], p[2]-last[2]) < 6: return ("stuck", p)
        last = p
        stick(dx/d, -dz/d, max(3, min(24, int(d/7))))
    return ("limit", screen().get("pos"))
for t in [(2620,12250),(2770,12200),(2770,11900),(2620,11700)]:
    r = drive(*t)
    print(t, r)
    if r[0] != "ok": break
print(screen().get("pos"))
film(200)
```

### Turn 1533 · 11:00:20

I've got past the rock group on its right side, so I'll go a little right, then north and left onto the stairs.

```python
import math
def to(x,z,tol=45,n=9):
    last=None
    for i in range(n):
        s=screen()
        p=s.get("pos")
        if not p or s.get("text"): return ("stop",s.get("text"),p)
        dx=x-p[0]; dz=z-p[2]; d=math.hypot(dx,dz)
        if d<tol: return ("ok",p)
        if last and math.hypot(p[0]-last[0],p[2]-last[2])<12: return ("stuck",p)
        last=p
        stick(dx/d,-dz/d,int(max(6,min(24,d/8))))
    return ("limit",screen().get("pos"))
for t in [(2800,11690),(2800,11480),(2610,11400),(2600,11100),(2600,10700)]:
    r=to(*t)
    print(t,r)
    if r[0]!="ok": break
film()
```

### Turn 1534 · 11:00:42

The right-hand gap is a pit all the way across, so I'll go around the far left of the rock line instead.

```python
import math
def to(x,z,tol=50,n=14):
    last=None
    for i in range(n):
        s=screen()
        p=s.get("pos")
        if not p or s.get("text"): return ("stop",s.get("text"),p)
        dx=x-p[0]; dz=z-p[2]; d=math.hypot(dx,dz)
        if d<tol: return ("ok",p)
        if last and math.hypot(p[0]-last[0],p[2]-last[2])<12: return ("stuck",p)
        if last and math.hypot(p[0]-last[0],p[2]-last[2])>330: return ("fell?",p)
        last=p
        stick(dx/d,-dz/d,int(max(6,min(28,d/8))))
    return ("limit",screen().get("pos"))
for t in [(2700,11880),(2200,11900),(1750,11850),(1750,11450),(2100,11420),(2600,11420),(2600,11000)]:
    r=to(*t)
    print(t,r)
    if r[0]!="ok": break
film()
```

### Turn 1535 · 11:00:52

I've found a pit west of the rock pair. I need a look at the arena from the platform before choosing the next route.

```python
wait(40)
s=screen(); print(s.get("pos"), s.get("blocked"), s.get("candidates"))
film(30)
```

### Turn 1536 · 11:01:03

The pit sits between the single rock and the rock pair. I'll step off the platform's west side, pass south of the single rock, then follow the left wall north.

```python
import math
def to(x,z,tol=50,n=16):
    last=None
    for i in range(n):
        s=screen()
        p=s.get("pos")
        if not p or s.get("text"): return ("stop",s.get("text"),p)
        dx=x-p[0]; dz=z-p[2]; d=math.hypot(dx,dz)
        if d<tol: return ("ok",p)
        if last and math.hypot(p[0]-last[0],p[2]-last[2])<12: return ("stuck",p)
        if last and p==[2600,7,12300]: return ("fell",last)
        last=p
        stick(dx/d,-dz/d,int(max(6,min(24,d/8))))
    return ("limit",screen().get("pos"))
for t in [(2450,12430),(1950,12430),(1940,11900),(1940,11450),(2250,11420),(2600,11420),(2600,11000)]:
    r=to(*t)
    print(t,r)
    if r[0]!="ok": break
film()
```

### Turn 1537 · 11:01:19

```python
wait(45)
film(8)
```

### Turn 1538 · 11:01:30

The new pit stops just behind the rock pair, so I'll squeeze between it and the pair along z about 11620, heading east to the stairs.

```python
import math
def to(x,z,tol=40,n=16,m=24):
    last=None
    for i in range(n):
        s=screen()
        p=s.get("pos")
        if not p or s.get("text"): return ("stop",s.get("text"),p)
        dx=x-p[0]; dz=z-p[2]; d=math.hypot(dx,dz)
        if d<tol: return ("ok",p)
        if last and p==[2600,7,12300]: return ("fell",last)
        if last and math.hypot(p[0]-last[0],p[2]-last[2])<10: return ("stuck",p)
        last=p
        stick(dx/d,-dz/d,int(max(6,min(m,d/8.5))))
    return ("limit",screen().get("pos"))
for t in [(2450,12420),(1950,12420),(1950,11900),(1960,11640),(2120,11625),(2280,11600),(2400,11520),(2600,11450),(2600,11100),(2600,10800)]:
    r=to(*t)
    print(t,r)
    if r[0]!="ok": break
film(200)
```

### Turn 1539 · 11:01:51

I made it onto the stairs and the game is panning the camera, so I'll wait for it to finish and see the next section.

```python
r=scene(600)
print(r.get("outcome"),r.get("log"))
wait(30)
s=screen(); print(s.get("pos"),s.get("place"))
film(16)
```

### Turn 1540 · 11:02:03

Control is back, so up the stairs.

```python
for i in range(9):
    s=screen(); p=s.get("pos")
    if s.get("text"): print(s.get("text")); break
    print(p)
    stick(0,1,45)
film(400)
```

> That’s it... That’s the ticket...  
> Take a deep breath. Focus.  

### Turn 1541 · 11:02:32

A visible pit blocks the middle here, so I'll go through the wide opening on the left towards the left trainer's platform.

```python
import math
def to(x,z,tol=45,n=16,m=26):
    last=None
    for i in range(n):
        s=screen()
        p=s.get("pos")
        if not p or s.get("text"): return ("stop",s.get("text"),p)
        dx=x-p[0]; dz=z-p[2]; d=math.hypot(dx,dz)
        if d<tol: return ("ok",p)
        if last and math.hypot(p[0]-last[0],p[2]-last[2])>350: return ("fell",last,p)
        if last and math.hypot(p[0]-last[0],p[2]-last[2])<10: return ("stuck",p)
        last=p
        stick(dx/d,-dz/d,int(max(6,min(m,d/8.5))))
    return ("limit",screen().get("pos"))
for t in [(2300,9400),(2010,9350),(2000,9000),(1980,8800),(1960,8550)]:
    r=to(*t)
    print(t,r)
    if r[0]!="ok": break
film()
```

### Turn 1542 · 11:02:47

The rock at the platform corner is blocking me, so I'll shift left and step onto the platform.

```python
import math
def to(x,z,tol=45,n=12,m=26):
    last=None
    for i in range(n):
        s=screen()
        p=s.get("pos")
        if not p or s.get("text"): return ("stop",s.get("text"),p)
        dx=x-p[0]; dz=z-p[2]; d=math.hypot(dx,dz)
        if d<tol: return ("ok",p)
        if last and math.hypot(p[0]-last[0],p[2]-last[2])>350: return ("fell",last,p)
        if last and math.hypot(p[0]-last[0],p[2]-last[2])<10: return ("stuck",p)
        last=p
        stick(dx/d,-dz/d,int(max(6,min(m,d/8.5))))
    return ("limit",screen().get("pos"))
for t in [(1850,9010),(1850,8750),(1850,8650)]:
    r=to(*t)
    print(t,r)
    if r[0]!="ok": break
r=scene(600); print(r.get("outcome"),r.get("log"))
```

### Turn 1543 · 11:03:11

The trainer is facing right and hasn't challenged me. I'll head for the stairs through the gap between the rock groups and only fight if he stops me.

```python
import math
def to(x,z,tol=45,n=12,m=26):
    last=None
    for i in range(n):
        s=screen()
        p=s.get("pos")
        if not p or s.get("text"): return ("stop",s.get("text"),p)
        dx=x-p[0]; dz=z-p[2]; d=math.hypot(dx,dz)
        if d<tol: return ("ok",p)
        if last and math.hypot(p[0]-last[0],p[2]-last[2])>330: return ("fell",last,p)
        if last and math.hypot(p[0]-last[0],p[2]-last[2])<10: return ("stuck",p)
        last=p
        stick(dx/d,-dz/d,int(max(6,min(m,d/8.5))))
    return ("limit",screen().get("pos"))
for t in [(2060,8640),(2110,8400),(2340,8330),(2600,8200),(2600,7900),(2600,7600)]:
    r=to(*t)
    print(t,r)
    if r[0]!="ok": break
film()
```

> really amazing!  

### Turn 1544 · 11:03:18

He did challenge me, so I'll start the battle with Dojo leading.

```python
r=scene(3000)
print(r.get("outcome"),r.get("log"))
r=battle_wait()
print(r)
```

> really amazing!  
> You are challenged by Gym Trainer Kiera!  
> Gym Trainer Kiera sent out Crustle!  
> I know you can do it!  

### Turn 1545 · 11:03:38

Dojo resists both Rock and Bug, so he can stay in and use Brick Break.

```python
r=move("Brick Break")
print(r.get("outcome"),r.get("hp_changes"))
```

> Dojo used Brick Break!  
> The opposing Crustle used X-Scissor!  
> It’s not very effective...  

### Turn 1546 · 11:03:55

That's 36% per hit against 23 HP a turn back, so two more Brick Breaks should finish it safely.

```python
for i in range(2):
    s=screen(); 
    hp=[t[0] for t in s.get("text",[]) if t[0].endswith("/109")]
    print(hp, s.get("hp_bar_percent"))
    if not hp or int(hp[0].split("/")[0])<50: break
    r=move("Brick Break")
    print(r.get("outcome"))
    if r.get("outcome")!="commands": break
```

> Dojo used Brick Break!  
> The opposing Crustle used X-Scissor!  
> It’s not very effective...  
> The opposing Crustle fainted!  
> Your Pokémon gained Exp. Points!  
> You defeated Gym Trainer Kiera!  
> Rock types are?  
> You got 3,648 for winning!  

### Turn 1547 · 11:04:41

Kiera is beaten. On towards the stairs through the gap between the rock groups.

```python
import math
wait(35)
def to(x,z,tol=45,n=12,m=26):
    last=None
    for i in range(n):
        s=screen()
        p=s.get("pos")
        if not p or s.get("text"): return ("stop",s.get("text"),p)
        dx=x-p[0]; dz=z-p[2]; d=math.hypot(dx,dz)
        if d<tol: return ("ok",p)
        if last and math.hypot(p[0]-last[0],p[2]-last[2])>330: return ("fell",last,p)
        if last and math.hypot(p[0]-last[0],p[2]-last[2])<10: return ("stuck",p)
        last=p
        stick(dx/d,-dz/d,int(max(6,min(m,d/8.5))))
    return ("limit",screen().get("pos"))
for t in [(2110,8380),(2330,8240),(2560,8170),(2600,7950),(2600,7650)]:
    r=to(*t)
    print(t,r)
    if r[0]!="ok": break
film()
```

### Turn 1548 · 11:04:56

The pit fills the direct gap, but I now have a checkpoint on the second platform. I'll go around the left end of the rock group instead.

```python
import math
wait(45)
def to(x,z,tol=45,n=12,m=26):
    last=None
    for i in range(n):
        s=screen()
        p=s.get("pos")
        if not p or s.get("text"): return ("stop",s.get("text"),p)
        dx=x-p[0]; dz=z-p[2]; d=math.hypot(dx,dz)
        if d<tol: return ("ok",p)
        if last and (math.hypot(p[0]-last[0],p[2]-last[2])>330 or p==[2600,407,8350]): return ("fell",last,p)
        if last and math.hypot(p[0]-last[0],p[2]-last[2])<10: return ("stuck",p)
        last=p
        stick(dx/d,-dz/d,int(max(6,min(m,d/8.5))))
    return ("limit",screen().get("pos"))
for t in [(2350,8260),(2040,8180),(2030,7850),(2300,7780),(2600,7760),(2600,7450)]:
    r=to(*t)
    print(t,r)
    if r[0]!="ok": break
film()
```

### Turn 1549 · 11:05:12

```python
wait(45)
film(4)
```

### Turn 1550 · 11:05:26

The second pit looks like it stops a little short of the back wall. I'll hug that wall and slide east along it to the stairs.

```python
import math
def to(x,z,tol=45,n=12,m=26):
    last=None
    for i in range(n):
        s=screen()
        p=s.get("pos")
        if not p or s.get("text"): return ("stop",s.get("text"),p)
        dx=x-p[0]; dz=z-p[2]; d=math.hypot(dx,dz)
        if d<tol: return ("ok",p)
        if last and (math.hypot(p[0]-last[0],p[2]-last[2])>330 or p==[2600,407,8350]): return ("fell",last,p)
        if last and math.hypot(p[0]-last[0],p[2]-last[2])<10: return ("stuck",p)
        last=p
        stick(dx/d,-dz/d,int(max(6,min(m,d/8.5))))
    return ("limit",screen().get("pos"))
ok=True
for t in [(2350,8260),(2040,8180),(2030,7860),(2010,7500)]:
    r=to(*t)
    print(t,r)
    if r[0]=="fell" or r[0]=="stop": ok=False; break
if ok:
    for i in range(5):
        p=screen().get("pos"); print(p)
        if not p or p==[2600,407,8350] or p[0]>2560: break
        stick(0.97,0.24,24)
film()
```

### Turn 1551 · 11:05:51

The second pit runs right up to the wall, so the left is closed. I'll heal Dojo for the likely battle, then go around the right side past the other trainer.

```python
import math
r=use_item("Hyper Potion","Dojo"); print(r.get("used"),r.get("reason"))
def to(x,z,tol=45,n=12,m=26):
    last=None
    for i in range(n):
        s=screen()
        p=s.get("pos")
        if not p or s.get("text"): return ("stop",s.get("text"),p)
        dx=x-p[0]; dz=z-p[2]; d=math.hypot(dx,dz)
        if d<tol: return ("ok",p)
        if last and (math.hypot(p[0]-last[0],p[2]-last[2])>330 or p==[2600,407,8350]): return ("fell",last,p)
        if last and math.hypot(p[0]-last[0],p[2]-last[2])<10: return ("stuck",p)
        last=p
        stick(dx/d,-dz/d,int(max(6,min(m,d/8.5))))
    return ("limit",screen().get("pos"))
for t in [(2030,7900),(2050,8190),(2350,8265),(2640,8400),(2900,8430),(3150,8400),(3240,8200),(3240,7930),(2950,7830),(2620,7830),(2600,7500)]:
    r=to(*t)
    print(t,r)
    if r[0]!="ok": break
film()
```

> Challenge the next Gym at Circhester Stadium!  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> A spray-type medicine for treating burns. It can be used to heal a single Pokémon suffering from a burn.  
> A spray-type medicine for treating poisoning. It can be used to lift the effects of being poisoned from a single Pokémon.  
> A spray-type medicine to wake the sleeping. It can be used to rouse a single Pokémon from the clutches of sleep.  
> A spray-type medicine for treating paralysis. It can be used to free a single Pokémon that has been paralyzed.  
> A spray-type medicine for treating wounds. It can be used to restore 120 HP to a single Pokémon.  
> Which Pokémon will you use it on?  
> Gordie’s amazing qualities... Number one!  
> He’s cool and fashionable!  

### Turn 1552 · 11:06:29

Dojo is at full health, so I'll take this battle.

```python
r=scene(3000)
print(r.get("outcome"))
r=battle_wait()
if r.get("outcome")!="commands": 
    wait(45); r=battle_wait()
print(r.get("outcome"))
```

> Gordie’s amazing qualities... Number one!  
> He’s cool and fashionable!  
> You are challenged by Gym Trainer Oliver!  
> Gym Trainer Oliver sent out Carkol!  
> I know you can do it!  

### Turn 1553 · 11:06:46

Carkol is Rock/Fire, so Brick Break is super effective and should need about two hits.

```python
r=move("Brick Break"); print(r.get("outcome"))
s=screen(); b=s.get("hp_bar_percent") or {}
print(b)
if r.get("outcome")=="commands" and b.get("own",0)>45:
    r=move("Brick Break"); print(r.get("outcome"))
```

> Dojo used Brick Break!  
> It’s super effective!  
> The opposing Carkol used Flame Charge!  
> The opposing Carkol’s Speed rose!  
> The opposing Carkol fainted!  
> Your Pokémon gained Exp. Points!  
> Dojo grew to Lv. 39!  
> Talon grew to Lv. 41!  
> Clay grew to Lv. 40!  
> the move Heavy Slam.  
> replaced with Heavy Slam?  

### Turn 1554 · 11:07:46

Heavy Slam hits Rock and Ice types super effectively, so it can replace Mega Punch on Clay.

```python
pick("Forget an old move"); wait(40)
print(screen().get("text"))
print(pick("Mega Punch").get("outcome")); wait(20)
print(pick("Yes").get("outcome")); wait(30)
r=battle_wait(); print(r.get("outcome"))
```

> replaced with Heavy Slam?  
> Driven by frustration, the user attacks the target. If the user’s previous move has failed, the power of this move doubles.  
> The user hardens its body’s surface like iron, sharply raising its Defense stat.  
> The target is slugged by a punch thrown with muscle-packed power.  
> and learn Heavy Slam?  
> Clay forgot Mega Punch!  
> And it learned Heavy Slam instead!  
> You defeated Gym Trainer Oliver!  
> Gordie’s amazing qualities... Number two!  
> He’s lively and stylish!  
> You got 3,744 for winning!  

### Turn 1555 · 11:08:17

Oliver is beaten too. I'll leave the platform on its right side, go north there, then west along the back wall to the stairs.

```python
import math
wait(45)
def to(x,z,tol=45,n=12,m=26):
    last=None
    for i in range(n):
        s=screen()
        p=s.get("pos")
        if not p or s.get("text"): return ("stop",s.get("text"),p)
        dx=x-p[0]; dz=z-p[2]; d=math.hypot(dx,dz)
        if d<tol: return ("ok",p)
        if last and (math.hypot(p[0]-last[0],p[2]-last[2])>330 or p==[2600,407,8350]): return ("fell",last,p)
        if last and math.hypot(p[0]-last[0],p[2]-last[2])<10: return ("stuck",p)
        last=p
        stick(dx/d,-dz/d,int(max(6,min(m,d/8.5))))
    return ("limit",screen().get("pos"))
for t in [(3100,8430),(3260,8230),(3260,7950),(3200,7850),(2900,7830),(2620,7830),(2600,7500)]:
    r=to(*t)
    print(t,r)
    if r[0]!="ok": break
film()
```

### Turn 1556 · 11:08:31

There's a rock right in front of me, so I'll take the gap on its left, next to the trainer's rock group.

```python
import math
def to(x,z,tol=45,n=12,m=26):
    last=None
    for i in range(n):
        s=screen()
        p=s.get("pos")
        if not p or s.get("text"): return ("stop",s.get("text"),p)
        dx=x-p[0]; dz=z-p[2]; d=math.hypot(dx,dz)
        if d<tol: return ("ok",p)
        if last and (math.hypot(p[0]-last[0],p[2]-last[2])>330 or p==[2600,407,8350]): return ("fell",last,p)
        if last and math.hypot(p[0]-last[0],p[2]-last[2])<10: return ("stuck",p)
        last=p
        stick(dx/d,-dz/d,int(max(6,min(m,d/8.5))))
    return ("limit",screen().get("pos"))
for t in [(3125,8250),(3125,7990),(3080,7840),(2850,7830),(2620,7830),(2600,7500)]:
    r=to(*t)
    print(t,r)
    if r[0]!="ok": break
film()
```

### Turn 1557 · 11:08:41

That gap is trapped as well. What's left is going around the right side of that rock, so I'll take that and then follow the back wall west.

```python
import math
wait(45)
def to(x,z,tol=45,n=12,m=26):
    last=None
    for i in range(n):
        s=screen()
        p=s.get("pos")
        if not p or s.get("text"): return ("stop",s.get("text"),p)
        dx=x-p[0]; dz=z-p[2]; d=math.hypot(dx,dz)
        if d<tol: return ("ok",p)
        if last and (math.hypot(p[0]-last[0],p[2]-last[2])>330 or p==[2600,407,8350]): return ("fell",last,p)
        if last and math.hypot(p[0]-last[0],p[2]-last[2])<10: return ("stuck",p)
        last=p
        stick(dx/d,-dz/d,int(max(6,min(m,d/8.5))))
    return ("limit",screen().get("pos"))
for t in [(3000,8430),(3150,8400),(3440,8290),(3430,8000),(3340,7880),(3080,7850),(2850,7840),(2620,7840),(2600,7500)]:
    r=to(*t)
    print(t,r)
    if r[0]!="ok": break
film()
```

### Turn 1558 · 11:09:10

Another pit. I'll walk back over there, stay clear of it, and see how far it stretches before stepping past.

```python
import math
wait(45)
def to(x,z,tol=45,n=12,m=26):
    last=None
    for i in range(n):
        s=screen()
        p=s.get("pos")
        if not p or s.get("text"): return ("stop",s.get("text"),p)
        dx=x-p[0]; dz=z-p[2]; d=math.hypot(dx,dz)
        if d<tol: return ("ok",p)
        if last and (math.hypot(p[0]-last[0],p[2]-last[2])>330 or p==[2600,407,8350]): return ("fell",last,p)
        if last and math.hypot(p[0]-last[0],p[2]-last[2])<10: return ("stuck",p)
        last=p
        stick(dx/d,-dz/d,int(max(6,min(m,d/8.5))))
    return ("limit",screen().get("pos"))
for t in [(3000,8430),(3150,8400),(3480,8320)]:
    r=to(*t)
    print(t,r)
    if r[0]!="ok": break
```

### Turn 1559 · 11:09:24

I can see that pit now, and there's a strip of sand beside the wall. I'll pass on its right and then cut west between it and the corner rock.

```python
import math
def to(x,z,tol=40,n=12,m=26):
    last=None
    for i in range(n):
        s=screen()
        p=s.get("pos")
        if not p or s.get("text"): return ("stop",s.get("text"),p)
        dx=x-p[0]; dz=z-p[2]; d=math.hypot(dx,dz)
        if d<tol: return ("ok",p)
        if last and (math.hypot(p[0]-last[0],p[2]-last[2])>330 or p==[2600,407,8350]): return ("fell",last,p)
        if last and math.hypot(p[0]-last[0],p[2]-last[2])<10: return ("stuck",p)
        last=p
        stick(dx/d,-dz/d,int(max(6,min(m,d/8.5))))
    return ("limit",screen().get("pos"))
for t in [(3600,8300),(3600,8000),(3400,7950),(3200,7860),(2850,7840),(2620,7840),(2600,7500)]:
    r=to(*t)
    print(t,r)
    if r[0]!="ok": break
film()
```

### Turn 1560 · 11:09:42

That clears the second arena. I'll wait out the camera pan and climb the stairs, stopping as soon as anything new comes up.

```python
r=scene(300); print(r.get("outcome"),r.get("log"))
s=screen()
if (s.get("pos") or [0])[0]>2000 and not s.get("text"):
    last=None
    for i in range(8):
        p=s.get("pos"); print(p,s.get("text"),s.get("bubbles"))
        if s.get("text") or not p or p==last: break
        last=p
        stick(0,1,45)
        s=screen()
        if s.get("pos") and s["pos"][2]<6050: break
```

> It might get a bit harder to see, now...  
> You have to carry on, not knowing what lies before you.  

### Turn 1561 · 11:10:00

The third arena is covered by a sandstorm. I'll try the gap between the long rock ahead and the group on the right.

```python
import math
def to(x,z,tol=40,n=12,m=26):
    last=None
    for i in range(n):
        s=screen()
        p=s.get("pos")
        if not p or s.get("text"): return ("stop",s.get("text"),p)
        dx=x-p[0]; dz=z-p[2]; d=math.hypot(dx,dz)
        if d<tol: return ("ok",p)
        if last and math.hypot(p[0]-last[0],p[2]-last[2])>330: return ("fell",last,p)
        if last and math.hypot(p[0]-last[0],p[2]-last[2])<10: return ("stuck",p)
        last=p
        stick(dx/d,-dz/d,int(max(6,min(m,d/8.5))))
    return ("limit",screen().get("pos"))
for t in [(2860,5950),(2870,5650),(2870,5450)]:
    r=to(*t)
    print(t,r)
    if r[0]!="ok": break
film()
```

### Turn 1562 · 11:10:13

The right gap is trapped, so I'll try around the left end of the long rock.

```python
import math
wait(40)
def to(x,z,tol=40,n=14,m=26):
    last=None
    for i in range(n):
        s=screen()
        p=s.get("pos")
        if not p or s.get("text"): return ("stop",s.get("text"),p)
        dx=x-p[0]; dz=z-p[2]; d=math.hypot(dx,dz)
        if d<tol: return ("ok",p)
        if last and (p==[2600,815,6650] or math.hypot(p[0]-last[0],p[2]-last[2])>330): return ("fell",last,p)
        if last and math.hypot(p[0]-last[0],p[2]-last[2])<10: return ("stuck",p)
        last=p
        stick(dx/d,-dz/d,int(max(6,min(m,d/8.5))))
    return ("limit",screen().get("pos"))
for t in [(2590,6080),(1900,5980),(1880,5700),(1900,5500)]:
    r=to(*t)
    print(t,r)
    if r[0]!="ok": break
film(300)
```

> Tsk, tsk! No rubbing your eyes!  

### Turn 1563 · 11:10:56

I'm at the left wall with the gap beside the long rock ahead, so I'll push north along the wall in short checked steps.

```python
import math
def P():
    s=screen(); return s.get("pos"), s
def leg(tx,tz,n=14):
    last,_=P()
    for i in range(n):
        dx=tx-last[0]; dz=tz-last[2]; d=math.hypot(dx,dz)
        if d<45: return "ok",last
        f=int(max(4,min(26,d/8.5)))
        stick(dx/d,-dz/d,f)
        p,s=P()
        if not p: return "nopos",last
        if s.get("text"): return "text",p
        if math.hypot(p[0]-last[0],p[2]-last[2])>400: return "fell",[last,p]
        if math.hypot(p[0]-last[0],p[2]-last[2])<12: return "stuck",p
        last=p
    return "end",last
for t in [(2075,5960),(2075,5700),(2075,5450),(2200,5300)]:
    r=leg(*t); print(t,r)
    if r[0]!="ok": break
if r[0]=="fell": wait(45)
film()
```

> Tsk, tsk! No rubbing your eyes!  

### Turn 1564 · 11:11:09

I'm past the first row. A rock blocks straight ahead, so I'll go right between the rows and try north beside the next rock.

```python
import math
def P():
    s=screen(); return s.get("pos"), s
def leg(tx,tz,n=14):
    last,_=P()
    for i in range(n):
        dx=tx-last[0]; dz=tz-last[2]; d=math.hypot(dx,dz)
        if d<45: return "ok",last
        f=int(max(4,min(26,d/8.5)))
        stick(dx/d,-dz/d,f)
        p,s=P()
        if not p: return "nopos",last
        if s.get("text"): return "text",p
        m=math.hypot(p[0]-last[0],p[2]-last[2])
        if m>400: return "fell",[last,p]
        if m<12: return "stuck",p
        last=p
    return "end",last
for t in [(2250,5640),(2440,5630),(2450,5400),(2450,5200)]:
    r=leg(*t); print(t,r)
    if r[0]!="ok": break
if r[0]=="fell": wait(45)
film()
```

### Turn 1565 · 11:11:21

The pit behind the long rock is now visible, so I'll go back along the wall and pass north between that pit and the left rock.

```python
import math
def P():
    s=screen(); return s.get("pos"), s
def leg(tx,tz,n=14):
    last,_=P()
    for i in range(n):
        dx=tx-last[0]; dz=tz-last[2]; d=math.hypot(dx,dz)
        if d<45: return "ok",last
        f=int(max(4,min(26,d/8.5)))
        stick(dx/d,-dz/d,f)
        p,s=P()
        if not p: return "nopos",last
        if s.get("text"): return "text",p
        m=math.hypot(p[0]-last[0],p[2]-last[2])
        if m>400: return "fell",[last,p]
        if m<12: return "stuck",p
        last=p
    return "end",last
for t in [(2590,6090),(2085,5985),(2085,5690),(2225,5630),(2230,5420),(2230,5200),(2300,5000)]:
    r=leg(*t); print(t,r)
    if r[0]!="ok": break
if r[0]=="fell": wait(45)
film(200)
```

### Turn 1566 · 11:11:43

I've crossed the checkpoint platform and I'm on a tiled strip along the left wall, so I'll keep going north on it.

```python
import math
def P():
    s=screen(); return s.get("pos"), s
def leg(tx,tz,n=14):
    last,_=P()
    for i in range(n):
        dx=tx-last[0]; dz=tz-last[2]; d=math.hypot(dx,dz)
        if d<45: return "ok",last
        f=int(max(4,min(26,d/8.5)))
        stick(dx/d,-dz/d,f)
        p,s=P()
        if not p: return "nopos",last
        if s.get("text"): return "text",p
        m=math.hypot(p[0]-last[0],p[2]-last[2])
        if m>400: return "fell",[last,p]
        if m<12: return "stuck",p
        last=p
    return "end",last
for t in [(2180,4850),(2160,4600),(2160,4380)]:
    r=leg(*t); print(t,r)
    if r[0]!="ok": break
if r[0]=="fell": wait(45)
film()
```

> No hesitation. Your only choice is forward.  

### Turn 1567 · 11:11:53

The walkway carries on north, so I'll follow it and stop if a trainer's text appears.

```python
import math
def P():
    s=screen(); return s.get("pos"), s
def leg(tx,tz,n=14):
    last,_=P()
    for i in range(n):
        dx=tx-last[0]; dz=tz-last[2]; d=math.hypot(dx,dz)
        if d<45: return "ok",last
        f=int(max(4,min(26,d/8.5)))
        stick(dx/d,-dz/d,f)
        p,s=P()
        if not p: return "nopos",last
        if s.get("text"): return "text",p
        m=math.hypot(p[0]-last[0],p[2]-last[2])
        if m>400: return "fell",[last,p]
        if m<12: return "stuck",p
        last=p
    return "end",last
for t in [(2160,4180),(2160,3960),(2160,3740)]:
    r=leg(*t); print(t,r)
    if r[0]!="ok": break
if r[0]=="fell": wait(45)
film()
```

> No hesitation. Your only choice is forward.  
> Gym Challenger! I know you’re there.  

### Turn 1568 · 11:12:00

A trainer has stopped me. Dojo leads at good health, so I'll start the battle and see what I face.

```python
r=advance()
print(r.get("log"))
b=battle_wait()
print(b)
if b.get("outcome")=="quiet":
    wait(45); print(battle_wait())
```

> Gym Challenger! I know you’re there.  
> You are challenged by Gym Trainer Wendy!  
> Gym Trainer Wendy sent out Sudowoodo!  
> I know you can do it!  

### Turn 1569 · 11:12:27

Sudowoodo is pure Rock and slower than Dojo, so Brick Break should nearly take it out.

```python
r=move("Brick Break")
print(r)
```

> Dojo used Brick Break!  
> It’s super effective!  
> A critical hit!  
> The opposing Sudowoodo endured the hit!  
> The opposing Sudowoodo used Block!  
> Dojo can no longer escape!  

### Turn 1570 · 11:12:49

Sturdy left it on 1 HP and it wasted its turn on Block, so Low Sweep will finish it.

```python
r=move("Low Sweep")
print(r.get("outcome"))
if r.get("outcome")!="commands":
    b=battle_wait(); print(b.get("outcome"), b)
    if b.get("outcome")=="quiet":
        wait(45); print(battle_wait())
```

> Dojo used Low Sweep!  
> It’s super effective!  
> The opposing Sudowoodo fainted!  
> Your Pokémon gained Exp. Points!  
> Sage grew to Lv. 39!  
> You defeated Gym Trainer Wendy!  
> see a path to victory.  
> You got 3,744 for winning!  

### Turn 1571 · 11:13:29

Wendy is beaten with no damage taken. I'll pass on her left and keep north along the wall.

```python
import math
def P():
    s=screen(); return s.get("pos"), s
def leg(tx,tz,n=14):
    last,_=P()
    for i in range(n):
        dx=tx-last[0]; dz=tz-last[2]; d=math.hypot(dx,dz)
        if d<45: return "ok",last
        f=int(max(4,min(26,d/8.5)))
        stick(dx/d,-dz/d,f)
        p,s=P()
        if not p: return "nopos",last
        if s.get("text"): return "text",p
        m=math.hypot(p[0]-last[0],p[2]-last[2])
        if m>400: return "fell",[last,p]
        if m<12: return "stuck",p
        last=p
    return "end",last
for t in [(2110,4020),(2090,3800),(2090,3600)]:
    r=leg(*t); print(t,r)
    if r[0]!="ok": break
if r[0]=="fell": wait(45)
film()
```

### Turn 1572 · 11:13:40

Rocks block the north end. The opening seems to be to the right, between the two rock groups behind Wendy, so I'll go east there.

```python
import math
def P():
    s=screen(); return s.get("pos"), s
def leg(tx,tz,n=14):
    last,_=P()
    for i in range(n):
        dx=tx-last[0]; dz=tz-last[2]; d=math.hypot(dx,dz)
        if d<45: return "ok",last
        f=int(max(4,min(26,d/8.5)))
        stick(dx/d,-dz/d,f)
        p,s=P()
        if not p: return "nopos",last
        if s.get("text"): return "text",p
        m=math.hypot(p[0]-last[0],p[2]-last[2])
        if m>400: return "fell",[last,p]
        if m<12: return "stuck",p
        last=p
    return "end",last
for t in [(2160,4170),(2340,4180),(2520,4170),(2700,4150)]:
    r=leg(*t); print(t,r)
    if r[0]!="ok": break
if r[0]=="fell": wait(45)
film()
```

### Turn 1573 · 11:13:55

The dowsing ring seems to point towards nearby pits after a pause. I'll move up to the gap between the middle and right rocks, stopping to read it.

```python
import math
wait(40)
p=screen().get("pos")
for tx,tz in [(2800,4060)]:
    dx=tx-p[0];dz=tz-p[2];d=math.hypot(dx,dz)
    stick(dx/d,-dz/d,int(min(26,d/8.5)))
wait(40)
print(screen().get("pos"))
film()
```

### Turn 1574 · 11:14:06

The ring is large and to the upper right, so that gap is trapped. I'll check the gap left of the middle rock.

```python
import math
def P():
    s=screen(); return s.get("pos"), s
def leg(tx,tz,n=6):
    last,_=P()
    for i in range(n):
        dx=tx-last[0]; dz=tz-last[2]; d=math.hypot(dx,dz)
        if d<40: return "ok",last
        stick(dx/d,-dz/d,int(max(4,min(26,d/8.5))))
        p,s=P()
        m=math.hypot(p[0]-last[0],p[2]-last[2])
        if m>400: return "fell",[last,p]
        if m<12: return "stuck",p
        last=p
    return "end",last
print(leg(2580,4110))
wait(70)
film(90)
```

### Turn 1575 · 11:14:19

Only a short setback, since the checkpoint moved up to the walkway. That pit now shows, so I'll try the left gap directly.

```python
import math
def P():
    s=screen(); return s.get("pos"), s
def leg(tx,tz,n=14):
    last,_=P()
    for i in range(n):
        dx=tx-last[0]; dz=tz-last[2]; d=math.hypot(dx,dz)
        if d<40: return "ok",last
        f=int(max(4,min(26,d/8.5)))
        stick(dx/d,-dz/d,f)
        p,s=P()
        if not p: return "nopos",last
        if s.get("text"): return "text",p
        m=math.hypot(p[0]-last[0],p[2]-last[2])
        if m>400: return "fell",[last,p]
        if m<12: return "stuck",p
        last=p
    return "end",last
for t in [(2170,4180),(2340,4180),(2530,4150),(2530,4030),(2530,3900),(2530,3750)]:
    r=leg(*t); print(t,r)
    if r[0]!="ok": break
if r[0]=="fell": wait(45)
film(260)
```

> Failure opens your eyes to things you couldn’t see before.  

### Turn 1576 · 11:14:35

That gap was open. The ring now shows a pit straight ahead, so I'll sidestep right towards the rock and read it again.

```python
import math
def P():
    s=screen(); return s.get("pos"), s
def leg(tx,tz,n=6):
    last,_=P()
    for i in range(n):
        dx=tx-last[0]; dz=tz-last[2]; d=math.hypot(dx,dz)
        if d<30: return "ok",last
        stick(dx/d,-dz/d,int(max(4,min(26,d/8.5))))
        p,s=P()
        m=math.hypot(p[0]-last[0],p[2]-last[2])
        if m>400: return "fell",[last,p]
        if m<12: return "stuck",p
        last=p
    return "end",last
print(leg(2670,3730))
wait(45)
film(60)
```

> Failure opens your eyes to things you couldn’t see before.  

### Turn 1577 · 11:14:46

No ring shows here, so I'll go north close beside the rock.

```python
import math
def P():
    s=screen(); return s.get("pos"), s
def leg(tx,tz,n=14):
    last,_=P()
    for i in range(n):
        dx=tx-last[0]; dz=tz-last[2]; d=math.hypot(dx,dz)
        if d<40: return "ok",last
        f=int(max(4,min(20,d/8.5)))
        stick(dx/d,-dz/d,f)
        p,s=P()
        if not p: return "nopos",last
        if s.get("text"): return "text",p
        m=math.hypot(p[0]-last[0],p[2]-last[2])
        if m>400: return "fell",[last,p]
        if m<12: return "stuck",p
        last=p
    return "end",last
for t in [(2670,3560),(2660,3400),(2650,3200)]:
    r=leg(*t); print(t,r)
    if r[0]!="ok": break
if r[0]=="fell": wait(45)
film()
```

> Failure opens your eyes to things you couldn’t see before.  

### Turn 1578 · 11:15:03

I got further this time, and the new pit at about (2655,3270) is now visible. I'll repeat the route and pass it on the right, by the next rock.

```python
import math
def P():
    s=screen(); return s.get("pos"), s
def leg(tx,tz,n=14):
    last,_=P()
    for i in range(n):
        dx=tx-last[0]; dz=tz-last[2]; d=math.hypot(dx,dz)
        if d<40: return "ok",last
        f=int(max(4,min(24,d/8.5)))
        stick(dx/d,-dz/d,f)
        p,s=P()
        if not p: return "nopos",last
        if s.get("text"): return "text",p
        m=math.hypot(p[0]-last[0],p[2]-last[2])
        if m>400: return "fell",[last,p]
        if m<12: return "stuck",p
        last=p
    return "end",last
for t in [(2170,4180),(2340,4180),(2530,4150),(2530,3900),(2535,3770),(2680,3730),(2670,3560),(2670,3410),(2820,3370),(2830,3200),(2820,3030)]:
    r=leg(*t); print(t,r)
    if r[0]!="ok": break
if r[0]=="fell": wait(45)
film(260)
```

### Turn 1579 · 11:15:27

I passed it. The ring points straight ahead again, so I'll swing left towards the gap between the two far rocks, on the exit's line.

```python
import math
def P():
    s=screen(); return s.get("pos"), s
def leg(tx,tz,n=14):
    last,_=P()
    for i in range(n):
        dx=tx-last[0]; dz=tz-last[2]; d=math.hypot(dx,dz)
        if d<40: return "ok",last
        f=int(max(4,min(20,d/8.5)))
        stick(dx/d,-dz/d,f)
        p,s=P()
        if not p: return "nopos",last
        if s.get("text"): return "text",p
        m=math.hypot(p[0]-last[0],p[2]-last[2])
        if m>400: return "fell",[last,p]
        if m<12: return "stuck",p
        last=p
    return "end",last
for t in [(2650,3040),(2640,2880),(2630,2720)]:
    r=leg(*t); print(t,r)
    if r[0]!="ok": break
if r[0]=="fell": wait(45)
film()
```

> Don’t let yourself slip up now. Not this close to the end.  

### Turn 1580 · 11:15:36

The end is close and a fall from here would cost a long walk, so I'll edge forward and read the ring before crossing the last row.

```python
stick(0,1,8)
wait(60)
print(screen().get("pos"))
film(75)
```

> Don’t let yourself slip up now. Not this close to the end.  

### Turn 1581 · 11:15:44

No ring at all, so I'll carry on north through the centre gap in small steps.

```python
last=screen().get("pos")
for i in range(8):
    stick(0,1,12)
    s=screen(); p=s.get("pos"); print(p,s.get("text"))
    if not p or s.get("text") or abs(p[2]-last[2])>400 or abs(p[2]-last[2])<10: break
    last=p
film()
```

> Don’t let yourself slip up now. Not this close to the end.  

### Turn 1582 · 11:16:02

The storm is gone and the stairs are in view, with only the revealed pit in the middle. I'll go around the left rock and on to the stairs.

```python
import math
def P():
    s=screen(); return s.get("pos"), s
def leg(tx,tz,n=14):
    last,_=P()
    for i in range(n):
        dx=tx-last[0]; dz=tz-last[2]; d=math.hypot(dx,dz)
        if d<40: return "ok",last
        f=int(max(4,min(22,d/8.5)))
        stick(dx/d,-dz/d,f)
        p,s=P()
        if not p: return "nopos",last
        if s.get("text"): return "text",p
        m=math.hypot(p[0]-last[0],p[2]-last[2])
        if m>300: return "fell",[last,p]
        if m<12: return "stuck",p
        last=p
    return "end",last
for t in [(2400,2480),(2270,2440),(2270,2250),(2290,2110),(2450,2090),(2600,2060),(2600,1850)]:
    r=leg(*t); print(t,r)
    if r[0]!="ok": break
if r[0]=="fell": wait(45)
film()
```

### Turn 1583 · 11:16:16

Arena 3 is cleared and the camera pan is running. I'll let it finish, then climb the stairs.

```python
r=scene(300); print(r.get("outcome"),r.get("log"))
for i in range(6):
    stick(0,1,45)
    s=screen(); print(s.get("pos"),s.get("text"),s.get("place"))
    if s.get("text"): break
film()
```

> You did...wonderfully. Just wonderfully.  
> Now, Gym Challenger. Join me on the pitch.  

### Turn 1584 · 11:16:41

Before the pitch I'll heal Dojo, so Sturdy works again, put Morel in the lead for Gordie's likely Barbaracle, and open the save screen.

```python
u=use_item("Super Potion","Dojo"); print(u)
w=swap("Dojo","Morel"); print(w)
press("X"); wait(25); press("R"); wait(45)
print(screen())
```

> Challenge the next Gym at Circhester Stadium!  
> A spray-type medicine for treating wounds. It can be used to restore 120 HP to a single Pokémon.  
> A spray-type medicine for treating paralysis. It can be used to free a single Pokémon that has been paralyzed.  
> A spray-type medicine to wake the sleeping. It can be used to rouse a single Pokémon from the clutches of sleep.  
> A spray-type medicine for treating poisoning. It can be used to lift the effects of being poisoned from a single Pokémon.  
> A spray-type medicine for treating burns. It can be used to heal a single Pokémon suffering from a burn.  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> Which Pokémon will you use it on?  
> Which Pokémon do you want to swap with?  

### Turn 1585 · 11:17:28

Everyone is at full HP and Morel leads. I'll save, climb into the pitch entrance and follow the scene.

```python
press("A"); wait(130)
s=screen(); print(s.get("text"),s.get("pos"))
for i in range(5):
    if screen().get("text"): break
    stick(0,1,45)
    s=screen(); print(s.get("pos"),s.get("text"),s.get("place"))
r=scene(1500); print(r.get("outcome"),r.get("log"))
film()
```

> Now saving your Pokémon adventure... Don’t turn off the power.  
> You saved your progress!  
> Gym mission cleared!  

### Turn 1586 · 11:17:54

The mission is cleared and the game saved. I'll walk out of the tunnel and follow the introduction to the first battle command.

```python
for i in range(7):
    s=screen()
    if s.get("text"): break
    stick(0,1,45)
    print(screen().get("pos"))
for k in range(4):
    r=scene(3000); print(r.get("outcome"),r.get("log"))
    if r.get("outcome")!="quiet": break
    wait(45)
b=battle_wait(); print(b)
```

> Hey there. The name’s Gordie.  
> that my Pokémon are unbeatable!  
> So, let’s get this over with, Challenger!  
> You are challenged by Gym Leader Gordie!  
> Gym Leader Gordie sent out Barbaracle!  

### Turn 1587 · 11:18:41

It's Barbaracle as expected, so Giga Drain at 4x is the move.

```python
r=move("Giga Drain")
print(r.get("outcome"))
```

> The opposing Barbaracle used Shell Smash!  
> The opposing Barbaracle’s Defense fell!  
> The opposing Barbaracle’s Sp. Def fell!  

### Turn 1588 · 11:18:55

Shell Smash halved its defences just before my hit, so it should fall. I'll wait for the result.

```python
wait(45)
for k in range(4):
    b=battle_wait(); print(b.get("outcome"), b.get("state",{}).get("text"))
    if b.get("outcome")!="quiet": break
    wait(45)
```

> The opposing Barbaracle’s Attack rose sharply!  
> The opposing Barbaracle’s Sp. Atk rose sharply!  
> The opposing Barbaracle’s Speed rose sharply!  
> Morel used Giga Drain!  
> It’s super effective!  
> The opposing Barbaracle fainted!  
> Your Pokémon gained Exp. Points!  
> Morel grew to Lv. 39!  
> Gym Leader Gordie is about to send out Shuckle.  

### Turn 1589 · 11:19:27

Barbaracle went down in one hit. Shuckle hits weakly but has huge defences, so I'll bring in Talon for super effective Steel Wing.

```python
press("A"); wait(30)
b=battle_wait(); print(b.get("outcome"))
if b.get("outcome")=="quiet":
    wait(45); b=battle_wait(); print(b.get("outcome"))
print(b.get("state",{}).get("text"))
r=pick("Switch Pokémon"); print(r.get("outcome")); wait(40)
s=screen(); print(s.get("text"),s.get("cursor"))
```

> Gym Leader Gordie is about to send out Shuckle.  
> Will you switch your Pokémon?  
> Contact with the Pokémon may inflict poison, sleep, or paralysis on its attacker.  

### Turn 1590 · 11:19:41

I'll choose Talon here, then open with Steel Wing.

```python
press("DOWN"); wait(5); press("DOWN"); wait(8)
c=screen().get("cursor"); print(c)
if c and c[0]=="Talon":
    press("A"); wait(25)
    print(pick("Swap Pokémon").get("outcome"))
    for k in range(4):
        b=battle_wait(); print(b.get("outcome"))
        if b.get("outcome")!="quiet": break
        wait(45)
    if b.get("outcome")=="commands":
        r=move("Steel Wing"); print(r.get("outcome"))
        if r.get("outcome")=="quiet":
            wait(45); print(battle_wait().get("outcome"))
```

> Contact with the Pokémon may inflict poison, sleep, or paralysis on its attacker.  
> It cannot be knocked out with one hit. One-hit KO moves cannot knock it out, either.  
> By putting pressure on the opposing Pokémon, it raises their PP usage.  
> Morel, switch out!  
> Gym Leader Gordie sent out Shuckle!  
> Talon is exerting its pressure!  
> Talon used Steel Wing!  
> The opposing Shuckle avoided the attack!  
> The opposing Shuckle used Rock Tomb!  
> Talon’s Speed fell!  

### Turn 1591 · 11:20:27

Steel Wing missed, but Rock Tomb only took 7 HP. I'll keep attacking, with a check on Talon's HP between turns.

```python
for t in range(5):
    r=move("Steel Wing"); 
    if r.get("outcome")=="quiet":
        wait(45); r=battle_wait()
    s=screen(); hp=s.get("hp_bar_percent")
    print(r.get("outcome"),hp)
    if r.get("outcome")!="commands": break
    if not hp or hp.get("own",0)<55: break
    if not any(x[0]=="Shuckle" for x in s.get("text",[])): break
```

> Talon used Steel Wing!  
> It’s super effective!  
> The opposing Shuckle used Rock Tomb!  
> Talon’s Speed fell!  
> The opposing Shuckle fainted!  
> Your Pokémon gained Exp. Points!  
> Gym Leader Gordie is about to send out Stonjourner.  

### Turn 1592 · 11:21:36

Stonjourner is next. Dojo resists Rock, should outspeed it, and has Sturdy at full HP, so he's the safest answer.

```python
press("A"); wait(30)
b=battle_wait(); print(b.get("outcome"))
if b.get("outcome")=="quiet":
    wait(45); b=battle_wait()
r=pick("Switch Pokémon"); print(r.get("outcome")); wait(40)
c=screen().get("cursor"); print(c)
for i in range(6):
    if c and c[0]=="Dojo": break
    press("DOWN"); wait(8); c=screen().get("cursor")
print(c)
if c and c[0]=="Dojo":
    press("A"); wait(25)
    print(pick("Swap Pokémon").get("outcome"))
    for k in range(4):
        b=battle_wait(); print(b.get("outcome"))
        if b.get("outcome")!="quiet": break
        wait(45)
    if b.get("outcome")=="commands":
        r=move("Brick Break"); print(r.get("outcome"))
        if r.get("outcome")=="quiet":
            wait(45); print(battle_wait().get("outcome"))
```

> Gym Leader Gordie is about to send out Stonjourner.  
> Will you switch your Pokémon?  
> By putting pressure on the opposing Pokémon, it raises their PP usage.  
> It cannot be knocked out with one hit. One-hit KO moves cannot knock it out, either.  
> Talon, switch out!  
> Gym Leader Gordie sent out Stonjourner!  
> Dojo used Brick Break!  
> It’s super effective!  
> The opposing Stonjourner used Stealth Rock!  
> Pointed stones float in the air around your team!  

### Turn 1593 · 11:23:03

Brick Break took 44 percent and it only set up Stealth Rock. Its options into Dojo look weak, so I'll use this foe to raise Dojo's Attack and Defense for Coalossal, watching his HP.

```python
for t in range(2):
    r=move("Bulk Up")
    if r.get("outcome")=="quiet":
        wait(45); r=battle_wait()
    s=screen(); hp=s.get("hp_bar_percent")
    print(r.get("outcome"),hp)
    if r.get("outcome")!="commands" or not hp or hp.get("own",0)<60: break
```

> Dojo used Bulk Up!  
> Dojo’s Attack rose!  
> Dojo’s Defense rose!  
> The opposing Stonjourner used Body Slam!  
> The opposing Stonjourner used Rock Tomb!  
> It’s not very effective...  
> Dojo’s Speed fell!  

### Turn 1594 · 11:23:57

Dojo is at +2/+2, but another Rock Tomb would cost more Speed. Brick Break should now finish Stonjourner.

```python
r=move("Brick Break")
if r.get("outcome")=="quiet":
    wait(45); r=battle_wait()
print(r.get("outcome"),screen().get("hp_bar_percent"))
```

> The opposing Stonjourner used Body Slam!  
> Dojo is paralyzed!  
> It may be unable to move!  
> Dojo used Brick Break!  
> It’s super effective!  
> The opposing Stonjourner fainted!  
> Your Pokémon gained Exp. Points!  
> Gym Leader Gordie is about to send out Coalossal.  

### Turn 1595 · 11:24:32

Stonjourner is down, but Body Slam paralysed Dojo. His boosts are too good to give up, so I'll keep him in and use a Hyper Potion first to put Sturdy back.

```python
press("A"); wait(30)
b=battle_wait(); print(b.get("outcome"))
if b.get("outcome")=="quiet":
    wait(45); b=battle_wait()
print(pick("Keep current Pokémon").get("outcome"))
for k in range(5):
    b=battle_wait(); print(b.get("outcome"))
    if b.get("outcome")!="quiet": break
    wait(45)
print(screen().get("text"))
if b.get("outcome")=="commands":
    u=use_item("Hyper Potion","Dojo"); print(u.get("outcome"),u.get("reason"))
    if u.get("outcome")=="quiet":
        wait(45); print(battle_wait().get("outcome"))
```

> Gym Leader Gordie is about to send out Coalossal.  
> Will you switch your Pokémon?  
> Not yet! I’m not crumbling to dust just yet.  
> We can still battle!  
> Gym Leader Gordie sent out Coalossal!  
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
> Dojo had its HP restored.  
> Like a giant mountain boulder!  
> The opposing Coalossal used Max Flare!  
> The sunlight turned harsh!  

### Turn 1596 · 11:26:11

Max Flare did exactly the 45 I'd estimated. Sunlight will push the next one to about 68, so I'll heal to full again and let Sturdy guard while the Gigantamax runs out.

```python
for t in range(2):
    u=use_item("Hyper Potion","Dojo"); print(u.get("outcome"),u.get("reason"))
    if u.get("outcome")=="quiet":
        wait(45); u=battle_wait()
    s=screen(); print(u.get("outcome"),s.get("hp_bar_percent"),s.get("text"))
    if u.get("outcome")!="commands" : break
```

> A spray-type medicine for treating wounds. It can be used to restore 120 HP to a single Pokémon.  
> Which Pokémon will you use it on?  
> You used a Hyper Potion.  
> Dojo had its HP restored.  
> The opposing Coalossal used Max Flare!  

### Turn 1597 · 11:27:29

The Gigantamax is over. Max Flare's damage points to Heat Crash as its base move, and that fails against a Dynamaxed target. So I'll Dynamax Dojo now and hit with a +2 Max Knuckle.

```python
r=max_move("Brick Break")
print(r.get("outcome"),r)
if r.get("outcome")=="quiet":
    wait(45); r=battle_wait(); print(r.get("outcome"))
s=screen(); print(s.get("hp_bar_percent"),s.get("text"))
```

> The opposing Coalossal used Heat Crash!  
> The opposing Coalossal shook its head.  
> It seems like it can’t use this move...  
> Dojo used Max Knuckle!  
> It’s super effective!  
> The opposing Coalossal fainted!  
> Your Pokémon gained Exp. Points!  
> Dojo grew to Lv. 40!  
> the move Counter.  
> replaced with Counter?  

### Turn 1598 · 11:28:38

Heat Crash failed just as hoped, and Max Knuckle knocked Coalossal out: Gordie is beaten with no losses. Counter pairs well with Sturdy, so it replaces the unused Retaliate.

```python
print(pick("Forget an old move").get("outcome")); wait(40)
r=pick("Retaliate"); print(r.get("outcome")); wait(20)
s=screen(); print(s.get("text"),s.get("cursor"))
if any(x[0]=="Yes" for x in s.get("text",[])):
    print(pick("Yes").get("outcome")); wait(30)
for k in range(5):
    b=battle_wait(); print(b.get("outcome"))
    if b.get("outcome")!="quiet": break
    wait(45)
for k in range(3):
    r=scene(3000); print(r.get("outcome"),r.get("log"))
    if r.get("outcome")!="quiet": break
    wait(45)
```

> replaced with Counter?  
> The user attacks with a swift chop. It can also break barriers, such as Light Screen and Reflect.  
> The user gets revenge for a fainted ally. If an ally fainted in the previous turn, this move’s power is increased.  
> and learn Counter?  
> Dojo forgot Retaliate!  
> And it learned Counter instead!  
> You defeated Gym Leader Gordie!  
> I just want to climb into a hole...  
> Well, I guess it’d be more like falling from here.  
> You got 6,720 for winning!  
> That was...impressive.  
> Rules are rules. Here, take this Rock Badge.  

**Rock Badge**

