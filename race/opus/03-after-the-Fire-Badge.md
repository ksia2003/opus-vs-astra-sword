# Claude Opus 5.6: after the Fire Badge

### Turn 840 · 05:59:37

Kabu is beaten with no losses. I'll follow the badge scene through to the lobby.

```python
for i in range(10):
    r=scene(3000)
    s=screen()
    print(i,r.get("outcome"),s.get("pos"),s.get("place"),s.get("cursor"),[x[0] for x in (s.get("text") or [])][:8])
    if r.get("outcome") not in ("quiet",):
        t=" ".join(x[0] for x in (s.get("text") or []))
        if s.get("next_page"): 
            advance(); continue
        if ("obtained" in t or "received" in t) : 
            press("A"); wait(30); continue
        break
```

> of the Gym Challenge, and yet you defeated me!  
> I still have much to learn!  
> become a fantastic team.  
> I’m glad I could battle you today!  
> you’ve defeated me!  

### Turn 841 · 05:59:58

The Fire Badge is mine; I'll keep going through the scene with waits between the quiet gaps.

```python
for i in range(14):
    r=scene(3000)
    s=screen()
    t=" ".join(x[0] for x in (s.get("text") or []))
    print(i,r.get("outcome"),s.get("pos"),s.get("place"),s.get("cursor"),t[:120])
    if s.get("next_page"): advance(); continue
    if r.get("outcome")=="quiet": wait(90); continue
    if "obtained" in t or "received" in t: press("A"); wait(40); continue
    break
```

> You can now catch Pokémon of up to Lv. 35!  
> Galar region’s culture.  
> for keeping our culture alive.  
> alive, you also help it become something better.  
> We adults will be the pillars for you to build on.  
> Raboot would be the ones...but still!  
> That match had me right at the edge of my seat!  
> Badges from the Grass, Water, and Fire Gyms.  
> you accomplished here today!  
> The user shoots a sinister flame at the target to inflict a burn.  
> And take one of our uniforms.  
> It’s the same design as Kabu himself wears.  

### Turn 842 · 06:00:32

I'll finish the lobby dialogue and the item boxes.

```python
for i in range(12):
    r=scene(3000)
    s=screen()
    t=" ".join(x[0] for x in (s.get("text") or []))
    print(i,r.get("outcome"),s.get("pos"),s.get("place"),s.get("cursor"),t[:160])
    o=r.get("outcome")
    if s.get("next_page"): advance(); continue
    if o=="item": press("A"); wait(30); continue
    if o=="quiet": wait(60); continue
    break
print(screen().get("exits"))
```

> And take one of our uniforms.  
> It’s the same design as Kabu himself wears.  
> starting in the city of Hammerlocke.  
> this city, then make your way to Hammerlocke!  
> fierce Pokémon you find deep in the Wild Area.  
> Let’s go find out for ourselves!  

### Turn 843 · 06:00:55

Back in the lobby with three Badges. I'll walk out of the stadium and head for the lower town, where the Pokémon Center and the Wild Area gate are.

```python
r=go(2414,3150); print(r.get("outcome"),r.get("pos"))
r=pad([[70,[0,-1]]]); wait(90)
s=screen(); print(s.get("pos"),s.get("place"),s.get("text"),s.get("exits"))
```

### Turn 844 · 06:01:09

Outside the stadium now, with Hop running ahead. I'll take the gear lift down to the lower town.

```python
for i in range(4):
    r=scene(1500)
    print(r.get("outcome"),r.get("log"))
    if r.get("outcome")!="quiet": break
    if i>=1: break
r=go(31300,8970); print(r.get("outcome"),screen().get("pos"))
wait(120)
s=screen(); print(s.get("pos"),s.get("text"),s.get("exits"))
print(party())
```

> Hurry it up, Claude!  
> way to see us off?  
> who’ll become the next Champion, yeah?  
> give up on the Gym Challenge altogether...  
> are able to defeat me.  
> Whew, we made it...  
> Thank goodness for Flying Taxis!  
> It’s pretty amazing you two defeated Kabu!  
> Gym Badge from Kabu.  
> of showing our support.  
> proper, sporty chant!  
> You can do it, you can do it, Claude!  
> tough opponents.  
> But I believe that you will prevail!  
> Believe in your Pokémon and keep pushing on!  
> Thanks, you all!  
> want a face-off in the Champion Cup, after all!  
> Come on, Claude!  
> Let’s head for Hammerlocke!  
> Make your way through the Wild Area to reach Hammerlocke!  
> Hello again, Wild Area, my old friend!  
> I’ve come back to you even stronger than before!  
> Hammerlocke is up that way—got it?  

### Turn 845 · 06:02:08

The story already moved us into the Wild Area. I'll finish Hop's talk and then check the team.

```python
for i in range(6):
    r=scene(2000)
    s=screen()
    print(r.get("outcome"),r.get("log"),s.get("cursor"),s.get("text"))
    if r.get("outcome") not in ("quiet","limit"): break
    if r.get("outcome")=="quiet" and not s.get("text"):
        wait(40)
        if i>=2: break
s=screen(); print(s.get("pos"),s.get("place"),s.get("exits"),s.get("candidates"))
print(party())
```

> there without a single detour...  
> we should be able to catch stronger Pokémon!  
> So I know what I’m doing.  
> fill in the next page in the tale of my legend!  
> Don’t waste your efforts.  
> through the Gym Challenge, anyway.  
> rocker to endorse the likes of you.  
> Poké Ball properly.  
> recognize greatness when you see it.  
> finest Champion the world has ever seen!  
> I’m not gonna listen to you insulting him!  
> How tiresome...  
> Fine. I’ll battle you over there.  
> just how weak you are.  
> You’re on then.  
> in Galar Mine No. 2 and lost to him there.  
> And I’m his greatest rival.  
> In other words...there’s no way you’re beating me.  
> Champion and whatnot...  
> Do you not have anything of your own to show?  
> I’ll show this wally my real skills in battle!  
> So, see you later, Claude!  

### Strategy time · 06:03:23

I'm about four and a half hours behind, and four of those hours are my four lost Pokémon, so the gap was mostly made by losses rather than by slow play. Kabu went well apart from one critical hit that left Talon at 6 HP, so I'll keep a bigger HP margin against aces. From here I'll lose nobody else, take a few quick strong catches on the way through the Wild Area, and move briskly to the fourth Gym.

```python
plan_write("""STANDING (after the Fire Badge): my record 15:07:00, 3 Badges, 4 lost (Girder, Ziggy, Riff, Marina). Rival 10:39:42, 3 Badges, none lost, on Route 6. I am about 4h27 behind; 4h of that is losses. Finishing comes first; no more losses.

LESSONS SO FAR
- Continue a move loop only if own HP is above 1.5x the biggest hit seen in this battle. After any hit over 40 percent, stop and decide by hand.
- Kabu's G-Max Centiferno crit did 100 of 115 to Dynamaxed Talon (6 HP left after Fire Spin). Against an ace, plan for a critical hit = 1.5x the normal hit, on top of chip damage. Trapping moves stop switching.
- Underleveled Pokemon do not lead against trainers. Defense boosts do nothing against special moves. Save my Dynamax for the ace.
- Heal on an earlier weak opponent or switch at the free prompt.

NOW, WILD AREA (arrived at about (37908,86971), raining, party fully healed)
- Goal: Hammerlocke, up north across Bridge Field and Hammerlocke Hills (from memory). Use the bike, walk around big wild Pokemon.
- SAVE BY HAND soon, before any catching attempt and again before Hammerlocke.
- Each named zone is a place of its own, catch limit Lv35. Take a catch only if it is on the road and useful: Water, Ground, Rock, Electric, Psychic or Fairy types at Lv28 to 35. First one met counts, so look at it before touching it. Avoid tall grass with strong random encounters.
- Balls: 9 Great, 11 Poke, 1 Premier, 3 Heal, 1 Dusk. Buy more Great Balls in Hammerlocke.
- Flee from anything far above my level. Never let a weak one stay in to weaken a strong wild Pokemon.

HAMMERLOCKE TO THE 4TH GYM (from memory, not seen)
- Hammerlocke: Pokemon Center, shops, story scene at the vault with Sonia and Leon. Then west to Route 6 (Team Yell blocks the way), then Stow-on-Side. A rival battle with Hop is likely there; his starter is the Grass line, so Ember and Talon are good.
- Route 6: one catch. Trainers there give Exp; use them to level the team, healing between fights.
- Before the Gym: Super or Hyper Potions 20+, Paralyze Heal, Full Heals if sold. Save by hand at the Gym door.

4TH GYM, BEA (Fighting, from memory): Hitmontop, Pangoro (Fighting/Dark), Sirfetch'd, Machamp (Gigantamax), about Lv34 to 36.
- Want Lv33+ on the main fighters, Ember at Lv35 or more if it comes naturally (evolves to Cinderace, from memory).
- Sage (Noctowl Lv26): Air Slash and Extrasensory are 2x; Reflect halves physical hits. Takes neutral Fighting damage, Defense is low.
- Talon (Corvisquire Lv28): resists Fighting, Pluck 2x. Main answer and likely Dynamax for Machamp. Watch Rock moves.
- Wick (Litwick Lv26): immune to Fighting, but Dark moves from Pangoro hurt; Will-O-Wisp cuts physical attackers.
- Truffle (Swirlix Lv24): resists Fighting, Draining Kiss 2x (4x on Pangoro), but low level. TM38 Will-O-Wisp is in the Bag.
- Acorn (Nuzleaf, Dark): weak to Fighting. Keep OUT of this Gym. A Leaf Stone would evolve it.

TEAM CARE
- Give the 5 Exp. Candy XS to Truffle or Sage. Percy (Lv16) and Volt (Lv20) stay in the Box as reserves. Fallen ones are all boxed.

TIME
- Bundle travel, dialogue and menus. scene() returns "quiet" early: repeat with a short wait. Item boxes need press("A"). Think briefly in the field, longer when a Pokemon is at risk.
""")
say("Three Badges each now! You're flying, and I'm not done chasing. See you on the Champion's stage!")
```

### Turn 846 · 06:03:26

The party is fully healed. I'll save here, then get on the bike and head north, looking out for useful wild Pokémon.

```python
press("X"); wait(20); press("R"); wait(45)
s=screen(); print(s.get("text"),s.get("cursor"))
```

> Make your way through the Wild Area to reach Hammerlocke!  

### Turn 847 · 06:03:36

Saving now, then I'll mount the bike and ride north to see the layout.

```python
press("A"); wait(120)
s=screen(); print(s.get("text"),s.get("pos"))
if s.get("text"): advance(); wait(30)
press("PLUS"); wait(30)
r=walk("north",distance=5000); print(r)
s=screen(); print(s.get("pos"),s.get("place"),s.get("text"),s.get("candidates"))
```

> Now saving your Pokémon adventure... Don’t turn off the power.  
> You saved your progress!  

### Turn 848 · 06:03:56

North runs straight into Motostoke's wall. The castle was visible to the northeast, so I'll ride around the wall that way.

```python
r=walk("east",distance=3000); print(r.get("outcome"),r.get("left"),r.get("trail",[])[-1:])
r=walk("northeast",distance=7000); print(r.get("outcome"),r.get("left"),r.get("trail",[])[-1:],r.get("rotation"))
s=screen(); print(s.get("pos"),s.get("place"),s.get("text"),s.get("candidates"),s.get("exits"))
film()
```

### Turn 849 · 06:04:13

A Garbodor walked into us. I'll check its level before choosing between fighting, catching and running.

```python
r=battle_wait(); print(r.get("outcome"))
s=screen(); print(s.get("text"),s.get("hp_bar_percent"),s.get("cursor"),s.get("place"))
```

> You encountered a very strong-looking Garbodor!  
> I know you can do it!  
> An electric current is running across the battlefield!  

### Turn 850 · 06:04:27

It's level 36, above my catch limit of 35, and too strong for my team to fight. The game would refuse the ball, so the place isn't used up. I'm running.

```python
r=pick("Run"); print(r.get("outcome"))
r=battle_wait(); s=screen()
print(r.get("outcome"),s.get("text"),s.get("hp_bar_percent"),s.get("pos"),s.get("place"),s.get("candidates"))
```

> You got away safely!  

### Turn 851 · 06:04:39

Got away safely. The path ahead bends around the wall toward the castle, so I'll ride along it.

```python
r=follow(238,250,300,132); print(r.get("outcome"),r.get("trail",[])[-1:])
s=screen(); print(s.get("pos"),s.get("place"),s.get("text"))
if not s.get("text") and s.get("pos")[0]>1000:
    for d in (("northeast",4000),("north",4000)):
        r=walk(d[0],distance=d[1]); print(d,r.get("outcome"),r.get("left"),r.get("nearest"),r.get("trail",[])[-1:],r.get("why"))
        if r.get("outcome")=="wild alert": break
s=screen(); print(s.get("pos"),s.get("place"),s.get("text"),s.get("candidates"))
film()
```

### Turn 852 · 06:04:57

The tools know this terrain, so I'll try distant northern targets and let the route planner find the way.

```python
for tgt in ((42000,60000),(46141,80611),(47000,76000)):
    r=go(*tgt)
    print(tgt,r.get("outcome"),r.get("distance"),r.get("left"),r.get("nearest"),r.get("why"),r.get("trail",[])[-2:])
    s=screen(); print(s.get("pos"),s.get("place"),s.get("text"))
    if s.get("text") or not s.get("pos") or s["pos"][0]==0: break
    if r.get("outcome")!="no path": 
        r=go(*tgt); print(r.get("outcome"),r.get("left"),r.get("trail",[])[-1:])
        break
s=screen(); print(s.get("pos"),s.get("exits"),s.get("candidates"))
```

### Turn 853 · 06:05:15

A new zone, North Lake Miloch, and the planner has a full route north. I'll keep riding and stop if something comes at us.

```python
for i in range(5):
    r=go(42000,60000)
    s=screen()
    print(i,r.get("outcome"),r.get("left"),r.get("distance"),s.get("pos"),s.get("place"),s.get("text"),s.get("candidates"))
    if s.get("text") or not s.get("pos") or s["pos"][0]==0: break
    if r.get("outcome") in ("no path","arrived","reached","approaching motion","wild alert"): break
film(200)
```

### Turn 854 · 06:05:38

The lake edge is blocking me; the planner treats the water as passable. I'll follow the dirt path on the left instead.

```python
r=follow(240,250,75,122); print(r)
s=screen(); print(s.get("pos"),s.get("place"),s.get("text"))
if not s.get("text"):
    p=s["pos"]
    print([ (d, (lambda r:(r.get("outcome"),r.get("left"),r.get("trail",[])[-1:]))(walk(d,distance=1500))) for d in ("northeast",)])
    print(screen().get("pos"))
film(200)
```

### Turn 855 · 06:05:48

The picture point on the path works out to about (45667,83830), which is reachable. I'll go there and carry on north along the dirt path.

```python
r=go(45667,83830); print(r.get("outcome"),r.get("left"),r.get("trail",[])[-1:])
s=screen(); print(s.get("pos"),s.get("text"))
if not s.get("text"):
    r=walk("north",distance=5000); print(r.get("outcome"),r.get("left"),r.get("nearest"),r.get("why"),r.get("trail",[])[-1:],r.get("rotation"))
s=screen(); print(s.get("pos"),s.get("text"),s.get("place"))
```

### Turn 856 · 06:05:59

I'm back on the strip between the two zones. Motostoke Riverbank should be north of here, so I'll go on up the path.

```python
for i in range(4):
    p=screen()["pos"]
    r=walk("north",distance=6000); s=screen()
    print(i,r.get("outcome"),r.get("left"),r.get("nearest"),r.get("why"),r.get("trail",[])[-1:],s.get("pos"),s.get("place"),s.get("text"))
    if r.get("outcome")=="no path" and r.get("nearest"):
        r=go(*r["nearest"]); s=screen(); print("near",r.get("outcome"),s.get("pos"),s.get("text"))
    if r.get("outcome") in ("wild alert","approaching motion","blocked","no path") : break
film(240)
```

### Turn 857 · 06:06:18

The dirt path clearly goes straight ahead, up the slope. I'll steer for it by sight.

```python
r=follow(212,240,262,106); print(r.get("outcome"),r.get("goal"),r.get("nearest"),r.get("why"),r.get("distance"),r.get("trail",[])[-2:])
s=screen(); print(s.get("pos"),s.get("text"))
if r.get("outcome")=="no path" and r.get("nearest"):
    r=go(*r["nearest"]); s=screen(); print(r.get("outcome"),r.get("left"),s.get("pos"),s.get("text"))
if not s.get("text"):
    for d in ("north","northeast"):
        for q in (2500,):
            r=walk(d,distance=q); s=screen(); print(d,r.get("outcome"),r.get("left"),r.get("nearest"),r.get("distance"),s.get("pos"),s.get("text"))
        if s.get("text"): break
```

### Turn 858 · 06:06:22

I'll push straight ahead with the stick along the visible path and read the heading from the change in position.

```python
def st(): 
    s=screen(); return s.get("pos"),s.get("place"),s.get("text")
print(st())
stick(0,1,30); print(st())
stick(0,1,60); print(st())
stick(0.15,1,60); print(st())
film(170)
```

### Turn 859 · 06:06:32

That settles the heading: the path runs east. A Liepard has reached us, the first Pokémon met in North Lake Miloch, so I'll check its level.

```python
r=battle_wait(); s=screen()
print(r.get("outcome"),s.get("text"),s.get("hp_bar_percent"),s.get("cursor"))
```

> You encountered a wild Liepard!  
> I know you can do it!  
> The sunlight is harsh!  

### Turn 860 · 06:06:48

It's level 28, so I can catch it, and a fast, fully evolved Dark type is a useful reserve. Ember will chip it with Quick Attack, then I'll throw Great Balls, stopping if Ember's HP runs low.

```python
def info():
    s=screen(); t=" ".join(x[0] for x in (s.get("text") or []))
    m=re.search(r"(\d+)/(\d+)",t)
    return s, (int(m.group(1)) if m else None), (s.get("hp_bar_percent") or {}).get("opponent"), t
for i in range(6):
    s,hp,opp,t=info()
    print(i,hp,opp,t[:80])
    if "Fight" not in t: 
        r=battle_wait(); s,hp,opp,t=info()
        if "Fight" not in t: print("stop",t[:200]); break
    if hp is None or hp<42: break
    if opp is not None and opp>58: 
        r=move("Quick Attack")
    else:
        r=use_item("Great Ball",None)
    print(r.get("outcome"),r.get("messages"))
    if r.get("outcome") not in ("commands","quiet"): break
```

> Ember used Quick Attack!  
> The wild Liepard used Fury Swipes!  
> A critical hit!  
> The Pokémon was hit 3 times!  
> The wild Liepard used Torment!  
> Ember was subjected to torment!  
> Ember can’t use the same move twice in a row due to the torment!  

### Turn 861 · 06:07:42

Torment blocks repeating Quick Attack, and both Fire moves and Double Kick could knock it out. I'll throw a Great Ball now, which also lets me use Quick Attack again next turn if I need to.

```python
def info():
    s=screen(); t=" ".join(x[0] for x in (s.get("text") or []))
    m=re.search(r"(\d+)/(\d+) Ember",t) or re.search(r"(\d+)/(\d+)",t)
    return s, (int(m.group(1)) if m else None), (s.get("hp_bar_percent") or {}).get("opponent"), t
press("B"); wait(30)
last="QA"
for i in range(5):
    s,hp,opp,t=info()
    print(i,hp,opp,t[:90],last)
    if "Fight" not in t or "Liepard" not in t: break
    if hp is None or hp<36: break
    if last=="ball" and opp is not None and opp>40:
        r=move("Quick Attack"); last="QA"
    else:
        r=use_item("Great Ball",None); last="ball"
    print(r.get("outcome"),r.get("had"))
    if r.get("outcome") not in ("commands","quiet"): break
```

> A spray-type medicine for treating wounds. It can be used to restore 20 HP to a single Pokémon.  
> A device for catching wild Pokémon. It’s thrown like a ball at a Pokémon, comfortably encapsulating its target.  
> A remedial Poké Ball that restores the HP of a Pokémon caught with it and eliminates any status conditions.  
> A somewhat different Poké Ball that makes it easier to catch wild Pokémon at night or in dark places such as caves.  
> A good, high-performance Poké Ball that provides a higher success rate for catching Pokémon than a standard Poké Ball.  
> You used a Great Ball.  
> The Pokémon broke free!  
> The wild Liepard used Fury Swipes!  
> The Pokémon was hit 3 times!  

### Turn 862 · 06:08:20

Ember is at 31 HP, and a five-hit Fury Swipes could finish it. I'll bring in Talon at full HP, whose Pluck should leave Liepard at around 20 to 25 percent.

```python
r=pick("Pokémon"); wait(35)
s=screen(); print(s.get("cursor"))
for k in range(6):
    s=screen()
    c=s.get("cursor")
    if c and c[0]=="Talon": break
    press("DOWN"); wait(8)
s=screen(); print(s.get("cursor"),k)
if s.get("cursor") and s["cursor"][0]=="Talon" or k==3:
    press("A"); wait(20)
    print(screen().get("text"),screen().get("cursor"))
    r=pick("Swap Pokémon"); print(r.get("outcome"))
    r=battle_wait(); print(r.get("outcome"))
```

> Powers up Fire-type moves when the Pokémon’s HP is low.  
> Boosts the Pokémon’s Speed stat in harsh sunlight.  
> Keen eyes prevent other Pokémon from lowering this Pokémon’s accuracy.  
> You’re in charge, Talon!  
> The wild Liepard used Assurance!  

### Turn 863 · 06:08:58

Assurance did 36, so staying at 41 HP would risk a critical knocking Talon out. Acorn has full HP, resists Dark and has gentle Mega Drain chip damage, so I'm switching to it.

```python
def info():
    s=screen(); t=" ".join(x[0] for x in (s.get("text") or []))
    m=re.search(r"(\d+)/(\d+)",t)
    return s, (int(m.group(1)) if m else None), (s.get("hp_bar_percent") or {}).get("opponent"), t
r=pick("Pokémon"); wait(35)
for k in range(6):
    c=screen().get("cursor")
    if c and c[0]=="Acorn": break
    press("DOWN"); wait(8)
c=screen().get("cursor"); print(c)
if c and c[0]=="Acorn":
    press("A"); wait(20)
    print(pick("Swap Pokémon").get("outcome"))
    print(battle_wait().get("outcome"))
    s,hp,opp,t=info(); print(hp,opp,t)
    if "Fight" in t and "Acorn" in t and hp>45:
        r=move("Mega Drain"); print(r.get("outcome")); s,hp,opp,t=info(); print(hp,opp,t)
```

> Keen eyes prevent other Pokémon from lowering this Pokémon’s accuracy.  
> Boosts the Pokémon’s Speed stat in harsh sunlight.  
> Talon, switch out!  
> You’re in charge, Acorn!  
> The wild Liepard used Assurance!  
> It’s not very effective...  
> Acorn used Mega Drain!  
> The wild Liepard had its energy drained!  

### Turn 864 · 06:09:52

Mega Drain takes about 20 percent and Acorn loses about 21 a turn. I'll drain once more, then throw Great Balls and heal Acorn whenever a critical hit could be dangerous.

```python
def info():
    s=screen(); t=" ".join(x[0] for x in (s.get("text") or []))
    m=re.search(r"(\d+)/(\d+)",t)
    return s, (int(m.group(1)) if m else None), (s.get("hp_bar_percent") or {}).get("opponent"), t
for i in range(8):
    s,hp,opp,t=info()
    print(i,hp,opp,t[:80])
    if "Fight" not in t or "Acorn" not in t: break
    if hp<36: r=use_item("Super Potion","Acorn"); a="heal"
    elif opp>32: r=move("Mega Drain"); a="drain"
    else: r=use_item("Great Ball",None); a="ball"
    print(a,r.get("outcome"),r.get("had"),r.get("messages"))
    if r.get("outcome") not in ("commands","quiet"): break
```

> Acorn used Mega Drain!  
> The wild Liepard had its energy drained!  
> The wild Liepard used Torment!  
> Acorn was subjected to torment!  
> A good, high-performance Poké Ball that provides a higher success rate for catching Pokémon than a standard Poké Ball.  
> You used a Great Ball.  
> The Pokémon broke free!  
> The wild Liepard used Assurance!  
> It’s not very effective...  
> It appeared to be caught!  
> The wild Liepard used Fury Swipes!  
> The Pokémon was hit 4 times!  
> A Berry to be consumed by Pokémon. If a Pokémon holds one, it can restore its own HP by 10 points during battle.  
> A spray-type medicine for treating wounds. It can be used to restore 20 HP to a single Pokémon.  
> A medicine that can be used to revive a single Pokémon that has fainted. It also restores half of the Pokémon’s max HP.  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> Which Pokémon will you use it on?  
> You used a Super Potion.  
> Acorn had its HP restored.  
> The wild Liepard used Hone Claws!  
> The wild Liepard’s Attack rose!  
> The wild Liepard’s accuracy rose!  
> The Pokémon was hit 3 times!  

### Turn 865 · 06:13:02

That was too close: Acorn dropped to 4 HP because my heal line ignored a four or five-hit Fury Swipes. Liepard's Attack is now raised, and five hits could do about 65. From here I'll only throw a ball with Acorn at 70 HP or more, and heal otherwise.

```python
def info():
    s=screen(); t=" ".join(x[0] for x in (s.get("text") or []))
    m=re.search(r"(\d+)/(\d+)",t)
    return s, (int(m.group(1)) if m else None), (s.get("hp_bar_percent") or {}).get("opponent"), t
balls=3
for i in range(7):
    s,hp,opp,t=info()
    print(i,hp,opp,t[:70])
    if "Fight" not in t or "Acorn" not in t: break
    if hp<70: r=use_item("Super Potion","Acorn"); a="heal"
    else:
        b="Great Ball" if balls>0 else "Poké Ball"; balls-=1
        r=use_item(b,None); a=b
    print(a,r.get("outcome"),r.get("had"))
    if r.get("outcome") not in ("commands","quiet"): break
```

> A good, high-performance Poké Ball that provides a higher success rate for catching Pokémon than a standard Poké Ball.  
> A Berry to be consumed by Pokémon. If a Pokémon holds one, it can restore its own HP by 10 points during battle.  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> Which Pokémon will you use it on?  
> You used a Super Potion.  
> Acorn had its HP restored.  
> The wild Liepard used Assurance!  
> It’s not very effective...  
> The wild Liepard used Hone Claws!  
> The wild Liepard’s Attack rose!  
> The wild Liepard’s accuracy rose!  
> You used a Great Ball.  
> It appeared to be caught!  
> The wild Liepard used Fury Swipes!  
> The Pokémon was hit 2 times!  
> A critical hit!  
> The wild Liepard used Torment!  
> It was so close, too!  

### Turn 866 · 06:15:53

Liepard is at +2 Attack now, so a five-hit Fury Swipes could take a full 82 HP. Acorn moves first in the sun and can finish it with Razor Leaf whenever I choose. I'll throw the last Great Ball, try another ball only if Acorn is still at full HP, and otherwise end the battle.

```python
def info():
    s=screen(); t=" ".join(x[0] for x in (s.get("text") or []))
    m=re.search(r"(\d+)/(\d+)",t)
    return s, (int(m.group(1)) if m else None), (s.get("hp_bar_percent") or {}).get("opponent"), t
balls=["Great Ball","Poké Ball","Poké Ball"]
for i in range(5):
    s,hp,opp,t=info()
    print(i,hp,opp,t[:70])
    if "Fight" not in t or "Acorn" not in t: break
    if hp>=82 and balls: a=balls.pop(0); r=use_item(a,None)
    else: a="Razor Leaf"; r=move(a)
    print(a,r.get("outcome"),r.get("had"))
    if r.get("outcome") not in ("commands","quiet"): break
```

> A good, high-performance Poké Ball that provides a higher success rate for catching Pokémon than a standard Poké Ball.  
> You used a Great Ball.  
> The Pokémon broke free!  
> The wild Liepard used Assurance!  
> It’s not very effective...  
> Acorn used Razor Leaf!  
> A critical hit!  
> The wild Liepard fainted!  
> Your Pokémon gained Exp. Points!  
> Talon grew to Lv. 29!  
> Ember grew to Lv. 28!  

### Turn 867 · 06:17:14

The Liepard fainted, so that place is used up. I'll heal the three hurt team members and open the save screen before riding on.

```python
r=use_item("Super Potion",["Ember","Talon","Acorn"])
print(r.get("used"),r.get("reason"))
press("X")
wait(20)
press("R")
wait(45)
```

> Make your way through the Wild Area to reach Hammerlocke!  
> A spray-type medicine for treating wounds. It can be used to restore 20 HP to a single Pokémon.  
> A medicine that can be used to revive a single Pokémon that has fainted. It also restores half of the Pokémon’s max HP.  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> Which Pokémon will you use it on?  

### Turn 868 · 06:17:55

Save here, then follow the dirt path ahead.

```python
press("A")
wait(120)
print(screen().get("text"))
for i in range(4):
    s=stick(0,1,60)
    print(s.get("pos"),s.get("place"),s.get("text"))
    if s.get("text"): break
film(240)
```

> Now saving your Pokémon adventure... Don’t turn off the power.  
> You saved your progress!  

### Turn 869 · 06:18:10

Good progress; I'll keep riding ahead along the path, just right of the tall grass.

```python
for i in range(5):
    s=stick(0.12 if i==0 else 0,1,60)
    print(s.get("pos"),s.get("place"),s.get("text"))
    if s.get("text"): break
film(300)
```

> You encountered a wild Dwebble!  

### Turn 870 · 06:18:28

A wild Dwebble in the grass; this zone is most likely still North Lake Miloch, already used, so I'll check the command screen and run.

```python
r=battle_wait()
print(r.get("outcome"),r.get("state",{}).get("text"))
t=[x[0] for x in screen().get("text",[])]
print(t)
if "Run" in t:
    print(pick("Run"))
    print(battle_wait())
```

> I know you can do it!  
> The sunlight is harsh!  
> You got away safely!  

### Turn 871 · 06:18:39

Got away. I'll ride right around the grass toward the path.

```python
wait(40)
for i in range(3):
    s=stick(0.5 if i==0 else 0.1,0.9,50)
    print(s.get("pos"),s.get("place"),s.get("text"))
    if s.get("text"): break
film(200)
```

> You encountered a wild Dwebble!  
> I know you can do it!  

### Turn 872 · 06:18:49

The Dwebble chased me again; run, then ride right and away from it at once.

```python
r=battle_wait()
t=[x[0] for x in screen().get("text",[])]
print(t)
if "Run" in t:
    pick("Run")
    q=battle_wait(); print(q.get("outcome"))
    if q.get("outcome")=="field":
        for k in range(5):
            wait(8)
            if screen().get("pos",[0])[0]: break
        for i in range(3):
            s=stick(1 if i==0 else 0.2,0.3 if i==0 else 0.95,45)
            print(s.get("pos"),s.get("place"),s.get("text"))
            if s.get("text"): break
film(200)
```

> The sunlight is harsh!  
> You got away safely!  

### Turn 873 · 06:19:06

I'm heading south here, but Hammerlocke is north, and the brick gate I passed was on the north side. I'll ride back toward it and look.

```python
print(screen().get("candidates",[])[:20])
r=go(57500,84500)
print(r)
r=walk("north",distance=1500,center=True)
print(r.get("outcome"),r.get("pos"))
print(screen().get("candidates",[])[:30])
film()
```

### Turn 874 · 06:19:16

Galarian Linoone is Dark/Normal, 4× weak to Double Kick, so it's quick safe Exp for Ember if the level is reasonable.

```python
r=battle_wait()
t=[x[0] for x in screen().get("text",[])]
print(t)
lv=int(t[t.index("Lv.")+1]) if "Lv." in t else 99
if "Run" in t:
    if "Linoone" in t and lv<=33:
        m=move("Double Kick"); print(m.get("outcome"))
    else:
        pick("Run"); print(battle_wait().get("outcome"))
```

> You encountered a very strong-looking Skuntank!  
> I know you can do it!  
> The sunlight is harsh!  
> You couldn’t get away!  
> The wild Skuntank used Toxic!  
> Ember was badly poisoned!  
> Ember was hurt by poison!  

### Turn 875 · 06:19:46

Skuntank Lv36 is too strong; I'll try running again.

```python
pick("Run")
r=battle_wait()
print(r.get("outcome"))
print([x[0] for x in screen().get("text",[])])
```

> You got away safely!  

### Turn 876 · 06:19:55

Away. Ride west quickly, back to where the brick gate stood.

```python
r=go(58500,85500); print(r.get("outcome"),screen().get("pos"))
if not screen().get("text"):
    r=go(57500,84000); print(r.get("outcome"),screen().get("pos"))
if not screen().get("text"):
    r=walk("north",distance=1500,center=True); print(r.get("outcome"),screen().get("pos"))
film()
```

### Turn 877 · 06:20:04

Another encounter; run, then ride west on the south side of the grass where the path is.

```python
r=battle_wait()
t=[x[0] for x in screen().get("text",[])]
print(t)
if "Run" in t:
    pick("Run"); q=battle_wait(); print(q.get("outcome"))
    if q.get("outcome")=="field":
        for k in range(6):
            wait(8)
            if screen().get("pos",[0])[0]: break
        w=walk_path([[63800,90200],[61500,90000],[58000,88300],[55500,86300]],tol=250,skip=True)
        print(w.get("outcome"),screen().get("pos"))
film(240)
```

> You encountered a wild Stufful!  
> I know you can do it!  
> The sunlight is harsh!  
> You got away safely!  

### Turn 878 · 06:20:26

I can see a brick tower behind the trees to the north. I'll circle the right end of the grass and head for it.

```python
w=walk_path([[65300,89300],[65600,87800],[65000,86500],[63500,85800]],tol=250,skip=True)
print(w.get("outcome"),w.get("waypoints"),screen().get("pos"))
print(walk("north",distance=1500,center=True))
film(240)
```

### Turn 879 · 06:20:50

Good: the way goes along the river and under the big bridge to the north. I'll skirt the grass on the right and keep on.

```python
for d in [(0.9,0.4,30),(0.35,0.9,45),(0,1,45)]:
    s=stick(*d)
    print(s.get("pos"),s.get("place"),s.get("text"))
    if s.get("text"): break
film(150)
```

### Turn 880 · 06:20:59

Water and the bridge pier block this side. One look at the Town Map to get the route right.

```python
press("X"); wait(20)
press("DOWN"); wait(5)
print(screen().get("cursor"))
press("LEFT"); wait(5)
c=screen().get("cursor"); print(c)
```

> Make your way through the Wild Area to reach Hammerlocke!  

### Turn 881 · 06:21:06

```python
press("PLUS"); wait(75)
film(20)
```

> Make your way through the Wild Area to reach Hammerlocke!  
> Dynamax Pokémon spotted in the Wild Area!  

### Turn 882 · 06:21:18

The map shows a wooden bridge over the river just north-west of me. I'll back out and ride west along the bank to it.

```python
press("B"); wait(40)
press("B"); wait(30)
if screen().get("text"): press("B"); wait(30)
w=walk_path([[63600,84700],[61500,84500],[60500,83800]],tol=250,skip=True)
print(w)
if not screen().get("text"):
    print(walk("north",distance=1200,center=True))
film(200)
```

> Make your way through the Wild Area to reach Hammerlocke!  

### Turn 883 · 06:21:33

The far bank opens up to the left, so the bridge is further west. I'll go around the south side of the grass and west.

```python
w=walk_path([[63500,85000],[61000,85900],[58500,85500],[57000,84300]],tol=300,skip=True)
print(w)
if not screen().get("text"):
    print(walk("north",distance=1000,center=True))
film(300)
```

### Turn 884 · 06:21:42

The alerts keep stopping me early; I'll loop toward the western waypoints and only stop for battles.

```python
pts=[[62500,86000],[60000,86000],[58000,85200],[57000,84000]]
i=0
for n in range(14):
    r=go(*pts[i]); s=screen(); p=s.get("pos",[0,0,0])
    print(i,r.get("outcome"),p)
    if s.get("text") or not p[0]: break
    if r.get("outcome") in("arrived","partway","no path") or math.hypot(p[0]-pts[i][0],p[2]-pts[i][1])<400:
        i+=1
        if i==len(pts): break
if screen().get("pos",[0])[0]: print(walk("north",distance=300,center=True).get("outcome"))
film(300)
```

### Turn 885 · 06:21:54

The wooden bridge is visible to the north-west. Run from this one, then take the bare ground south of the grass.

```python
r=battle_wait()
t=[x[0] for x in screen().get("text",[])]
print(t)
for k in range(2):
    if "Run" in [x[0] for x in screen().get("text",[])]:
        pick("Run"); q=battle_wait(); print(q.get("outcome"))
for k in range(8):
    if screen().get("pos",[0])[0]: break
    wait(8)
pts=[[61200,87900],[58500,87600],[56000,86000],[55500,84500]]
i=0
for n in range(14):
    if not screen().get("pos",[0])[0]: break
    r=go(*pts[i]); s=screen(); p=s.get("pos",[0,0,0])
    print(i,r.get("outcome"),p)
    if s.get("text") or not p[0]: break
    if r.get("outcome") in("arrived","partway","no path") or math.hypot(p[0]-pts[i][0],p[2]-pts[i][1])<400:
        i+=1
        if i==len(pts): break
if screen().get("pos",[0])[0]: print(walk("north",distance=300,center=True).get("outcome"))
film(300)
```

> You encountered a wild Baltoy!  
> I know you can do it!  
> The sunlight is harsh!  
> You got away safely!  

### Turn 886 · 06:22:23

```python
r=battle_wait()
t=[x[0] for x in screen().get("text",[])]
print(t)
lv=int(t[t.index("Lv.")+1]) if "Lv." in t else 99
if "Run" in t:
    if "Linoone" in t and lv<=33:
        m=move("Double Kick"); print(m.get("outcome"))
    else:
        pick("Run"); q=battle_wait(); print(q.get("outcome"),[x[0] for x in screen().get("text",[])])
if screen().get("pos",[0])[0]:
    wait(20)
    print(walk("north",distance=1500,center=True))
film(60)
```

> You encountered a wild Stunky!  
> I know you can do it!  
> The sunlight is harsh!  
> You got away safely!  

### Turn 887 · 06:22:44

Dwebble again. Run, then ride straight at the bridge, running from anything that jumps in.

```python
def esc():
    q=battle_wait()
    for k in range(3):
        t=[x[0] for x in screen().get("text",[])]
        if "Run" not in t: break
        hp=[a for a in t if "/" in a]; print(t[:3],hp)
        if hp and int(hp[0].split("/")[0])<45: return False
        pick("Run"); q=battle_wait()
    for k in range(8):
        if screen().get("pos",[0])[0]: return True
        wait(8)
    return False
ok=True
n=0
while ok and n<8:
    n+=1
    s=screen()
    if not s.get("pos",[0])[0]:
        ok=esc(); continue
    r=go(57700,82300); p=screen().get("pos",[0,0,0]); print(r.get("outcome"),p)
    if p[0] and (r.get("outcome") in ("arrived","partway","no path") or math.hypot(p[0]-57700,p[2]-82300)<500): break
if screen().get("pos",[0])[0]: stick(0,1,2)
film(300)
```

> You encountered a wild Dwebble!  
> I know you can do it!  
> The sunlight is harsh!  
> You got away safely!  

### Turn 888 · 06:22:58

The bridge is just to the left. Ride west along the bank to its near end, then north over it.

```python
for i in range(4):
    r=go(54600,83300); p=screen().get("pos",[0,0,0]); print(r.get("outcome"),p)
    if not p[0] or r.get("outcome") in("arrived","partway","no path"): break
if screen().get("pos",[0])[0]:
    print(walk("north",distance=400,center=True))
film(240)
```

### Turn 889 · 06:23:10

```python
def esc():
    q=battle_wait()
    for k in range(3):
        t=[x[0] for x in screen().get("text",[])]
        if "Run" not in t: break
        hp=[a for a in t if "/" in a]; print(t[:3],hp)
        if hp and int(hp[0].split("/")[0])<45: return False
        pick("Run"); q=battle_wait()
    for k in range(8):
        if screen().get("pos",[0])[0]: return True
        wait(8)
    return False
n=0
G=(53300,82300)
while n<8:
    n+=1
    if not screen().get("pos",[0])[0]:
        if not esc(): break
        continue
    r=go(*G); p=screen().get("pos",[0,0,0]); print(r.get("outcome"),p)
    if p[0] and (r.get("outcome") in ("arrived","partway","no path") or math.hypot(p[0]-G[0],p[2]-G[1])<500): break
if screen().get("pos",[0])[0]: print(walk("north",distance=300,center=True).get("outcome"))
film(300)
```

> You encountered a wild Stunky!  
> I know you can do it!  
> The sunlight is harsh!  
> You got away safely!  

### Turn 890 · 06:23:24

The bridge stairs are right there; ride to their foot and then up and across.

```python
r=follow(220,250,85,122)
print(r)
print(screen().get("candidates",[])[:15])
film(100)
```

### Turn 891 · 06:23:36

On the bridge, which runs north (to the right). Ride across and keep going.

```python
for g in [(51800,79000),(51800,76000),(52500,72500)]:
    for i in range(3):
        r=go(*g); p=screen().get("pos",[0,0,0]); print(g,r.get("outcome"),r.get("why"),p,screen().get("place"))
        if not p[0] or r.get("outcome") in("arrived","partway","no path"): break
    if not screen().get("pos",[0])[0]: break
if screen().get("pos",[0])[0]: print(walk("north",distance=300,center=True).get("outcome"))
film(300)
```

### Turn 892 · 06:23:58

The rail is ahead and the bridge runs to my right; push right.

```python
for d in [(1,0,60),(1,0,60)]:
    s=stick(*d); print(s.get("pos"),s.get("place"))
film(130)
```

### Turn 893 · 06:24:12

Across into Motostoke Riverbank, a new place. Something blue stands beyond the steps; I'll go to the bridge's end and look before touching it.

```python
s=stick(0.0,1,22); print(s.get("pos"),s.get("place"),s.get("text"))
print(screen().get("candidates"))
film(40)
```

### Turn 894 · 06:24:20

A Snorlax sits there: very bulky, probably above my catch limit, and dangerous. I'll ride past it on the right and carry on north.

```python
s=stick(0.75,0.65,35); print(s.get("pos"),s.get("text"))
for g in [(53800,75500),(53500,71500)]:
    for i in range(4):
        if not screen().get("pos",[0])[0]: break
        r=go(*g); p=screen().get("pos",[0,0,0]); print(g,r.get("outcome"),r.get("why"),p,screen().get("place"))
        if not p[0] or r.get("outcome") in("arrived","partway","no path"): break
film(300)
```

### Turn 895 · 06:25:06

Sawk would be a strong team member and most of its moves are Fighting-type, so I'll switch to Wick, who is immune to those, and burn it before throwing balls.

```python
print(pick("Pokémon").get("outcome"))
wait(35)
ok=False
for i in range(7):
    s=screen()
    c=s.get("cursor")
    if c and "Wick" in str(c[0]):
        ok=True
        break
    press("DOWN")
    wait(8)
print(ok, screen().get("cursor"))
if ok:
    press("A")
    wait(20)
    print(pick("Swap Pokémon").get("outcome"))
    r=battle_wait()
    s=screen()
    t=str(s.get("text"))
    print(t)
    if "Wick" in t and "Fight" in t:
        move("Will-O-Wisp")
```

> Powers up Fire-type moves when the Pokémon’s HP is low.  
> Boosts the Pokémon’s Speed stat in harsh sunlight.  
> Keen eyes prevent other Pokémon from lowering this Pokémon’s accuracy.  
> Contact with the Pokémon may burn the attacker.  
> Ember, switch out!  
> The wild Sawk used Quick Guard!  
> The wild Sawk used Low Sweep!  
> Wick used Will-O-Wisp!  
> The wild Sawk was burned!  
> The wild Sawk was hurt by its burn!  

### Turn 896 · 06:26:04

Wick is untouched, and by my estimate a doubled Hex should take about half its HP without a knockout, so I'll use Hex and then throw the first ball.

```python
r=move("Hex")
s=screen()
hp=(s.get("hp_bar_percent") or {}).get("opponent")
print(hp, s.get("text"))
if hp and hp<60 and "Fight" in str(s.get("text")):
    b=use_item("Dusk Ball",None)
    print(b.get("outcome"),b.get("messages"))
```

> The wild Sawk used Double Kick!  
> The wild Sawk was hurt by its burn!  
> A spray-type medicine for treating wounds. It can be used to restore 20 HP to a single Pokémon.  
> A device for catching wild Pokémon. It’s thrown like a ball at a Pokémon, comfortably encapsulating its target.  
> A remedial Poké Ball that restores the HP of a Pokémon caught with it and eliminates any status conditions.  
> A somewhat different Poké Ball that makes it easier to catch wild Pokémon at night or in dark places such as caves.  
> You used a Dusk Ball.  
> It was so close, too!  
> The wild Sawk used Low Sweep!  

### Turn 897 · 06:26:52

Wick takes no damage from it, so I'll keep throwing Poké Balls while the burn leaves it enough HP.

```python
for i in range(6):
    s=screen()
    hp=(s.get("hp_bar_percent") or {}).get("opponent")
    own=(s.get("hp_bar_percent") or {}).get("own")
    print(i,hp,own)
    if not ("Fight" in str(s.get("text"))) or not hp or hp<6.5 or own<60: break
    b=use_item("Poké Ball",None)
    print(b.get("outcome"))
    if b.get("outcome")!="commands": break
```

> A somewhat rare Poké Ball that was made as a commemorative item used to celebrate an event of some sort.  
> A remedial Poké Ball that restores the HP of a Pokémon caught with it and eliminates any status conditions.  
> A device for catching wild Pokémon. It’s thrown like a ball at a Pokémon, comfortably encapsulating its target.  
> You used a Poké Ball.  
> The Pokémon broke free!  
> The wild Sawk used Low Sweep!  
> The wild Sawk was hurt by its burn!  
> It appeared to be caught!  
> The wild Sawk used Double Kick!  
> The wild Sawk used Quick Guard!  

### Turn 898 · 06:28:58

The burn leaves time for two more throws, so I'll use both.

```python
for name in ["Poké Ball","Heal Ball"]:
    s=screen()
    hp=(s.get("hp_bar_percent") or {}).get("opponent")
    print(name,hp)
    if not ("Fight" in str(s.get("text"))) or not hp: break
    b=use_item(name,None)
    print(b.get("outcome"))
    if b.get("outcome")!="commands": break
```

> A device for catching wild Pokémon. It’s thrown like a ball at a Pokémon, comfortably encapsulating its target.  
> You used a Poké Ball.  
> The Pokémon broke free!  
> The wild Sawk used Double Kick!  
> The wild Sawk was hurt by its burn!  
> A remedial Poké Ball that restores the HP of a Pokémon caught with it and eliminates any status conditions.  
> You used a Heal Ball.  
> Sawk was caught!  
> Your Pokémon gained Exp. Points!  
> Acorn grew to Lv. 28!  
> Sage grew to Lv. 27!  
> Truffle grew to Lv. 25!  
> If you see a Sawk training in the mountains in its single-minded pursuit of strength, it’s best to quietly pass by.  

### Turn 899 · 06:30:17

Caught it with the last safe ball. I'll name it Dojo and give it Truffle's place in the party.

```python
press("A")
wait(40)
print(screen().get("text"))
print(pick("Yes").get("outcome"))
wait(20)
print(type_name("Dojo"))
wait(40)
s=screen(); print(s.get("text"), s.get("cursor"))
r=pick("Add to your party"); print(r.get("outcome"))
wait(20)
print(advance())
wait(30)
for i in range(7):
    s=screen(); c=s.get("cursor")
    if c and "Truffle" in str(c[0]): break
    press("DOWN"); wait(8)
s=screen(); print(s.get("cursor"), s.get("text"))
```

> If you see a Sawk training in the mountains in its single-minded pursuit of strength, it’s best to quietly pass by.  
> Where do you want to send Dojo to?  
> Please select a Pokémon to swap from your party.  

### Turn 900 · 06:30:55

I'll swap Truffle into the Box, then ride on north once the field is back.

```python
press("A")
print(advance())
for i in range(8):
    s=screen()
    if s.get("pos") and s["pos"][0]!=0 and not s.get("text"): break
    if s.get("next_page"): advance()
    wait(20)
s=screen(); print(s.get("pos"), s.get("text"), s.get("place"))
if s.get("pos") and s["pos"][0]!=0 and not s.get("text"):
    wait(20)
    for i in range(6):
        r=go(53600,68000)
        s=screen()
        print(r.get("outcome"), s.get("pos"), s.get("place"))
        if not s.get("pos") or s["pos"][0]==0 or r.get("outcome") in ("arrived","no path"): break
film()
```

> and Truffle will be sent to a Box.  

### Turn 901 · 06:31:14

This is a Purrloin and not worth the balls, so I'll run and keep riding north.

```python
battle_wait()
s=screen(); print(s.get("text"))
if "Run" in str(s.get("text")):
    pick("Run"); battle_wait(); wait(30)
for i in range(6):
    s=screen()
    if s.get("pos") and s["pos"][0]!=0: break
    wait(20)
if s.get("pos") and s["pos"][0]!=0:
    for i in range(8):
        r=go(53600,62000)
        s=screen()
        print(r.get("outcome"), s.get("pos"), s.get("place"), s.get("text"))
        if not s.get("pos") or s["pos"][0]==0 or r.get("outcome") in ("arrived","no path"): break
film()
```

> You encountered a wild Purrloin!  
> I know you can do it!  
> You got away safely!  

### Turn 902 · 06:31:33

A pond blocks the way due north, so I'll ride up to its near side and check which way goes round.

```python
for t in [(53600,67500),(51500,66000)]:
    for i in range(5):
        r=go(*t)
        s=screen()
        print(t,r.get("outcome"),r.get("why"),r.get("nearest"),r.get("left"), s.get("pos"), s.get("place"), s.get("text"))
        if not s.get("pos") or s["pos"][0]==0 or r.get("outcome") in ("arrived","no path","partway"): break
    if not s.get("pos") or s["pos"][0]==0: break
s=screen()
print(s.get("candidates"))
print(s.get("blocked"))
print(s.get("exits"))
film()
```

> You encountered a wild Koffing!  
> I know you can do it!  

### Turn 903 · 06:31:41

I'll run from Koffing and head on along the pond's left side.

```python
battle_wait()
s=screen()
if "Run" in str(s.get("text")):
    pick("Run"); battle_wait(); wait(30)
for i in range(6):
    s=screen()
    if s.get("pos") and s["pos"][0]!=0: break
    wait(20)
dead=False
if s.get("pos") and s["pos"][0]!=0:
    for t in [(53000,68200),(51000,66500)]:
        for i in range(5):
            r=go(*t)
            s=screen()
            print(t,r.get("outcome"),r.get("why"),r.get("nearest"),r.get("left"), s.get("pos"), s.get("place"), s.get("text"))
            if not s.get("pos") or s["pos"][0]==0: dead=True; break
            if r.get("outcome") in ("arrived","no path","partway"): break
        if dead: break
s=screen()
print(s.get("candidates"))
print(s.get("blocked"))
film()
```

> You got away safely!  

### Turn 904 · 06:32:06

I'm in Bridge Field now, so I'll ride round the pond's left side and watch for a good first encounter.

```python
wait(30)
stopped=False
for t in [(51200,66500),(51000,63500),(51800,60500)]:
    for i in range(7):
        r=go(*t)
        s=screen()
        print(t,r.get("outcome"),r.get("why"),r.get("nearest"),r.get("left"), s.get("pos"))
        if not s.get("pos") or s["pos"][0]==0: stopped=True; break
        if r.get("outcome") in ("arrived","no path","partway"): break
        wait(10)
    if stopped: break
print(screen().get("text"))
film()
```

### Turn 905 · 06:32:32

The way is clear, so I'll make a long run north toward Hammerlocke Hills.

```python
stopped=False
for t in [(51800,56000),(51800,51000),(51800,46000)]:
    for i in range(7):
        r=go(*t)
        s=screen()
        print(t,r.get("outcome"),r.get("why"),r.get("nearest"),r.get("left"), s.get("pos"), s.get("text"))
        if not s.get("pos") or s["pos"][0]==0: stopped=True; break
        if r.get("outcome") in ("arrived","no path","partway"): break
        wait(10)
    if stopped: break
film()
```

### Turn 906 · 06:32:45

A first encounter in Bridge Field; I'll see what it is before deciding.

```python
print(battle_wait().get("outcome"))
print(screen().get("text"))
```

> You encountered a wild Cutiefly!  
> I know you can do it!  

### Turn 907 · 06:33:00

Cutiefly Lv29 is an excellent find: it evolves at its next level-up and resists Fighting twice over. I'll chip it with Quick Attack, which can't knock it out, and then throw a ball.

```python
r=move("Quick Attack")
s=screen(); h=s.get("hp_bar_percent") or {}
print(h, s.get("text"))
if "Fight" in str(s.get("text")) and h.get("opponent",0)>62 and h.get("own",0)>60:
    move("Quick Attack")
    s=screen(); h=s.get("hp_bar_percent") or {}
    print(h)
if "Fight" in str(s.get("text")) and h.get("own",0)>45 and h.get("opponent",0)>0:
    b=use_item("Poké Ball",None); print(b.get("outcome"))
```

> Ember used Quick Attack!  
> The wild Cutiefly used Struggle Bug!  
> It’s not very effective...  
> Ember’s Sp. Atk fell!  
> Ember was hurt by poison!  
> The wild Cutiefly used Draining Kiss!  
> Ember had its energy drained!  
> A spray-type medicine for treating wounds. It can be used to restore 20 HP to a single Pokémon.  
> A device for catching wild Pokémon. It’s thrown like a ball at a Pokémon, comfortably encapsulating its target.  
> You used a Poké Ball.  
> It appeared to be caught!  

### Turn 908 · 06:34:25

Poison makes it unsafe to keep Ember in, so Wick comes in. It resists both of Cutiefly's attacks and can burn it.

```python
print(pick("Pokémon").get("outcome"))
wait(35)
ok=False
for i in range(7):
    c=screen().get("cursor")
    if c and "Wick" in str(c[0]):
        ok=True; break
    press("DOWN"); wait(8)
if ok:
    press("A"); wait(20)
    print(pick("Swap Pokémon").get("outcome"))
    battle_wait()
    s=screen(); t=str(s.get("text")); print(s.get("hp_bar_percent"),t)
    if "Wick" in t and "Fight" in t:
        r=move("Will-O-Wisp"); s=screen(); h=s.get("hp_bar_percent") or {}
        print(h, s.get("text"))
        if "Fight" in str(s.get("text")) and h.get("own",0)>50:
            b=use_item("Poké Ball",None); print(b.get("outcome"))
```

> Powers up Fire-type moves when the Pokémon’s HP is low.  
> Boosts the Pokémon’s Speed stat in harsh sunlight.  
> Keen eyes prevent other Pokémon from lowering this Pokémon’s accuracy.  
> Contact with the Pokémon may burn the attacker.  
> You’re in charge, Wick!  
> The wild Cutiefly used Draining Kiss!  
> It’s not very effective...  
> Wick had its energy drained!  
> The wild Cutiefly used Stun Spore!  
> Wick is paralyzed!  
> It may be unable to move!  
> A device for catching wild Pokémon. It’s thrown like a ball at a Pokémon, comfortably encapsulating its target.  
> You used a Poké Ball.  
> The Pokémon broke free!  
> The wild Cutiefly used Struggle Bug!  
> Wick’s Sp. Atk fell!  

### Turn 909 · 06:35:53

There are five balls left. I'll try one more burn, since it helps catching, and then throw while Wick is healthy.

```python
move("Will-O-Wisp")
for name in ["Poké Ball","Poké Ball","Premier Ball","Heal Ball"]:
    s=screen(); h=s.get("hp_bar_percent") or {}
    print(name,h)
    if "Fight" not in str(s.get("text")) or h.get("own",0)<35 or h.get("opponent",0)<7: break
    b=use_item(name,None); print(b.get("outcome"),b.get("reason"))
    if b.get("outcome")!="commands": break
```

> The wild Cutiefly used Sweet Scent!  
> Wick’s evasiveness harshly fell!  
> Wick used Will-O-Wisp!  
> The wild Cutiefly avoided the attack!  
> A device for catching wild Pokémon. It’s thrown like a ball at a Pokémon, comfortably encapsulating its target.  
> You used a Poké Ball.  
> The wild Cutiefly used Draining Kiss!  
> It’s not very effective...  
> Wick had its energy drained!  
> The Pokémon broke free!  
> A remedial Poké Ball that restores the HP of a Pokémon caught with it and eliminates any status conditions.  
> A somewhat rare Poké Ball that was made as a commemorative item used to celebrate an event of some sort.  
> You used a Premier Ball.  
> The wild Cutiefly used Struggle Bug!  
> Wick’s Sp. Atk fell!  
> You used a Heal Ball.  

### Turn 910 · 06:38:11

There's one Heal Ball left, so it has to count. Wick can safely take one more hit (about 11, or 16 on a critical) while trying the burn.

```python
move("Will-O-Wisp")
s=screen(); print(s.get("hp_bar_percent"), s.get("text"))
```

> The wild Cutiefly used Struggle Bug!  
> It’s not very effective...  
> Wick’s Sp. Atk fell!  
> Wick is paralyzed!  

### Turn 911 · 06:38:33

Wick could now fall to a critical hit, so Sage comes in. One Extrasensory should bring Cutiefly to about 40%.

```python
print(pick("Pokémon").get("outcome"))
wait(35)
ok=False
for i in range(7):
    c=screen().get("cursor")
    if c and "Sage" in str(c[0]):
        ok=True; break
    press("DOWN"); wait(8)
if ok:
    press("A"); wait(20)
    print(pick("Swap Pokémon").get("outcome"))
    battle_wait()
    s=screen(); print(s.get("hp_bar_percent"),s.get("text"))
```

> Contact with the Pokémon may burn the attacker.  
> Boosts the Pokémon’s Speed stat in harsh sunlight.  
> Keen eyes prevent other Pokémon from lowering this Pokémon’s accuracy.  
> Wick, switch out!  
> The wild Cutiefly used Sweet Scent!  
> Sage’s evasiveness harshly fell!  

### Turn 912 · 06:39:06

Sage is at full HP, so Extrasensory now.

```python
move("Extrasensory")
s=screen(); print(s.get("hp_bar_percent"), s.get("text"))
```

> The wild Cutiefly used Stun Spore!  
> Sage is paralyzed!  
> It may be unable to move!  
> Sage used Extrasensory!  

### Turn 913 · 06:39:27

Sage is paralyzed and Cutiefly is at 41%, which is ideal: Psycho Shift passes the paralysis over, and then I'll throw the last ball.

```python
r=move("Psycho Shift")
s=screen(); h=s.get("hp_bar_percent") or {}
t=str(r)
print(h, r.get("outcome"), s.get("text"))
print(len(t), "status onto" in t, "moved its" in t, t[:600])
```

> The wild Cutiefly used Struggle Bug!  
> It’s not very effective...  
> Sage’s Sp. Atk fell!  
> Sage used Psycho Shift!  
> The wild Cutiefly is paralyzed!  
> It may be unable to move!  
> Sage was cured of paralysis!  

### Turn 914 · 06:39:57

Cutiefly is paralyzed at 41%, about an 85% chance by my reckoning, so I'll throw the last Heal Ball.

```python
b=use_item("Heal Ball",None); print(b.get("outcome"),b.get("messages"))
s=screen(); print(s.get("text"))
```

> A remedial Poké Ball that restores the HP of a Pokémon caught with it and eliminates any status conditions.  
> You used a Heal Ball.  
> The Pokémon broke free!  
> The wild Cutiefly is paralyzed!  

### Turn 915 · 06:40:19

That was the last ball and it broke free, so Bridge Field's chance is gone. I'll at least take the experience with Air Slash.

```python
r=move("Air Slash")
print(r.get("outcome"))
s=screen(); print(s.get("text"), s.get("pos"), s.get("hp_bar_percent"))
```

> Sage used Air Slash!  
> It’s super effective!  
> The wild Cutiefly fainted!  
> Your Pokémon gained Exp. Points!  

### Turn 916 · 06:41:12

Ember is low and badly poisoned, so I'll run from this Cutiefly, heal Ember and Wick, put healthy Talon in front, and keep riding north.

```python
r = pick("Run")
print(r.get("outcome"))
b = battle_wait()
wait(30)
s = screen()
print(b.get("outcome"), s.get("pos"), s.get("text"))
p = s.get("pos") or [0,0,0]
if p[0] != 0 and not s.get("text"):
    u = use_item("Super Potion", ["Ember", "Wick"])
    print(u.get("used"), u.get("reason"))
    w = swap("Ember", "Talon")
    print(w.get("order"), w.get("reason"))
    for i in range(4):
        g = go(51800, 56000)
        s = screen()
        p = s.get("pos") or [0,0,0]
        print(g.get("outcome"), p, s.get("text"))
        if p[0] == 0 or s.get("text") or g.get("outcome") in ("arrived", "no path"):
            break
```

> You got away safely!  
> Make your way through the Wild Area to reach Hammerlocke!  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> Which Pokémon will you use it on?  
> Which Pokémon do you want to swap with?  

### Turn 917 · 06:42:17

Everyone is healed and Hammerlocke's lights are visible to the northwest, so I'll ride on north past the tree and between the bridge pillars.

```python
def ride(x,z,n=5):
    for i in range(n):
        g = go(x,z)
        s = screen()
        p = s.get("pos") or [0,0,0]
        print((x,z), g.get("outcome"), g.get("why"), g.get("nearest"), p, s.get("text"))
        if p[0]==0 or s.get("text"):
            return "stop"
        if g.get("outcome") in ("arrived","no path","partway"):
            return g.get("outcome")
    return "loop"
for t in [(51800,51000),(51800,46000),(51000,41000)]:
    if ride(*t) != "arrived":
        break
film()
```

### Turn 918 · 06:42:31

We've entered Stony Wilderness with the castle straight ahead, so I'll keep riding north along the open path left of the tall grass.

```python
def ride(x,z,n=7):
    for i in range(n):
        g = go(x,z)
        s = screen()
        p = s.get("pos") or [0,0,0]
        t = [q[0] for q in (s.get("text") or [])]
        print((x,z), g.get("outcome"), g.get("why"), g.get("nearest"), p, t)
        if p[0]==0 or (t and "Wild Area" not in t):
            return "stop"
        if g.get("outcome") in ("arrived","no path","partway"):
            return g.get("outcome")
    return "loop"
for t in [(51000,49500),(50800,45000),(50800,40500),(50800,36000)]:
    if ride(*t) != "arrived":
        break
film()
```

### Turn 919 · 06:43:04

I'm not sure which side the Hammerlocke entrance is on from Dusty Bowl, so I'll check the Town Map once before riding any further through this high-level zone.

```python
press("X")
wait(25)
press("PLUS")
wait(60)
s = screen()
print(s.get("text"), s.get("cursor"), s.get("place"))
film()
```

> Make your way through the Wild Area to reach Hammerlocke!  

### Turn 920 · 06:43:21

The flag is due north of the bowl, but Dusty Bowl is sunken, and I remember the hills to Hammerlocke rising on its east side. I'll close the map and ride around that way.

```python
press("B"); wait(40)
s = screen()
if s.get("text"):
    press("B"); wait(40)
def ride(x,z,n=7):
    for i in range(n):
        g = go(x,z)
        s = screen()
        p = s.get("pos") or [0,0,0]
        t = [q[0] for q in (s.get("text") or [])]
        print((x,z), g.get("outcome"), g.get("why"), g.get("nearest"), p, t)
        if p[0]==0 or (t and "Wild Area" not in t):
            return "stop"
        if t: wait(40)
        if g.get("outcome") in ("arrived","no path","partway"):
            return g.get("outcome")
    return "loop"
for t in [(50500,44000),(55500,45500),(60500,45000)]:
    if ride(*t) == "stop":
        break
film()
```

> Make your way through the Wild Area to reach Hammerlocke!  

### Turn 921 · 06:43:33

A Scraggy walked into us; Talon's Pluck is super effective on it, but I want to see its level before deciding to fight.

```python
b = battle_wait()
s = b["state"]
print(b.get("outcome"), s.get("text"), s.get("hp_bar_percent"))
```

> You encountered a very strong-looking Scraggy!  
> I know you can do it!  

### Turn 922 · 06:43:41

Level 43 can't be caught and its Crunch could knock Talon out in one hit, so I'm running at once.

```python
r = pick("Run")
b = battle_wait()
wait(30)
s = screen()
print(b.get("outcome"), s.get("pos"), s.get("text"), s.get("hp_bar_percent"))
if s.get("text") and any(q[0]=="Run" for q in s["text"]):
    if (s.get("hp_bar_percent") or {}).get("own",0) > 60:
        pick("Run"); b = battle_wait(); wait(30); s = screen()
        print(b.get("outcome"), s.get("pos"), s.get("text"))
def ride(x,z,n=7):
    for i in range(n):
        g = go(x,z)
        s = screen()
        p = s.get("pos") or [0,0,0]
        t = [q[0] for q in (s.get("text") or [])]
        print((x,z), g.get("outcome"), g.get("why"), g.get("nearest"), p, t)
        if p[0]==0 or (t and "Wild Area" not in t):
            return "stop"
        if t: wait(40)
        if g.get("outcome") in ("arrived","no path","partway"):
            return g.get("outcome")
    return "loop"
if (s.get("pos") or [0])[0] != 0 and not s.get("text"):
    for t in [(50500,44000),(55500,45500),(60500,45000)]:
        if ride(*t) == "stop":
            break
film()
```

> You got away safely!  

### Turn 923 · 06:44:10

A Rhydon rammed us and is surely far stronger, with Rock moves that would crush Talon, so I'm fleeing immediately; Talon should outspeed it.

```python
b = battle_wait()
s = b["state"]
print(b.get("outcome"), s.get("text"))
r = pick("Run")
b = battle_wait()
wait(30)
s = screen()
print(b.get("outcome"), s.get("pos"), s.get("text"), s.get("hp_bar_percent"), s.get("candidates"))
film(60)
```

> You encountered a very strong-looking Rhydon!  
> I know you can do it!  
> You got away safely!  

### Turn 924 · 06:44:27

Got away cleanly. Now I'll ride east across Stony Wilderness toward the slope up to Hammerlocke Hills.

```python
def ride(x,z,n=7):
    for i in range(n):
        g = go(x,z)
        s = screen()
        p = s.get("pos") or [0,0,0]
        t = [q[0] for q in (s.get("text") or [])]
        print((x,z), g.get("outcome"), g.get("why"), g.get("nearest"), p, t)
        if p[0]==0 or (t and "Wild Area" not in t):
            return "stop"
        if t: wait(40)
        if g.get("outcome") in ("arrived","no path","partway"):
            return g.get("outcome")
    return "loop"
for t in [(52000,46000),(56000,46000),(60500,45000)]:
    if ride(*t) != "arrived":
        break
film()
```

### Turn 925 · 06:44:47

A Dewpider in the rain would hit very hard with boosted Water moves, so I'll run from this too and then follow the open ground east toward the signpost.

```python
b = battle_wait()
s = b["state"]
print(b.get("outcome"), s.get("text"))
r = pick("Run")
b = battle_wait()
wait(30)
s = screen()
print(b.get("outcome"), s.get("pos"), s.get("text"), s.get("hp_bar_percent"))
def ride(x,z,n=7):
    for i in range(n):
        g = go(x,z)
        s = screen()
        p = s.get("pos") or [0,0,0]
        t = [q[0] for q in (s.get("text") or [])]
        print((x,z), g.get("outcome"), g.get("why"), g.get("nearest"), p, t)
        if p[0]==0 or (t and "Wild Area" not in t):
            return "stop"
        if t: wait(40)
        if g.get("outcome") in ("arrived","no path","partway"):
            return g.get("outcome")
    return "loop"
if (s.get("pos") or [0])[0] != 0 and not s.get("text"):
    for t in [(55500,47000),(58500,46500)]:
        if ride(*t) != "arrived":
            break
film()
```

> You encountered a wild Dewpider!  
> I know you can do it!  
> You got away safely!  

### Turn 926 · 06:45:22

The red glow was a raid den. A brown dirt track runs behind this grass along the cliff, so I'll skirt the left side of the grass and look north.

```python
def ride(x,z,n=6):
    for i in range(n):
        g = go(x,z)
        s = screen()
        p = s.get("pos") or [0,0,0]
        t = [q[0] for q in (s.get("text") or [])]
        print((x,z), g.get("outcome"), g.get("why"), g.get("nearest"), p, t)
        if p[0]==0 or (t and "Wild Area" not in t):
            return "stop"
        if t: wait(40)
        if g.get("outcome") in ("arrived","no path","partway"):
            return g.get("outcome")
    return "loop"
a = ride(56500,45000)
if a != "stop":
    w = walk("north", distance=1200, center=True)
    print(w.get("outcome"))
    wait(20)
film()
```

### Turn 927 · 06:45:32

Another Dewpider from the grass. If it's around level 28, Talon moves first and super effective Pluck should one-shot it for good experience; otherwise I'll run.

```python
b = battle_wait()
s = b["state"]
lv = 99
for q in s.get("text") or []:
    if q[1] > 1700 and q[2] < 100 and str(q[0]).isdigit():
        lv = int(q[0])
print(b.get("outcome"), lv)
if lv <= 29:
    m = move("Pluck")
    print(m.get("outcome"), m["state"].get("text"), m["state"].get("hp_bar_percent"))
else:
    pick("Run")
    b = battle_wait(); wait(30)
    s = screen()
    print(b.get("outcome"), s.get("pos"), s.get("text"))
```

> You encountered a wild Dewpider!  
> I know you can do it!  
> You got away safely!  

### Turn 928 · 06:45:44

It was level 30, so I ran as planned. The dirt track is just ahead, so I'll cross to it going north and turn the camera that way.

```python
w = walk("north", distance=2500, center=True)
s = screen()
print(w.get("outcome"), w.get("why"), w.get("nearest"), w.get("trail"), s.get("pos"), s.get("text"))
if (s.get("pos") or [0])[0] != 0:
    w = walk("north", distance=3000, center=True)
    s = screen()
    print(w.get("outcome"), w.get("why"), s.get("pos"), s.get("text"))
film()
```

### Turn 929 · 06:45:54

A Ninjask: Talon resists its Bug moves and Pluck is super effective, and it's too fast to flee from reliably, so I'll fight if the level is reasonable.

```python
b = battle_wait()
s = b["state"]
lv = 99
for q in s.get("text") or []:
    if q[1] > 1700 and q[2] < 100 and str(q[0]).isdigit():
        lv = int(q[0])
print(b.get("outcome"), lv)
if lv <= 35:
    m = move("Pluck")
    print(m.get("outcome"), m["state"].get("text"), m["state"].get("hp_bar_percent"))
    hp = (m["state"].get("hp_bar_percent") or {})
    if m.get("outcome") == "commands" and hp.get("own",0) > 60:
        m = move("Pluck")
        print(m.get("outcome"), m["state"].get("text"), m["state"].get("hp_bar_percent"))
else:
    pick("Run")
    b = battle_wait(); wait(30)
    s = screen()
    print(b.get("outcome"), s.get("pos"), s.get("text"))
```

> You encountered a wild Ninjask!  
> I know you can do it!  
> The wild Ninjask used Agility!  
> The wild Ninjask’s Speed rose sharply!  
> Talon used Pluck!  
> It’s super effective!  
> The wild Ninjask’s Speed rose!  
> The wild Ninjask used Absorb!  
> It’s not very effective...  
> Talon had its energy drained!  
> The wild Ninjask fainted!  
> Your Pokémon gained Exp. Points!  
> Ember grew to Lv. 29!  
> Wick grew to Lv. 27!  

### Turn 930 · 06:46:59

Great, almost 1,000 experience for Talon, and Ember and Wick each gained a level. Now on north to the dirt track.

```python
wait(30)
for i in range(4):
    w = walk("north", distance=2600, center=(i==0))
    s = screen()
    p = s.get("pos") or [0,0,0]
    t = [q[0] for q in (s.get("text") or [])]
    print(w.get("outcome"), w.get("why"), p, t)
    if p[0]==0 or (t and "Wild Area" not in t):
        break
    if p[2] < 43500 or w.get("outcome") in ("no path","partway"):
        break
film()
```

### Turn 931 · 06:47:07

The second Ninjask jumped in right away. Talon handled the first with ease and this is excellent experience, so I'll repeat it, with a safety limit on Talon's HP.

```python
b = battle_wait()
s = b["state"]
lv = 99
for q in s.get("text") or []:
    if q[1] > 1700 and q[2] < 100 and str(q[0]).isdigit():
        lv = int(q[0])
print(b.get("outcome"), lv)
if lv <= 35:
    for i in range(4):
        m = move("Pluck")
        hp = m["state"].get("hp_bar_percent") or {}
        print(m.get("outcome"), hp)
        if m.get("outcome") != "commands" or (hp.get("own") or 0) < 60:
            break
    if m.get("outcome") == "field":
        wait(60)
        s = screen()
        print(s.get("pos"), s.get("text"))
        if (s.get("pos") or [0])[0] != 0:
            w = walk("north", distance=2600, center=True)
            print(w.get("outcome"), w.get("why"), screen().get("pos"))
film()
```

> You encountered a wild Ninjask!  
> I know you can do it!  
> The wild Ninjask used Agility!  

### Turn 932 · 06:47:17

The tool returned early mid-turn; I'll follow the battle on and use Pluck again if it's still standing.

```python
def settle():
    b = None
    for i in range(6):
        b = battle_wait()
        if b.get("outcome") != "quiet":
            break
        wait(20)
    return b
b = settle()
for i in range(4):
    hp = b["state"].get("hp_bar_percent") or {}
    print(b.get("outcome"), hp)
    if b.get("outcome") != "commands" or (hp.get("own") or 0) < 60:
        break
    b = move("Pluck")
    if b.get("outcome") == "quiet":
        b = settle()
if b.get("outcome") == "field":
    wait(60)
    s = screen()
    print(s.get("pos"), s.get("text"))
    if (s.get("pos") or [0])[0] != 0 and not s.get("text"):
        w = walk("north", distance=2600, center=True)
        print(w.get("outcome"), w.get("why"), screen().get("pos"))
film()
```

> The wild Ninjask’s Speed rose sharply!  
> Talon used Pluck!  
> It’s super effective!  
> The wild Ninjask’s Speed rose!  
> The wild Ninjask used Harden!  
> The wild Ninjask’s Defense rose!  
> The wild Ninjask fainted!  
> Your Pokémon gained Exp. Points!  
> Talon grew to Lv. 30!  

### Turn 933 · 06:47:51

Talon reached level 30. This raised track leads up toward the castle, so I'll keep right, away from the purple wild Pokémon ahead, and ride on.

```python
def ride(x,z,n=6):
    for i in range(n):
        g = go(x,z)
        s = screen()
        p = s.get("pos") or [0,0,0]
        t = [q[0] for q in (s.get("text") or [])]
        print((x,z), g.get("outcome"), g.get("why"), g.get("nearest"), p, t)
        if p[0]==0 or (t and "Wild Area" not in t):
            return "stop"
        if t: wait(40)
        if g.get("outcome") in ("arrived","no path","partway"):
            return g.get("outcome")
    return "loop"
for t in [(60800,40500),(60800,36500),(60800,32000)]:
    if ride(*t) != "arrived":
        break
film()
```

### Turn 934 · 06:48:16

No trouble on this rise. The track keeps climbing north between the bare trees, so I'll keep going.

```python
def ride(x,z,n=6):
    for i in range(n):
        g = go(x,z)
        s = screen()
        p = s.get("pos") or [0,0,0]
        t = [q[0] for q in (s.get("text") or [])]
        print((x,z), g.get("outcome"), g.get("why"), g.get("nearest"), p, t)
        if p[0]==0 or (t and "Wild Area" not in t):
            return "stop"
        if t: wait(40)
        if g.get("outcome") in ("arrived","no path","partway"):
            return g.get("outcome")
    return "loop"
for t in [(61000,28000),(61000,24000),(60500,19500)]:
    if ride(*t) != "arrived":
        break
film()
```

### Turn 935 · 06:48:26

A boulder blocks the left, so I'll cut through this corner of the grass and round it.

```python
def ride(x,z,n=6):
    for i in range(n):
        g = go(x,z)
        s = screen()
        p = s.get("pos") or [0,0,0]
        t = [q[0] for q in (s.get("text") or [])]
        print((x,z), g.get("outcome"), g.get("why"), g.get("nearest"), p, t)
        if p[0]==0 or (t and "Wild Area" not in t):
            return "stop"
        if t: wait(40)
        if g.get("outcome") in ("arrived","no path","partway"):
            return g.get("outcome")
    return "loop"
for t in [(62000,26500),(61800,24000),(60500,19500)]:
    if ride(*t) != "arrived":
        break
film()
```

### Turn 936 · 06:48:36

Something jumped us in the grass. I'll see what it is and its level before choosing.

```python
b = None
for i in range(5):
    b = battle_wait()
    if b.get("outcome") != "quiet":
        break
    wait(20)
print(b.get("outcome"), b["state"].get("text"))
```

> A very strong-looking Skuntank appeared!  
> I know you can do it!  

### Turn 937 · 06:48:51

Level 41 again, too strong. Talon is my fastest option for escaping, so I'll run now and look again if the first try fails.

```python
r = pick("Run")
b = None
for i in range(6):
    b = battle_wait()
    if b.get("outcome") != "quiet":
        break
    wait(20)
print(b.get("outcome"), b["state"].get("text"), b["state"].get("hp_bar_percent"))
if b.get("outcome") == "field":
    wait(40)
    s = screen()
    print(s.get("pos"), s.get("candidates"))
```

> You couldn’t get away!  
> The wild Skuntank used Night Slash!  

### Turn 938 · 06:49:23

A full-power Night Slash left Talon at 5 HP, and another failed escape would kill it. Dojo resists Dark and takes everything else neutrally, so I'm switching to Dojo.

```python
r = pick("Pokémon")
wait(35)
for i in range(7):
    s = screen()
    c = s.get("cursor")
    if c and c[0] == "Dojo":
        break
    press("DOWN"); wait(8)
s = screen()
print(s.get("cursor"))
if s.get("cursor") and s["cursor"][0] == "Dojo":
    press("A"); wait(20)
    x = pick("Swap Pokémon")
    b = None
    for i in range(6):
        b = battle_wait()
        if b.get("outcome") != "quiet":
            break
        wait(20)
    print(b.get("outcome"), b["state"].get("text"), b["state"].get("hp_bar_percent"))
else:
    print(s.get("text"))
```

> Keen eyes prevent other Pokémon from lowering this Pokémon’s accuracy.  
> Boosts the Pokémon’s Speed stat in harsh sunlight.  
> Powers up Fire-type moves when the Pokémon’s HP is low.  
> Contact with the Pokémon may burn the attacker.  
> It cannot be knocked out with one hit. One-hit KO moves cannot knock it out, either.  
> Talon, switch out!  
> The wild Skuntank used Toxic!  
> Dojo was badly poisoned!  
> Dojo was hurt by poison!  

### Turn 939 · 06:50:10

The switch came in against Toxic, so Dojo is at 72/76 but badly poisoned. Night Slash can't knock it out from here, so I'll run again.

```python
r = pick("Run")
b = None
for i in range(6):
    b = battle_wait()
    if b.get("outcome") != "quiet":
        break
    wait(20)
print(b.get("outcome"), b["state"].get("text"), b["state"].get("hp_bar_percent"))
if b.get("outcome") == "field":
    wait(40)
    s = screen()
    print(s.get("pos"), s.get("candidates"))
```

> You couldn’t get away!  
> The wild Skuntank used Memento!  
> Dojo’s Attack harshly fell!  
> Dojo’s Sp. Atk harshly fell!  
> The wild Skuntank fainted!  
> Your Pokémon gained Exp. Points!  
> Dojo grew to Lv. 27!  
> Acorn grew to Lv. 29!  
> Sage grew to Lv. 28!  
> the move Take Down.  
> replaced with Take Down?  

### Turn 940 · 06:51:07

Skuntank knocked itself out with Memento and everyone gained a lot of experience. I'll keep Sage's moves, then heal Talon and put Ember, my fastest, in front.

```python
r = pick("Keep old moves")
wait(30)
b = None
for i in range(8):
    b = battle_wait()
    print(b.get("outcome"), b["state"].get("text"))
    if b.get("outcome") != "quiet":
        break
    wait(20)
if b.get("outcome") == "field":
    wait(50)
    s = screen()
    if (s.get("pos") or [0])[0] != 0 and not s.get("text"):
        u = use_item("Super Potion", ["Talon"])
        print(u.get("used"), u.get("reason"))
        u = use_item("Potion", ["Talon"])
        print(u.get("used"), u.get("reason"))
        w = swap("Talon", "Ember")
        print(w.get("order"), w.get("reason"))
        print(w.get("party"))
        s = screen()
        print(s.get("pos"), s.get("candidates"))
```

> replaced with Take Down?  
> Make your way through the Wild Area to reach Hammerlocke!  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> Which Pokémon will you use it on?  
> You encountered a very strong-looking Scraggy!  
> I know you can do it!  

### Turn 941 · 06:52:08

I'll run from this strong Scraggy, then leave the tan grass heading north.

```python
r=pick("Run")
b=battle_wait()
w=wait(40)
s=screen()
print(b.get("outcome"), s.get("pos"), s.get("text"), s.get("hp_bar_percent"))
if s.get("pos") and s["pos"][0]!=0:
    for i in range(4):
        g=go(62000,26000)
        s=screen()
        print(g.get("outcome"), s.get("pos"), s.get("text"))
        p=s.get("pos")
        if not p or p[0]==0 or g.get("outcome")=="arrived":
            break
    p=s.get("pos")
    if p and p[0]!=0 and p[2]<26600:
        for i in range(4):
            g=go(61800,24000)
            s=screen()
            print(g.get("outcome"), s.get("pos"), s.get("text"))
            p=s.get("pos")
            if not p or p[0]==0 or g.get("outcome")=="arrived":
                break
```

> You couldn’t get away!  
> The wild Scraggy used Scary Face!  
> Talon’s Speed harshly fell!  

### Turn 942 · 06:52:48

Crunch could knock Talon out and its Speed is halved. I'll switch to Ember, who can take a normal hit and is fast enough to escape for sure.

```python
r=pick("Pokémon")
wait(35)
ok=False
for i in range(7):
    s=screen()
    c=s.get("cursor")
    if c and c[0]=="Ember":
        ok=True
        break
    press("DOWN"); wait(6)
print(ok, s.get("cursor"))
if ok:
    press("A"); wait(20)
    print(pick("Swap Pokémon").get("outcome"))
    b=battle_wait()
    s=screen()
    print(b.get("outcome"), s.get("text"), s.get("hp_bar_percent"))
```

> Keen eyes prevent other Pokémon from lowering this Pokémon’s accuracy.  
> Boosts the Pokémon’s Speed stat in harsh sunlight.  
> Powers up Fire-type moves when the Pokémon’s HP is low.  
> Talon, switch out!  
> The wild Scraggy used Brick Break!  
> Ember was hurt by poison!  

### Turn 943 · 06:53:37

Ember's Speed of 66 should beat any Scraggy at this level, so I'll run now. If that works, I'll heal Ember and Talon and leave the grass.

```python
r=pick("Run")
b=battle_wait()
w=wait(30)
s=screen()
p=s.get("pos")
print(b.get("outcome"), p, s.get("text"), s.get("hp_bar_percent"))
if p and p[0]!=0:
    u=use_item("Super Potion",["Ember","Talon","Ember"])
    print(u.get("used"), u.get("reason"))
    for x,z in [(62000,26000),(61800,24000)]:
        for i in range(5):
            s=screen(); p=s.get("pos")
            if not p or p[0]==0: break
            g=go(x,z)
            print(g.get("outcome"), screen().get("pos"))
            if g.get("outcome") in ("arrived","partway","no path"): break
```

> You got away safely!  
> Make your way through the Wild Area to reach Hammerlocke!  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> Which Pokémon will you use it on?  

### Turn 944 · 06:54:28

Another Scraggy caught me. Talon is at full HP, so I'll run and then get out of the grass without pausing.

```python
b=battle_wait()
s=screen()
print(b.get("outcome"), s.get("text"), s.get("hp_bar_percent"))
if b.get("outcome")!="commands":
    b=battle_wait(); s=screen()
    print(b.get("outcome"))
if s.get("hp_bar_percent") and s["hp_bar_percent"].get("own",0)>90:
    r=pick("Run")
    b=battle_wait()
    s=screen()
    print(b.get("outcome"), s.get("pos"), s.get("hp_bar_percent"))
    if s.get("pos") and s["pos"][0]!=0:
        for x,z in [(62000,26000),(61800,24000)]:
            for i in range(5):
                p=screen().get("pos")
                if not p or p[0]==0: break
                g=go(x,z)
                print(g.get("outcome"), screen().get("pos"))
                if g.get("outcome") in ("arrived","partway","no path"): break
film()
```

> You encountered a very strong-looking Scraggy!  
> I know you can do it!  
> You couldn’t get away!  
> The wild Scraggy used High Jump Kick!  
> It’s not very effective...  

### Turn 945 · 06:55:08

Every switch-in except Wick could be knocked out by High Jump Kick, and Crunch would knock out Wick. The best odds are another escape attempt with Talon, followed by healing and putting Ember in the lead.

```python
r=pick("Run")
b=battle_wait()
s=screen()
p=s.get("pos")
print(b.get("outcome"), p, s.get("text"), s.get("hp_bar_percent"))
if p and p[0]!=0:
    u=use_item("Super Potion",["Talon","Talon"])
    print(u.get("used"), u.get("reason"))
    s=screen(); p=s.get("pos")
    if p and p[0]!=0:
        w=swap("Talon","Ember")
        print(w.get("order"), w.get("reason"))
        print(screen().get("candidates"))
        for x,z in [(62000,26000),(61800,24000)]:
            for i in range(5):
                p=screen().get("pos")
                if not p or p[0]==0: break
                g=go(x,z)
                print(g.get("outcome"), screen().get("pos"))
                if g.get("outcome") in ("arrived","partway","no path"): break
film(270)
```

> You couldn’t get away!  
> The wild Scraggy used Swagger!  
> Talon’s Attack rose sharply!  

### Turn 946 · 06:55:25

Swagger landed, so Talon is unhurt but confused. A third escape attempt has the best odds yet, so I'll run again.

```python
b=battle_wait()
s=screen()
print(b.get("outcome"), s.get("hp_bar_percent"))
if b.get("outcome")!="commands":
    b=battle_wait(); s=screen(); print(b.get("outcome"))
r=pick("Run")
b=battle_wait()
s=screen()
p=s.get("pos")
print(b.get("outcome"), p, s.get("text"), s.get("hp_bar_percent"))
if b.get("outcome")=="field" and p and p[0]!=0:
    u=use_item("Super Potion",["Talon","Talon"])
    print(u.get("used"), u.get("reason"))
    s=screen(); p=s.get("pos")
    if p and p[0]!=0:
        w=swap("Talon","Ember")
        print(w.get("order"), w.get("reason"))
        print(screen().get("candidates"))
        for x,z in [(62000,26000),(61800,24000)]:
            for i in range(5):
                p=screen().get("pos")
                if not p or p[0]==0: break
                g=go(x,z)
                print(g.get("outcome"), screen().get("pos"))
                if g.get("outcome") in ("arrived","partway","no path"): break
film(270)
```

> Talon became confused!  
> You got away safely!  
> Make your way through the Wild Area to reach Hammerlocke!  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> Which Pokémon will you use it on?  
> Which Pokémon do you want to swap with?  

### Turn 947 · 06:56:30

We got away and everyone is healed. I'm on open ground now, so I'll turn the camera north and keep riding toward Hammerlocke.

```python
for d in (3000,3000,3000):
    g=walk("north",distance=d,center=True)
    s=screen()
    print(g.get("outcome"), s.get("pos"), g.get("left"), g.get("why"), g.get("nearest"))
    p=s.get("pos")
    if not p or p[0]==0: break
    if g.get("outcome") in ("no path","blocked"): break
wait(10)
film()
```

### Turn 948 · 06:56:47

I've reached Hammerlocke Hills and something nearby has noticed me. I'll get out of the tall grass to the northwest, towards the lawn by the tree.

```python
for d in range(5):
    g=walk("northwest",distance=2500)
    s=screen()
    print(g.get("outcome"), s.get("pos"), g.get("left"), g.get("why"), g.get("nearest"))
    p=s.get("pos")
    if not p or p[0]==0: break
    if g.get("outcome") in ("no path","blocked","arrived","partway"): break
film()
```

### Turn 949 · 06:56:56

I'm on safe short grass, so I'll keep heading north and look for the stairs up to Hammerlocke.

```python
for d in range(5):
    g=walk("north",distance=4000,center=True)
    s=screen()
    print(g.get("outcome"), s.get("pos"), g.get("left"), g.get("why"), g.get("nearest"), s.get("candidates"))
    p=s.get("pos")
    if not p or p[0]==0: break
    if g.get("outcome") in ("no path","blocked","arrived","partway"): break
film()
```

### Turn 950 · 06:57:17

It's a Wobbuffet. Its Shadow Tag blocks both fleeing and switching, so I'll check its level and Ember's moves before choosing.

```python
b=battle_wait()
s=screen()
if b.get("outcome")!="commands":
    b=battle_wait(); s=screen()
print(b.get("outcome"), s.get("text"), s.get("hp_bar_percent"))
m=moves()
print(m)
```

> You encountered a wild Wobbuffet!  
> I know you can do it!  

### Turn 951 · 06:57:37

It's only Lv. 29 and can only hit back with twice the damage it takes. I'll use Ember while Ember's HP is comfortably above that, use potions when it isn't, and avoid finishing it right after Destiny Bond.

```python
def st():
    s=screen()
    hp=None
    for t in (s.get("text") or []):
        m=re.match(r"^(\d+)/82$",str(t[0]))
        if m: hp=int(m.group(1))
    op=(s.get("hp_bar_percent") or {}).get("opponent")
    return s,hp,op
press("B"); wait(15)
est=27.0; db=False; prev=100.0
for t in range(9):
    s,hp,op=st()
    if hp is None or op is None:
        print("stop",s.get("text")); break
    need=2*est+16
    kill = op/100*158 <= est*1.7
    if hp>need and not (db and kill):
        r=move("Ember"); act="Ember"
    else:
        r=use_item("Super Potion","Ember"); act="potion"
    msgs=json.dumps(r)
    s2,hp2,op2=st()
    used=("used Destiny Bond" in msgs)
    print(t,act,r.get("outcome"),hp,"->",hp2,op,"->",op2,"DB" if used else "", [m for m in (r.get("messages") or [])])
    db=used
    if hp2 is None or op2 is None: break
    if act=="Ember":
        d=(op-op2-6.25-(6.25 if "burn" in msgs else 0))*1.58
        if d>5: est=max(20,d*1.15)
        print("est",round(est,1))
    if r.get("outcome") in ("refused","unavailable"): break
```

### Turn 952 · 07:02:14

The log shows it's safe: Destiny Bond isn't active and Wobbuffet has 17% left. Flame Charge plus the hail should finish it this turn.

```python
s=screen()
print(s.get("text"), s.get("hp_bar_percent"))
r=move("Flame Charge")
print(r.get("outcome"), r.get("messages"))
s=screen()
print(s.get("text"), s.get("hp_bar_percent"), s.get("pos"))
```

> Ember used Flame Charge!  
> The wild Wobbuffet fainted!  
> Your Pokémon gained Exp. Points!  
> Wick grew to Lv. 28!  
> the move Night Shade.  
> replaced with Night Shade?  

### Turn 953 · 07:03:07

Wobbuffet is down. Wick will learn Night Shade in place of Fire Spin, then I'll check the surroundings.

```python
print(pick("Forget an old move").get("outcome"))
wait(40)
print(pick("Fire Spin").get("outcome"))
wait(20)
print(pick("Yes").get("outcome"))
wait(30)
a=advance()
b=battle_wait()
s=screen()
print(b.get("outcome"), s.get("text"), s.get("pos"))
```

> replaced with Night Shade?  
> The target is exposed to a sinister ray that triggers confusion.  
> This relentless attack does massive damage to a target affected by status conditions.  
> The user shoots a sinister flame at the target to inflict a burn.  
> The target becomes trapped within a fierce vortex of fire that rages for four to five turns.  
> and learn Night Shade?  
> Wick forgot Fire Spin!  
> And it learned Night Shade instead!  

### Turn 954 · 07:03:43

There's curved stonework behind the trees to the north, so I'll ride straight through this grass towards it.

```python
for d in range(4):
    g=walk("north",distance=2600)
    s=screen()
    print(g.get("outcome"), s.get("pos"), g.get("left"), g.get("why"), g.get("nearest"))
    p=s.get("pos")
    if not p or p[0]==0: break
    if g.get("outcome") in ("no path","blocked","arrived","partway") or p[2]<14800: break
film()
```

### Turn 955 · 07:05:08

I'll flee from Inkay, since this zone's catch is already used and Ember is poisoned, then keep riding north toward the stonework.

```python
r = pick("Run")
w = battle_wait()
s = screen()
print(w.get("outcome"), s.get("pos"), s.get("text"))
if s.get("pos") and s["pos"][0] != 0 and not s.get("hp_bar_percent"):
    for i in range(4):
        r = walk("north", distance=2600, center=False)
        st = r.get("state") or {}
        s = screen()
        p = s.get("pos") or [0,0,0]
        print(i, r.get("outcome"), p, r.get("left"), r.get("why"), r.get("nearest"))
        if p[0] == 0 or s.get("text") or s.get("hp_bar_percent") or p[2] < 14800:
            break
        if r.get("outcome") in ("no path", "blocked", "partway"):
            break
    s = screen()
    print(s.get("place"), s.get("exits"), s.get("candidates", [])[:12])
film()
```

> You got away safely!  

### Turn 956 · 07:05:41

Another wild Pokémon jumped in, so I'll flee this one too and keep pushing north along the stone tower.

```python
def own():
    h = (screen().get("hp_bar_percent") or {})
    return h.get("own")
done = False
for c in range(6):
    s = screen()
    p = s.get("pos") or [0,0,0]
    if p[0] == 0 or s.get("hp_bar_percent"):
        w = battle_wait()
        s = screen()
        for q in range(3):
            if s.get("hp_bar_percent") or (s.get("pos") or [0])[0] == 0:
                cur = s.get("cursor")
                if cur and cur[0] in ("Fight", "Pokémon", "Bag", "Run"):
                    break
                wait(40)
                battle_wait()
                s = screen()
            else:
                break
        if s.get("hp_bar_percent"):
            o = own()
            print("battle", [t[0] for t in s.get("text") or []], o)
            if o is not None and o < 45:
                print("low hp, stop")
                break
            cur = s.get("cursor")
            if not cur or cur[0] not in ("Fight", "Pokémon", "Bag", "Run"):
                print("other screen", cur)
                break
            pick("Run")
            battle_wait()
            wait(20)
            continue
    r = walk("north", distance=2600, center=False)
    s = screen()
    p = s.get("pos") or [0,0,0]
    print(c, r.get("outcome"), p, r.get("left"), r.get("why"), r.get("nearest"))
    if p[0] != 0 and (r.get("outcome") in ("no path", "blocked", "partway") or p[2] < 14300 or s.get("text")):
        break
s = screen()
print(s.get("place"), s.get("exits"), s.get("candidates", [])[:12])
film()
```

> You encountered a wild Swinub!  
> I know you can do it!  
> You got away safely!  

### Turn 957 · 07:06:22

This is the foot of Hammerlocke's wall where it meets the cliff, so the stairs must be to the west. I'll follow the wall that way.

```python
def flee():
    for q in range(5):
        battle_wait()
        s = screen()
        if s.get("hp_bar_percent"):
            o = s["hp_bar_percent"].get("own")
            cur = s.get("cursor")
            print("battle", [t[0] for t in s.get("text") or []][:5], o)
            if o is not None and o < 45: return False
            if cur and cur[0] in ("Fight","Pokémon","Bag","Run"):
                pick("Run"); battle_wait(); wait(20)
                s = screen()
        if (s.get("pos") or [0])[0] != 0 and not s.get("hp_bar_percent"):
            return True
        wait(30)
    return False
targets = [("west",2500),("southwest",1200),("west",3000),("northwest",1500),("west",3000),("west",3000)]
i = 0
for c in range(14):
    s = screen()
    p = s.get("pos") or [0,0,0]
    if p[0] == 0 or s.get("hp_bar_percent"):
        if not flee(): break
        continue
    if s.get("text"):
        print("text", s.get("text")); break
    if i >= len(targets): break
    d, n = targets[i]
    r = walk(d, distance=n, center=(i in (0,)))
    print(d, r.get("outcome"), (r.get("state") or {}).get("pos"), screen().get("pos"), r.get("left"), r.get("nearest"))
    if r.get("outcome") in ("arrived","no path","partway","blocked"):
        i += 1
s = screen()
print(s.get("place"), s.get("exits"), s.get("candidates", [])[:12])
film()
```

> You encountered a wild Wobbuffet!  
> I know you can do it!  
> The wild Wobbuffet prevents escape with Shadow Tag!  

### Turn 958 · 07:07:04

Shadow Tag blocks both fleeing and switching, so Ember has to win this one. I'll use the weak special move to keep any Mirror Coat small, and check HP after every turn.

```python
r = move("Ember")
print(r.get("outcome"), r.get("messages"), r.get("hp_changes"))
s = screen()
print(s.get("hp_bar_percent"), [t[0] for t in s.get("text") or []])
```

> Ember used Ember!  
> The wild Wobbuffet used Mirror Coat!  
> Ember is buffeted by the hail!  
> The wild Wobbuffet is buffeted by the hail!  
> Ember was hurt by poison!  

### Turn 959 · 07:07:34

Mirror Coat cost 32 HP, and hail plus poison takes another 15 a turn. I'll heal and switch to Double Kick, because Counter should only return its last weak hit. I'll stop before the finish because of Destiny Bond.

```python
def hp():
    s = screen()
    h = None
    for t in s.get("text") or []:
        m = re.match(r"^(\d+)/82$", t[0])
        if m: h = int(m.group(1))
    b = (s.get("hp_bar_percent") or {}).get("opponent")
    return h, b, s
for t in range(7):
    h, b, s = hp()
    cur = s.get("cursor")
    print("turn", t, h, b, cur)
    if h is None or b is None or not cur or cur[0] not in ("Fight","Pokémon","Bag","Run"):
        break
    if b < 27:
        break
    if h < 41:
        r = use_item("Super Potion", "Ember")
        print("potion", r.get("outcome"), r.get("had"))
        if r.get("outcome") not in ("commands", "used", "ok"):
            break
    else:
        r = move("Double Kick")
        print("kick", r.get("outcome"))
        if r.get("outcome") != "commands":
            break
```

> A spray-type medicine for treating wounds. It can be used to restore 20 HP to a single Pokémon.  
> A medicine that can be used to revive a single Pokémon that has fainted. It also restores half of the Pokémon’s max HP.  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> Which Pokémon will you use it on?  
> You used a Super Potion.  
> Ember had its HP restored.  
> The wild Wobbuffet used Safeguard!  
> The opposing team cloaked itself in a mystical veil!  
> Ember is buffeted by the hail!  
> The wild Wobbuffet is buffeted by the hail!  
> Ember was hurt by poison!  
> Ember used Double Kick!  
> It’s not very effective...  
> The Pokémon was hit 2 times!  
> The wild Wobbuffet used Counter!  
> The wild Wobbuffet used Mirror Coat!  
> The opposing team is no longer protected by Safeguard!  

### Turn 960 · 07:09:54

Wobbuffet is down to about 31 HP. One more Double Kick is safe because its last move was Counter, so no Destiny Bond is active. I'll only land the finishing hit if it doesn't use Destiny Bond this turn.

```python
r = move("Double Kick")
d = json.dumps(r, ensure_ascii=False)
print(list(r.keys()), r.get("outcome"))
used = re.findall(r"The wild Wobbuffet used ([A-Za-z ]+)!", d)
s = screen()
b = (s.get("hp_bar_percent") or {})
print(used, b)
if s.get("cursor") and b.get("opponent") and used and "Destiny" not in " ".join(used) and "Destiny" not in d and b["opponent"] < 11:
    r = move("Flame Charge")
    print(r.get("outcome"))
    wait(20)
    w = battle_wait()
    print(w.get("outcome"))
    print(screen().get("text"), screen().get("pos"))
```

> Ember used Double Kick!  
> It’s not very effective...  
> The Pokémon was hit 2 times!  
> The wild Wobbuffet used Safeguard!  
> The opposing team cloaked itself in a mystical veil!  
> Ember is buffeted by the hail!  
> The wild Wobbuffet is buffeted by the hail!  
> Ember was hurt by poison!  
> Ember used Flame Charge!  
> The wild Wobbuffet fainted!  
> Your Pokémon gained Exp. Points!  
> Ember grew to Lv. 30!  
> the move Headbutt.  
> replaced with Headbutt?  

### Turn 961 · 07:10:34

Wobbuffet is beaten without a loss. Headbutt is a much better use of Ember's Attack (64) than the weak special move Ember, so I'll replace that. Then I'll heal and put Wick in the lead: as a Ghost type, it shouldn't be held by Shadow Tag.

```python
r = pick("Forget an old move")
wait(40)
s = screen()
rows = [t[0] for t in s.get("text") or []]
print(rows, s.get("cursor"))
r = pick("Ember")
print("pick", r.get("outcome"))
wait(20)
s = screen()
print([t[0] for t in s.get("text") or []], s.get("cursor"))
if any(t[0] == "Yes" for t in s.get("text") or []):
    pick("Yes")
    wait(30)
    advance()
    for q in range(3):
        w = battle_wait()
        s = screen()
        if (s.get("pos") or [0])[0] != 0 and not s.get("text"):
            break
        if w.get("outcome") in ("choice", "commands"):
            break
        wait(30)
    s = screen()
    print(w.get("outcome"), s.get("pos"), s.get("text"))
    if (s.get("pos") or [0])[0] != 0 and not s.get("text"):
        print(use_item("Super Potion", "Ember"))
        print(swap("Ember", "Wick"))
```

> replaced with Headbutt?  
> Cloaking itself in flame, the user attacks the target. Then, building up more power, the user raises its Speed stat.  
> The target is quickly kicked twice in succession using both feet.  
> The target is attacked with small flames. This may also leave the target with a burn.  
> and learn Headbutt?  
> Ember forgot Ember!  
> And it learned Headbutt instead!  
> Talon grew to Lv. 31!  
> Make your way through the Wild Area to reach Hammerlocke!  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> Which Pokémon will you use it on?  
> Which Pokémon do you want to swap with?  

### Turn 962 · 07:11:33

A second Wobbuffet is close by on the lower left. I'll get onto the short grass by the wall and head west from there.

```python
def flee():
    for q in range(5):
        battle_wait()
        s = screen()
        if s.get("hp_bar_percent"):
            o = s["hp_bar_percent"].get("own")
            cur = s.get("cursor")
            print("battle", [t[0] for t in s.get("text") or []][:5], o)
            if o is not None and o < 60: return False
            if cur and cur[0] in ("Fight","Pokémon","Bag","Run"):
                pick("Run"); battle_wait(); wait(20)
                s = screen()
                if s.get("hp_bar_percent"):
                    print("still in battle"); return False
        if (s.get("pos") or [0])[0] != 0 and not s.get("hp_bar_percent"):
            return True
        wait(30)
    return False
targets = [("north",900),("west",2500),("west",2500),("west",2500)]
i = 0
for c in range(12):
    s = screen()
    p = s.get("pos") or [0,0,0]
    if p[0] == 0 or s.get("hp_bar_percent"):
        if not flee(): break
        continue
    if s.get("text"):
        print("text", s.get("text")); break
    if i >= len(targets): break
    d, n = targets[i]
    r = walk(d, distance=n, center=False)
    print(d, r.get("outcome"), screen().get("pos"), r.get("left"), r.get("nearest"))
    if r.get("outcome") in ("arrived","no path","partway","blocked"):
        i += 1
film()
```

> You encountered a wild Cubchoo!  
> You got away safely!  

### Turn 963 · 07:12:19

Fleeing works with Wick, paralysis and all. The wall curves southwest, so I'll follow it to the known reachable point and look west from there.

```python
def flee():
    for q in range(5):
        battle_wait()
        s = screen()
        if s.get("hp_bar_percent"):
            o = s["hp_bar_percent"].get("own")
            cur = s.get("cursor")
            print("battle", [t[0] for t in s.get("text") or []][:5], o)
            if o is not None and o < 60: return False
            if cur and cur[0] in ("Fight","Pokémon","Bag","Run"):
                pick("Run"); battle_wait(); wait(20)
                s = screen()
                if s.get("hp_bar_percent"):
                    print("still in battle"); return False
        if (s.get("pos") or [0])[0] != 0 and not s.get("hp_bar_percent"):
            return True
        wait(30)
    return False
steps = [("go",(59604,18720)),("walk",("west",2500)),("walk",("west",2500))]
i = 0
for c in range(12):
    s = screen()
    p = s.get("pos") or [0,0,0]
    if p[0] == 0 or s.get("hp_bar_percent"):
        if not flee(): break
        continue
    if s.get("text"):
        print("text", s.get("text")); break
    if i >= len(steps): break
    k, a = steps[i]
    r = go(*a) if k == "go" else walk(a[0], distance=a[1], center=True)
    print(a, r.get("outcome"), screen().get("pos"), r.get("left"), r.get("nearest"), r.get("why"))
    if r.get("outcome") in ("arrived","no path","partway","blocked"):
        i += 1
s = screen()
print(s.get("exits"), s.get("candidates", [])[:12])
film()
```

> You encountered a wild Cubchoo!  
> You got away safely!  

### Turn 964 · 07:12:59

The screen has gone black, which may mean I've entered the city. I'll wait and look.

```python
wait(60)
s = screen()
print(s.get("pos"), s.get("place"), s.get("text"), s.get("exits"))
r = scene(900)
print(r.get("outcome"), r.get("log"))
s = screen()
print(s.get("pos"), s.get("place"), s.get("text"), s.get("exits"), s.get("candidates", [])[:12])
```

> Allow me to check your Gym Badges!  
> And the Fire Badge!  
> Leaders, including the leader of Motostoke!  
> I wish you the best of luck in your future battles!  
> I doubt Hop will be coming.  
> It’s only natural.  
> way he could look the Champion in the eye.  
> I’m sure he’ll withdraw from the challenge.  
> Thank you, Challenger Bede.  
> I can confirm you have the required Badges!  
> I must excuse myself.  

### Turn 965 · 07:13:27

That was the gate check, so I've reached Hammerlocke. I'll let the rest of the scene play out.

```python
for q in range(5):
    r = scene(1500)
    print(r.get("outcome"), r.get("log"))
    s = screen()
    print(s.get("pos"), s.get("place"), [t[0] for t in s.get("text") or []], s.get("exits"))
    if s.get("cursor") and s.get("text") and not s.get("next_page"):
        break
    p = s.get("pos") or [0,0,0]
    if p[0] not in (0, 55814) and not s.get("text") and q >= 1:
        break
    wait(60)
s = screen()
print(s.get("candidates", [])[:20])
film()
```

### Turn 966 · 07:13:40

The scene is over and the stairs to Hammerlocke are straight ahead, with the guard off to the right. I'll go around him and up.

```python
r = pad([[14,[-1,0.2]],[110,[0,1]]])
print(r.get("outcome"), screen().get("pos"), screen().get("text"))
wait(60)
s = screen()
print(s.get("pos"), s.get("place"), s.get("text"), s.get("exits"))
for q in range(2):
    sc = scene(1200)
    print(sc.get("outcome"), sc.get("log"))
    s = screen()
    print(s.get("pos"), s.get("place"), s.get("text"), s.get("exits"), s.get("candidates", [])[:20])
    wait(45)
film()
```

### Turn 967 · 07:13:55

I'm caught on the left railing. I'll step right to the middle of the stairs, then go up.

```python
r = pad([[9,[1,0]],[130,[0,1]]])
print(screen().get("pos"), screen().get("text"))
wait(75)
s = screen()
print(s.get("pos"), s.get("place"), s.get("text"), s.get("exits"), s.get("candidates", [])[:20])
film()
```

> Make your way through the Wild Area to reach Hammerlocke!  

### Turn 968 · 07:14:08

I'm in Hammerlocke. People are waiting ahead, so I'll walk up, play that scene, and then go to the Pokémon Center on the left.

```python
r = walk("north", distance=1500, center=False)
print(r.get("outcome"), screen().get("pos"))
for q in range(4):
    sc = scene(2500)
    print(sc.get("outcome"), sc.get("log"))
    s = screen()
    if sc.get("outcome") not in ("quiet", "limit", "field"):
        break
    if not sc.get("log") and q >= 1:
        break
    wait(40)
s = screen()
print(s.get("pos"), s.get("place"), s.get("text"), s.get("exits"), s.get("candidates", [])[:20])
```

> Gym Badges as fast as I can!  
> Good work, Bede.  
> chairman who endorsed you.  
> Oh, it’s not just about me.  
> It’s for the future of the whole Galar region.  
> And we’ll need more than just Wishing Stars.  
> someone like the Champion.  
> just how outclassed he was.  
> I’m sure I’ll be able to defeat the Champion.  
> No, I WILL defeat the Champion!  
> to really keep the Gym Challenge energized!  
> to discuss with you.  
> Do you have a moment?  

### Turn 969 · 07:14:43

The scene with Rose is still going, so I'll keep following it.

```python
for q in range(6):
    wait(30)
    sc = scene(2500)
    print(sc.get("outcome"), sc.get("log"))
    if sc.get("outcome") not in ("quiet", "limit", "field"):
        break
    if not sc.get("log") and q >= 2:
        break
s = screen()
print(s.get("pos"), s.get("place"), s.get("text"), s.get("exits"), s.get("candidates", [])[:20])
```

> I hope you were listening, Claude.  
> your Pokémon into giants, though!  
> They hold far more energy than that!  
> If you’re curious, you should head to the stadium.  
> In fact, we should head inside right away!  
> region gets its energy!  

### Turn 970 · 07:15:04

Control is back and the Pokémon Center is right beside me. I'll heal there before going to the stadium.

```python
r = go(19170, 12650)
print(r.get("outcome"), screen().get("pos"), r.get("nearest"))
s = screen()
print(s.get("candidates", [])[:20])
r = pad([[70,[0,1]]])
wait(80)
s = screen()
print(s.get("pos"), s.get("place"), s.get("text"), s.get("exits"), s.get("candidates", [])[:20])
film()
```

### Turn 971 · 07:15:16

The door is about 200 units to my left. I'll line up with it and go in.

```python
r = go(18945, 12640)
print(r.get("outcome"), screen().get("pos"))
r = pad([[60,[0,1]]])
wait(90)
s = screen()
print(s.get("pos"), s.get("place"), s.get("text"), s.get("exits"), s.get("candidates", [])[:20])
film()
```

### Turn 972 · 07:15:28

I'm inside. First the nurse heals everyone.

```python
r = pad([[45,[0,1]]])
press("A")
wait(20)
log = advance()
print(log.get("log"))
s = screen()
print([t[0] for t in s.get("text") or []], s.get("cursor"), s.get("pos"))
```

> Hello, and welcome to the Pokémon Center.  
> Would you like to rest your Pokémon?  

### Turn 973 · 07:15:39

Healing now, then straight to the shop clerk on the right.

```python
r = pick("Yes")
for q in range(4):
    sc = scene(900)
    s = screen()
    print(sc.get("outcome"), sc.get("log"), s.get("pos"), s.get("text"))
    if not s.get("text") and q >= 1:
        break
    wait(30)
r = go(1320, 1000)
print(r.get("outcome"), screen().get("pos"), r.get("nearest"))
stick(0, 1, 12)
press("A")
wait(25)
a = advance()
s = screen()
print(a.get("log"), [t[0] for t in s.get("text") or []], s.get("cursor"), s.get("pos"))
```

> Hello, and welcome to the Pokémon Center.  
> Would you like to rest your Pokémon?  
> I’ll take your Pokémon for a few seconds, then.  

### Turn 974 · 07:15:51

The healing animation is still running. I'll finish it and then walk to the clerk.

```python
wait(60)
for q in range(3):
    sc = scene(900)
    s = screen()
    print(sc.get("outcome"), sc.get("log"), s.get("pos"), s.get("text"))
    if sc.get("log"):
        break
    wait(45)
wait(30)
```

> rest of your team should be all better now!  
> We hope to see you again!  
> Wedgehurst Station now.  

### Turn 975 · 07:16:03

Everyone is healed. Now the shop clerk on the right.

```python
r = go(1330, 990)
print(r.get("outcome"), screen().get("pos"), r.get("nearest"))
stick(0, 1, 15)
print(screen().get("pos"))
press("A")
wait(25)
a = advance()
s = screen()
print(a.get("log"), [t[0] for t in s.get("text") or []], s.get("cursor"), s.get("pos"))
```

### Turn 976 · 07:16:37

I'll step back in front of the first clerk, face the counter with a short tap and talk to him.

```python
go(1400,1000)
stick(0.5,0.85,3)
press("A")
wait(25)
s=screen()
print(s.get("text"),s.get("pos"))
if not s.get("text"):
    go(1500,1020)
    stick(0.5,0.85,3)
    press("A")
    wait(25)
    s=screen()
    print(s.get("text"),s.get("pos"))
```

> Welcome to the Poké Mart!  
> May I help you?  

### Turn 977 · 07:16:43

The shop dialogue is open, so I'll turn the page and look at the stock.

```python
advance()
wait(20)
s=screen()
print(s.get("text"))
if any("buy" in t[0].lower() for t in (s.get("text") or [])):
    pass
```

> Welcome to the Poké Mart!  
> May I help you?  

### Turn 978 · 07:16:50

Opening the buy list.

```python
pick("I’m here to buy")
wait(45)
print(screen().get("text"))
```

> Welcome to the Poké Mart!  
> May I help you?  
> A somewhat different Poké Ball that works especially well when catching Pokémon that live underwater.  

### Turn 979 · 07:16:58

This is the specialty clerk, so I'll back out and talk to the one on the left.

```python
press("B")
wait(30)
advance()
wait(20)
s=screen()
print(s.get("text"))
if s.get("text"):
    press("B"); wait(30); advance(); wait(20)
go(1325,945)
stick(0.5,0.85,3)
press("A")
wait(25)
advance()
wait(20)
print(screen().get("text"),screen().get("pos"))
```

> A somewhat different Poké Ball that works especially well when catching Pokémon that live underwater.  
> Is there anything else I can do for you?  
> Welcome to the Poké Mart!  
> May I help you?  

### Turn 980 · 07:17:15

Same clerk again. I'll leave, slide left along the counter and face the other one.

```python
press("B")
wait(30)
advance()
wait(20)
stick(-0.85,0.5,8)
print(screen().get("pos"))
stick(0.4,0.9,3)
print(screen().get("pos"))
press("A")
wait(25)
advance()
wait(20)
pick("I’m here to buy")
wait(45)
print(screen().get("text"),screen().get("pos"))
```

> Welcome to the Poké Mart!  
> May I help you?  
> A device for catching wild Pokémon. It’s thrown like a ball at a Pokémon, comfortably encapsulating its target.  

### Turn 981 · 07:17:33

Twenty Great Balls first.

```python
press("DOWN")
wait(8)
press("A")
wait(25)
press("RIGHT")
press("RIGHT")
wait(8)
print(screen().get("text"))
```

> A device for catching wild Pokémon. It’s thrown like a ball at a Pokémon, comfortably encapsulating its target.  
> A good, high-performance Poké Ball that provides a higher success rate for catching Pokémon than a standard Poké Ball.  
> So how many Great Balls?  

### Turn 982 · 07:17:41

21 is fine; confirming to see the purchase flow.

```python
press("A")
wait(30)
s=screen()
print(s.get("text"),s.get("cursor"))
```

> A good, high-performance Poké Ball that provides a higher success rate for catching Pokémon than a standard Poké Ball.  
> So how many Great Balls?  
> So you want 21 Great Balls?  
> It’ll be 12,600. All right?  

### Turn 983 · 07:17:48

Confirm, then set up 40 Super Potions.

```python
pick("Yes")
wait(30)
advance()
wait(20)
s=screen(); print(s.get("text"),s.get("cursor"))
press("DOWN"); press("DOWN"); wait(8)
s=screen(); print(s.get("cursor"))
if any(t[0]=="Super Potion" and t[1]==938 for t in s["text"]):
    press("A"); wait(25)
    for _ in range(4): press("RIGHT")
    press("DOWN")
    wait(8)
```

> A good, high-performance Poké Ball that provides a higher success rate for catching Pokémon than a standard Poké Ball.  
> So you want 21 Great Balls?  
> It’ll be 12,600. All right?  
> Then here you are.  
> Thank you for your business!  

### Turn 984 · 07:17:58

The page still needs turning; then on to 40 Super Potions.

```python
advance()
wait(20)
advance()
wait(15)
press("DOWN"); press("DOWN"); wait(8)
s=screen(); print(s.get("cursor"))
if any(t[0]=="Super Potion" and t[1]==938 for t in s["text"]):
    press("A"); wait(25)
    for _ in range(4): press("RIGHT")
    press("DOWN")
    wait(8)
    print([t for t in screen()["text"] if t[2]==690])
    press("A"); wait(30)
```

> A good, high-performance Poké Ball that provides a higher success rate for catching Pokémon than a standard Poké Ball.  
> Then here you are.  
> Thank you for your business!  

### Turn 985 · 07:18:05

advance() doesn't turn this page, so I'll press A myself.

```python
press("A")
wait(25)
s=screen()
print([t[0] for t in s["text"] if t[2]>900], s.get("cursor"))
```

> A good, high-performance Poké Ball that provides a higher success rate for catching Pokémon than a standard Poké Ball.  
> Then here you are.  
> Thank you for your business!  
> And have 2 Premier Balls on the house!  

### Turn 986 · 07:18:11

Two free Premier Balls. Now the Super Potions.

```python
press("A")
wait(20)
press("DOWN"); press("DOWN"); wait(8)
s=screen(); print(s.get("cursor"))
if any(t[0]=="Super Potion" and t[1]==938 for t in s["text"]):
    press("A"); wait(25)
    for _ in range(4): press("RIGHT")
    press("DOWN")
    wait(8)
    print([t[0] for t in screen()["text"] if t[2]==690])
    press("A"); wait(30)
```

> A good, high-performance Poké Ball that provides a higher success rate for catching Pokémon than a standard Poké Ball.  
> And have 2 Premier Balls on the house!  
> A spray-type medicine for treating wounds. It can be used to restore 20 HP to a single Pokémon.  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> So how many Super Potions?  
> So you want 40 Super Potions?  
> It’ll be 28,000. All right?  

### Turn 987 · 07:18:29

Confirm, then buy 5 each of Antidote, Awakening and Paralyze Heal, and leave the shop.

```python
pick("Yes")
wait(30)
press("A")
wait(20)
def cur():
    s=screen()
    for t in s.get("text") or []:
        if t[1]==938 and t[2]==838: return t[0]
def buy(name,ups):
    for _ in range(8):
        c=cur()
        if c==name: break
        press("DOWN"); wait(6)
    if cur()!=name:
        print("not found",name,cur()); return False
    press("A"); wait(20)
    for _ in range(ups): press("UP")
    wait(8)
    print(name,[t[0] for t in screen()["text"] if t[2]==690])
    press("A"); wait(30)
    r=pick("Yes"); wait(30)
    press("A"); wait(20)
    return True
ok=buy("Antidote",4) and buy("Awakening",4) and buy("Paralyze Heal",4)
print(ok,cur())
```

> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> So you want 40 Super Potions?  
> It’ll be 28,000. All right?  
> Then here you are.  
> Thank you for your business!  
> A spray-type medicine for treating poisoning. It can be used to lift the effects of being poisoned from a single Pokémon.  
> So how many Antidotes?  
> So you want 5 Antidotes?  
> It’ll be 1,000. All right?  
> A spray-type medicine for treating burns. It can be used to heal a single Pokémon suffering from a burn.  
> A spray-type medicine for treating freezing. It can be used to thaw out a single Pokémon that has been frozen solid.  
> A spray-type medicine to wake the sleeping. It can be used to rouse a single Pokémon from the clutches of sleep.  
> So how many Awakenings?  
> So you want 5 Awakenings?  
> A spray-type medicine for treating paralysis. It can be used to free a single Pokémon that has been paralyzed.  
> So how many Paralyze Heals?  
> So you want 5 Paralyze Heals?  

### Turn 988 · 07:19:29

Shopping is done. Leaving the shop and the Center.

```python
press("B"); wait(25)
press("B"); wait(30)
press("A"); wait(20)
print(screen().get("text"))
go(1105,1330)
pad([[50,[0,-1]]])
wait(100)
s=screen(); print(s.get("pos"),s.get("place"),s.get("exits"))
```

> A spray-type medicine for treating paralysis. It can be used to free a single Pokémon that has been paralyzed.  
> Is there anything else I can do for you?  

### Turn 989 · 07:19:45

Autosaved outside. Now to the big gate to the north-east.

```python
go(19770,12500)
s=screen(); print(s.get("pos"),s.get("exits"),s.get("candidates"))
r=walk("north",distance=3000,center=False)
print(r.get("outcome"),r.get("why"),r.get("nearest"))
s=screen(); print(s.get("pos"),s.get("place"),s.get("text"),s.get("exits"),s.get("candidates"))
```

### Turn 990 · 07:19:54

Entering the stadium; following whatever scene comes.

```python
wait(120)
r=scene()
print(r.get("outcome"),r.get("log"))
wait(40)
s=screen(); print(s.get("pos"),s.get("place"),s.get("text"),s.get("exits"),s.get("candidates"))
```

> Now, have a look at my tablet.  
> I’ve got all the information you need on it.  
> Oh! It’s time for me to get to work.  
> give me another earful.  
> you should find the vault without any issues!  

### Turn 991 · 07:20:24

Out of the stadium, then west along the main street toward Route 6.

```python
pad([[60,[0,-1]]])
wait(120)
s=screen(); print(s.get("pos"),s.get("text"))
if s.get("pos",[0])[0]>5000:
    r=go(19793,12600); print(r.get("outcome"),r.get("state",{}).get("pos"))
    press("PLUS"); wait(40)
    for i in range(3):
        r=walk("west",distance=9000,center=False)
        print(r.get("outcome"),r.get("why"),r.get("nearest"),r.get("left"),r.get("closest"))
        s=screen(); print(s.get("pos"),s.get("place"),s.get("text"),s.get("exits"))
        if s.get("text") or r.get("outcome")=="no path": break
```

> Head to the vault next! It lies elsewhere in Hammerlocke!  
> How are things?  
> Seems you’re doing well collecting Gym Badges.  

### Turn 992 · 07:20:46

Leon showed up; playing through his scene.

```python
for i in range(6):
    r=scene()
    print(r.get("outcome"),r.get("log"))
    s=r.get("state",{})
    if r.get("outcome") not in ("quiet",): break
    wait(60)
    s=screen()
    if s.get("pos",[0])[0]>0 and not s.get("text"): break
print(screen().get("pos"),screen().get("place"),screen().get("exits"))
```

> Did something happen with him?  
> He was acting really odd when I ran into him.  
> for anything, and I’ve no idea what it was for!  
> hard losses in battle?  

### Turn 993 · 07:21:03

I'll tell him the plain fact about Bede.

```python
pick("He lost to that Challenger Bede")
for i in range(8):
    r=scene()
    print(r.get("outcome"),r.get("log"))
    if r.get("outcome") not in ("quiet",): break
    wait(60)
    s=screen()
    if s.get("pos",[0])[0]>0 and not s.get("text"): break
s=screen()
print(s.get("pos"),s.get("place"),s.get("exits"),s.get("candidates"))
```

> hard losses in battle?  
> When you lose, you feel down in the dumps.  
> But then there’s nowhere left to go but back up!  
> You’ve got to think on why it was you lost, though.  
> might yet become a surprisingly great Trainer!  
> Blast, and look at the time!  
> Nearly forgot my meeting with the chairman.  
> That Oleana really lets me hear it when I’m late!  
> Now if only I could remember which way to go...  
> to Raihan while you’re here, Claude.  
> hurdle you’ll have to face in the Gym Challenge.  
> He should still be around the vault, if you hurry.  
> It’s down that way—on the way to Route 6.  

### Turn 994 · 07:21:26

On toward the vault, west along the street, by bike if it mounts.

```python
press("PLUS"); wait(40)
last=None
for i in range(5):
    r=walk("west",distance=9000,center=False)
    s=screen(); print(r.get("outcome"),r.get("left"),s.get("pos"),s.get("place"),s.get("text"),s.get("exits"),s.get("candidates"))
    if s.get("text") or r.get("outcome")=="no path" or s.get("pos")==last: break
    last=s.get("pos")
```

### Turn 995 · 07:21:46

Overshot onto a stairway. The door with the banner up right looks like the vault; heading back up to look there.

```python
r=go(6300,9500); print(r.get("outcome"),r.get("state",{}).get("pos"))
wait(20)
s=screen(); print(s.get("pos"),s.get("place"),s.get("text"),s.get("candidates"),s.get("exits"))
```

### Turn 996 · 07:21:54

The big double door is just to the right, with someone orange-haired in front (Sonia, probably). Going there.

```python
r=follow(240,210,455,175,talk=True); print(r.get("outcome"),r.get("state",{}).get("pos"))
wait(30)
s=screen(); print(s.get("pos"),s.get("place"),s.get("text"),s.get("candidates"),s.get("exits"))
```

### Turn 997 · 07:22:00

That's Raihan at the vault door. Talking to him.

```python
r=follow(240,205,355,182,talk=True); print(r.get("outcome"),r.get("state",{}).get("pos"))
wait(30)
s=screen()
if not s.get("text"):
    r=go(7700,9080,talk=True); print(r.get("outcome"),r.get("state",{}).get("pos")); wait(30)
r=scene(); print(r.get("outcome"),r.get("log"))
print(screen().get("pos"),screen().get("text"))
```

> If it isn’t the Trainer endorsed by the Champion!  
> Let’s see... What was your name again?  
> And if Leon himself recognized your potential...  
> then I guess you’ll grow into quite the Trainer.  
> up to it by earning seven Gym Badges first.  

### Turn 998 · 07:22:18

Here for the vault, then.

```python
pick("I’m here to visit the vault")
for i in range(8):
    r=scene()
    print(r.get("outcome"),r.get("log"))
    if r.get("outcome") not in ("quiet",): break
    wait(90)
    s=screen()
    if s.get("pos",[0])[0]>0 and not s.get("text"): break
s=screen()
print(s.get("pos"),s.get("place"),s.get("text"),s.get("exits"),s.get("candidates"))
```

> up to it by earning seven Gym Badges first.  
> studying history certainly isn’t a bad idea.  
> I like your spirit, kid!  
> Follow me, why don’t you.  
> I’ll even spare you one of my League Cards.  
> You got Raihan’s League Card!  
> You put the League Card in your album.  
> If it’s the vault you want, it’s up those stairs there.  

### Turn 999 · 07:22:46

The arched door on the right wall should lead to the stairs.

```python
r=follow(240,200,385,160); print(r.get("outcome"),r.get("state",{}).get("pos"),r.get("closest"))
s=screen(); print(s.get("pos"))
if s.get("pos",[0])[0]>1000:
    pad([[40,[1,0.2]]])
    wait(90)
s=screen(); print(s.get("pos"),s.get("place"),s.get("text"),s.get("exits"),s.get("candidates"))
```

> Weren’t you here to see the vault?  
> That girl’s up there, too. You know.  

### Turn 1000 · 07:22:56

The carpet in front of the open, lit passage on the left looks like the way up. Going there.

```python
press("A"); wait(30)
s=screen(); print(s.get("pos"),s.get("text"))
r=go(1300,860); print(r.get("outcome"),r.get("state",{}).get("pos"),r.get("closest"))
r=walk("west",distance=1500,center=False); print(r.get("outcome"),r.get("state",{}).get("pos"),r.get("closest"),r.get("nearest"))
wait(60)
s=screen(); print(s.get("pos"),s.get("place"),s.get("text"),s.get("exits"),s.get("candidates"))
```

> Weren’t you here to see the vault?  
> That girl’s up there, too. You know.  

### Turn 1001 · 07:23:04

One more page, then west to the passage.

```python
r=scene(); print(r.get("outcome"),r.get("log"))
s=screen(); print(s.get("pos"),s.get("text"))
if not s.get("text"):
    r=go(1300,860); print(r.get("outcome"),r.get("state",{}).get("pos"),r.get("closest"))
    r=walk("west",distance=1500,center=False); print(r.get("outcome"),r.get("state",{}).get("pos"),r.get("closest"),r.get("nearest"))
    wait(60)
    s=screen(); print(s.get("pos"),s.get("place"),s.get("text"),s.get("exits"),s.get("candidates"))
```

> That girl’s up there, too. You know.  

### Turn 1002 · 07:23:15

Out on the castle wall. The path runs toward the camera, so south.

```python
for d in ("south","east","north"):
    r=walk(d,distance=4000,center=False)
    s=screen(); print(d,r.get("outcome"),r.get("left"),r.get("why"),s.get("pos"),s.get("place"),s.get("text"),s.get("exits"))
    if s.get("text") or s.get("pos",[0])[0]==0: break
```

### Turn 1003 · 07:23:20

Going to the reported reachable point south, then east.

```python
r=go(6436,8640); print(r.get("outcome"),r.get("state",{}).get("pos"))
wait(20)
s=screen(); print(s.get("pos"),s.get("exits"))
for i in range(3):
    r=walk("east",distance=4000,center=False)
    s=screen(); print(r.get("outcome"),r.get("left"),r.get("why"),r.get("nearest"),s.get("pos"),s.get("place"),s.get("text"),s.get("exits"))
    if s.get("text") or r.get("outcome")=="no path": break
```

### Turn 1004 · 07:23:26

Stairs climb to the right. Following them.

```python
r=go(8240,8656); print(r.get("outcome"),r.get("state",{}).get("pos"))
s=screen(); print(s.get("pos"),s.get("text"))
if not s.get("text") and s.get("pos",[0])[0]>0:
    r=walk("east",distance=1500,center=False); print(r.get("outcome"),r.get("why"),r.get("nearest"),r.get("left"))
    wait(60)
    s=screen(); print(s.get("pos"),s.get("place"),s.get("text"),s.get("exits"),s.get("candidates"))
```

### Turn 1005 · 07:23:36

The vault door is up the steps at about x 7640, behind me.

```python
r=go(7640,8650); print(r.get("outcome"),r.get("state",{}).get("pos"))
r=walk("north",distance=2000,center=False); print(r.get("outcome"),r.get("why"),r.get("nearest"),r.get("left"),r.get("closest"))
wait(60)
s=screen(); print(s.get("pos"),s.get("place"),s.get("text"),s.get("exits"),s.get("candidates"))
```

### Turn 1006 · 07:23:44

```python
r=go(7500,7850); print(r.get("outcome"),r.get("state",{}).get("pos"))
pad([[60,[0,1]]])
wait(120)
s=screen(); print(s.get("pos"),s.get("place"),s.get("text"),s.get("exits"),s.get("candidates"))
```

### Turn 1007 · 07:23:57

In the vault, with Sonia ahead.

```python
r=walk("north",distance=1500,center=False); print(r.get("outcome"),r.get("state",{}).get("pos"),r.get("nearest"))
s=screen()
if not s.get("text"):
    press("A"); wait(20)
for i in range(8):
    r=scene()
    print(r.get("outcome"),r.get("log"))
    if r.get("outcome") not in ("quiet",): break
    wait(90)
    s=screen()
    if s.get("pos",[0])[0]>0 and not s.get("text"): break
s=screen()
print(s.get("pos"),s.get("place"),s.get("text"),s.get("exits"),s.get("candidates"))
```

> Oh, you’re here.  
> The two youths watching a Wishing Star.  
> A disaster occurs...  
> The two bewildered youths.  
> that stop the disaster.  
> The youths being crowned.  
> creation of a kingdom in Galar.  
> you most about them?  
> There’s two heroes?  

### Turn 1008 · 07:24:25

Two youths where the legend speaks of one hero, so that's what I'll say.

```python
pick("There’s two heroes?")
for i in range(8):
    r=scene()
    print(r.get("outcome"),r.get("log"))
    if r.get("outcome") not in ("quiet",): break
    wait(90)
    s=screen()
    if s.get("pos",[0])[0]>0 and not s.get("text"): break
s=screen()
print(s.get("pos"),s.get("place"),s.get("text"),s.get("exits"))
if s.get("pos",[0])[0]>0 and not s.get("text"):
    r=go(1120,1800); print(r.get("outcome"),r.get("state",{}).get("pos"))
    pad([[50,[0,-1]]]); wait(100)
    s=screen(); print(s.get("pos"),s.get("place"),s.get("text"),s.get("exits"))
```

> you most about them?  
> There’s two heroes?  
> you slice it. But here, we clearly have two youths.  
> two? And what even caused the Darkest Day?  
> Thanks for letting me bounce some ideas off you.  
> I think I’ve got some theories now.  
> but you have your Gym Challenge, right?  
> I’m cheering for you, so take a couple of these.  
> I hope to see more of your wins!  

### Turn 1009 · 07:24:52

Vault done. Back down: steps, along the wall, and in at the side door.

```python
r=go(1120,1800); print(r.get("outcome"),r.get("state",{}).get("pos"))
pad([[50,[0,-1]]]); wait(100)
s=screen(); print(s.get("pos"),s.get("place"),s.get("text"))
r=walk_path([[7503,8350],[7503,8640],[6440,8656],[6440,8000]]); print(r.get("outcome"),r.get("state",{}).get("pos"))
pad([[40,[1,0]]]); wait(100)
s=screen(); print(s.get("pos"),s.get("place"),s.get("text"),s.get("exits"))
```

### Turn 1010 · 07:25:15

Down the stairs and out through the office's front.

```python
r=walk_path([[1180,868],[1388,1080],[1725,1400]]); print(r.get("outcome"),r.get("state",{}).get("pos"))
r=walk("south",distance=1200,center=False); s=screen(); print(r.get("outcome"),r.get("nearest"),r.get("why"),s.get("pos"),s.get("text"))
if s.get("pos",[0])[0]>0 and not s.get("text") and s["pos"][0]<5000:
    pad([[40,[0,-1]]])
wait(100)
s=screen(); print(s.get("pos"),s.get("place"),s.get("text"),s.get("exits"))
```

### Turn 1011 · 07:25:25

It was blocked right by the door; I'll steer by hand down the stairs.

```python
pad([[8,[0.3,1]],[60,[1,0]]])
s=screen(); print(s.get("pos"))
r=walk_path([[1180,868],[1388,1080],[1725,1400]]); print(r.get("outcome"),r.get("state",{}).get("pos"))
s=screen()
if s.get("pos",[0])[0]>1500 and not s.get("text"):
    pad([[45,[0,-1]]])
    wait(100)
s=screen(); print(s.get("pos"),s.get("place"),s.get("text"),s.get("exits"))
```

> the Galar region’s past.  

### Turn 1012 · 07:25:36

Raihan has a word; finish it and leave by the front.

```python
for i in range(6):
    r=scene(); print(r.get("outcome"),r.get("log"))
    if r.get("outcome")!="quiet": break
    wait(60)
    s=screen()
    if s.get("pos",[0])[0]>0 and not s.get("text"): break
s=screen()
if s.get("pos",[0])[0]>1000 and not s.get("text"):
    r=go(1740,1500); print(r.get("outcome"),r.get("state",{}).get("pos"),r.get("nearest"))
    pad([[60,[0,-1]]]); wait(100)
s=screen(); print(s.get("pos"),s.get("place"),s.get("text"),s.get("exits"))
```

> the Galar region’s past.  
> to be our Champion, Leon.  
> Listen up, Claude.  
> Your goal is to defeat that superstar Leon.  
> along the way to Stow-on-Side!  

### Turn 1013 · 07:26:09

I'll leave Raihan's office by the front, then ride west towards the drawbridge if I come out on the street.

```python
s=screen()
print(s.get("exits"),s.get("pos"))
r=go(1718,1053)
print(r.get("outcome"))
r=pad([[70,[0,-1]]])
wait(90)
s=screen()
print(s.get("pos"),s.get("place"),s.get("exits"),s.get("text"))
p=s.get("pos") or [0,0,0]
if p[0]>4000 and not s.get("text"):
    for t in [(5960,9820),(2927,9623)]:
        for i in range(3):
            r=go(*t)
            print(t,r.get("outcome"),screen().get("pos"))
            if r.get("outcome") in ("arrived","reached"):
                break
            if screen().get("text"):
                break
film()
```

### Turn 1014 · 07:26:24

I'm outside, so I'll step off the door and head west to the drawbridge.

```python
pad([[35,[0,-1]]])
s=screen()
print(s.get("pos"),s.get("text"))
if not s.get("text"):
    done=False
    for t in [(5960,9820),(2927,9623)]:
        for i in range(3):
            r=go(*t)
            st=r.get("state",{})
            print(t,r.get("outcome"),st.get("pos"),r.get("nearest"),st.get("text"))
            if st.get("text"):
                done=True
                break
            if r.get("outcome") in ("arrived","reached","no path","partway"):
                break
        if done: break
film()
```

> Head to Stow-on-Side next!  

### Turn 1015 · 07:26:36

Route 6 reached; I'll keep heading west until something happens, following any story scene that starts.

```python
for i in range(5):
    r=walk("west",distance=6000)
    st=r.get("state",{})
    print(r.get("outcome"),st.get("pos"),r.get("nearest"),st.get("text"),st.get("candidates"))
    if st.get("text") or r.get("outcome") in ("text","interaction","scene"):
        q=scene()
        print(q.get("outcome"),q.get("log"))
        break
    if r.get("outcome")=="no path":
        if r.get("nearest"):
            r=go(*r["nearest"]); print(r.get("outcome"),r.get("state",{}).get("pos"))
        else: break
film()
```

### Turn 1016 · 07:26:48

The Team Yell scene with the sleeping Silicobra has started, so I'll follow it up to the first battle.

```python
for i in range(5):
    q=scene()
    print(q.get("outcome"),q.get("log"),q.get("state",{}).get("text"))
    if q.get("outcome")!="quiet": break
    wait(45)
```

> What a cute Silicobra.  
> Just look at those adorable eyes.  
> gets a nice, peaceful sleep!  
> Pokémon, will you let me through?  
> Of course! It’d be our pleasure.  

### Turn 1017 · 07:27:08

```python
for i in range(6):
    q=scene()
    print(q.get("outcome"),q.get("log"),q.get("state",{}).get("text"))
    if q.get("outcome")!="quiet": break
    wait(45)
```

> You’re heading to Stow-on-Side, right?  
> you’ll let us through?  
> Nah, you kids are way too loud.  
> Can’t be lettin’ you through.  
> What do you say, Claude?  
> continue our Gym Challenge at Stow-on-Side...  
> I’ll battle them!  
> Let me think...  

### Turn 1018 · 07:27:23

I want Dojo up front instead of Wick against Dark types, so I'll back out, swap them, then accept.

```python
r=pick("Let me think...")
print(r.get("outcome"),r.get("state",{}).get("text"))
for i in range(3):
    q=scene()
    print(q.get("outcome"),q.get("log"))
    if q.get("outcome")!="quiet": break
    wait(30)
r=swap("Wick","Dojo")
print(r)
film()
```

> continue our Gym Challenge at Stow-on-Side...  
> I’ll battle them!  
> Let me think...  
> much about the situation. What else you got?  

### Turn 1019 · 07:27:32

```python
r=swap("Wick","Dojo")
print(r)
wait(15)
r=go(29600,29912)
print(r.get("outcome"),r.get("state",{}).get("text"))
for i in range(4):
    q=scene()
    print(q.get("outcome"),q.get("log"),q.get("state",{}).get("text"))
    if q.get("outcome")!="quiet": break
    wait(30)
```

> Head to Stow-on-Side next!  
> Which Pokémon do you want to swap with?  
> What do you say, Claude?  
> continue our Gym Challenge at Stow-on-Side...  
> I’ll battle them!  
> Let me think...  

### Turn 1020 · 07:27:59

Dojo is in front; time to accept the battle.

```python
r=pick("I’ll battle them!")
print(r.get("outcome"),r.get("state",{}).get("text"))
for i in range(6):
    q=scene()
    print(q.get("outcome"),q.get("log"),q.get("state",{}).get("text"))
    if q.get("outcome")!="quiet": break
    wait(45)
```

> continue our Gym Challenge at Stow-on-Side...  
> I’ll battle them!  
> Let me think...  
> Yeah, that’s the spirit!  
> wake up Silicobra, now do you?  
> choice. We have to send you packin’.  
> It’s all for the sake of Silicobra!  
> You are challenged by the Team Yell Grunt!  

### Turn 1021 · 07:28:11

```python
for i in range(3):
    q=battle_wait()
    print(q.get("outcome"),q.get("state",{}).get("text"))
    if any("Fight" in str(t) for t in screen().get("text",[])): break
    wait(30)
print(moves())
```

> You are challenged by the Team Yell Grunt!  
> The Team Yell Grunt sent out Stunky!  
> The sunlight is harsh!  

### Turn 1022 · 07:28:32

Only neutral on Stunky, but a clean start: Low Sweep also cuts its Speed. I'll go two turns if Dojo stays healthy.

```python
r=move("Low Sweep")
print(r.get("outcome"),r.get("messages"),r.get("hp_changes"))
s=screen()
print(s.get("text"))
```

> The opposing Stunky used Feint!  
> Dojo used Low Sweep!  
> The opposing Stunky’s Speed fell!  

### Turn 1023 · 07:28:52

One more Low Sweep should finish it.

```python
r=move("Low Sweep")
print(r.get("outcome"))
s=screen()
print(s.get("text"),s.get("cursor"))
```

> The opposing Stunky used Feint!  
> Dojo used Low Sweep!  
> The opposing Stunky fainted!  
> Your Pokémon gained Exp. Points!  
> The Team Yell Grunt is about to send out Linoone.  

### Turn 1024 · 07:29:23

Linoone is Dark/Normal, 4x weak to Fighting, so Dojo stays in.

```python
r=advance()
s=screen(); print(s.get("text"))
t=str(s.get("text"))
if "No" in t:
    for o in [x[0] for x in s["text"]]:
        if o.lower().startswith("no") or "keep" in o.lower() :
            r=pick(o); print(r.get("outcome")); break
q=battle_wait(); print(q.get("outcome"))
s=screen(); print(s.get("text"))
if "Fight" in str(s.get("text")):
    r=move("Low Sweep"); print(r.get("outcome"))
```

> The Team Yell Grunt is about to send out Linoone.  
> Will you switch your Pokémon?  

### Turn 1025 · 07:29:36

Dojo at 46 HP could fall to a fast critical hit, so I'll take the free switch to a healthy Ember, whose Double Kick is also 4x.

```python
r=pick("Switch Pokémon"); wait(35)
s=screen(); print(s.get("text"),s.get("cursor"))
for i in range(6):
    s=screen()
    c=s.get("cursor")
    if c and "Ember" in str(c[0]): break
    press("DOWN"); wait(8)
s=screen(); print(s.get("cursor"))
if "Ember" in str(s.get("cursor")):
    press("A"); wait(20)
    print(screen().get("text"))
    r=pick("Swap Pokémon"); print(r.get("outcome"))
    r=battle_wait(); print(r.get("outcome"))
    if "Fight" in str(screen().get("text")):
        r=move("Double Kick"); print(r.get("outcome"))
```

> Will you switch your Pokémon?  
> It cannot be knocked out with one hit. One-hit KO moves cannot knock it out, either.  
> Boosts the Pokémon’s Speed stat in harsh sunlight.  
> Keen eyes prevent other Pokémon from lowering this Pokémon’s accuracy.  
> Powers up Fire-type moves when the Pokémon’s HP is low.  
> Dojo, switch out!  
> The Team Yell Grunt sent out Linoone!  
> Ember used Double Kick!  
> It’s super effective!  
> The Pokémon was hit 2 times!  
> The opposing Linoone fainted!  

### Turn 1026 · 07:30:27

Linoone went down without landing a hit; I'll watch what comes next.

```python
for i in range(4):
    q=battle_wait()
    print(q.get("outcome"),q.get("state",{}).get("text"))
    if q.get("outcome")!="quiet": break
    wait(30)
if screen().get("pos",[0,0,0])[0]!=0 or q.get("outcome") in ("field",):
    q=scene(); print(q.get("outcome"),q.get("log"))
```

> Your Pokémon gained Exp. Points!  
> Dojo grew to Lv. 28!  
> You defeated the Team Yell Grunt!  
> Blimey, even your battles are too noisy...  
> You got 2,400 for winning!  
> Think I’ll leave this to you, Claude.  
> Keep up the pace.  

### Turn 1027 · 07:30:50

```python
for i in range(4):
    q=battle_wait()
    print(q.get("outcome"),q.get("state",{}).get("text"))
    if q.get("outcome")!="quiet": break
    wait(30)
```

> You are challenged by the Team Yell Grunt!  
> The Team Yell Grunt sent out Liepard!  
> The sunlight is harsh!  

### Turn 1028 · 07:31:07

Low Sweep should one-shot Liepard, and its likely hits are resisted or survivable at 49 HP.

```python
r=move("Low Sweep"); print(r.get("outcome"))
s=screen(); print(s.get("text"),s.get("cursor"))
```

> The opposing Liepard used Fake Out!  
> Dojo flinched and couldn’t move!  

### Turn 1029 · 07:31:20

A high-crit Slash could just about finish Dojo at 36 HP, so I'll heal first, then Low Sweep.

```python
r=use_item("Super Potion","Dojo"); print(r.get("outcome"),r.get("messages"))
s=screen(); print(s.get("text"))
hp=0
for t in s.get("text",[]):
    m=re.match(r"(\d+)/82$",str(t[0]))
    if m: hp=int(m.group(1))
print(hp)
if hp>=48 and "Fight" in str(s.get("text")):
    r=move("Low Sweep"); print(r.get("outcome"))
```

> A spray-type medicine for treating wounds. It can be used to restore 20 HP to a single Pokémon.  
> A medicine that can be used to revive a single Pokémon that has fainted. It also restores half of the Pokémon’s max HP.  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> Which Pokémon will you use it on?  
> You used a Super Potion.  
> Dojo had its HP restored.  
> The opposing Liepard used Fury Swipes!  
> A critical hit!  
> The Pokémon was hit 2 times!  
> The opposing Liepard used Sand Attack!  
> Dojo’s accuracy fell!  
> Dojo used Low Sweep!  
> It’s super effective!  
> The opposing Liepard fainted!  
> Your Pokémon gained Exp. Points!  
> You defeated the Team Yell Grunt!  
> Ugh! Why d’you ’ave to be such a bother?!  
> You got 2,400 for winning!  

### Turn 1030 · 07:32:31

Both grunts are beaten; now the closing scene.

```python
for i in range(6):
    q=scene()
    print(q.get("outcome"),q.get("log"),q.get("state",{}).get("text"))
    if q.get("outcome")!="quiet": break
    wait(45)
film()
```

> Silicobra might wake up after all that ruckus!  
> Then there’s no point in us stickin’ around!  
> kids holler some other day!  
> You and Sawk were brilliant together!  
> last time we battled...  
> And don’t get me wrong—I can take a loss!  
> Battling means you’ve got to lose sometimes.  
> through the mud, being so rubbish like I was...  
> And I just can’t get those words out of my head!  
> If I’m weak, then people’ll think Lee’s weak, too...  
> down! He’s the unbeatable Champion!  
> out. See you around, Claude...  

### Turn 1031 · 07:33:06

```python
q=scene(); print(q.get("outcome"),q.get("log"))
wait(20)
for i in range(4):
    s=screen()
    if s.get("text"): 
        q=scene(); print(q.get("log"))
    r=walk("west",distance=5000)
    st=r.get("state",{})
    print(r.get("outcome"),st.get("pos"),r.get("nearest"),st.get("text"),st.get("candidates"))
    if r.get("outcome") in ("arrived","no path"): break
film()
```

> a look at my League Card.  
> You got Opal’s League Card!  
> You put the League Card in your album.  
> you can do when you go all out.  

### Turn 1032 · 07:33:33

```python
wait(30)
for i in range(6):
    r=walk("west",distance=5000)
    st=r.get("state",{})
    print(r.get("outcome"),st.get("pos"),r.get("nearest"),st.get("text"),st.get("candidates"))
    if r.get("outcome") in ("arrived","no path","partway"): break
    if st.get("text"): break
film()
```

### Turn 1033 · 07:33:40

A Trainer battle; Dojo leads at 68 of 82, so let's see what she sends out.

```python
q=scene(); print(q.get("outcome"),q.get("log"))
for i in range(5):
    q=battle_wait()
    print(q.get("outcome"),q.get("state",{}).get("text"))
    if q.get("outcome")!="quiet": break
    wait(30)
```

> You are challenged by Beauty Anita!  
> Beauty Anita sent out Clefairy!  
> The sunlight is harsh!  

### Turn 1034 · 07:34:00

Clefairy's Fairy moves threaten Dojo; Ember resists them and has sun-boosted Flame Charge, so I'll switch.

```python
r=pick("Pokémon"); wait(35)
for i in range(6):
    c=screen().get("cursor")
    if c and "Ember" in str(c[0]): break
    press("DOWN"); wait(8)
c=screen().get("cursor")
if c and "Ember" in str(c[0]):
    press("A"); wait(20)
    r=pick("Swap Pokémon"); print(r.get("outcome"))
    r=battle_wait(); print(r.get("outcome"))
    if "Fight" in str(screen().get("text")):
        r=move("Flame Charge"); print(r.get("outcome"),r.get("state",{}).get("hp_bar_percent"))
```

> It cannot be knocked out with one hit. One-hit KO moves cannot knock it out, either.  
> Boosts the Pokémon’s Speed stat in harsh sunlight.  
> Keen eyes prevent other Pokémon from lowering this Pokémon’s accuracy.  
> Powers up Fire-type moves when the Pokémon’s HP is low.  
> Dojo, switch out!  
> The opposing Clefairy used Metronome!  
> Waggling a finger let it use Sludge Wave!  
> The opposing Clefairy used Sludge Wave!  
> Ember used Flame Charge!  
> Ember’s Speed rose!  
> Ember fell in love!  
> Waggling a finger let it use Mud Shot!  
> The opposing Clefairy used Mud Shot!  
> It’s super effective!  
> Ember’s Speed fell!  

### Turn 1035 · 07:35:21

Ember is infatuated at 39 HP and Metronome is unpredictable, so a full-HP Talon is the safer finisher.

```python
r=pick("Pokémon"); wait(35)
for i in range(6):
    c=screen().get("cursor")
    if c and "Talon" in str(c[0]): break
    press("DOWN"); wait(8)
c=screen().get("cursor")
if c and "Talon" in str(c[0]):
    press("A"); wait(20)
    r=pick("Swap Pokémon"); print(r.get("outcome"))
    r=battle_wait(); print(r.get("outcome"))
    s=screen(); hp=[t[0] for t in s.get("text",[]) if "/85" in str(t[0])]
    print(hp)
    if "Fight" in str(s.get("text")) and hp and int(hp[0].split("/")[0])>=45:
        r=move("Pluck"); print(r.get("outcome"),r.get("state",{}).get("hp_bar_percent"))
```

> Powers up Fire-type moves when the Pokémon’s HP is low.  
> Boosts the Pokémon’s Speed stat in harsh sunlight.  
> Keen eyes prevent other Pokémon from lowering this Pokémon’s accuracy.  
> Good job, Ember!  
> Just a little more! Hang in there, Talon!  
> The opposing Clefairy used Metronome!  
> Waggling a finger let it use Hold Back!  
> The opposing Clefairy used Hold Back!  
> Talon used Pluck!  
> Talon fell in love!  
> The opposing Clefairy fainted!  
> Your Pokémon gained Exp. Points!  
> Acorn grew to Lv. 30!  
> the move Nature Power.  
> replaced with Nature Power?  

### Turn 1036 · 07:36:29

Nature Power isn't worth a slot on Acorn; I'll keep the old moves and finish up.

```python
r=pick("Keep old moves"); print(r.get("outcome"),r.get("state",{}).get("text"))
wait(20)
for i in range(6):
    q=battle_wait()
    print(q.get("outcome"),q.get("state",{}).get("text"))
    if q.get("outcome")!="quiet": break
    wait(30)
```

> Sage grew to Lv. 29!  
> Ember grew to Lv. 31!  
> Wick grew to Lv. 29!  
> Beauty Anita is about to send out Clefable.  

### Turn 1037 · 07:37:08

Clefable may carry strong special Fairy moves; Sage has full HP and the best Special Defense, so I'll take the free switch to Sage.

```python
advance(); wait(20)
r=pick("Switch Pokémon"); print(r.get("outcome")); wait(35)
for i in range(6):
    c=screen().get("cursor")
    if c and "Sage" in str(c[0]): break
    press("DOWN"); wait(8)
c=screen().get("cursor")
if c and "Sage" in str(c[0]):
    press("A"); wait(20)
    r=pick("Swap Pokémon"); print(r.get("outcome"))
    r=battle_wait(); print(r.get("outcome"))
    if "Fight" in str(screen().get("text")):
        r=move("Air Slash"); print(r.get("outcome"),r.get("state",{}).get("hp_bar_percent"))
```

> Beauty Anita is about to send out Clefable.  
> Will you switch your Pokémon?  
> Keen eyes prevent other Pokémon from lowering this Pokémon’s accuracy.  
> Boosts the Pokémon’s Speed stat in harsh sunlight.  
> Talon, switch out!  
> Beauty Anita sent out Clefable!  
> Sage used Air Slash!  
> The opposing Clefable flinched and couldn’t move!  

### Turn 1038 · 07:37:58

Air Slash takes 32% and Sage moves first; I'll continue while Sage's HP stays comfortable.

```python
def hp():
    for t in screen().get("text",[]):
        m=re.match(r"(\d+)/99$",str(t[0]))
        if m: return int(m.group(1))
prev=99; big=30
for i in range(5):
    h=hp()
    if h is None: break
    big=max(big,prev-h); prev=h
    if h<1.6*big: print("stop",h,big); break
    r=move("Air Slash"); print(r.get("outcome"),r.get("state",{}).get("hp_bar_percent"))
    if r.get("outcome")!="commands": break
```

> Sage used Air Slash!  
> The opposing Clefable flinched and couldn’t move!  
> The opposing Clefable used Metronome!  
> Waggling a finger let it use Head Charge!  
> The opposing Clefable used Head Charge!  

### Turn 1039 · 07:38:34

Clefable is at 3% and Sage is faster; Extrasensory never misses here, so it finishes.

```python
r=move("Extrasensory"); print(r.get("outcome"),r.get("state",{}).get("text"))
if r.get("outcome")=="quiet":
    wait(30); r=battle_wait(); print(r.get("outcome"),r.get("state",{}).get("text"))
if r.get("outcome")=="field":
    q=scene(); print(q.get("outcome"),q.get("log"))
```

> Sage used Extrasensory!  
> The opposing Clefable fainted!  
> Your Pokémon gained Exp. Points!  
> Dojo grew to Lv. 29!  
> You defeated Beauty Anita!  
> no matter where you go.  
> You got 2,880 for winning!  

### Turn 1040 · 07:39:14

I'll heal Ember, Sage and Dojo, put Talon in front (many Ground types out here), and then try the grass for my Route 6 catch.

```python
r=use_item("Super Potion",["Ember","Sage","Dojo"])
print(r.get("used"),r.get("reason"))
r=swap("Dojo","Talon"); print(r.get("order"),r.get("party"))
```

> Head to Stow-on-Side next!  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> Which Pokémon will you use it on?  
> Which Pokémon do you want to swap with?  

### Turn 1041 · 07:40:18

A small wild Pokémon is close by; I'll walk into it for my Route 6 encounter.

```python
r=follow(240,187,124,205)
print(r.get("outcome"),r.get("state",{}).get("pos"),r.get("state",{}).get("text"))
for i in range(2):
    wait(20)
q=None
if (screen().get("pos") or [1])[0]==0:
    q=battle_wait(); print(q.get("outcome"),q.get("state",{}).get("text"))
film()
```

> You encountered a wild Yamask!  
> I know you can do it!  
> The sunlight is harsh!  

### Turn 1042 · 07:40:35

A Galarian Yamask, Ground/Ghost at Lv32: a great catch. Its catch rate is high, so I'll throw Great Balls straight away.

```python
for i in range(4):
    r=use_item("Great Ball",None)
    print(r.get("outcome"),r.get("messages"),r.get("state",{}).get("hp_bar_percent"),r.get("state",{}).get("text"))
    if r.get("outcome")!="commands": break
    h=(r.get("state",{}).get("hp_bar_percent") or screen().get("hp_bar_percent") or {}).get("own",0)
    print(h)
    if h<50: break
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
> Yamask was caught!  
> Your Pokémon gained Exp. Points!  
> Talon grew to Lv. 32!  
> A clay slab with cursed engravings took possession of a Yamask. The slab is said to be absorbing the Yamask’s dark power.  

### Turn 1043 · 07:41:29

Caught on the first ball. I'll name it Slate and take it in Acorn's place, since it's immune to the next Gym's Fighting moves.

```python
press("A"); wait(40)
r=pick("Yes"); print(r.get("outcome"))
wait(20)
type_name("Slate"); wait(40)
s=screen(); print(s.get("text"))
r=pick("Add to your party"); print(r.get("outcome"),r.get("state",{}).get("text"))
wait(20); advance(); wait(30)
s=screen(); print(s.get("text"),s.get("cursor"))
for i in range(6):
    c=screen().get("cursor")
    if c and "Acorn" in str(c[0]): break
    press("DOWN"); wait(8)
print(screen().get("cursor"))
film()
```

> A clay slab with cursed engravings took possession of a Yamask. The slab is said to be absorbing the Yamask’s dark power.  
> Where do you want to send Slate to?  
> Please select a Pokémon to swap from your party.  

### Turn 1044 · 07:42:00

```python
press("A"); wait(30)
r=scene(); print(r.get("outcome"),r.get("log"))
s=screen(); print(s.get("text"),s.get("pos"))
if s.get("pos",[0])[0]!=0 and not s.get("text"):
    for i in range(6):
        r=walk("west",distance=5000)
        st=r.get("state",{})
        print(r.get("outcome"),st.get("pos"),r.get("nearest"),r.get("feature"),r.get("why"),st.get("text"),st.get("candidates"))
        if r.get("outcome") in ("arrived","no path","partway"): break
        if st.get("text"): break
film()
```

> and Acorn will be sent to a Box.  

### Turn 1045 · 07:42:35

I'll run from this Duskull, since Route 6's catch is already used, and then keep heading west toward the ladder.

```python
r=pick("Run")
print(r.get("outcome"))
b=battle_wait()
wait(45)
s=screen()
print(s.get("pos"),s.get("text"))
if s.get("pos") and s["pos"][0]!=0:
    for i in range(4):
        w=walk("west",distance=4000,center=False)
        print(w.get("outcome"),w.get("state",{}).get("pos"),w.get("why"),w.get("nearest"),w.get("feature"))
        if w.get("outcome") in ("screen changed","not in field","no path"):
            break
    s=screen()
    print(s.get("pos"),s.get("candidates"),s.get("exits"))
film()
```

> You got away safely!  

### Turn 1046 · 07:42:50

A wild Yamask appeared, so I'll flee again and head for the ladder on the left.

```python
b=battle_wait()
print(b.get("outcome"))
r=pick("Run")
print(r.get("outcome"))
b=battle_wait()
wait(40)
s=screen()
print(s.get("pos"),s.get("candidates"))
if s.get("pos") and s["pos"][0]!=0:
    for i in range(5):
        w=walk("west",distance=2500,center=False)
        print(w.get("outcome"),w.get("state",{}).get("pos"),w.get("why"),w.get("nearest"),w.get("feature"))
        if w.get("outcome") in ("screen changed","not in field","no path","arrived"):
            break
    s=screen()
    print(s.get("pos"),s.get("candidates"),s.get("exits"))
film()
```

> You encountered a wild Yamask!  
> I know you can do it!  
> The sunlight is harsh!  
> You got away safely!  

### Turn 1047 · 07:43:04

I ran past the ladder into the next patch of grass. I'll flee, then look at where the ladder is.

```python
b=battle_wait()
print(b.get("outcome"), b.get("state",{}).get("text"))
r=pick("Run")
print(r.get("outcome"))
b=battle_wait()
wait(40)
s=screen()
print(s.get("pos"),s.get("candidates"),s.get("exits"),s.get("blocked"))
if s.get("pos") and s["pos"][0]!=0:
    w=go(25500,29900)
    print(w.get("outcome"),w.get("state",{}).get("pos"),w.get("why"),w.get("nearest"))
```

> You encountered a wild Silicobra!  
> I know you can do it!  
> The sunlight is harsh!  
> You got away safely!  

### Turn 1048 · 07:43:25

The ladder is to my right, so I'll go to its base and climb.

```python
f=follow(240,185,460,203)
print(f.get("outcome"),f.get("state",{}).get("pos"))
s=screen(); print(s.get("pos"),s.get("candidates"))
if s.get("pos") and s["pos"][0]!=0:
    p=pad([[40,[0,1]]])
    press("A")
    wait(60)
    s=screen(); print(s.get("pos"),s.get("text"))
    pad([[60,[0,1]]])
    print(screen().get("pos"))
film()
```

### Turn 1049 · 07:43:37

The ladder is slightly to my left, so I'll line up at its foot and climb.

```python
g=go(26145,29960)
print(g.get("outcome"),g.get("state",{}).get("pos"))
pad([[25,[0,1]]])
press("A")
wait(75)
s=screen(); print(s.get("pos"),s.get("text"))
if s.get("pos") and s["pos"][1]<100:
    pad([[90,[0,1]]])
    print(screen().get("pos"))
film()
```

### Turn 1050 · 07:43:50

I'm a little left of the ladder now, and comparing the two views puts it at about x = 26160.

```python
g=go(26162,29985)
print(g.get("outcome"),g.get("state",{}).get("pos"))
p=screen().get("pos")
if p and abs(p[0]-26162)>15:
    dx=26162-p[0]
    stick(0.5 if dx>0 else -0.5,0,max(2,int(abs(dx)/8)))
    print(screen().get("pos"))
pad([[25,[0,1]]])
print(screen().get("pos"))
press("A")
wait(75)
s=screen(); print(s.get("pos"),s.get("text"))
film()
```

### Turn 1051 · 07:44:01

I'm on the ladder, so I'll hold up to climb and then look at the next tier.

```python
pad([[110,[0,1]]])
s=screen(); print(s.get("pos"),s.get("candidates"),s.get("exits"))
pad([[60,[0,1]]])
wait(20)
s=screen(); print(s.get("pos"),s.get("candidates"),s.get("exits"))
film()
```

### Turn 1052 · 07:44:12

The next ladder is up and to the right, so I'll see whether the tools can route me there.

```python
g=go(26380,29080)
print({k:v for k,v in g.items() if k!='state'}, g.get("state",{}).get("pos"))
s=screen(); print(s.get("pos"),s.get("text"))
film()
```

### Turn 1053 · 07:44:34

There's no direct route up, so I'll check the way beside the pool to the northwest first, then the east side.

```python
for d in ["northwest","north","east"]:
    w=walk(d,distance=1500,center=False)
    print(d,w.get("outcome"),w.get("state",{}).get("pos"),w.get("why"),w.get("nearest"),w.get("feature"),w.get("trail"))
    wait(10)
film()
```

### Turn 1054 · 07:44:46

That way ends at the dark pool, so I'll try the east side of this ledge.

```python
g=go(26200,29680)
print(g.get("outcome"),g.get("state",{}).get("pos"))
for d in ["east","southeast","northeast","east","northeast"]:
    w=walk(d,distance=2500,center=False)
    print(d,w.get("outcome"),w.get("state",{}).get("pos"),w.get("why"),w.get("nearest"),w.get("feature"))
film()
```

### Turn 1055 · 07:45:01

This ledge only holds a fishing pool, so it's a dead end. I'll climb back down and follow the ground path west.

```python
pad([[20,[0.8,-0.6]]])
g=go(26155,29690)
print(g.get("outcome"),g.get("state",{}).get("pos"))
if g.get("outcome")!="arrived":
    pad([[25,[1,-0.4]]])
    g=go(26155,29690); print(g.get("outcome"),g.get("state",{}).get("pos"))
pad([[130,[0,-1]]])
s=screen(); print(s.get("pos"))
if s["pos"][1]<100:
    for i in range(4):
        w=walk("west",distance=6000,center=False)
        print(w.get("outcome"),w.get("state",{}).get("pos"),w.get("why"),w.get("nearest"),w.get("feature"))
        if w.get("outcome") in ("screen changed","not in field","no path"): break
film()
```

### Turn 1056 · 07:45:10

I'm just right of the ladder's line, so I'll nudge left, climb down, and head west along the ground.

```python
stick(-0.5,0,5)
print(screen().get("pos"))
pad([[130,[0,-1]]])
s=screen(); print(s.get("pos"))
if s["pos"][1]>250:
    stick(-0.5,0,5)
    pad([[130,[0,-1]]])
    s=screen(); print(s.get("pos"))
if s["pos"][1]<250:
    for i in range(4):
        w=walk("west",distance=6000,center=False)
        print(w.get("outcome"),w.get("state",{}).get("pos"),w.get("why"),w.get("nearest"),w.get("feature"))
        if w.get("outcome") in ("screen changed","not in field","no path"): break
film()
```

### Turn 1057 · 07:45:22

It's another wild battle in the grass. I'll flee, then take the bare road just south of the grass.

```python
b=battle_wait()
print(b.get("outcome"), b.get("state",{}).get("text"))
r=pick("Run")
b=battle_wait(); wait(40)
s=screen(); print(b.get("outcome"),s.get("pos"))
if s.get("pos") and s["pos"][0]!=0:
    x,h,z=s["pos"]
    g=go(x-250,z+600)
    print(g.get("outcome"),g.get("state",{}).get("pos"),g.get("nearest"))
    for i in range(4):
        w=walk("west",distance=6000,center=False)
        print(w.get("outcome"),w.get("state",{}).get("pos"),w.get("why"),w.get("nearest"),w.get("feature"))
        if w.get("outcome") in ("screen changed","not in field","no path"): break
film()
```

> You encountered a wild Duskull!  
> I know you can do it!  
> The sunlight is harsh!  
> You got away safely!  

### Turn 1058 · 07:45:35

I've hit another random encounter, but there's a second ladder and a person just to the west. I'll flee and head for that ladder.

```python
b=battle_wait()
print(b.get("outcome"), b.get("state",{}).get("text"))
r=pick("Run")
b=battle_wait(); wait(40)
s=screen(); print(b.get("outcome"),s.get("pos"),s.get("candidates"))
if s.get("pos") and s["pos"][0]!=0:
    x,h,z=s["pos"]
    for i in range(3):
        g=go(x-420,z-60)
        print(g.get("outcome"),g.get("state",{}).get("pos"),g.get("nearest"))
        if g.get("outcome") not in ("wild alert","route changed"): break
film()
```

> You encountered a wild Yamask!  
> I know you can do it!  
> The sunlight is harsh!  
> You got away safely!  

### Turn 1059 · 07:45:51

There are two ladders side by side, with a pair of Trainers between them. I'll climb the nearer one to see where it leads.

```python
g=go(24680,30130)
print(g.get("outcome"),g.get("state",{}).get("pos"),g.get("nearest"))
s=screen(); print(s.get("pos"),s.get("text"))
film()
```

### Turn 1060 · 07:45:56

I'm almost lined up with the ladder. A Maractus is approaching, so I'll climb quickly.

```python
stick(0.5,0,5)
print(screen().get("pos"))
pad([[25,[0,1]]])
s=screen(); print(s.get("pos"))
if s.get("pos") and s["pos"][1]<345 and s["pos"][0]!=0:
    stick(0.5,0,5)
    pad([[25,[0,1]]])
    s=screen(); print(s.get("pos"))
if s.get("pos") and s["pos"][1]>345:
    pad([[230,[0,1]]])
    s=screen(); print(s.get("pos"),s.get("text"),s.get("candidates"))
film()
```

### Turn 1061 · 07:46:06

A backpacker spotted me on the ledge, so I'll follow the dialogue into the battle.

```python
for i in range(4):
    s=scene()
    print(s.get("outcome"),s.get("log"),s.get("state",{}).get("text"))
    if s.get("state",{}).get("cursor"): break
    wait(45)
b=battle_wait()
print(b.get("outcome"),b.get("state",{}).get("text"))
m=moves()
print(m)
```

> battle a Gym Challenger.  
> You are challenged by Backpacker Diane!  
> Backpacker Diane sent out Sawk!  
> I know you can do it!  
> The sunlight is harsh!  

### Turn 1062 · 07:46:28

Her lead is Sawk. Talon resists Fighting and hits it for double damage, so I'll use Pluck.

```python
m=move("Pluck")
st=m.get("state",{})
print(m.get("outcome"),m.get("messages"),m.get("hp_changes"),st.get("text"))
own=(st.get("hp_bar_percent") or {}).get("own",0)
c=st.get("cursor")
if c and c[0]=="Fight" and own>65 and any(t[0]=="Sawk" for t in st.get("text",[])):
    m=move("Pluck"); st=m.get("state",{})
    print(m.get("outcome"),m.get("messages"),st.get("text"))
```

> The opposing Sawk used Low Sweep!  
> It’s not very effective...  
> Talon’s Speed fell!  
> Talon used Pluck!  
> It’s super effective!  

### Turn 1063 · 07:46:48

Pluck took 55% and Sawk only did 22, so a second Pluck should finish it.

```python
m=move("Pluck"); st=m.get("state",{})
print(m.get("outcome"),st.get("text"))
if m.get("outcome")!="commands":
    b=battle_wait(); print(b.get("outcome"),b.get("state",{}).get("text"))
```

> The opposing Sawk used Bulk Up!  
> The opposing Sawk’s Attack rose!  
> The opposing Sawk’s Defense rose!  
> Talon used Pluck!  
> It’s super effective!  

### Turn 1064 · 07:47:10

Sawk is at 8%. Even a boosted critical Low Sweep shouldn't take 56 HP, so I'll finish it.

```python
m=move("Pluck"); st=m.get("state",{})
print(m.get("outcome"),st.get("text"))
if m.get("outcome")=="quiet":
    b=battle_wait(); print(b.get("outcome"),b.get("state",{}).get("text"))
```

> The opposing Sawk used Low Sweep!  
> It’s not very effective...  
> Talon’s Speed fell!  
> Talon used Pluck!  
> It’s super effective!  
> The opposing Sawk fainted!  
> Your Pokémon gained Exp. Points!  
> You defeated Backpacker Diane!  
> Muy dramático! Fantástico!  
> You got 2,232 for winning!  

### Turn 1065 · 07:47:46

I won. I'll heal Talon, then head for the left-hand ladder behind the backpacker, since Stow-on-Side lies to the west.

```python
u=use_item("Super Potion","Talon")
print(u.get("used"),u.get("reason"),u.get("party"))
for i in range(3):
    g=go(24100,29300)
    print(g.get("outcome"),g.get("state",{}).get("pos"),g.get("nearest"))
    if g.get("outcome") not in ("wild alert","route changed","approaching motion"): break
s=screen(); print(s.get("pos"),s.get("candidates"))
film()
```

> Head to Stow-on-Side next!  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> Which Pokémon will you use it on?  

### Turn 1066 · 07:48:44

The ladder is just up and to my left, so I'll line up at its base and climb.

```python
f=follow(240,182,204,132)
print(f.get("outcome"),f.get("state",{}).get("pos"),f.get("rotation"))
p0=screen().get("pos")
pad([[25,[0,1]]])
s=screen(); print(s.get("pos"))
if s["pos"][1]>795:
    pad([[230,[0,1]]])
    s=screen(); print(s.get("pos"),s.get("text"))
film()
```

### Turn 1067 · 07:48:51

The ladder is about 160 units to my left, so I'll shift over and climb.

```python
g=go(23885,28800)
print(g.get("outcome"),g.get("state",{}).get("pos"),g.get("nearest"))
for i in range(3):
    pad([[25,[0,1]]])
    s=screen(); print(s.get("pos"))
    if s["pos"][1]>795: break
    dx=23885-s["pos"][0]
    if abs(dx)>10: stick(0.5 if dx>0 else -0.5,0,max(3,min(20,int(abs(dx)/8))))
if s["pos"][1]>795:
    pad([[260,[0,1]]])
    s=screen(); print(s.get("pos"),s.get("text"))
film()
```

### Turn 1068 · 07:49:07

I've reached the top, and a red-roofed gate and town are visible to the upper left. I'll head northwest around the tent.

```python
g=go(23500,27800)
print(g.get("outcome"),g.get("state",{}).get("pos"),g.get("nearest"))
for d,n in [("west",3000),("northwest",4000),("north",4000)]:
    w=walk(d,distance=n,center=False)
    print(d,w.get("outcome"),w.get("state",{}).get("pos"),w.get("why"),w.get("nearest"),w.get("feature"),w.get("state",{}).get("text"))
    if w.get("outcome") in ("screen changed","not in field"): break
s=screen(); print(s.get("pos"),s.get("place"),s.get("exits"),s.get("text"))
film()
```

### Turn 1069 · 07:49:17

I'm wedged behind the tent, so I'll back out to the south and go around the camper.

```python
pad([[14,[1,-0.6]]])
print(screen().get("pos"))
r=walk_path([[24000,27850],[23800,28050],[23350,28050],[23100,27700]],tol=120,skip=True)
print(r.get("outcome"),r.get("waypoints"))
s=screen(); print(s.get("pos"))
w=walk("west",distance=4000,center=False)
print(w.get("outcome"),w.get("state",{}).get("pos"),w.get("why"),w.get("nearest"),w.get("feature"))
film()
```

### Turn 1070 · 07:49:26

That's the fossil researcher, and I have no fossils. I'll go past her toward the town gate in the north-west.

```python
for d,n in [("north",3000),("northwest",3000),("north",4000),("northwest",3000)]:
    w=walk(d,distance=n,center=False)
    print(d,w.get("outcome"),w.get("state",{}).get("pos"),w.get("why"),w.get("nearest"),w.get("feature"),w.get("state",{}).get("text"))
    if w.get("outcome") in ("screen changed","not in field") or w.get("state",{}).get("text"): break
s=screen(); print(s.get("pos"),s.get("place"),s.get("exits"),s.get("text"))
film()
```

### Turn 1071 · 07:49:34

The north side is walled off by ruins, so I'll follow this level west.

```python
for d,n in [("west",6000),("southwest",4000),("west",6000),("northwest",5000),("north",5000)]:
    for k in range(3):
        w=walk(d,distance=n,center=False)
        print(d,w.get("outcome"),w.get("state",{}).get("pos"),w.get("nearest"),w.get("feature"),w.get("state",{}).get("text"))
        if w.get("outcome") not in ("wild alert","approaching motion","route changed","position changed"): break
    if w.get("outcome") in ("screen changed","not in field") or w.get("state",{}).get("text"): break
s=screen(); print(s.get("pos"),s.get("place"),s.get("exits"),s.get("text"))
film()
```

### Turn 1072 · 07:49:42

This researcher's ledge is a dead end to the west. I'll check the east side of the plateau, by the item ball.

```python
for d,n in [("southeast",1000),("east",6000),("northeast",5000),("north",5000)]:
    for k in range(3):
        w=walk(d,distance=n,center=False)
        print(d,w.get("outcome"),w.get("state",{}).get("pos"),w.get("nearest"),w.get("feature"),w.get("state",{}).get("text"))
        if w.get("outcome") not in ("wild alert","approaching motion","route changed","position changed"): break
    if w.get("outcome") in ("screen changed","not in field") or w.get("state",{}).get("text"): break
s=screen(); print(s.get("pos"),s.get("place"),s.get("exits"),s.get("text"))
film()
```

### Turn 1073 · 07:49:53

It's closed off here too, so the other ladder must be the way on. I'll grab this item since it's right next to me, then climb back down.

```python
f=follow(240,184,84,226,talk=True)
print(f.get("outcome"),f.get("state",{}).get("pos"),f.get("state",{}).get("text"))
s=screen()
if not s.get("text"):
    press("A"); wait(20)
sc=scene(); print(sc.get("outcome"),sc.get("log"))
g=go(23900,28560); print(g.get("outcome"),g.get("state",{}).get("pos"))
film()
```

### Turn 1074 · 07:50:07

I missed the item and it isn't worth chasing. I'll climb down and make for the right-hand ladder.

```python
stick(0.5,0,4)
pad([[250,[0,-1]]])
s=screen(); print(s.get("pos"))
if s["pos"][1]>1300:
    dx=23918-s["pos"][0]
    stick(0.5 if dx>0 else -0.5,0,4)
    pad([[250,[0,-1]]]); s=screen(); print(s.get("pos"))
if s["pos"][1]<850:
    for i in range(3):
        g=go(24990,29180)
        print(g.get("outcome"),g.get("state",{}).get("pos"),g.get("nearest"))
        if g.get("outcome") not in ("wild alert","route changed","approaching motion","position changed"): break
film()
```

### Turn 1075 · 07:50:18

I'm already on the right-hand ladder, so I'll climb to the top.

```python
pad([[280,[0,1]]])
s=screen(); print(s.get("pos"),s.get("text"),s.get("candidates"),s.get("exits"))
film()
```

### Turn 1076 · 07:50:27

A Model Trainer is challenging me, and Talon leads with 81/87 HP.

```python
for i in range(4):
    s=scene()
    print(s.get("outcome"),s.get("log"))
    if s.get("outcome")=="battle" or s.get("state",{}).get("cursor"): break
    wait(40)
b=battle_wait()
print(b.get("outcome"),b.get("state",{}).get("text"))
```

> You are challenged by Model Nicola!  
> Model Nicola sent out Skorupi!  
> I know you can do it!  
> The sunlight is harsh!  

### Turn 1077 · 07:50:47

Skorupi is weak to Flying, so Pluck should take it in two hits.

```python
m=move("Pluck"); st=m.get("state",{})
print(m.get("outcome"),st.get("text"))
if m.get("outcome")=="quiet":
    b=battle_wait(); st=b.get("state",{}); print(b.get("outcome"),st.get("text"))
own=(screen().get("hp_bar_percent") or {}).get("own",0)
c=screen().get("cursor")
if c and c[0]=="Fight" and own>60 and any(t[0]=="Skorupi" for t in screen().get("text",[])):
    m=move("Pluck"); st=m.get("state",{})
    print(m.get("outcome"),st.get("text"))
```

> Talon used Pluck!  
> It’s super effective!  
> The opposing Skorupi used Bug Bite!  
> It’s not very effective...  
> The opposing Skorupi fainted!  
> Your Pokémon gained Exp. Points!  
> Model Nicola is about to send out Pawniard.  

### Turn 1078 · 07:51:27

Pawniard is Dark/Steel, so Fighting hits it for four times damage. I'll switch to Dojo at the free prompt.

```python
a=advance()
print(a.get("log"),a.get("state",{}).get("text"),a.get("state",{}).get("cursor"))
wait(10)
r=pick("Switch Pokémon"); print(r.get("outcome"))
wait(35)
s=screen(); print(s.get("text"),s.get("cursor"))
for i in range(6):
    c=screen().get("cursor")
    if c and c[0]=="Dojo": break
    press("DOWN")
c=screen().get("cursor"); print(c)
if c and c[0]=="Dojo":
    press("A"); wait(20)
    r=pick("Swap Pokémon"); print(r.get("outcome"))
    b=battle_wait(); print(b.get("outcome"),b.get("state",{}).get("text"))
```

> Model Nicola is about to send out Pawniard.  
> Will you switch your Pokémon?  
> Keen eyes prevent other Pokémon from lowering this Pokémon’s accuracy.  
> The Pokémon exchanges Abilities with a Pokémon that hits it with a move that makes direct contact.  
> It cannot be knocked out with one hit. One-hit KO moves cannot knock it out, either.  
> Talon, switch out!  
> Model Nicola sent out Pawniard!  

### Turn 1079 · 07:52:01

Dojo gets a four-times effective Low Sweep here.

```python
m=move("Low Sweep"); st=m.get("state",{})
print(m.get("outcome"),st.get("text"),st.get("cursor"))
if m.get("outcome")=="quiet":
    wait(30); b=battle_wait(); st=b.get("state",{}); print(b.get("outcome"),st.get("text"),st.get("cursor"))
```

> Dojo used Low Sweep!  
> It’s super effective!  
> The opposing Pawniard fainted!  
> Your Pokémon gained Exp. Points!  
> Sage grew to Lv. 30!  
> You defeated Model Nicola!  
> will never fade.  
> You got 3,600 for winning!  

### Turn 1080 · 07:52:58

Nicola is beaten, so I'll walk on along the upper path to the northeast and look for the way to Stow-on-Side.

```python
s=screen()
print(s.get("exits"), s.get("candidates",[])[:25])
r=walk("northeast",distance=2500)
print(r.get("outcome"), r.get("why"), r.get("nearest"))
s=screen()
print(s.get("pos"), s.get("text"), s.get("exits"))
film()
```

### Turn 1081 · 07:53:04

The passage opens to the northwest past this person, so I'll step around them and head for the opening toward the ruins.

```python
r=walk("north",distance=1500)
print(r.get("outcome"), r.get("why"))
s=screen(); print(s.get("pos"), s.get("text"))
if not s.get("text") and s.get("pos",[0])[0]:
    r=walk("northwest",distance=2500)
    print(r.get("outcome"), r.get("why"))
    s=screen(); print(s.get("pos"), s.get("text"), s.get("exits"))
film()
```

### Turn 1082 · 07:53:11

The person is standing right in my path, so I'll back up a little, pass on the left side and head for the bright opening.

```python
r=pad([[10,[0,-1]],[14,[-1,-0.2]],[30,[-0.6,0.8]]])
s=screen(); print(s.get("pos"), s.get("text"))
if not s.get("text") and s.get("pos",[0])[0]:
    for d in ("northwest","north","northwest"):
        r=walk(d,distance=1500)
        s=screen(); print(d, r.get("outcome"), s.get("pos"), s.get("text"))
        if s.get("text") or not s.get("pos",[0])[0]: break
film()
```

> Pokémon is art, too, if we both give it our all!  

### Turn 1083 · 07:53:16

It's a Trainer battle with an Artist, so I'll advance and see what comes out against Talon.

```python
r=advance()
r=scene()
print(r.get("outcome"))
r=battle_wait()
s=screen(); print(s.get("text"))
```

> You are challenged by Artist Duncan!  
> Artist Duncan sent out Koffing!  
> I know you can do it!  
> The sunlight is harsh!  
> Neutralizing gas filled the area!  

### Turn 1084 · 07:53:40

Koffing has high Defense but is weak to Psychic, so I'll switch to Sage and use Extrasensory.

```python
pick("Pokémon"); wait(35)
s=screen(); print(s.get("text"), s.get("cursor"))
for i in range(6):
    s=screen(); c=s.get("cursor")
    if c and "Sage" in str(c[0]): break
    press("DOWN"); wait(6)
print(screen().get("cursor"))
press("A"); wait(20)
r=pick("Swap Pokémon"); print(r.get("outcome"))
r=battle_wait(); print(r.get("outcome"))
s=screen()
if any(t[0]=="Fight" for t in s.get("text") or []) and any(t[0]=="Sage" for t in s.get("text")):
    move("Extrasensory")
```

> Keen eyes prevent other Pokémon from lowering this Pokémon’s accuracy.  
> The Pokémon exchanges Abilities with a Pokémon that hits it with a move that makes direct contact.  
> Talon, switch out!  
> The opposing Koffing used Self-Destruct!  
> The opposing Koffing fainted!  
> The effects of the neutralizing gas wore off!  
> Your Pokémon gained Exp. Points!  
> Artist Duncan is about to send out Sudowoodo.  

### Turn 1085 · 07:54:27

Koffing blew itself up and Sage survived. Sudowoodo is a Rock type, so I'll use the free switch to Dojo and hit it with Low Sweep.

```python
advance()
r=pick("Switch Pokémon"); print(r.get("outcome"))
wait(35)
for i in range(6):
    c=screen().get("cursor")
    if c and "Dojo" in str(c[0]): break
    press("DOWN"); wait(6)
c=screen().get("cursor"); print(c)
if c and "Dojo" in str(c[0]):
    press("A"); wait(20)
    r=pick("Swap Pokémon"); print(r.get("outcome"))
    r=battle_wait(); print(r.get("outcome"))
    names=[t[0] for t in screen().get("text") or []]
    if "Fight" in names and "Dojo" in names:
        move("Low Sweep")
```

> Artist Duncan is about to send out Sudowoodo.  
> Will you switch your Pokémon?  
> Keen eyes prevent other Pokémon from lowering this Pokémon’s accuracy.  
> The Pokémon exchanges Abilities with a Pokémon that hits it with a move that makes direct contact.  
> It cannot be knocked out with one hit. One-hit KO moves cannot knock it out, either.  
> Sage, switch out!  
> Artist Duncan sent out Sudowoodo!  
> Dojo used Low Sweep!  
> It’s super effective!  
> The opposing Sudowoodo’s Speed fell!  
> The opposing Sudowoodo used Slam!  

### Turn 1086 · 07:55:20

Low Sweep did 57% and Dojo moves first, so one more should finish Sudowoodo.

```python
r=move("Low Sweep")
print(r.get("outcome"))
if r.get("outcome") not in ("commands","field"):
    r=battle_wait(); print(r.get("outcome"))
    r=scene(); print(r.get("outcome"))
s=screen(); print(s.get("pos"), s.get("text"))
```

> Dojo used Low Sweep!  
> It’s super effective!  
> The opposing Sudowoodo fainted!  
> Your Pokémon gained Exp. Points!  
> Dojo grew to Lv. 30!  
> the move Retaliate.  
> replaced with Retaliate?  

### Turn 1087 · 07:55:52

Retaliate adds 70-power Normal coverage, which is worth more than Quick Guard, so I'll replace that.

```python
r=pick("Forget an old move"); print(r.get("outcome"))
wait(40)
r=pick("Quick Guard"); print(r.get("outcome"))
wait(20)
s=screen(); print(s.get("text"))
r=pick("Yes"); print(r.get("outcome"))
wait(30)
advance()
r=battle_wait(); print(r.get("outcome"))
r=scene(); print(r.get("outcome"))
s=screen(); print(s.get("pos"), s.get("text"))
```

> replaced with Retaliate?  
> The target is quickly kicked twice in succession using both feet.  
> The user protects itself and its allies from priority moves.  
> and learn Retaliate?  
> Dojo forgot Quick Guard!  
> And it learned Retaliate instead!  
> Wick grew to Lv. 30!  
> You defeated Artist Duncan!  
> completely fascinated by them.  
> You got 1,984 for winning!  

### Turn 1088 · 07:56:28

Duncan is beaten. Now I'll go through the opening ahead toward the ruins.

```python
for d,dist in (("north",2500),("northwest",2500),("north",2000)):
    r=walk(d,distance=dist)
    s=screen(); print(d, r.get("outcome"), r.get("left"), s.get("pos"), s.get("text"), s.get("exits"))
    if s.get("text") or not s.get("pos",[0])[0]: break
film()
```

### Turn 1089 · 07:56:43

The film shows stairs on the left leading up to town, so I'll follow the fence west.

```python
for d,dist in (("west",3000),("northwest",2500),("west",2500)):
    r=walk(d,distance=dist)
    s=screen(); print(d, r.get("outcome"), r.get("left"), s.get("pos"), s.get("place"), s.get("text"), s.get("exits"))
    if s.get("text") or not s.get("pos",[0])[0]: break
film()
```

### Turn 1090 · 07:56:51

We've reached Stow-on-Side, and the Pokémon Center is right here, so I'll go in and heal first.

```python
wait(60)
s=screen(); print(s.get("pos"), s.get("place"), s.get("text"), s.get("exits"), s.get("candidates",[])[:30])
r=follow(240,205,83,152)
print(r.get("outcome"))
s=screen(); print(s.get("pos"), s.get("place"), s.get("text"))
if s.get("pos",[0])[0] and not s.get("text"):
    pad([[60,[0,1]]]); wait(90)
    s=screen(); print(s.get("pos"), s.get("place"), s.get("text"), s.get("exits"))
film()
```

### Turn 1091 · 07:57:05

The pillar was in the way. I'll step left first, line up with the door and go in.

```python
r=walk("west",distance=500)
print(r.get("outcome"), screen().get("pos"))
r=go(21558,24960); print(r.get("outcome"), r.get("nearest"))
s=screen(); print(s.get("pos"), s.get("text"))
if s.get("pos",[0])[0] and not s.get("text"):
    pad([[60,[0,1]]]); wait(90)
    s=screen(); print(s.get("pos"), s.get("place"), s.get("text"), s.get("exits"))
film()
```

### Turn 1092 · 07:57:20

I ended up left of the doorway. The door is about 350 to the right, so I'll shift over and enter.

```python
r=walk("south",distance=150)
r=follow(240,205,408,212); print(r.get("outcome"), r.get("goal"))
s=screen(); print(s.get("pos"), s.get("place"), s.get("text"))
if s.get("pos",[0])[0] and not s.get("text") and s.get("place")=="Stow-on-Side":
    pad([[60,[0,1]]]); wait(90)
    s=screen(); print(s.get("pos"), s.get("place"), s.get("text"), s.get("exits"))
film()
```

### Turn 1093 · 07:57:33

Too far right this time. Comparing the two views puts the door at x of about 21756.

```python
walk("south",distance=120)
r=go(21756,24930); print(r.get("outcome"))
s=screen(); print(s.get("pos"))
x=s.get("pos")[0]
if abs(x-21756)>30:
    pad([[max(2,int(abs(x-21756)/12)),[1 if x<21756 else -1,0]]]); print(screen().get("pos"))
pad([[60,[0,1]]]); wait(90)
s=screen(); print(s.get("pos"), s.get("place"), s.get("text"), s.get("exits"), s.get("candidates",[])[:20])
film()
```

### Turn 1094 · 07:57:47

I'm inside and the game autosaved. Next I'll walk up to the nurse and heal the team.

```python
pad([[70,[0,1]]])
print(screen().get("pos"))
press("A"); wait(30)
s=screen(); print(s.get("text"))
for i in range(4):
    s=screen(); names=[t[0] for t in s.get("text") or []]
    if "Yes" in names: break
    if s.get("next_page"): advance()
    wait(20)
s=screen(); names=[t[0] for t in s.get("text") or []]
if "Yes" in names:
    pick("Yes")
    for i in range(6):
        wait(60)
        r=scene(); print(r.get("outcome"))
        s=screen()
        if s.get("pos",[0])[0] and not s.get("text") and i>=2: break
print(screen().get("text"))
r=party(); print(r.get("party"))
```

> Hello, and welcome to the Pokémon Center.  
> Would you like to rest your Pokémon?  
> I’ll take your Pokémon for a few seconds, then.  

### Turn 1095 · 07:58:06

The healing animation is still playing, so I'll wait it out, confirm the team is full and look at the right-hand shop's stock.

```python
for i in range(5):
    wait(60)
    r=scene(); s=screen(); print(r.get("outcome"), s.get("pos"), s.get("text"))
r=party(); print(r.get("closed"), [(p.get("name"),p.get("level"),p.get("hp"),p.get("max_hp"),p.get("status")) for p in (r.get("party") or [])])
s=screen(); print(s.get("exits"), s.get("candidates"))
```

> rest of your team should be all better now!  
> We hope to see you again!  
> Wedgehurst Station now.  

### Turn 1096 · 07:58:22

The team is healed and supplies are fine. I'll go back outside and look for the way up to the stadium.

```python
r=pad([[80,[0,-1]]]); wait(90)
s=screen()
print(s.get("pos"), s.get("place"), s.get("text"))
if s.get("place")!="Stow-on-Side":
    pad([[40,[0,-1]]]); wait(90)
s=screen(); print(s.get("pos"), s.get("place"), s.get("text"), s.get("exits"), s.get("candidates",[])[:20])
if s.get("pos",[0])[0] and not s.get("text") and s.get("place")=="Stow-on-Side":
    r=walk("west",distance=2500,center=True)
    s=screen(); print(r.get("outcome"), s.get("pos"), s.get("text"))
film()
```

### Turn 1097 · 07:58:33

I'll step away from the doorway first, then head west along the street.

```python
r=go(21600,25250); print(r.get("outcome"), screen().get("pos"))
for d,dist in (("west",2500),("northwest",2000)):
    r=walk(d,distance=dist)
    s=screen(); print(d, r.get("outcome"), r.get("why"), r.get("left"), s.get("pos"), s.get("text"), s.get("exits"))
    if s.get("text") or not s.get("pos",[0])[0]: break
film()
```

### Turn 1098 · 07:58:45

The big staircase with the bunting leads up to the stadium, and someone who might be Hop is at its foot. I'll head there.

```python
r=walk("northeast",distance=1300)
s=screen(); print(r.get("outcome"), r.get("why"), s.get("pos"), s.get("text"))
if not s.get("text") and s.get("pos",[0])[0]:
    r=walk("north",distance=2500)
    s=screen(); print(r.get("outcome"), r.get("why"), r.get("left"), s.get("pos"), s.get("text"), s.get("exits"))
film()
```

### Turn 1099 · 07:58:51

It's Hop. The team is fully healed, so I'll go through the dialogue into the battle.

```python
for i in range(6):
    r=scene(); s=screen(); names=[t[0] for t in s.get("text") or []]
    print(r.get("outcome"), names)
    if r.get("outcome") in ("battle","choice") or "Fight" in names: break
    wait(40)
if r.get("outcome")=="battle":
    r=battle_wait(); print(r.get("outcome"), [t[0] for t in screen().get("text") or []])
```

> that stuff I told you before...  
> good name and all, yeah?  
> But the only thing I can do is get stronger, right?  
> against you and see what works!  
> Wait a second...  

### Turn 1100 · 07:59:05

The whole team is fresh, so I accept the challenge.

```python
r=pick("You’re on!"); print(r.get("outcome"))
for i in range(6):
    r=scene(); names=[t[0] for t in screen().get("text") or []]
    print(r.get("outcome"), names)
    if r.get("outcome") in ("battle","choice") or "Fight" in names: break
    wait(40)
r=battle_wait(); print(r.get("outcome"), [t[0] for t in screen().get("text") or []])
```

> against you and see what works!  
> true rival will help me get my head on straight!  
> You are challenged by Pokémon Trainer Hop!  
> Pokémon Trainer Hop sent out Cramorant!  
> I know you can do it!  
> to help me grab it!  

### Turn 1101 · 07:59:33

Talon outlevels Cramorant, and Pluck gets STAB for neutral damage. Attacking.

```python
r=move("Pluck"); print(r.get("outcome"))
s=screen(); print(s.get("hp_bar_percent"), [t[0] for t in s.get("text") or []])
```

> The opposing Cramorant used Pluck!  
> Talon used Pluck!  

### Turn 1102 · 07:59:51

Each Pluck from Cramorant costs me 28, and at 59 HP even a crit won't drop Talon. One more attack, then I'll reassess.

```python
r=move("Pluck"); print(r.get("outcome"))
s=screen(); print(s.get("hp_bar_percent"), [t[0] for t in s.get("text") or []])
```

> The opposing Cramorant used Dive!  
> The opposing Cramorant hid underwater!  
> Talon used Pluck!  
> The opposing Cramorant avoided the attack!  

### Turn 1103 · 08:00:26

Dive should do about 37 when it surfaces. After that Cramorant holds Gulp Missile, which hits back for a quarter of my HP. At 59 HP that adds up to a possible loss, so I'll use a Super Potion on Talon now.

```python
r=use_item("Super Potion","Talon"); print(r.get("outcome"), r.get("had"))
s=screen(); print(s.get("hp_bar_percent"), [t[0] for t in s.get("text") or []])
film()
```

> A spray-type medicine for treating wounds. It can be used to restore 20 HP to a single Pokémon.  
> A medicine that can be used to revive a single Pokémon that has fainted. It also restores half of the Pokémon’s max HP.  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> Which Pokémon will you use it on?  
> You used a Super Potion.  
> Talon had its HP restored.  
> The opposing Cramorant used Dive!  

### Turn 1104 · 08:01:33

It now holds a fish, so whoever hits it loses a quarter of their HP, and Talon can't afford that plus another Pluck. I'll bring in Sage, who has the most HP, to set Reflect before triggering it.

```python
pick("Pokémon"); wait(35)
for i in range(6):
    c=screen().get("cursor")
    if c and "Sage" in str(c[0]): break
    press("DOWN"); wait(6)
c=screen().get("cursor"); print(c)
if c and "Sage" in str(c[0]):
    press("A"); wait(20)
    r=pick("Swap Pokémon"); print(r.get("outcome"))
    r=battle_wait(); print(r.get("outcome"))
s=screen(); print(s.get("hp_bar_percent"), [t[0] for t in s.get("text") or []])
```

> Keen eyes prevent other Pokémon from lowering this Pokémon’s accuracy.  
> The Pokémon exchanges Abilities with a Pokémon that hits it with a move that makes direct contact.  
> Good job, Talon!  
> You’re in charge, Sage!  
> The opposing Cramorant used Fury Attack!  
> The Pokémon was hit 3 times!  

### Turn 1105 · 08:02:09

Fury Attack only did 18, so Sage has 84 HP. Even a crit plus the fish leaves her standing, so Air Slash now.

```python
r=move("Air Slash"); print(r.get("outcome"))
s=screen(); print(s.get("hp_bar_percent"), [t[0] for t in s.get("text") or []])
```

> The opposing Cramorant used Dive!  
> The opposing Cramorant hid underwater!  
> Sage used Air Slash!  
> The opposing Cramorant avoided the attack!  

### Turn 1106 · 08:02:29

Dive lands this turn at around 45. A crit plus the fish could knock Sage out if I attack now, so I'll put up Reflect instead.

```python
r=move("Reflect"); print(r.get("outcome"))
s=screen(); print(s.get("hp_bar_percent"), [t[0] for t in s.get("text") or []])
```

> The opposing Cramorant used Dive!  
> Sage used Reflect!  
> Reflect made your team stronger against physical moves!  

### Turn 1107 · 08:02:50

Reflect is up. One Super Potion makes Sage safe against everything Cramorant has left.

```python
r=use_item("Super Potion","Sage"); print(r.get("outcome"))
s=screen(); print(s.get("hp_bar_percent"), [t[0] for t in s.get("text") or []])
```

> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> Which Pokémon will you use it on?  
> You used a Super Potion.  
> Sage had its HP restored.  
> The opposing Cramorant used Fury Attack!  
> The Pokémon was hit 4 times!  

### Turn 1108 · 08:03:20

Sage has 86 HP behind Reflect, so I can attack safely with Air Slash. If Cramorant dives and it misses, I'll use it again next turn.

```python
r=move("Air Slash"); print(r.get("outcome"))
s=screen(); print(s.get("hp_bar_percent"))
names=[t[0] for t in s.get("text") or []]; hp=s.get("hp_bar_percent") or {}
if r.get("outcome")=="commands" and "Fight" in names and hp.get("own",0)>70 and hp.get("opponent",0)>50:
    r=move("Air Slash"); print(r.get("outcome")); s=screen(); print(s.get("hp_bar_percent"))
```

> The opposing Cramorant used Fury Attack!  
> The Pokémon was hit 3 times!  
> Sage used Air Slash!  
> Sage’s Defense fell!  

### Turn 1109 · 08:03:53

The fish is gone and Cramorant is down to about 15%. Extrasensory never misses at this range and finishes it.

```python
r=move("Extrasensory"); print(r.get("outcome"))
s=screen(); print(s.get("hp_bar_percent"), [t[0] for t in s.get("text") or []])
```

> Pokémon Trainer Hop used a Super Potion!  
> The opposing Cramorant had its HP restored.  
> Sage used Extrasensory!  

### Turn 1110 · 08:04:19

Hop healed Cramorant back to 56%, but it isn't holding a fish now. Sage's Defense is lowered, so I'll bring in the faster Ember while Reflect lasts one more turn.

```python
pick("Pokémon"); wait(35)
for i in range(6):
    c=screen().get("cursor")
    if c and "Ember" in str(c[0]): break
    press("DOWN"); wait(6)
c=screen().get("cursor"); print(c)
if c and "Ember" in str(c[0]):
    press("A"); wait(20)
    r=pick("Swap Pokémon"); print(r.get("outcome"))
    r=battle_wait(); print(r.get("outcome"))
s=screen(); print(s.get("hp_bar_percent"), [t[0] for t in s.get("text") or []])
```

> Keen eyes prevent other Pokémon from lowering this Pokémon’s accuracy.  
> The Pokémon exchanges Abilities with a Pokémon that hits it with a move that makes direct contact.  
> It cannot be knocked out with one hit. One-hit KO moves cannot knock it out, either.  
> Powers up Fire-type moves when the Pokémon’s HP is low.  
> Sage, switch out!  
> You’re in charge, Ember!  
> The opposing Cramorant used Dive!  
> The opposing Cramorant hid underwater!  
> Your team’s Reflect wore off!  

### Turn 1111 · 08:05:00

Dive was a bad roll here, because it's super effective on Ember. Dojo takes it best with solid Defense, high HP and Sturdy, so I'll switch him in.

```python
pick("Pokémon"); wait(35)
for i in range(6):
    c=screen().get("cursor")
    if c and "Dojo" in str(c[0]): break
    press("DOWN"); wait(6)
c=screen().get("cursor"); print(c)
if c and "Dojo" in str(c[0]):
    press("A"); wait(20)
    r=pick("Swap Pokémon"); print(r.get("outcome"))
    r=battle_wait(); print(r.get("outcome"))
s=screen(); print(s.get("hp_bar_percent"), [t[0] for t in s.get("text") or []])
```

> Powers up Fire-type moves when the Pokémon’s HP is low.  
> The Pokémon exchanges Abilities with a Pokémon that hits it with a move that makes direct contact.  
> Keen eyes prevent other Pokémon from lowering this Pokémon’s accuracy.  
> It cannot be knocked out with one hit. One-hit KO moves cannot knock it out, either.  
> Ember, switch out!  
> You’re in charge, Dojo!  
> The opposing Cramorant used Dive!  

### Turn 1112 · 08:06:21

It's holding another fish, and Dojo is weak to Pluck. Slate is immune to its Fury Attack and has high Defense, so he can take the fish safely. Switching to Slate.

```python
pick("Pokémon"); wait(35)
for i in range(6):
    c=screen().get("cursor")
    if c and "Slate" in str(c[0]): break
    press("DOWN"); wait(6)
c=screen().get("cursor"); print(c)
if c and "Slate" in str(c[0]):
    press("A"); wait(20)
    r=pick("Swap Pokémon"); print(r.get("outcome"))
    r=battle_wait(); print(r.get("outcome"))
s=screen(); print(s.get("hp_bar_percent"), [t[0] for t in s.get("text") or []])
```

> It cannot be knocked out with one hit. One-hit KO moves cannot knock it out, either.  
> The Pokémon exchanges Abilities with a Pokémon that hits it with a move that makes direct contact.  
> Dojo, switch out!  
> You’re in charge, Slate!  
> The opposing Cramorant used Pluck!  

### Turn 1113 · 08:06:51

As expected, Pluck only did 19. Even a crit plus the fish leaves Slate alive, and Hex can't miss like Slam can, so I'll use it to clear the fish.

```python
r=move("Hex"); print(r.get("outcome"))
s=screen(); print(s.get("hp_bar_percent"), [t[0] for t in s.get("text") or []])
```

> The opposing Cramorant used Dive!  
> The opposing Cramorant hid underwater!  
> Slate used Hex!  
> The opposing Cramorant avoided the attack!  

### Turn 1114 · 08:07:29

It dived again, and Dive is super effective on Slate. Dojo has 54 HP and takes about 33, so he survives even a crit. Switching.

```python
pick("Pokémon"); wait(35)
for i in range(6):
    c=screen().get("cursor")
    if c and "Dojo" in str(c[0]): break
    press("DOWN"); wait(6)
c=screen().get("cursor"); print(c)
if c and "Dojo" in str(c[0]):
    press("A"); wait(20)
    r=pick("Swap Pokémon"); print(r.get("outcome"))
    r=battle_wait(); print(r.get("outcome"))
s=screen(); print(s.get("hp_bar_percent"), [t[0] for t in s.get("text") or []])
```

> The Pokémon exchanges Abilities with a Pokémon that hits it with a move that makes direct contact.  
> It cannot be knocked out with one hit. One-hit KO moves cannot knock it out, either.  
> Slate, switch out!  
> You’re in charge, Dojo!  
> The opposing Cramorant used Dive!  

### Turn 1115 · 08:08:26

Dojo has to leave. Talon can take any hit coming in, including a crit, and one Super Potion next turn puts him in range to trade safely with the fish.

```python
pick("Pokémon"); wait(35)
for i in range(6):
    c=screen().get("cursor")
    if c and "Talon" in str(c[0]): break
    press("DOWN"); wait(6)
c=screen().get("cursor"); print(c)
if c and "Talon" in str(c[0]):
    press("A"); wait(20)
    r=pick("Swap Pokémon"); print(r.get("outcome"))
    r=battle_wait(); print(r.get("outcome"))
s=screen(); print(s.get("hp_bar_percent"), [t[0] for t in s.get("text") or []])
```

> It cannot be knocked out with one hit. One-hit KO moves cannot knock it out, either.  
> The Pokémon exchanges Abilities with a Pokémon that hits it with a move that makes direct contact.  
> Keen eyes prevent other Pokémon from lowering this Pokémon’s accuracy.  
> Dojo, switch out!  
> You’re in charge, Talon!  
> The opposing Cramorant used Pluck!  

### Turn 1116 · 08:08:59

I'll heal Talon now. If he still has at least 63 HP afterwards, he can attack safely straight away.

```python
r=use_item("Super Potion","Talon"); print(r.get("outcome"))
s=screen(); t=[x[0] for x in s.get("text") or []]; print(s.get("hp_bar_percent"), t)
hp=next((int(x.split("/")[0]) for x in t if x.endswith("/87")),0)
if r.get("outcome")=="commands" and "Fight" in t and hp>=63:
    r=move("Pluck"); print(r.get("outcome"))
    s=screen(); print(s.get("hp_bar_percent"), [x[0] for x in s.get("text") or []])
```

> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> Which Pokémon will you use it on?  
> You used a Super Potion.  
> Talon had its HP restored.  
> The opposing Cramorant used Fury Attack!  
> The Pokémon was hit 2 times!  
> Talon used Pluck!  
> Talon’s Defense fell!  

### Turn 1117 · 08:09:59

Cramorant is almost down, but Talon's Defense dropped and Pluck could finish him. I'll switch to the healthy Ember, whose Quick Attack goes first next turn.

```python
pick("Pokémon"); wait(35)
for i in range(6):
    c=screen().get("cursor")
    if c and "Ember" in str(c[0]): break
    press("DOWN"); wait(6)
c=screen().get("cursor"); print(c)
if c and "Ember" in str(c[0]):
    press("A"); wait(20)
    r=pick("Swap Pokémon"); print(r.get("outcome"))
    r=battle_wait(); print(r.get("outcome"))
s=screen(); print(s.get("hp_bar_percent"), [t[0] for t in s.get("text") or []])
```

> Keen eyes prevent other Pokémon from lowering this Pokémon’s accuracy.  
> The Pokémon exchanges Abilities with a Pokémon that hits it with a move that makes direct contact.  
> It cannot be knocked out with one hit. One-hit KO moves cannot knock it out, either.  
> Powers up Fire-type moves when the Pokémon’s HP is low.  
> Good job, Talon!  
> Your opponent’s weak!  
> The opposing Cramorant used Pluck!  

### Turn 1118 · 08:10:30

Quick Attack goes first and finishes Cramorant.

```python
r=move("Quick Attack"); print(r.get("outcome"))
s=screen(); print(s.get("hp_bar_percent"), [t[0] for t in s.get("text") or []], s.get("cursor"))
```

> Ember used Quick Attack!  
> The opposing Cramorant fainted!  
> Your Pokémon gained Exp. Points!  
> Ember grew to Lv. 32!  
> Talon grew to Lv. 33!  
> Pokémon Trainer Hop is about to send out Silicobra.  

### Turn 1119 · 08:11:05

Silicobra is a Ground type, so Ember should leave. Sage is immune to Ground and Air Slash hits its weak Special Defense, so she goes in on the free switch.

```python
advance()
r=pick("Switch Pokémon"); wait(35)
for i in range(6):
    c=screen().get("cursor")
    if c and "Sage" in str(c[0]): break
    press("DOWN"); wait(6)
c=screen().get("cursor"); print(c)
if c and "Sage" in str(c[0]):
    press("A"); wait(20)
    r=pick("Swap Pokémon"); r=battle_wait(); print(r.get("outcome"))
    names=[t[0] for t in screen().get("text") or []]
    if "Fight" in names and "Sage" in names:
        r=move("Air Slash"); print(r.get("outcome"))
s=screen(); print(s.get("hp_bar_percent"), [t[0] for t in s.get("text") or []])
```

> Pokémon Trainer Hop is about to send out Silicobra.  
> Will you switch your Pokémon?  
> Powers up Fire-type moves when the Pokémon’s HP is low.  
> The Pokémon exchanges Abilities with a Pokémon that hits it with a move that makes direct contact.  
> It cannot be knocked out with one hit. One-hit KO moves cannot knock it out, either.  
> Keen eyes prevent other Pokémon from lowering this Pokémon’s accuracy.  
> Ember, switch out!  
> Pokémon Trainer Hop sent out Silicobra!  
> Sage used Air Slash!  
> The opposing Silicobra flinched and couldn’t move!  

### Turn 1120 · 08:11:55

Excellent, that did 77% and Silicobra flinched. Sage is faster, and Extrasensory should be enough without any chance of missing.

```python
r=move("Extrasensory"); print(r.get("outcome"))
s=screen(); print(s.get("hp_bar_percent"), [t[0] for t in s.get("text") or []], s.get("cursor"))
```

> Sage used Extrasensory!  
> A critical hit!  
> critical hit like that one!  
> The opposing Silicobra fainted!  
> Your Pokémon gained Exp. Points!  
> Pokémon Trainer Hop is about to send out Thwackey.  

### Turn 1121 · 08:12:28

Thwackey is the Grass type, so Ember is the safest pick: faster, resists Grass, and Flame Charge is super effective.

```python
advance()
r=pick("Switch Pokémon"); wait(35)
for i in range(6):
    c=screen().get("cursor")
    if c and "Ember" in str(c[0]): break
    press("DOWN"); wait(6)
c=screen().get("cursor"); print(c)
if c and "Ember" in str(c[0]):
    press("A"); wait(20)
    r=pick("Swap Pokémon"); r=battle_wait(); print(r.get("outcome"))
    names=[t[0] for t in screen().get("text") or []]
    if "Fight" in names and "Ember" in names:
        r=move("Flame Charge"); print(r.get("outcome"))
s=screen(); print(s.get("hp_bar_percent"), [t[0] for t in s.get("text") or []])
```

> Pokémon Trainer Hop is about to send out Thwackey.  
> Will you switch your Pokémon?  
> Keen eyes prevent other Pokémon from lowering this Pokémon’s accuracy.  
> The Pokémon exchanges Abilities with a Pokémon that hits it with a move that makes direct contact.  
> It cannot be knocked out with one hit. One-hit KO moves cannot knock it out, either.  
> Powers up Fire-type moves when the Pokémon’s HP is low.  
> Sage, switch out!  
> Pokémon Trainer Hop sent out Thwackey!  
> Ember used Flame Charge!  
> It’s super effective!  
> had the chance, right?  
> Ember’s Speed rose!  
> The opposing Thwackey used Round!  

### Turn 1122 · 08:13:27

Flame Charge did 64%, and Ember is faster still now. One more should finish it.

```python
r=move("Flame Charge"); print(r.get("outcome"))
for i in range(4):
    s=screen(); t=[x[0] for x in s.get("text") or []]
    if r.get("outcome") in ("commands","choice","field"): break
    wait(30); r=battle_wait(); print(r.get("outcome"))
s=screen(); print(s.get("hp_bar_percent"), s.get("pos"), [x[0] for x in s.get("text") or []], s.get("cursor"))
```

> Ember used Flame Charge!  
> It’s super effective!  
> Ember’s Speed rose!  
> The opposing Thwackey fainted!  
> Your Pokémon gained Exp. Points!  
> Pokémon Trainer Hop is about to send out Toxel.  

### Turn 1123 · 08:13:55

Toxel is a weak baby Pokémon, and Ember has two Speed boosts. I'll keep Ember in and use Flame Charge.

```python
advance()
r=pick("Keep current Pokémon"); print(r.get("outcome"))
r=battle_wait(); print(r.get("outcome"))
for i in range(3):
    s=screen(); t=[x[0] for x in s.get("text") or []]; hp=s.get("hp_bar_percent") or {}
    print(hp, t)
    if "Fight" not in t or "Ember" not in t or hp.get("own",0)<30: break
    r=move("Flame Charge"); print(r.get("outcome"))
    if r.get("outcome")!="commands": break
s=screen(); print(s.get("hp_bar_percent"), s.get("pos"), [x[0] for x in s.get("text") or []], s.get("cursor"))
```

> Pokémon Trainer Hop is about to send out Toxel.  
> Will you switch your Pokémon?  
> I don’t know what I can do to try to win now...  
> but all I can do is try! There’s nothing else for it!  
> Pokémon Trainer Hop sent out Toxel!  
> Ember used Flame Charge!  
> Ember’s Speed rose!  
> The opposing Toxel used Acid!  
> Ember’s Sp. Def fell!  
> The opposing Toxel fainted!  
> Your Pokémon gained Exp. Points!  
> Sage grew to Lv. 31!  
> You defeated Pokémon Trainer Hop!  
> these bad thoughts running through my head...  
> You got 2,640 for winning!  

### Turn 1124 · 08:15:29

Hop is beaten, so I'll finish his dialogue and see where the scene leaves me.

```python
r=scene()
print(r.get("outcome"), r.get("log"))
for i in range(3):
    s=screen()
    if s.get("place") and not s.get("text"):
        break
    wait(45)
    r=scene()
    print(r.get("outcome"), r.get("log"))
s=screen()
print(s.get("pos"), s.get("place"), s.get("text"), s.get("exits"))
```

> max out their potential in every matchup, but...  
> We just couldn’t get it together somehow...  
> Maybe that’s why I’m still so weak...  
> But Lee really is the greatest Trainer!  
> all because his little brother is rubbish!  
> It’s not enough! I’ve got to try harder!  
> And harder and harder till no one’s laughing!  
> that I can really draw the strength out of!  
> their own Pokémon.  
> Why worry about saving the Champion’s name?  
> We all know he’s unbeatable.  
> You got Bea’s League Card!  
> You put the League Card in your album.  
> Stow-on-Side Gym next, no?  
> The Gym Challenge is about having fun.  

### Turn 1125 · 08:16:06

I'll let the scene end, then check the team and head back east to the Pokémon Center to heal.

```python
wait(90)
s=screen()
if s.get("text"):
    print(scene())
p=party()
print(p)
r=go(21600,25250)
print(r.get("outcome"), r.get("pos"))
if r.get("outcome")!="arrived":
    r=go(21600,25250)
    print(r.get("outcome"), r.get("pos"))
s=screen()
print(s.get("pos"), s.get("text"))
```

> Challenge the next Gym at Stow-on-Side Stadium!  

### Turn 1126 · 08:16:29

The Center door is just ahead, so I'll go in, heal with the nurse, and come back out.

```python
r=go(21735,24977)
print(r.get("outcome"), screen().get("pos"))
s=screen()
x=s["pos"][0]
if abs(x-21738)>25:
    print(go(21738,24977).get("outcome"), screen().get("pos"))
pad([[60,[0,1]]])
wait(90)
print(screen().get("pos"), screen().get("place"))
pad([[70,[0,1]]])
wait(10)
r=press("A")
wait(30)
s=screen()
print(s.get("text"), s.get("cursor"))
a=advance()
print(a)
```

> Hello, and welcome to the Pokémon Center.  
> Would you like to rest your Pokémon?  

### Turn 1127 · 08:16:48

I'll heal, leave, and head west and up the big staircase toward the stadium.

```python
print(pick("Yes"))
for i in range(5):
    r=scene()
    print(r.get("outcome"), r.get("log"))
    wait(40)
    s=screen()
    if not s.get("text") and r.get("outcome")=="field": break
    if not s.get("text") and i>=2: break
pad([[80,[0,-1]]])
wait(90)
s=screen(); print(s.get("pos"), s.get("place"))
r=go(21600,25250); print(r.get("outcome"))
r=go(19537,25250); print(r.get("outcome"))
r=go(19537,24400); print(r.get("outcome"))
r=walk("north",distance=3000); print(r.get("outcome"), r)
s=screen(); print(s.get("pos"), s.get("place"), s.get("text"), s.get("exits"))
```

> Hello, and welcome to the Pokémon Center.  
> Would you like to rest your Pokémon?  
> I’ll take your Pokémon for a few seconds, then.  

### Turn 1128 · 08:16:59

Healing is running; I'll let it finish and close the dialogue.

```python
wait(120)
r=scene()
print(r.get("outcome"), r.get("log"))
wait(30)
s=screen(); print(s.get("text"), s.get("pos"))
if s.get("text"):
    print(scene())
```

> rest of your team should be all better now!  
> We hope to see you again!  
> Wedgehurst Station now.  

### Turn 1129 · 08:17:10

The team is fully healed, so I'll leave the Center and climb the staircase toward the stadium.

```python
pad([[80,[0,-1]]])
wait(90)
s=screen(); print(s.get("pos"), s.get("place"))
for t in [(21600,25250),(19537,25250),(19537,24400)]:
    r=go(*t); print(t, r.get("outcome"), r.get("why"))
    if r.get("outcome")!="arrived":
        r=go(*t); print("again", r.get("outcome"), r.get("why"))
r=walk("north",distance=3000); print(r)
s=screen(); print(s.get("pos"), s.get("place"), s.get("text"), s.get("exits"))
```

> I hear the Gym mission really makes you dizzy!  

### Turn 1130 · 08:17:28

The stadium doors are straight up the stairs. I'll climb to just short of them and save by hand before going in.

```python
r=go(19543,21700); print(r.get("outcome"), r.get("why"))
s=screen(); print(s.get("pos"), s.get("text"), s.get("candidates"), s.get("exits"))
if not s.get("text"):
    press("X"); wait(20); press("R"); wait(45)
    print(screen().get("text"))
```

> Challenge the next Gym at Stow-on-Side Stadium!  

### Turn 1131 · 08:17:39

I'll confirm the save and then go on up into the stadium.

```python
press("A"); wait(120)
s=screen(); print(s.get("text"))
if s.get("text"):
    advance(); wait(20)
for i in range(3):
    s=screen()
    if s.get("text"): press("B"); wait(25)
    else: break
r={}
for i in range(5):
    r=go(19543,21400); print(r.get("outcome"), r.get("why"), r.get("nearest"))
    s=screen()
    if s.get("text") or r.get("outcome") in ("arrived","no path","partway"): break
s=screen(); print(s.get("pos"), s.get("place"), s.get("text"), s.get("exits"), s.get("candidates"))
```

> Now saving your Pokémon adventure... Don’t turn off the power.  
> You saved your progress!  
> I got some great deals in the market!  

### Turn 1132 · 08:17:51

The save went through and I'm entering the stadium; I'll wait for the lobby to load and look around.

```python
wait(90)
s=screen()
print(s.get("pos"), s.get("place"), s.get("text"), s.get("exits"), s.get("candidates"))
if s.get("text"):
    r=scene(); print(r.get("outcome"), r.get("log"))
    s=screen(); print(s.get("pos"), s.get("text"), s.get("candidates"))
```

### Turn 1133 · 08:17:59

The receptionist is at the end of the orange carpet, so I'll walk up and register for the Gym challenge.

```python
r=walk("north",distance=1900); print(r.get("outcome"), r.get("why"), r.get("nearest"), r.get("left"))
s=screen(); print(s.get("pos"), s.get("text"), s.get("candidates"))
if not s.get("text"):
    r=press("A"); wait(20)
s=screen(); print(s.get("text"))
if s.get("text"):
    r=scene(); print(r.get("outcome"), r.get("log"))
s=screen(); print(s.get("pos"), s.get("text"), s.get("cursor"))
```

> apply to challenge this Gym?  

### Turn 1134 · 08:18:08

I'll register for the challenge and follow the staff's directions to the changing room.

```python
print(pick("I am!").get("outcome"))
for i in range(4):
    r=scene(); print(r.get("outcome"), r.get("log"))
    wait(40)
    s=screen()
    if s.get("cursor") or (not s.get("text") and i>=1): break
s=screen(); print(s.get("pos"), s.get("place"), s.get("text"), s.get("cursor"), s.get("candidates"), s.get("exits"))
```

> change into your uniform.  
> Then go to the Gym mission room.  

### Turn 1135 · 08:18:46

The Gym mission course is being shown: a pinball-style slope. I'll follow the intro until I have control.

```python
for i in range(6):
    r=scene(); print(r.get("outcome"), r.get("log"))
    wait(30)
    s=screen()
    if s.get("cursor"): break
    if r.get("outcome")=="field": break
s=screen(); print(s.get("pos"), s.get("place"), s.get("text"), s.get("candidates"), s.get("exits"))
film(300)
```

> while trying to avoid obstacles!  
> this fun attraction.  
> will start to spin to the right.  
> Rotate it to the left to make the cup spin left!  
> can to get yourself out of that sticky situation!  
> as you try to reach the goal!  
> Then on you spin! And good luck!  

### Turn 1136 · 08:19:06

I have control and the cup is straight ahead, so I'll walk to it and climb in.

```python
pad([[45,[0,1]]])
wait(15)
s=screen(); print(s.get("pos"), s.get("text"), s.get("cursor"))
if not s.get("text"):
    press("A"); wait(30)
    s=screen(); print(s.get("pos"), s.get("text"), s.get("cursor"))
wait(60)
s=screen(); print(s.get("pos"), s.get("text"), s.get("cursor"))
film(150)
```

### Turn 1137 · 08:19:17

The cup slid into the L-shaped block. I'll spin right to see which way that carries it and measure the drift.

```python
for i in range(4):
    spin("right",30)
    s=screen(); print(s.get("frame"), s.get("pos"), s.get("text"))
film(150)
```

### Turn 1138 · 08:19:33

Spinning right moves the cup right on screen (lower x). I'll spin left to slide off the triangle and into the gap near x 3500, checking position as I go.

```python
for i in range(14):
    s=screen(); p=s.get("pos"); print(s.get("frame"), p)
    if s.get("text") or not p: break
    if p[2]<19700: break
    if p[0]<3250: spin("left",16)
    elif p[0]>3650: spin("right",12)
    else: wait(8)
s=screen(); print(s.get("frame"), s.get("pos"), s.get("text"))
film(200)
```

### Turn 1139 · 08:19:45

The next block sits straight below. I'll go round its left side at about x 4300, then come back to the central opening near x 3490.

```python
phase=0
for i in range(22):
    s=screen(); p=s.get("pos"); print(s.get("frame"), p, phase)
    if s.get("text") or not p or p[1]==0: break
    if phase==0 and p[2]<18900: phase=1
    if phase==0:
        if p[0]<4150: spin("left",12)
        elif p[0]>4450: spin("right",8)
        else: wait(6)
    else:
        if p[2]<17900: break
        if p[0]>3700: spin("right",12)
        elif p[0]<3300: spin("left",12)
        else: wait(6)
s=screen(); print(s.get("frame"), s.get("pos"), s.get("text"))
film(240)
```

### Turn 1140 · 08:19:59

The cup reached the end of the first slope by itself. A Gym Trainer waits on this platform; Talon leads with Flying moves, so I'll walk down and take the battle for Exp.

```python
wait(30)
s=screen(); print(s.get("pos"), s.get("text"), s.get("candidates"))
r=go(3500,17300); print(r.get("outcome"), r.get("why"))
for i in range(4):
    r=scene(); print(r.get("outcome"), r.get("log"))
    if r.get("outcome") not in ("quiet",): break
    s=screen()
    if s.get("cursor"): break
    wait(30)
s=screen(); print(s.get("pos"), s.get("text"), s.get("candidates"))
```

### Turn 1141 · 08:20:12

The camera is flipped here, so `go` pushed the wrong way. I'll steer with the stick toward the bottom of the picture.

```python
pad([[20,[0,-1]]]); wait(5)
s=screen(); print(s.get("pos"), s.get("text"))
if not s.get("text"):
    pad([[40,[0,-1]]]); wait(5)
    s=screen(); print(s.get("pos"), s.get("text"))
r=scene(); print(r.get("outcome"), r.get("log"))
s=screen(); print(s.get("pos"), s.get("text"), s.get("cursor"))
film(120)
```

> battle in that condition?  
> You are challenged by Gym Trainer Ian!  

### Turn 1142 · 08:20:22

Gym Trainer Ian's battle is starting; I'll see what he sends out before choosing a move.

```python
r=battle_wait(); print(r.get("outcome"))
s=screen(); print(s.get("text"), s.get("hp_bar_percent"))
if r.get("outcome")!="commands":
    wait(40); r=battle_wait(); print(r.get("outcome")); s=screen(); print(s.get("text"))
```

> You are challenged by Gym Trainer Ian!  
> Gym Trainer Ian sent out Stufful!  
> I know you can do it!  

### Turn 1143 · 08:20:37

Stufful's Fluffy will halve contact hits, but Pluck is still super effective and Talon resists Fighting. I'll attack with Pluck.

```python
for i in range(4):
    r=move("Pluck"); s=screen()
    print(r.get("outcome"), s.get("hp_bar_percent"), [t[0] for t in s.get("text") or []])
    hp=(s.get("hp_bar_percent") or {}).get("own")
    if r.get("outcome")!="commands" or hp is None or hp<55 or "Stufful" not in [t[0] for t in s.get("text") or []]: break
```

> Talon used Pluck!  
> It’s super effective!  
> The opposing Stufful used Strength!  
> A critical hit!  
> The opposing Stufful fainted!  
> Your Pokémon gained Exp. Points!  
> Slate grew to Lv. 33!  
> Gym Trainer Ian is about to send out Bewear.  

### Turn 1144 · 08:21:51

Bewear hits hard and Talon is at 50 HP, so I'm switching. Sage's Air Slash is a double-damage hit that makes no contact, so Fluffy doesn't help; Sage is healthy and should survive one Strength.

```python
advance()
print(pick("Switch Pokémon").get("outcome")); wait(35)
s=screen(); print(s.get("text"), s.get("cursor"))
def names(s): return [(t[0],t[1],t[2]) for t in s.get("text") or []]
for i in range(6):
    s=screen(); c=s.get("cursor")
    row=[t for t in s.get("text") or [] if t[0]=="Sage"]
    if c and row and abs(c[2]-row[0][2])<45: break
    press("DOWN"); wait(8)
s=screen(); print(s.get("cursor"), names(s))
```

> Gym Trainer Ian is about to send out Bewear.  
> Will you switch your Pokémon?  
> Keen eyes prevent other Pokémon from lowering this Pokémon’s accuracy.  
> The Pokémon exchanges Abilities with a Pokémon that hits it with a move that makes direct contact.  

### Turn 1145 · 08:22:07

I'll swap Sage in and open with Air Slash.

```python
press("A"); wait(20)
r=pick("Swap Pokémon"); print(r.get("outcome"))
r=battle_wait(); print(r.get("outcome"))
s=screen(); print([t[0] for t in s.get("text") or []])
if r.get("outcome")!="commands":
    wait(30); r=battle_wait(); print(r.get("outcome")); s=screen(); print([t[0] for t in s.get("text") or []])
if "Bewear" in [t[0] for t in s.get("text") or []] and r.get("outcome")=="commands":
    r=move("Air Slash")
    s=screen(); print(r.get("outcome"), s.get("hp_bar_percent"), [t[0] for t in s.get("text") or []])
```

> Keen eyes prevent other Pokémon from lowering this Pokémon’s accuracy.  
> Talon, switch out!  
> Gym Trainer Ian sent out Bewear!  
> Sage used Air Slash!  
> It’s super effective!  
> The opposing Bewear used Strength!  

### Turn 1146 · 08:22:47

Sage is faster, and Bewear has 25% left. Extrasensory is super effective, does about 50% and can't miss under normal conditions, unlike Air Slash, so it's the safe finish.

```python
r=move("Extrasensory")
s=screen(); print(r.get("outcome"), s.get("hp_bar_percent"), [t[0] for t in s.get("text") or []])
if r.get("outcome") not in ("commands","choice","field"):
    wait(40); r=battle_wait(); s=screen(); print(r.get("outcome"), [t[0] for t in s.get("text") or []])
```

> Sage used Extrasensory!  
> It’s super effective!  
> The opposing Bewear fainted!  
> Your Pokémon gained Exp. Points!  
> Dojo grew to Lv. 31!  
> Ember grew to Lv. 33!  
> You defeated Gym Trainer Ian!  
> incredible battle!  
> You got 3,072 for winning!  

### Turn 1147 · 08:23:26

Ian is beaten. I'll patch up Talon and Sage with Super Potions, then look at the second slope.

```python
wait(60)
s=screen(); print(s.get("pos"), s.get("text"))
if s.get("text"): print(scene().get("log"))
r=use_item("Super Potion",["Talon","Sage"]); print(r)
s=screen(); print(s.get("pos"), s.get("text"))
film(300)
```

> Challenge the next Gym at Stow-on-Side Stadium!  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> Which Pokémon will you use it on?  

### Turn 1148 · 08:23:56

Now I'll walk down into the second cup and film the start of the slope.

```python
pad([[60,[0,-1]]]); wait(5)
s=screen(); print(s.get("pos"), s.get("text"))
wait(60)
s=screen(); print(s.get("frame"), s.get("pos"), s.get("text"))
film(130)
```

### Turn 1149 · 08:24:05

The diagonal blocks guide left, so I'll spin left to about x 4150 and drop between the two walls, stopping to look at what's below.

```python
for i in range(12):
    s=screen(); p=s.get("pos"); print(s.get("frame"), p)
    if s.get("text") or not p or p[1]==0: break
    if p[2]<14900: break
    if p[0]<4050: spin("left",12)
    elif p[0]>4250: spin("right",8)
    else: wait(6)
s=screen(); print(s.get("frame"), s.get("pos"))
film(120)
```

### Turn 1150 · 08:24:35

This left channel ends at a boxing glove that punches the cup back up, and the exit is on the far side of the diagonal. My plan is to use the gloves: keep spinning right to hop along the pits until I clear the right wall near x 2600, then spin left down to the exit near x 3500.

```python
corr=False
last=None
for i in range(70):
    s=screen(); p=s.get("pos"); f=s.get("frame")
    if s.get("text") or not p or p[1]==0:
        print("stop", f, p, s.get("text")); break
    print(f, p[0], p[2], corr)
    if p[2]<12650: break
    if p[0]<2560 and p[2]>14200: corr=True
    if corr:
        if p[0]>3300 and p[2]>13900: corr=False
    if not corr:
        spin("right",16)
    else:
        if p[2]>14700:
            if p[0]>2500: spin("right",10)
            else: wait(5)
        elif p[0]<3350: spin("left",14)
        elif p[0]>3650: spin("right",8)
        else: wait(5)
film(280)
```

### Turn 1151 · 08:24:58

Riding the gloves worked and the second slope is finished. Next is the second trainer, with Talon still leading.

```python
wait(90)
s=screen(); print(s.get("pos"), s.get("text"))
for i in range(4):
    pad([[25,[0,-1]]]); wait(6)
    s=screen(); print(s.get("pos"), [t[0] for t in s.get("text") or []])
    if s.get("text"): break
r=scene(); print(r.get("outcome"), r.get("log"))
r=battle_wait(); print(r.get("outcome"))
if r.get("outcome")!="commands":
    wait(40); r=battle_wait(); print(r.get("outcome"))
s=screen(); print([t[0] for t in s.get("text") or []], s.get("hp_bar_percent"))
```

> Our Gym mission is like a theme-park attraction!  
> What do you think?  
> You are challenged by Gym Trainer Claire!  
> Gym Trainer Claire sent out Farfetch’d!  
> I know you can do it!  

### Turn 1152 · 08:25:26

Galarian Farfetch'd is pure Fighting, and Talon resists it. Pluck is the move, stopping if Talon takes a big hit.

```python
for i in range(4):
    r=move("Pluck"); s=screen(); n=[t[0] for t in s.get("text") or []]
    print(r.get("outcome"), s.get("hp_bar_percent"), n)
    hp=(s.get("hp_bar_percent") or {}).get("own")
    if r.get("outcome")!="commands" or hp is None or hp<60: break
```

> Talon used Pluck!  
> It’s super effective!  
> The opposing Farfetch’d fainted!  
> Your Pokémon gained Exp. Points!  
> Wick grew to Lv. 31!  
> You defeated Gym Trainer Claire!  
> sense of balance coming from you.  
> You got 3,072 for winning!  

### Turn 1153 · 08:25:57

One hit took it down. Talon is unhurt, so I'll get straight into the third cup and film the slope.

```python
wait(40)
pad([[60,[0,-1]]]); wait(5)
s=screen(); print(s.get("pos"), s.get("text"))
wait(66)
s=screen(); print(s.get("frame"), s.get("pos"), s.get("text"))
film(60)
```

### Turn 1154 · 08:26:12

The cup will keep sliding while I plan, so I'll grab a fresh look at where it settled and the layout around it.

```python
s=screen(); print(s.get("frame"), s.get("pos"), s.get("text"))
wait(20)
s=screen(); print(s.get("frame"), s.get("pos"))
film(40)
```

### Turn 1155 · 08:26:44

I'll ride the glove's punch upward and spin left at the top to drift over the dark block, then let the cup drop on its left side.

```python
out=[]
crossed=False
for i in range(60):
    s=screen()
    p=s.get("pos")
    out.append([s.get("frame"),p])
    if not p or s.get("text"):
        break
    x,h,z=p
    if x>3560:
        crossed=True
        break
    if z>9800:
        spin("left",16)
    else:
        wait(5)
for i in range(5):
    wait(6)
    s=screen()
    out.append([s.get("frame"),s.get("pos")])
print(crossed,out)
film(150)
```

### Turn 1156 · 08:27:11

I'll hop into the glove pit on the left, take its punch upward, then spin right over the wall into the right corridor.

```python
out=[]
phase=0
last=None
for i in range(70):
    s=screen()
    p=s.get("pos")
    out.append([s.get("frame"),p,phase])
    if not p or s.get("text"):
        break
    x,h,z=p
    if phase==0:
        if last and z>7950 and z>last[2]+60 and x>3900:
            phase=1
        elif x<4000 and z>7650:
            spin("left",12)
        else:
            wait(3)
    if phase==1:
        if x<3000:
            phase=2
            break
        if z<7850 and x>3400 and last and z<last[2]:
            phase=0
        else:
            spin("right",16)
    last=p
for i in range(4):
    wait(6)
    s=screen()
    out.append([s.get("frame"),s.get("pos"),phase])
print(out)
film(150)
```

### Turn 1157 · 08:28:40

The drift right loses too much height in the gaps between spins, so I'll use one long unbroken spin from the punch, and if that fails twice I'll go over the left wall instead.

```python
out=[]
tries=0
last=None
done=False
for i in range(60):
    s=screen()
    p=s.get("pos")
    if not p or s.get("text"):
        out.append(["stop",p]); break
    x,h,z=p
    if x<3350 or x>4430:
        done=True
        out.append(["over",p]); break
    if x>3950 and last and z>7760 and z>last[2]+60:
        tries+=1
        d="right" if tries<=2 else "left"
        r=spin(d,56 if d=="right" else 30)
        out.append([d,p,r.get("pos")])
        last=None
        if tries>=5: break
        continue
    if x<3980 and z<7960:
        spin("left",12)
    else:
        wait(2)
    last=p
for i in range(4):
    out.append(screen().get("pos"))
    wait(6)
print(done,tries,out)
film(170)
```

### Turn 1158 · 08:29:07

The corridor ends in a big glove, so I'll take its punch and spin right for as long as I stay high, aiming to clear both walls into the right corridor.

```python
out=[]
last=None
n=0
for i in range(70):
    s=screen()
    p=s.get("pos")
    if not p or s.get("text"):
        out.append(["stop",p]); break
    x,h,z=p
    out.append(p)
    if x<3300: 
        out.append("over"); break
    if last and z>7700 and z>last[2]+40 and n==0:
        n=1
        r=spin("right",80)
        out.append(["spin",r.get("pos")])
        continue
    if n>=1:
        if x>3300 and z>8000 and n<4:
            n+=1
            r=spin("right",30); out.append(["spin",r.get("pos")])
            continue
        break
    wait(4)
    last=p
print(n,out)
film(170)
```

### Turn 1159 · 08:29:24

I'm clear of both walls, so I'll nudge right into the corridor, fall past the side glove and film the bottom of the slope.

```python
out=[]
for i in range(40):
    s=screen()
    p=s.get("pos")
    if not p or s.get("text"):
        out.append(["stop",p]); break
    x,h,z=p
    out.append(p)
    if z<7250: break
    if x>2760: spin("right",8)
    elif x<2520 and z>7700: spin("left",5)
    else: wait(3)
for i in range(6):
    wait(4)
    out.append(screen().get("pos"))
print(out)
film(140)
```

### Turn 1160 · 08:29:30

Slope 3 is done. I'll walk down the platform toward the figure by the stairs, using raw stick input as before.

```python
r=scene(200)
print(r.get("outcome"),r.get("log"))
wait(60)
s=screen()
print(s.get("pos"),s.get("text"),s.get("candidates"))
if not s.get("text") and s.get("pos"):
    pad([[40,[0,-1]]])
    s=screen()
    print(s.get("pos"),s.get("text"),s.get("candidates"))
film(150)
```

### Turn 1161 · 08:29:41

I have control again, so I'll try to save by hand here before going to the figure by the stairs.

```python
press("X")
wait(20)
print(screen().get("text"))
press("R")
wait(45)
print(screen().get("text"))
film(60)
```

> Challenge the next Gym at Stow-on-Side Stadium!  

### Turn 1162 · 08:29:51

Saving works here, so I'll save and then walk toward the trainer.

```python
press("A")
wait(120)
s=screen()
print(s.get("text"))
if s.get("text"):
    advance()
    wait(30)
pad([[60,[0,-1]]])
s=screen()
print(s.get("pos"),s.get("text"))
film(90)
```

> Now saving your Pokémon adventure... Don’t turn off the power.  
> You saved your progress!  

### Turn 1163 · 08:30:01

Here the camera sits behind me, so up on the stick walks up the picture. I'll head up toward the stairs and the person beside them.

```python
r=pad([[100,[0,1]]])
s=screen()
print(s.get("pos"),s.get("text"),s.get("candidates"))
if s.get("text"):
    r=scene(1500); print(r.get("outcome"),r.get("log"))
film(110)
```

> You are challenged by Gym Trainer Simon!  

### Turn 1164 · 08:30:09

Gym Trainer Simon challenges me, so I'll go through the opening to the first command screen and see what he sends out.

```python
r=battle_wait()
print(r.get("outcome"),r["state"].get("text"))
if not r["state"].get("text") or len(r["state"].get("text"))<4:
    wait(45)
    r=battle_wait()
    print(r.get("outcome"),r["state"].get("text"))
```

> You are challenged by Gym Trainer Simon!  
> Gym Trainer Simon sent out Hitmonlee!  
> I know you can do it!  

### Turn 1165 · 08:30:22

Hitmonlee has low Defense and Pluck is super effective on it, so I'll use Pluck.

```python
r=move("Pluck")
print(r)
```

> Talon used Pluck!  
> It’s super effective!  
> The opposing Hitmonlee used Revenge!  
> It’s not very effective...  

### Turn 1166 · 08:30:47

Revenge took 43, and a critical Blaze Kick could knock Talon out from 47 HP. I'll heal first, since I'd need to before Bea anyway.

```python
r=use_item("Super Potion","Talon")
print(r.get("outcome"),r.get("hp_changes",None) and r["state"].get("text"))
```

> A spray-type medicine for treating wounds. It can be used to restore 20 HP to a single Pokémon.  
> A medicine that can be used to revive a single Pokémon that has fainted. It also restores half of the Pokémon’s max HP.  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> Which Pokémon will you use it on?  
> You used a Super Potion.  
> Talon had its HP restored.  
> The opposing Hitmonlee used Revenge!  
> It’s not very effective...  

### Turn 1167 · 08:31:14

Talon is at 69 HP, so Pluck should finish Hitmonlee now.

```python
r=move("Pluck")
print(r.get("outcome"),r["state"].get("text"))
```

> Talon used Pluck!  
> It’s super effective!  
> The opposing Hitmonlee fainted!  
> Your Pokémon gained Exp. Points!  
> Talon grew to Lv. 34!  
> the move Drill Peck.  
> replaced with Drill Peck?  

### Turn 1168 · 08:31:44

Drill Peck (80 power) is a big upgrade right before Bea. I'll replace Leer and keep Pluck for the extra Flying PP.

```python
r=pick("Forget an old move")
wait(40)
print(screen().get("text"))
r=pick("Leer")
wait(20)
print(screen().get("text"))
r=pick("Yes")
wait(30)
r=advance()
r=battle_wait()
print(r.get("outcome"),r["state"].get("text"))
```

> replaced with Drill Peck?  
> The user pecks the target. If the target is holding a Berry, the user eats it and gains its effect.  
> The user gives opposing Pokémon an intimidating leer that lowers the Defense stat.  
> and learn Drill Peck?  
> Talon forgot Leer!  
> And it learned Drill Peck instead!  
> Gym Trainer Simon is about to send out Hitmonchan.  

### Turn 1169 · 08:32:26

Hitmonchan may carry elemental punches, and Thunder Punch could knock out Talon at 71 HP. Wick is immune to Fighting and resists Ice and Fire, so I'll take the free switch to it and burn Hitmonchan.

```python
r=advance()
print(r)
r=pick("Switch Pokémon")
wait(35)
for i in range(5):
    press("DOWN"); wait(4)
s=screen()
print(s.get("cursor"),s.get("text"))
film(60)
```

> Gym Trainer Simon is about to send out Hitmonchan.  
> Will you switch your Pokémon?  
> Keen eyes prevent other Pokémon from lowering this Pokémon’s accuracy.  
> The Pokémon exchanges Abilities with a Pokémon that hits it with a move that makes direct contact.  
> It cannot be knocked out with one hit. One-hit KO moves cannot knock it out, either.  
> Powers up Fire-type moves when the Pokémon’s HP is low.  
> Contact with the Pokémon may burn the attacker.  

### Turn 1170 · 08:32:47

The cursor is on Wick. I'll send it in and open with Will-O-Wisp to halve Hitmonchan's punches.

```python
press("A")
wait(20)
r=pick("Swap Pokémon")
r=battle_wait()
print(r.get("outcome"),r["state"].get("text"))
if r.get("outcome")!="commands":
    wait(40)
    r=battle_wait()
    print(r.get("outcome"))
t=str(screen().get("text"))
if "Wick" in t and "Fight" in t:
    r=move("Will-O-Wisp")
    print(r.get("outcome"),r["state"].get("text"))
```

> Contact with the Pokémon may burn the attacker.  
> Talon, switch out!  
> Gym Trainer Simon sent out Hitmonchan!  
> The opposing Hitmonchan used Bullet Punch!  
> It’s not very effective...  
> Wick used Will-O-Wisp!  
> The opposing Hitmonchan was burned!  
> The opposing Hitmonchan was hurt by its burn!  

### Turn 1171 · 08:33:36

Hitmonchan is burned and only hit Wick for 9. Hex doubles in power against a burned target, so I'll repeat it while Wick stays healthy.

```python
for i in range(4):
    r=move("Hex")
    s=r["state"]
    hb=s.get("hp_bar_percent") or {}
    print(r.get("outcome"),hb,s.get("text"))
    if r.get("outcome")!="commands" or hb.get("own",0)<50:
        break
```

> The opposing Hitmonchan used Bullet Punch!  
> It’s not very effective...  
> The opposing Hitmonchan was hurt by its burn!  
> The opposing Hitmonchan fainted!  
> Your Pokémon gained Exp. Points!  
> Sage grew to Lv. 32!  
> You defeated Gym Trainer Simon!  
> be a Gym Challenger!  
> You got 3,168 for winning!  

### Turn 1172 · 08:34:52

Simon is beaten. I'll heal Talon and Wick with Super Potions before heading up the stairs.

```python
wait(60)
s=screen()
print(s.get("pos"),s.get("text"))
if s.get("text"):
    print(advance())
r=use_item("Super Potion",["Talon","Wick"])
print(r.get("outcome"),r.get("used"),r.get("reason"))
```

> Challenge the next Gym at Stow-on-Side Stadium!  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> Which Pokémon will you use it on?  

### Turn 1173 · 08:35:29

The team is healed, so I'll walk straight up the stairs to finish the Gym mission.

```python
r=pad([[150,[0,1]]])
s=screen()
print(s.get("pos"),s.get("text"),s.get("place"))
r=scene(1500)
print(r.get("outcome"),r.get("log"),r["state"].get("pos"))
film(200)
```

> Gym mission cleared!  

### Turn 1174 · 08:36:22

Bea is at the end of this tunnel. From memory her first Pokémon, Hitmontop, has only Normal and Fighting attacks, which can't touch Wick. I'll put Wick in the lead and then open the save screen.

```python
r=swap("Talon","Wick")
print(r.get("outcome"),r.get("order"),r.get("reason"))
wait(15)
press("X")
wait(20)
press("R")
wait(45)
print(screen().get("text"),screen().get("cursor"))
```

> Challenge the next Gym at Stow-on-Side Stadium!  
> Which Pokémon do you want to swap with?  

### Turn 1175 · 08:36:53

Wick now leads. I'll save here, then walk out onto the pitch to face Bea.

```python
press("A")
wait(120)
s=screen()
print(s.get("pos"),s.get("text"))
r=pad([[120,[0,1]]])
r=scene(3000)
print(r.get("outcome"),r.get("log"))
for i in range(3):
    if r.get("outcome")=="quiet":
        wait(45)
        r=scene(3000)
        print(r.get("outcome"),r.get("log"))
```

> You saved your progress!  
> moved, no matter how you are attacked?  
> I think I’ll just test that out, shall I?  

### Turn 1176 · 08:37:27

The battle with Bea is starting, so I'll advance to the first command screen and check her lead.

```python
r=battle_wait()
print(r.get("outcome"),r["state"].get("text"))
for i in range(3):
    if r.get("outcome")!="commands":
        wait(45)
        r=battle_wait()
        print(r.get("outcome"),r["state"].get("text"))
```

> You are challenged by Gym Leader Bea!  
> Gym Leader Bea sent out Hitmontop!  
> I know you can do it!  

### Turn 1177 · 08:37:45

Her lead is Hitmontop, as I expected. I'll burn it first, then use Hex as long as Wick takes nothing serious.

```python
r=move("Will-O-Wisp")
s=r["state"]; hb=s.get("hp_bar_percent") or {}
print(r.get("outcome"),hb,s.get("text"))
if "BURN" not in str(r).upper():
    print("no burn seen")
for i in range(4):
    if r.get("outcome")!="commands" or hb.get("own",0)<65: break
    r=move("Hex")
    s=r["state"]; hb=s.get("hp_bar_percent") or {}
    print(r.get("outcome"),hb,s.get("text"))
```

> Wick used Will-O-Wisp!  
> The opposing Hitmontop avoided the attack!  
> The opposing Hitmontop used Counter!  
> The opposing Hitmontop used Revenge!  

### Turn 1178 · 08:38:51

Will-O-Wisp missed, but Hitmontop can't hurt Wick anyway. Night Shade always deals 31, which should finish the last third of its HP.

```python
r=move("Night Shade")
s=r["state"]
print(r.get("outcome"),s.get("hp_bar_percent"),s.get("text"))
for i in range(2):
    if r.get("outcome") in ("quiet","timeout"):
        wait(40); r=battle_wait(); print(r.get("outcome"),r["state"].get("text"))
```

> Wick used Night Shade!  
> The opposing Hitmontop fainted!  
> Your Pokémon gained Exp. Points!  
> Wick grew to Lv. 32!  
> the move Curse.  
> replaced with Curse?  

### Turn 1179 · 08:39:22

Hitmontop is down. Curse costs half its HP, which is too risky in a Nuzlocke, so I'll keep the old moves and see what comes next.

```python
r=pick("Keep old moves")
wait(30)
r=battle_wait()
print(r.get("outcome"),r["state"].get("text"))
for i in range(2):
    if r.get("outcome")!="choice" and r.get("outcome")!="commands":
        wait(40); r=battle_wait(); print(r.get("outcome"),r["state"].get("text"))
```

> replaced with Curse?  
> Gym Leader Bea is about to send out Pangoro.  

### Turn 1180 · 08:39:35

Pangoro is Fighting/Dark. Dojo resists Dark, is faster, and hits it super effectively with Low Sweep, so it goes in.

```python
advance()
r=pick("Switch Pokémon")
wait(35)
for i in range(3):
    press("DOWN"); wait(4)
s=screen()
c=s.get("cursor")
print(c)
if c and c[0]=="Dojo":
    press("A"); wait(20)
    pick("Swap Pokémon")
    r=battle_wait()
    print(r.get("outcome"),r["state"].get("text"))
    if r.get("outcome")!="commands":
        wait(40); r=battle_wait(); print(r.get("outcome"),r["state"].get("text"))
    t=str(r["state"].get("text"))
    if r.get("outcome")=="commands" and "Dojo" in t and "Pangoro" in t:
        r=move("Low Sweep")
        print(r.get("outcome"),r["state"].get("hp_bar_percent"),r["state"].get("text"))
```

> Gym Leader Bea is about to send out Pangoro.  
> Will you switch your Pokémon?  
> Contact with the Pokémon may burn the attacker.  
> The Pokémon exchanges Abilities with a Pokémon that hits it with a move that makes direct contact.  
> Keen eyes prevent other Pokémon from lowering this Pokémon’s accuracy.  
> It cannot be knocked out with one hit. One-hit KO moves cannot knock it out, either.  
> Wick, switch out!  
> Gym Leader Bea sent out Pangoro!  
> The opposing Pangoro breaks the mold!  
> Dojo used Low Sweep!  
> It’s super effective!  
> The opposing Pangoro’s Speed fell!  
> The opposing Pangoro used Circle Throw!  
> Talon was dragged out!  

### Turn 1181 · 08:40:43

Talon got dragged in at full HP and Pangoro is slowed at 40%. Drill Peck should finish it.

```python
r=move("Drill Peck")
print(r.get("outcome"),r["state"].get("hp_bar_percent"),r["state"].get("text"))
for i in range(2):
    if r.get("outcome") in ("quiet","timeout"):
        wait(40); r=battle_wait(); print(r.get("outcome"),r["state"].get("text"))
```

> Talon used Drill Peck!  
> It’s super effective!  
> The opposing Pangoro fainted!  
> Your Pokémon gained Exp. Points!  
> Dojo grew to Lv. 32!  
> Gym Leader Bea is about to send out Sirfetch’d.  

### Turn 1182 · 08:41:15

Sirfetch'd is next. Talon resists Fighting, is probably faster, and is at full HP, so I'll keep it in and use Drill Peck.

```python
r=advance()
print(screen().get("text"))
r=pick("Keep current Pokémon")
r=battle_wait()
print(r.get("outcome"),r["state"].get("text"))
if r.get("outcome")!="commands":
    wait(40); r=battle_wait(); print(r.get("outcome"),r["state"].get("text"))
t=str(r["state"].get("text"))
if r.get("outcome")=="commands" and "Sirfetch" in t and "Talon" in t:
    r=move("Drill Peck")
    print(r.get("outcome"),r["state"].get("hp_bar_percent"),r["state"].get("text"))
```

> Gym Leader Bea is about to send out Sirfetch’d.  
> Will you switch your Pokémon?  
> Gym Leader Bea sent out Sirfetch’d!  
> The opposing Sirfetch’d used Detect!  
> The opposing Sirfetch’d protected itself!  
> Talon used Drill Peck!  

### Turn 1183 · 08:41:46

It used Detect, so nothing changed. I'll use Drill Peck again for one turn and then check the damage.

```python
r=move("Drill Peck")
print(r.get("outcome"),r["state"].get("hp_bar_percent"),r["state"].get("text"))
```

> Talon used Drill Peck!  
> It’s super effective!  
> The opposing Sirfetch’d used Brutal Swing!  

### Turn 1184 · 08:42:22

One more Drill Peck should finish it, and Talon has shown it's faster. After that I want Sage to take on Machamp with Dynamax.

```python
r=move("Drill Peck")
print(r.get("outcome"),r["state"].get("hp_bar_percent"),r["state"].get("text"))
```

> The opposing Sirfetch’d used Detect!  
> The opposing Sirfetch’d protected itself!  
> Talon used Drill Peck!  

### Turn 1185 · 08:42:37

Another Detect. It rarely works twice in a row, so I'll use Drill Peck again.

```python
r=move("Drill Peck")
print(r.get("outcome"),r["state"].get("hp_bar_percent"),r["state"].get("text"))
```

> Talon used Drill Peck!  
> It’s super effective!  
> The opposing Sirfetch’d fainted!  
> Your Pokémon gained Exp. Points!  
> Talon grew to Lv. 35!  
> Slate grew to Lv. 34!  
> Ember grew to Lv. 34!  
> Gym Leader Bea is about to send out Machamp.  

### Turn 1186 · 08:43:17

Machamp is her last Pokémon. I'll take the free switch to Sage and check the command screen before Dynamaxing.

```python
advance()
r=pick("Switch Pokémon")
wait(35)
for i in range(2):
    press("DOWN"); wait(4)
c=screen().get("cursor")
print(c)
if c and c[0]=="Sage":
    press("A"); wait(20)
    pick("Swap Pokémon")
    r=battle_wait()
    print(r.get("outcome"),r["state"].get("text"))
    if r.get("outcome")!="commands":
        wait(40); r=battle_wait(); print(r.get("outcome"),r["state"].get("text"))
```

> Gym Leader Bea is about to send out Machamp.  
> Will you switch your Pokémon?  
> Keen eyes prevent other Pokémon from lowering this Pokémon’s accuracy.  
> The Pokémon exchanges Abilities with a Pokémon that hits it with a move that makes direct contact.  
> Talon, switch out!  
> It’s time to dig in our heels!  
> I’m not giving up, so neither should you!  
> Gym Leader Bea sent out Machamp!  

### Turn 1187 · 08:43:56

Sage is out against Machamp. I'll Dynamax and turn Air Slash into Max Airstream, which is super effective and raises Sage's Speed.

```python
r=max_move("Air Slash",3)
print(r.get("outcome"),r.get("used"),r.get("moves"),r["state"].get("hp_bar_percent"),r["state"].get("text"))
```

### Turn 1188 · 08:44:38

Bea is Gigantamaxing Machamp, so I'll follow the turn through until the next command screen and see how the first Max Airstream lands.

```python
r=battle_wait()
print(r.get("outcome"))
s=screen()
if not s.get("text"):
    wait(60)
    r=battle_wait()
    print(r.get("outcome"))
film()
```

> Sage used Max Airstream!  
> It’s super effective!  
> Sage’s Speed rose!  
> The opposing Machamp used Max Strike!  
> Sage’s Speed fell!  

### Turn 1189 · 08:45:58

Max Airstream did 52.5% and Machamp has 47.5% left, while Sage would fall to another hit. Sage moved first last turn, so I'm using Max Airstream again, which should finish Machamp unless the damage roll is low.

```python
r=max_move("Air Slash",3)
print(r.get("outcome"),r.get("used"))
for i in range(3):
    s=screen()
    if s.get("text") and s.get("cursor"): break
    wait(60)
    q=battle_wait()
    print(q.get("outcome"))
    if q.get("outcome")!="quiet": break
```

> Sage used Max Airstream!  
> It’s super effective!  
> The opposing Machamp fainted!  
> Your Pokémon gained Exp. Points!  
> Sage grew to Lv. 33!  
> the move Uproar.  
> replaced with Uproar?  

### Turn 1190 · 08:46:35

Machamp fainted and Bea is beaten with no losses. Psycho Shift has been useless, so Sage will learn Uproar in its place, and then I'll follow the victory scene.

```python
r=pick("Forget an old move"); print(r.get("outcome"))
wait(40)
r=pick("Psycho Shift"); print(r.get("outcome"))
wait(20)
s=screen()
print(s.get("text"))
r=pick("Yes"); print(r.get("outcome"))
wait(30)
advance()
q=battle_wait(); print(q.get("outcome"))
for i in range(4):
    r=scene()
    print(r.get("outcome"))
    if r.get("outcome")!="quiet": break
    wait(45)
```

> replaced with Uproar?  
> A wondrous wall of light is put up to reduce damage from physical attacks for five turns.  
> Using its psychic power of suggestion, the user transfers its status conditions to the target.  
> and learn Uproar?  
> Sage forgot Psycho Shift!  
> And it learned Uproar instead!  
> You defeated Gym Leader Bea!  
> led them in battle.  
> You got 5,760 for winning!  

**Fighting Badge**

