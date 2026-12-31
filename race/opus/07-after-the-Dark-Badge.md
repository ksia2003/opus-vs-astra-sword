# Claude Opus 5.6: after the Dark Badge

### Turn 1765 · 12:39:35

Piers is beaten without a loss. I follow the badge scene.

```python
for i in range(5):
    s=scene()
    print(s.get("outcome"),s.get("log"))
    if s.get("outcome")!="quiet": break
    wait(90)
print(screen())
```

> Pokémon feel the same way.  

### Turn 1766 · 12:39:57

The Dark Badge is in, my seventh. I follow the rest of the ceremony.

```python
s=scene()
print(s.get("outcome"),s.get("log"))
s=scene()
print(s.get("outcome"),s.get("log"))
s=scene()
print(s.get("outcome"),s.get("log"))
```

> You can now catch Pokémon of up to Lv. 55!  
> them at my concerts.  
> That was actually kinda sweet.  
> So you were watchin’, Sis...  
> You won’t learn anythin’ from seein’ me lose.  
> learned to battle an’ all that.  
> wanted to tell you.  
> Spikemuth as its Gym Leader.  
> even if you don’t Dynamax your Pokémon.  
> I love you, but my answer is a big, fat “NO”!  
> won’t be able to be a Gym Leader!  
> the skill to be a Champion!  
> amazin’ Pokémon battle with my brother.  
> It’s my turn next! So clear off for a bit, ’K?  
> TM to remember this moment!  
> The user yells as if it’s ranting about something, which lowers the Sp. Atk stats of opposing Pokémon.  

### Turn 1767 · 12:41:04

I follow the scene about the trouble on Route 9 to its end.

```python
r=scene()
print(r["outcome"],r["log"])
r=scene()
print(r["outcome"],r["log"],r["state"].get("pos"),r["state"].get("place"),r["state"].get("exits"))
```

> Hey! There’s some trouble over on Route 9!  
> Oh, hey! You gave Piers a thrashing, didn’t you?  
> You should head over there to help. C’mon, then!  
> I’ll show you the way.  
> Have a look around Spikemuth and see what it has to offer!  
> Thanks for coming, but I’ve got a handle on this!  
> Whatever’s making that noise, I’ll see to it!  
> I already told you, didn’t I?  
> Keep your eye on the goal!  
> And for you, that’s winning the Gym Challenge!  
> from the Dragon Gym’s Leader, Raihan. Right?  
> real rival. He’s that good, you know!  
> no time for me to be stopping for a chat.  
> There’s a bit of trouble here with my name on it.  
> But don’t you worry about a thing!  
> things and keep you all safe!  
> That came from the tunnel, wouldn’t you say?  
> Seems I’m about to have a champion time!  

### Strategy time · 12:43:42

I'm about 3h36 and one Badge behind, and three of those hours come from losing three more Pokémon than GPT-6.3 Astra. The Championship still comes first and the cup will need a full team, so I'll take no risks with anyone's life and make up time on travel and menus. Next is the story on Route 9 and in Hammerlocke, then Raihan, with Clay, Dojo and Morel as the core.

```python
plan_write("""STANDING (after the Dark Badge): my record 27:06:40, 7 Badges, 4 lost (Girder, Ziggy, Riff, Marina). Rival 23:30:42, 8 Badges, 1 lost. I am about 3h36 behind and one Badge short; 3h of that is losses. Finishing comes first: no more losses, then less wasted time.

LESSONS SO FAR
- Repeat a move only if own HP is above double the biggest hit seen in this battle: a critical hit ignores my raised defences.
- After any hit over 40 percent, stop and decide by hand. Trapping moves stop switching.
- Heal on a weak opponent or switch at the free prompt. On a faster enemy a heal still costs a hit; a switch into a resisting Pokemon costs less.
- Dojo: Bulk Up on a weak foe, full HP keeps Sturdy. Sandstorm damage or Stealth Rock breaks Sturdy.
- Weight-based moves (Heavy Slam) fail against Dynamaxed Pokemon.
- Heal the user to full BEFORE Dynamaxing and save Dynamax for the ace.
- Underleveled Pokemon do not lead against trainers.

NOW (Spikemuth, team at full HP at this reading; PP and status not shown)
- No save by hand seen since the Piers win: save soon. Center here if PP is not restored (Morel, Dojo, Ember were low).
- A man says there is trouble on Route 9 and the Champion came. Follow that, then the story to Hammerlocke.
- From memory, not seen: Leon and Hop on Route 9, then the way to Hammerlocke and its Stadium.
- Catch limit is now Lv55. Balls: 11 Ultra, 11 Great, 4 Premier. Only quick catches in unused places on the way.
- Money about 78,400: refill Hyper Potions (28 now) before the Gym if used.

TEAM (Lv43 to 46; aim for 46 to 48 before Raihan, from trainers on the way)
- Clay (Golurk 44): Stomping Tantrum, Heavy Slam, Shadow Ball, Iron Defense. Immune to Fighting, Normal, Electric. Key next.
- Dojo (Sawk 45): Brick Break, Low Sweep, Bulk Up, Counter. Key next.
- Morel (Shiinotic 43): Dazzling Gleam, Giga Drain, Sleep Powder, Strength Sap. Lowest level: Exp first, 5 Exp. Candy XS.
- Ember (Cinderace 46): Pyro Ball, Flame Charge, Double Kick, Bounce.
- Talon (Corviknight 45): Steel Wing, Drill Peck, Power Trip, Hone Claws. Immune to Ground.
- Buoy (Wailord 44): Bounce, Body Slam, Rest, Amnesia. No Water move: look at the TMs in the Bag (TM36 may be Whirlpool) and teach one if it fits, in place of Amnesia.
- Reserves: Sage (Noctowl 40, Reflect), Wick (Litwick 37), Purrl (Liepard 40), Slate (Yamask 35).

8TH GYM, HAMMERLOCKE, RAIHAN (double battles, weather, from memory, not seen): Gigalith, Flygon, Sandaconda, Duraludon (Gigantamax), about Lv46 to 48. His trainers are double battles with weather too.
- Sandstorm hurts all but Rock, Ground, Steel: Clay and Talon are safe in it.
- Gigalith (Rock): Clay's Stomping Tantrum, Dojo's Brick Break, Morel's Giga Drain are 2x. Not Ember or Talon in front of Rock moves.
- Flygon (Ground/Dragon): Morel's Dazzling Gleam 2x, hits both opponents. Talon takes no Ground damage. Watch for Steel moves on Morel.
- Sandaconda (Ground): Morel's Giga Drain 2x. Not Ember.
- Duraludon (Steel/Dragon): Clay's Ground and Dojo's Fighting are 2x; Clay is immune to its Fighting moves. Not Morel: Steel is 2x on it. Dynamax Clay for it, healed to full first.
- Lead idea: Clay and Morel. Both attack one target to remove it fast; keep Talon and Buoy for switches.
- Heal between the Gym trainers, save by hand before Raihan.

DOUBLES CONTROLS
- move() returns choice at the target screen: opponents top row, own bottom row. LEFT or RIGHT, check cursor, press A, wait(25), move() for the second, target, battle_wait().

TIME
- Bundle travel, dialogue and menus in one block. scene() can return early: repeat after a short wait. Item boxes need press("A"). Think briefly in the field, longer when a Pokemon is at risk.
""")
say("Seven seats, how thoughtful. Tell the ushers to keep the aisle clear, my Wailord needs the room.")
```

### Turn 1768 · 12:43:45

I'm outside Spikemuth with the team healed, so I save and check where the exits to the Route 9 Tunnel are.

```python
press("X");wait(25);press("R");wait(45);press("A");wait(130)
s=screen()
print(s.get("pos"),s.get("place"),s.get("text"))
print(s.get("exits"))
print(s.get("candidates"))
```

> Pass through the Route 9 Tunnel and make your way back to Hammerlocke!  
> Now saving your Pokémon adventure... Don’t turn off the power.  
> You saved your progress!  

### Turn 1769 · 12:44:03

The game is saved, so now I walk west past the signpost to look for the tunnel.

```python
r=walk("west",distance=3500)
print(r.get("outcome"),r.get("pos"),r.get("exits"))
r=walk("west",distance=3500)
print(r.get("outcome"),r.get("pos"),r.get("exits"))
film()
```

### Turn 1770 · 12:44:07

There is a way out to the west, so I walk to the reachable point and on through it.

```python
r=go(8417,40359)
print(r.get("outcome"),r.get("state",{}).get("pos"))
s=screen();print(s.get("pos"),s.get("place"),s.get("exits"),s.get("text"))
r=stick(-1,0,60)
r=scene()
print(r["outcome"],r["log"])
s=screen();print(s.get("pos"),s.get("place"),s.get("exits"))
film()
```

### Turn 1771 · 12:44:19

I'm in the Route 9 Tunnel, so I go around the man and head west through it.

```python
r=go(3900,1700)
print(r.get("outcome"),r.get("state",{}).get("pos"))
r=walk("west",distance=6000)
print(r.get("outcome"),r.get("why"),r.get("nearest"))
r=scene()
print(r["outcome"],r["log"])
s=screen();print(s.get("pos"),s.get("place"),s.get("exits"),s.get("candidates"))
film()
```

### Turn 1772 · 12:44:26

The road is clear to the west, so I run along it to near the far end and step on out.

```python
r=walk("west",distance=3300)
print(r.get("outcome"),r.get("why"),r.get("nearest"))
s=screen();print(s.get("pos"),s.get("place"),s.get("text"))
r=stick(-1,0,90)
r=scene()
print(r["outcome"],r["log"])
s=screen();print(s.get("pos"),s.get("place"),s.get("exits"),s.get("candidates"))
film()
```

### Turn 1773 · 12:44:39

The crowd blocks this lane, so I slip through the gap in the barrier on my right and go west along the lower lane.

```python
r=walk_path([[2300,1740],[2310,2000],[1500,2020]],tol=60)
print(r.get("outcome"),r.get("waypoints"))
s=screen();print(s.get("pos"),s.get("text"),s.get("bubbles"),s.get("blocked"))
if (s.get("pos") or [0,0,0])[2]>1900:
    r=walk("west",distance=2500)
    print(r.get("outcome"),r.get("why"),r.get("nearest"))
    r=scene()
    print(r["outcome"],r["log"])
s=screen();print(s.get("pos"),s.get("place"),s.get("exits"))
film()
```

### Turn 1774 · 12:44:47

The gap is actually just to my left, so I go down through it at about x 2150 and then west.

```python
r=walk_path([[2170,1760],[2150,1990]],tol=50)
print(r.get("outcome"),r.get("waypoints"))
s=screen();p=s.get("pos") or [0,0,0]
print(p)
if p[2]<1900:
    stick(0,-1,20);s=screen();p=s.get("pos") or [0,0,0];print(p)
if p[2]>1880:
    r=walk("west",distance=1500)
    print(r.get("outcome"),r.get("why"),r.get("nearest"))
    r=scene()
    print(r["outcome"],r["log"])
s=screen();print(s.get("pos"),s.get("place"),s.get("exits"))
film()
```

> What is this red light...?  
> Why is there a wild Dynamax Pokémon here?  

### Turn 1775 · 12:44:55

The tunnel mouth is just ahead, so I step around the old woman on the lower side and walk out.

```python
stick(0.1,-1,14)
s=screen();print(s.get("pos"))
stick(-1,0,50)
s=screen();print(s.get("pos"),s.get("place"),s.get("text"))
r=scene()
print(r["outcome"],r["log"])
s=screen();print(s.get("pos"),s.get("place"),s.get("exits"))
film()
```

> What is this red light...?  
> Why is there a wild Dynamax Pokémon here?  

### Turn 1776 · 12:45:09

There's a wall on the lower side and the woman fills the lane, so I use the next barrier gap back to the middle lane and pass below the crowd.

```python
r=walk_path([[1740,1920],[1740,1765],[1500,1775],[1200,1775],[850,1775]],tol=45)
print(r.get("outcome"),r.get("waypoints"))
s=screen();p=s.get("pos");print(p,s.get("place"),s.get("text"))
if r.get("outcome")=="arrived":
    stick(-1,0,60)
r=scene()
print(r["outcome"],r["log"])
s=screen();print(s.get("pos"),s.get("place"),s.get("exits"),s.get("blocked"))
film()
```

> What is this red light...?  
> Why is there a wild Dynamax Pokémon here?  

### Turn 1777 · 12:45:17

The gap is a bit further left, so I go up through it at about x 1610 and pass between the red-haired man and the barrier.

```python
r=walk_path([[1620,1920],[1620,1775],[1400,1780],[1150,1780],[850,1780]],tol=40)
print(r.get("outcome"),r.get("waypoints"))
s=screen();p=s.get("pos");print(p,s.get("place"),s.get("text"))
if r.get("outcome")=="arrived":
    stick(-1,0,60)
r=scene()
print(r["outcome"],r["log"])
s=screen();print(s.get("pos"),s.get("place"),s.get("exits"),s.get("blocked"))
film()
```

> Why is there a wild Dynamax Pokémon here?  
> What is this red light...?  

### Turn 1778 · 12:45:26

I'm just at the barrier's end, so I nudge right, go up into the middle lane by stick, and slide west below the man.

```python
stick(1,0,7)
print(screen().get("pos"))
stick(0,1,14)
print(screen().get("pos"))
stick(-1,-0.15,60)
s=screen();print(s.get("pos"),s.get("place"),s.get("text"))
if s.get("pos") and s["pos"][0]<1450:
    stick(-1,0,60)
r=scene()
print(r["outcome"],r["log"])
s=screen();print(s.get("pos"),s.get("place"),s.get("exits"),s.get("blocked"))
film()
```

> Why is there a wild Dynamax Pokémon here?  
> What is this red light...?  

### Turn 1779 · 12:45:36

I've slid in below the red-haired man, so I try pure west first, then a bit up-left.

```python
for d in [(-1,0),(-0.9,0.4),(-0.6,0.8),(-1,0)]:
    stick(d[0],d[1],30)
    s=screen();print(d,s.get("pos"),s.get("text"),s.get("place"))
film()
```

> Why is there a wild Dynamax Pokémon here?  
> What is this red light...?  

### Turn 1780 · 12:45:50

The lane is closed here, but the upper pavement behind the far barriers looks empty, so I let the pathfinder take me up there and go west along it.

```python
r=go(1700,1285)
print(r.get("outcome"),r.get("why"),r.get("nearest"),r.get("trail"))
s=screen();p=s.get("pos");print(p)
if p and p[2]<1400:
    r=walk("west",distance=1500)
    print(r.get("outcome"),r.get("why"),r.get("nearest"))
    s=screen();print(s.get("pos"),s.get("place"),s.get("text"))
film()
```

### Turn 1781 · 12:45:57

The red-haired man stands in that line, so I step right first and then take the upper gap to the pavement.

```python
r=walk_path([[1720,1750],[1880,1500],[1880,1285],[1500,1285],[900,1285]],tol=60)
print(r.get("outcome"),r.get("waypoints"))
s=screen();print(s.get("pos"),s.get("place"),s.get("text"),s.get("exits"),s.get("blocked"))
film()
```

### Turn 1782 · 12:46:03

I use the stick to back out to the right and then have the pathfinder take the pavement.

```python
stick(1,0,14)
print(screen().get("pos"))
stick(0.5,0.85,14)
print(screen().get("pos"))
r=walk_path([[1900,1290],[1500,1285],[900,1285]],tol=60)
print(r.get("outcome"),r.get("waypoints"))
s=screen();print(s.get("pos"),s.get("place"),s.get("text"),s.get("blocked"))
film()
```

> Why is there a wild Dynamax Pokémon here?  
> Wh-what’s with all this c-crazy sh-shaking?!  

### Turn 1783 · 12:46:12

I'm past the crowd, so I walk out of the tunnel and follow the scene with Leon.

```python
stick(-1,0,70)
s=screen();print(s.get("pos"),s.get("place"),s.get("text"))
r=scene();print(r["outcome"],r["log"])
wait(60)
r=scene();print(r["outcome"],r["log"])
s=screen();print(s.get("pos"),s.get("place"),s.get("exits"))
film()
```

> Pass through the Route 9 Tunnel and make your way back to Hammerlocke!  
> This is mad... You know what I mean?  
> What was that loud noise?  

### Turn 1784 · 12:46:28

I ask Hop where Leon is and follow the scene.

```python
r=pick("Where’s Leon?")
print(r.get("outcome"))
for i in range(4):
    r=scene();print(r["outcome"],r["log"])
    if r["outcome"] not in ("quiet",): break
s=screen();print(s.get("pos"),s.get("place"),s.get("text"),s.get("exits"))
film()
```

> What was that loud noise?  
> This is mad... You know what I mean?  
> That’s what I’d like to know!  
> That noise—it was like some massive explosion!  
> me, brazen as you like!  
> Pokémon in the blink of an eye!  
> I knew Lee was strong, but this!  
> Really makes you appreciate how great he is, eh?  
> Let’s go meet up with him, Claude!  
> He should be at Hammerlocke Stadium!  

### Turn 1785 · 12:46:54

Hop is off to Hammerlocke Stadium, so I follow west over the bridge.

```python
for i in range(4):
    r=walk("west",distance=6000)
    s=screen()
    print(r.get("outcome"),r.get("why"),r.get("nearest"),s.get("pos"),s.get("place"),s.get("text"))
    if s.get("text") or r.get("outcome") in ("no path","screen changed"): break
r=scene();print(r["outcome"],r["log"])
s=screen();print(s.get("pos"),s.get("place"),s.get("exits"))
film()
```

> in a contest of strength and wits.  
> You are challenged by Gentleman Caden!  

### Turn 1786 · 12:47:07

A trainer battle is good Exp, so I go to the first command screen and see what he sends out.

```python
r=battle_wait()
print(r.get("outcome"))
s=screen();print(s.get("text"),s.get("cursor"))
m=moves();print(m.get("moves"))
```

> You are challenged by Gentleman Caden!  
> Gentleman Caden sent out Doublade!  
> I know you can do it!  

### Turn 1787 · 12:47:28

Doublade's Steel moves threaten Morel, so I switch to Ember and burn it with Pyro Ball.

```python
press("B");wait(15)
r=pick("Pokémon");wait(45)
for i in range(6):
    c=screen().get("cursor")
    if c and c[0]=="Ember": break
    press("DOWN");wait(12)
c=screen().get("cursor");print(c)
if c and c[0]=="Ember":
    press("A");wait(25)
    print(pick("Swap Pokémon").get("outcome"))
    r=battle_wait();print(r.get("outcome"))
    if r.get("outcome")=="commands":
        move("Pyro Ball")
```

> Contact with the Pokémon may inflict poison, sleep, or paralysis on its attacker.  
> By putting pressure on the opposing Pokémon, it raises their PP usage.  
> It cannot be knocked out with one hit. One-hit KO moves cannot knock it out, either.  
> Powers up Fire-type moves when the Pokémon’s HP is low.  
> Morel, switch out!  
> The opposing Doublade used Iron Head!  
> It’s not very effective...  
> Ember used Pyro Ball!  
> It’s super effective!  
> The opposing Doublade fainted!  
> Your Pokémon gained Exp. Points!  
> Morel grew to Lv. 44!  
> the move Spore.  
> replaced with Spore?  

### Turn 1788 · 12:48:39

Pyro Ball knocked it out in one hit, and Spore (100% accurate sleep) is a clear upgrade over Sleep Powder.

```python
print(pick("Forget an old move").get("outcome"));wait(40)
print(pick("Sleep Powder").get("outcome"));wait(20)
print(pick("Yes").get("outcome"));wait(30)
r=battle_wait();print(r.get("outcome"))
s=screen();print(s.get("text"),s.get("cursor"))
```

> replaced with Spore?  
> The user scatters a big cloud of sleep-inducing dust around the target.  
> and learn Spore?  
> Morel forgot Sleep Powder!  
> And it learned Spore instead!  
> Gentleman Caden is about to send out Passimian.  

### Turn 1789 · 12:49:04

Passimian is a Fighting type, so I use the free switch to Morel, who resists it and hits it with Dazzling Gleam.

```python
press("A");wait(30)
r=battle_wait();print(r.get("outcome"))
r=pick("Switch Pokémon");wait(45)
for i in range(6):
    c=screen().get("cursor")
    if c and c[0]=="Morel": break
    press("DOWN");wait(12)
c=screen().get("cursor");print(c)
if c and c[0]=="Morel":
    press("A");wait(25)
    print(pick("Swap Pokémon").get("outcome"))
    r=battle_wait();print(r.get("outcome"))
    if r.get("outcome")=="commands":
        move("Dazzling Gleam")
```

> Gentleman Caden is about to send out Passimian.  
> Will you switch your Pokémon?  
> Powers up Fire-type moves when the Pokémon’s HP is low.  
> By putting pressure on the opposing Pokémon, it raises their PP usage.  
> It cannot be knocked out with one hit. One-hit KO moves cannot knock it out, either.  
> Contact with the Pokémon may inflict poison, sleep, or paralysis on its attacker.  
> Ember, switch out!  
> Gentleman Caden sent out Passimian!  
> The opposing Passimian used Bulk Up!  
> The opposing Passimian’s Attack rose!  
> The opposing Passimian’s Defense rose!  
> Morel used Dazzling Gleam!  
> It’s super effective!  

### Turn 1790 · 12:50:00

Passimian has 7% left, so I finish it with a second Dazzling Gleam and follow the battle to its end.

```python
r=move("Dazzling Gleam")
print(r.get("outcome"),r["state"].get("text"))
if r.get("outcome") not in ("commands","choice"):
    r=battle_wait();print(r.get("outcome"),r["state"].get("text"))
    r=scene();print(r["outcome"],r["log"])
s=screen();print(s.get("pos"),s.get("text"),s.get("cursor"))
```

> The opposing Passimian used Double-Edge!  
> A critical hit!  
> The opposing Passimian was damaged by the recoil!  
> The opposing Passimian fainted!  
> Your Pokémon gained Exp. Points!  
> Contact with the Pokémon may inflict poison, sleep, or paralysis on its attacker.  

**A Pokémon was lost.**

### Turn 1791 · 12:50:36

Morel fell to a critical Double-Edge right after its Bulk Up. It hurts, but I must send in the next one, and sturdy Talon is the safest against an unknown opponent.

```python
press("DOWN");wait(12)
c=screen().get("cursor");print(c)
if c and c[0]=="Talon":
    press("A");wait(25)
    s=screen();print(s.get("text"),s.get("cursor"))
    if s.get("cursor") and s["cursor"][0]=="Swap Pokémon":
        pick("Swap Pokémon")
    r=battle_wait();print(r.get("outcome"),r["state"].get("text"))
```

> Contact with the Pokémon may inflict poison, sleep, or paralysis on its attacker.  
> By putting pressure on the opposing Pokémon, it raises their PP usage.  
> Gentleman Caden sent out Polteageist!  
> Talon is exerting its pressure!  

### Turn 1792 · 12:51:19

Polteageist hits hard with special moves, but Talon at full HP survives even one boosted Shadow Ball, so I attack with Drill Peck.

```python
r=move("Drill Peck")
print(r.get("outcome"),r["state"].get("text"),r["state"].get("hp_bar_percent"))
```

> Talon used Drill Peck!  
> The opposing Polteageist’s Defense fell!  
> The opposing Polteageist’s Speed rose sharply!  
> The opposing Polteageist used Nasty Plot!  
> The opposing Polteageist’s Sp. Atk rose sharply!  

### Turn 1793 · 12:51:46

It used Nasty Plot, but Talon is still at full HP and one more Drill Peck should finish it.

```python
r=move("Drill Peck")
print(r.get("outcome"),r["state"].get("text"),r["state"].get("hp_bar_percent"))
```

> The opposing Polteageist used Sucker Punch!  
> Talon used Drill Peck!  
> The opposing Polteageist fainted!  
> Your Pokémon gained Exp. Points!  
> You defeated Gentleman Caden!  
> Ah, see? Exactly as I had thought.  
> You got 8,800 for winning!  

### Turn 1794 · 12:52:17

The Gentleman is beaten, though it cost Morel; I wait for the field and check the team's state.

```python
wait(60)
r=scene();print(r["outcome"],r["log"])
s=screen();print(s.get("pos"),s.get("place"),s.get("text"))
```

### Turn 1795 · 12:52:25

Talon will lead now. I keep to the south side, away from the other person at the tent, and head west into Hammerlocke.

```python
r=go(6500,5100)
print(r.get("outcome"),r.get("why"),r.get("nearest"))
for i in range(4):
    r=walk("west",distance=5000)
    s=screen()
    print(r.get("outcome"),r.get("why"),r.get("nearest"),s.get("pos"),s.get("place"),s.get("text"),s.get("exits"))
    if s.get("text") or r.get("outcome") in ("no path","screen changed"): break
film()
```

### Strategy time · 12:53:29

I'm about 4h37 behind, and 4h of that is my five losses against one, so finishing comes first and keeping everyone alive is the best way to close the gap. Morel fell to a critical hit from an opponent that had just boosted its Attack, so from now on I switch or resist as soon as a foe sets up. Next I'll box Morel, bring in Sage, look for a Water move for Buoy and rebuild the Raihan plan around Clay, Talon, Dojo and Buoy.

```python
plan_write("""STANDING (after losing Morel): my record 28:22:30, 7 Badges, 5 lost (Girder, Ziggy, Riff, Marina, Morel). Rival 23:45:07, 8 Badges, 1 lost. I am about 4h37 behind; 4h of that is losses. Finish first, no more losses, then less wasted time.

LESSONS
- NEW: a foe that boosted its Attack can KO a frail Pokemon from full HP with one critical hit (Passimian: Bulk Up, Double-Edge, 115 to 0). When a foe sets up, switch to a resisting or immune Pokemon or be sure of the KO this turn.
- Repeat a move only if own HP is above double the biggest hit seen in this battle. Critical hits ignore my raised defences.
- After any hit over 40 percent, stop and decide by hand. Trapping moves stop switching.
- Heal on a weak opponent or switch at the free prompt. On a faster enemy a switch into a resist beats a heal.
- Dojo: full HP keeps Sturdy; sandstorm or Stealth Rock breaks it.
- Heavy Slam fails against Dynamaxed Pokemon.
- Heal to full BEFORE Dynamaxing; save Dynamax for the ace.
- Underleveled Pokemon do not lead against trainers.

NOW (Route 7, west of the bridge)
1. Morel is fainted in first place: box it as soon as possible, never send it out.
2. Avoid the woman at the tent unless the team is healthy; Talon or Clay first in the party.
3. Hammerlocke: Pokemon Center heal, put Sage in Morel's place, save by hand.
4. Buoy has no Water move. Check the Center's move reminder (from memory: the man at the left counter) and TM36 (maybe Whirlpool). Replace Amnesia.
5. Story: Hop went to meet Leon at Hammerlocke Stadium. Follow it, then the Gym.
- Refill Hyper Potions if below 25 (28 now, money about 87,200).
- Catch limit Lv55. Balls: 11 Ultra, 11 Great, 4 Premier. Only quick catches in unused places on the way.

TEAM
- Clay (Golurk 44): Stomping Tantrum, Heavy Slam, Shadow Ball, Iron Defense. Immune to Fighting, Normal, Electric. KEY.
- Dojo (Sawk 45): Brick Break, Low Sweep, Bulk Up, Counter. KEY.
- Talon (Corviknight 45): Steel Wing, Drill Peck, Power Trip, Hone Claws. Immune to Ground, resists Dragon.
- Buoy (Wailord 44): Bounce, Body Slam, Rest, Amnesia. Most HP.
- Ember (Cinderace 46): Pyro Ball, Flame Charge, Double Kick, Bounce.
- Sage (Noctowl 40): Reflect, Roost, Air Slash, Extrasensory. Low level: support only, 5 Exp. Candy XS go here.
- Reserves: Purrl (Liepard 40), Wick (Litwick 37), Slate (Yamask 35).
- Aim for 46 to 48 before Raihan, from trainers on the way.

8TH GYM, RAIHAN (from memory, not seen): double battles with weather. Gigalith, Flygon, Sandaconda, Duraludon (Gigantamax), about Lv46 to 48.
- Sandstorm: Clay and Talon take no damage.
- LEAD: Clay and Talon. Talon is not left in front of Rock or Electric moves; swap in Dojo or Buoy.
- Gigalith: Clay's Stomping Tantrum, Dojo's Fighting, a Water move from Buoy, all 2x. Remove it first. Not Ember, Talon or Sage.
- Flygon: Talon takes it (Drill Peck). Clay is weak to Dark moves. No Fairy now.
- Sandaconda: Water from Buoy 2x, Talon is safe from Ground. Not Ember.
- Duraludon: Clay's Ground and Dojo's Fighting 2x. Dynamax Clay for it, healed to full first; Dojo second.
- Both attack one target. Heal between Gym trainers, save by hand before Raihan.

DOUBLES CONTROLS
- move() returns choice at the target screen: opponents top row, own bottom row. LEFT or RIGHT, check cursor, press A, wait(25), move() for the second, target, battle_wait().

TIME
- Bundle travel, dialogue and menus in one block. scene() can return early: repeat. Item boxes need press("A"). Think briefly in the field, longer when a Pokemon is at risk.
""")
say("A splash zone on the upper deck? Save me a dry seat, I'm coming up the stairs late but loud.")
```

### Turn 1796 · 12:53:33

I walk west across the bridge through the exit into Hammerlocke and read where I come out.

```python
r=stick(-1,0,90)
print(r.get("pos"),r.get("place"))
w=wait(60)
s=screen()
print(s.get("pos"),s.get("place"),s.get("text"),s.get("exits"))
if s.get("pos") and s["pos"][0]<1424 and s["pos"][0]>-3000 and s.get("place") in (None,"unknown"):
    r=stick(-1,0,90); wait(60)
s=scene(600)
print(s.get("outcome"),s.get("log"))
s=screen()
print(s.get("pos"),s.get("place"),s.get("exits"),s.get("candidates",[])[:25])
film()
```

> Make your way to Hammerlocke!  

### Turn 1797 · 12:53:49

The Pokémon Center is just to the west, so I head to its door and go in.

```python
r=follow(400,222,235,194)
print(r.get("outcome"),r.get("state",{}).get("pos"))
s=screen()
print(s.get("pos"),s.get("place"),s.get("candidates",[])[:20],s.get("exits"))
if s.get("place")=="Hammerlocke":
    r=stick(0,1,40); wait(60)
s=screen()
print(s.get("pos"),s.get("place"),s.get("candidates",[])[:20],s.get("exits"))
film()
```

### Turn 1798 · 12:54:00

I overshot to the left of the building, so I step back onto the street, line up with the door and walk in.

```python
r=go(29480,8960); print(r.get("outcome"),r["state"].get("pos"))
r=go(29980,8960); print(r.get("outcome"),r["state"].get("pos"))
r=stick(0,1,45); wait(60)
s=screen()
print(s.get("pos"),s.get("place"),s.get("candidates",[])[:20],s.get("exits"))
film()
```

### Turn 1799 · 12:54:10

I walk up to the counter and have the team healed.

```python
r=walk("north",distance=450); print(r.get("outcome"),r["state"].get("pos"))
press("A"); 
s=scene(600); print(s.get("outcome"),s.get("log"),s["state"].get("text"),s["state"].get("options"),s["state"].get("cursor"))
```

### Turn 1800 · 12:54:18

I step a little closer to the counter and talk to the nurse again.

```python
r=stick(0,1,20); print(r.get("pos"))
press("A"); wait(20)
s=scene(900); print(s.get("outcome"),s.get("log"),s["state"].get("text"),s["state"].get("options"),s["state"].get("cursor"))
```

> Hello, and welcome to the Pokémon Center.  
> Would you like to rest your Pokémon?  

### Turn 1801 · 12:54:25

I confirm the rest, then walk over to the left counter where the move man stands.

```python
pick("Yes"); wait(30)
s=scene(1500); print(s.get("outcome"),s.get("log"))
r=go(1000,1080); 
r=go(560,1100); print(r.get("outcome"),r["state"].get("pos"),r.get("why"))
s=screen(); print(s.get("pos"),s.get("text"),s.get("bubbles"))
```

> Hello, and welcome to the Pokémon Center.  
> Would you like to rest your Pokémon?  
> I’ll take your Pokémon for a few seconds, then.  
> rest of your team should be all better now!  

### Turn 1802 · 12:54:40

I finish her dialogue and walk to the left counter.

```python
s=scene(600); print(s.get("outcome"),s.get("log")); wait(30)
s=scene(200)
r=go(1000,1080); print(r.get("outcome"),r["state"].get("pos"))
r=go(560,1100); print(r.get("outcome"),r["state"].get("pos"),r.get("why"))
s=screen(); print(s.get("pos"),s.get("text"),s.get("bubbles"))
```

> rest of your team should be all better now!  
> We hope to see you again!  
> Wedgehurst Station now.  

### Turn 1803 · 12:54:52

The move man is just behind the counter to the north, so I step up beside the customer and talk to him.

```python
r=go(640,980); print(r.get("outcome"),r["state"].get("pos"))
stick(-0.5,0.85,12)
press("A"); wait(25)
s=screen(); print(s.get("pos"),s.get("text"))
s=scene(400); print(s.get("outcome"),s.get("log"),s["state"].get("text"))
```

> Got some Pokémon questions?  
> Feel free to ask away.  

### Turn 1804 · 12:54:59

He is the move reminder, so I choose to remember a move and look at Buoy's list.

```python
r=pick("Remember a move"); print(r.get("outcome")); wait(40)
s=scene(300); print(s.get("outcome"),s.get("log"),s["state"].get("text"),s["state"].get("cursor"))
```

> Got some Pokémon questions?  
> Feel free to ask away.  
> where they are now.  

### Turn 1805 · 12:55:10

The cursor sits on Girder in the box, so I move left to the party and down to Buoy.

```python
press("LEFT"); wait(15)
for i in range(4):
    press("DOWN"); wait(12)
s=screen(); print(s.get("cursor"),[t for t in s.get("text",[]) if "Lv." in t[0]][:14])
```

### Turn 1806 · 12:55:21

Buoy is selected, so I confirm and read which moves it can remember.

```python
press("A"); wait(50)
s=scene(300); print(s.get("outcome"),s.get("log"),s["state"].get("text"),s["state"].get("cursor"))
```

> What do you want to do with Buoy?  

### Turn 1807 · 12:55:29

I select Buoy and read the list of moves.

```python
press("A"); wait(60)
s=scene(400); print(s.get("outcome"),s.get("log"),s["state"].get("text"),s["state"].get("cursor"))
```

> What do you want to do with Buoy?  
> Which move should it remember?  
> The user shoots a torrent of water at the target and changes the target’s type to Water.  

### Turn 1808 · 12:55:38

Only six moves are read so far, so I jump to the bottom of the list to see whether a stronger Water move is there.

```python
press("UP"); wait(25)
s=screen(); print(s.get("text")[:20],s.get("cursor"))
press("UP"); wait(20)
s=screen(); print(s.get("text")[:14],s.get("cursor"))
film()
```

> The user shoots a torrent of water at the target and changes the target’s type to Water.  
> Diving on the first turn, the user floats up and attacks on the next turn.  
> The user traps the target in a violent swirling whirlpool for four to five turns.  

### Turn 1809 · 12:55:49

Brine hits at once at full accuracy and doubles against weakened foes, so I pick it for Buoy in place of Amnesia.

```python
press("UP"); wait(20)
s=screen(); t=s.get("text"); print([x for x in t if x[1] in(485,451)],s.get("cursor"))
if any("Power"==x[0] for x in t) and any(x[0]=="65" and x[1]==485 for x in t):
    press("A"); wait(50)
    s=scene(500); print(s.get("outcome"),s.get("log"),s["state"].get("text"),s["state"].get("cursor"))
```

> The user traps the target in a violent swirling whirlpool for four to five turns.  
> If the target’s HP is half or less, this attack will hit with double the power.  
> the move Brine?  

### Turn 1810 · 12:55:57

I confirm Brine and go on to the question of which move to forget.

```python
r=pick("Yes"); print(r.get("outcome")); wait(50)
s=scene(500); print(s.get("outcome"),s.get("log"),s["state"].get("text"),s["state"].get("cursor"))
```

> If the target’s HP is half or less, this attack will hit with double the power.  
> the move Brine?  

### Turn 1811 · 12:56:04

I turn the page and see where the cursor stands in Buoy's move list.

```python
press("A"); wait(40)
s=screen(); print(s.get("text"),s.get("cursor"))
```

> If the target’s HP is half or less, this attack will hit with double the power.  
> The user bounces up high, then drops on the target on the second turn. This may also leave the target with paralysis.  

### Turn 1812 · 12:56:12

I move down to Amnesia and choose it to be replaced.

```python
for i in range(3):
    press("DOWN"); wait(12)
s=screen(); d=[x[0] for x in s["text"] if x[1]==451]; print(d,s.get("cursor"))
if d and "Sp. Def" in d[0]:
    press("A"); wait(50)
    s=scene(600); print(s.get("outcome"),s.get("log"),s["state"].get("text"),s["state"].get("cursor"))
```

> The user bounces up high, then drops on the target on the second turn. This may also leave the target with paralysis.  
> The user drops onto the target with its full body weight. This may also leave the target with paralysis.  
> The user goes to sleep for two turns. This fully restores the user’s HP and heals any status conditions.  
> The user temporarily empties its mind to forget its concerns. This sharply raises the user’s Sp. Def stat.  
> and learn Brine?  

### Turn 1813 · 12:56:26

I confirm, then see whether the man offers another round so I can check Clay's list for a stronger Ground move.

```python
r=pick("Yes"); print(r.get("outcome")); wait(40)
s=scene(900); print(s.get("outcome"),s.get("log"),[t[0] for t in s["state"].get("text",[])][:20],s["state"].get("cursor"))
```

> The user temporarily empties its mind to forget its concerns. This sharply raises the user’s Sp. Def stat.  
> and learn Brine?  

### Turn 1814 · 12:56:31

Yes has not been pressed yet, but the box and cursor are right, so I press A now.

```python
press("A"); wait(50)
s=scene(900); print(s.get("outcome"),s.get("log"),[t[0] for t in s["state"].get("text",[])][:12],s["state"].get("cursor"))
```

> The user temporarily empties its mind to forget its concerns. This sharply raises the user’s Sp. Def stat.  
> and learn Brine?  
> Buoy forgot Amnesia!  
> And it learned Brine instead!  
> remember some moves?  

### Turn 1815 · 12:56:43

Buoy knows Brine now. I say yes once more and look at Clay's list for a better Ground move.

```python
r=pick("Yes"); wait(40)
s=scene(500); print(s.get("outcome"),s.get("log"),s["state"].get("cursor"))
press("LEFT"); wait(15)
c=None
for i in range(8):
    c=(screen().get("cursor") or [None])[0]
    if c=="Clay": break
    press("DOWN"); wait(12)
print(c)
if c=="Clay":
    press("A"); wait(45)
    s=screen(); print(s.get("cursor"),[t[0] for t in s.get("text",[]) if "want to do" in t[0]])
    press("A"); wait(60)
    s=scene(400); 
    s=screen(); print([t[0] for t in s.get("text",[])],s.get("cursor"))
    press("UP"); wait(25)
    s=screen(); print([t[0] for t in s.get("text",[])][:20],s.get("cursor"))
```

> remember some moves?  
> What do you want to do with Clay?  

### Turn 1816 · 12:57:08

I select Clay and read both ends of its list.

```python
press("A"); wait(60)
s=scene(400)
s=screen(); t=[x[0] for x in s.get("text",[])]; print(t,s.get("cursor"))
if "Accuracy" in t:
    press("UP"); wait(25)
    s=screen(); print([x[0] for x in s.get("text",[])][:20],s.get("cursor"))
```

> What do you want to do with Clay?  
> Which move should it remember?  
> The user fiercely attacks the target using its entire body.  
> The target is slugged by a punch thrown with muscle-packed power.  

### Turn 1817 · 12:57:20

High Horsepower (95 power) beats Stomping Tantrum, so I wrap around to the top and pick it.

```python
press("DOWN"); wait(25)
s=screen(); d=[x[0] for x in s["text"] if x[1] in (451,485)]; print(d)
if "95" in d:
    press("A"); wait(50)
    s=screen(); print([x[0] for x in s["text"] if x[1]==960],s.get("cursor"))
```

> The target is slugged by a punch thrown with muscle-packed power.  
> The user fiercely attacks the target using its entire body.  
> the move High Horsepower?  

### Turn 1818 · 12:57:29

I confirm, and at the replacement list I choose the first row, Stomping Tantrum.

```python
press("A"); wait(50)
s=screen(); print([x[0] for x in s["text"] if x[1]==960])
if any("replaced" in x[0] for x in s["text"]):
    press("A"); wait(45)
    s=screen(); d=[x[0] for x in s["text"] if x[1]==451]; print(d,s.get("cursor"))
    if (s.get("cursor") or [""])[0]=="Stomping Tantrum":
        press("A"); wait(50)
        s=screen(); print([x[0] for x in s["text"] if x[1]==960],s.get("cursor"))
```

> The user fiercely attacks the target using its entire body.  
> the move High Horsepower?  
> Driven by frustration, the user attacks the target. If the user’s previous move has failed, the power of this move doubles.  
> and learn High Horsepower?  

### Turn 1819 · 12:57:45

I confirm the swap and go back for Shadow Punch, which uses Clay's much higher Attack, unlike Shadow Ball.

```python
press("A"); wait(50)
s=scene(900); print(s.get("outcome"),s.get("log"),s["state"].get("cursor"))
if any("another Pok" in x[0] for x in s["state"].get("text",[])):
    r=pick("Yes"); wait(40)
    s=scene(500)
    press("LEFT"); wait(15)
    c=None
    for i in range(8):
        c=(screen().get("cursor") or [None])[0]
        if c=="Clay": break
        press("DOWN"); wait(10)
    if c=="Clay":
        press("A"); wait(45)
        print(screen().get("cursor"))
```

> and learn High Horsepower?  
> Driven by frustration, the user attacks the target. If the user’s previous move has failed, the power of this move doubles.  
> Clay forgot Stomping Tantrum!  
> And it learned High Horsepower instead!  
> remember some moves?  
> What do you want to do with Clay?  

### Turn 1820 · 12:58:17

I open Clay's list and step up from the bottom to Shadow Punch.

```python
press("A"); wait(60)
s=scene(400)
for i in range(4):
    press("UP"); wait(12)
s=screen(); d=[x[0] for x in s["text"] if x[1] in (451,485)]; print(d)
if "60" in d:
    press("A"); wait(50)
    s=screen(); print([x[0] for x in s["text"] if x[1]==960],s.get("cursor"))
```

> What do you want to do with Clay?  
> Which move should it remember?  
> The user focuses its mind before launching a punch. This move fails if the user is hit before it is used.  
> The target is slugged by a punch thrown with muscle-packed power.  
> Driven by frustration, the user attacks the target. If the user’s previous move has failed, the power of this move doubles.  
> The user makes the target see a frightening mirage. It inflicts damage equal to the user’s level.  
> A move that works differently for the Ghost type than for all other types.  

### Turn 1821 · 12:58:33

One more step up is Shadow Punch; I confirm it up to the replacement list and move to Shadow Ball.

```python
press("UP"); wait(12)
s=screen(); d=[x[0] for x in s["text"] if x[1] in (451,485)]; print(d)
if "60" in d:
    press("A"); wait(50)
    s=screen(); print([x[0] for x in s["text"] if x[1]==960],s.get("cursor"))
```

> A move that works differently for the Ghost type than for all other types.  
> The user throws a punch from the shadows. This attack never misses.  
> the move Shadow Punch?  

### Turn 1822 · 12:58:44

I confirm and select Shadow Ball as the move to drop.

```python
press("A"); wait(50)
s=screen()
if any("replaced" in x[0] for x in s["text"]):
    press("A"); wait(45)
    for i in range(3):
        press("DOWN"); wait(12)
    s=screen(); d=[x[0] for x in s["text"] if x[1] in(451,485)]; print(d,s.get("cursor"))
    if "80" in d:
        press("A"); wait(50)
        s=screen(); print([x[0] for x in s["text"] if x[1]==960],s.get("cursor"))
```

> The user throws a punch from the shadows. This attack never misses.  
> the move Shadow Punch?  
> The user fiercely attacks the target using its entire body.  
> The user hardens its body’s surface like iron, sharply raising its Defense stat.  
> The user slams into the target with its heavy body. The more the user outweighs the target, the greater the move’s power.  
> The user hurls a shadowy blob at the target. This may also lower the target’s Sp. Def stat.  
> and learn Shadow Punch?  

### Turn 1823 · 12:59:05

I confirm, say no to more moves, and then open the Boxes from the Pokémon menu to put Morel away.

```python
press("A"); wait(50)
s=scene(900); print(s.get("log"),s["state"].get("cursor"))
if any("another Pok" in x[0] for x in s["state"].get("text",[])):
    r=pick("No"); wait(40)
    s=scene(700); print(s.get("outcome"),s.get("log"),s["state"].get("cursor"))
    if any(x[0]=="Quit" for x in s["state"].get("text",[])):
        pick("Quit"); wait(30); s=scene(500); print(s.get("outcome"),s.get("log"))
    wait(20)
    s=screen()
    if not s.get("text"):
        press("X"); wait(35)
        s=screen(); print([x[0] for x in s.get("text",[])],s.get("cursor"))
```

> The user hurls a shadowy blob at the target. This may also lower the target’s Sp. Def stat.  
> and learn Shadow Punch?  
> Clay forgot Shadow Ball!  
> And it learned Shadow Punch instead!  
> remember some moves?  
> Well, come back anytime.  
> Make your way to Hammerlocke!  

### Turn 1824 · 12:59:23

The cursor is on Bag, so I go one left to Pokémon, open it and press R for the Boxes.

```python
press("LEFT"); wait(12)
press("A"); wait(60)
s=screen(); print([x[0] for x in s.get("text",[])][:30],s.get("cursor"))
press("R"); wait(70)
s=screen(); print([x[0] for x in s.get("text",[])],s.get("cursor"))
```

> Make your way to Hammerlocke!  
> Dynamax Pokémon spotted in the Wild Area!  

### Turn 1825 · 12:59:41

I walk the cursor to Sage in the second row and open its menu, so I can swap it with Morel.

```python
for i in range(5):
    press("RIGHT"); wait(10)
press("DOWN"); wait(20)
s=screen(); print([x for x in s.get("text",[]) if "Lv." in x[0]],s.get("cursor"))
if any("Sage" in x[0] for x in s.get("text",[])):
    press("A"); wait(45)
    s=screen(); print([x[0] for x in s.get("text",[]) if x[1]>1500 or "want" in x[0]],s.get("cursor"))
```

> What do you want to do with Sage?  

### Turn 1826 · 13:00:02

I pick Move and carry Sage over to Morel's place in the party.

```python
pick("Move"); wait(20)
press("UP"); wait(10)
for i in range(6):
    press("LEFT"); wait(10)
s=screen(); print(s.get("cursor"),[x for x in s.get("text",[]) if x[1]<400])
if (s.get("cursor") or [""])[0]=="Morel" or (s.get("cursor") or ["",999,999])[1]<450 and s["cursor"][2]<330:
    press("A"); wait(30)
    s=screen(); print([x for x in s.get("text",[]) if x[1]<400],s.get("cursor"))
```

> What do you want to do with Sage?  

### Turn 1827 · 13:00:24

Morel is boxed. I close the menus, put Clay at the front, save and leave the Center.

```python
for i in range(4):
    s=screen()
    if not s.get("text"): break
    press("B"); wait(40)
r=swap("Sage","Clay"); print(r.get("order"),r.get("reason"))
press("X"); wait(25); press("R"); wait(45); press("A"); wait(130)
s=screen(); print(s.get("text"),s.get("pos"))
r=go(1040,1130); print(r.get("outcome"))
r=stick(0,-1,40); wait(60)
s=screen(); print(s.get("pos"),s.get("place"),s.get("exits"),s.get("candidates",[])[:20])
```

> Make your way to Hammerlocke!  
> Which Pokémon do you want to swap with?  
> Now saving your Pokémon adventure... Don’t turn off the power.  
> You saved your progress!  

### Turn 1828 · 13:01:42

The team is healed, saved and in the right order, so I'm heading west along the main street to look for Hammerlocke Stadium.

```python
r=go(29974,9150)
print(r["outcome"])
r=walk("west",distance=6000)
print(r["outcome"], r["state"].get("pos"), r["state"].get("exits"))
s=screen()
print(s.get("text"), s.get("bubbles"), s.get("candidates"))
if r["outcome"] in ("arrived","partway") and not s.get("text"):
    r=walk("west",distance=5000)
    print(r["outcome"], r["state"].get("pos"), r["state"].get("exits"))
film()
```

### Turn 1829 · 13:01:50

That building is the train station, so the Stadium should be further west and I'll keep going.

```python
for i in range(5):
    r=walk("west",distance=5000)
    s=r["state"]
    print(r["outcome"], s.get("pos"), s.get("exits"), s.get("text"), s.get("bubbles"))
    if s.get("text"): break
    if r["outcome"] in ("no path","blocked"): break
film()
```

### Turn 1830 · 13:01:55

The road seems to bend here, so I'll move in shorter legs towards the big towers.

```python
for t in [(25500,9200),(24000,9200),(22500,9200),(21000,9200),(19500,9200),(18000,9200)]:
    r=go(*t)
    s=r["state"]
    print(t, r["outcome"], s.get("pos"), s.get("exits"), s.get("text"), r.get("nearest"), r.get("why"))
    if s.get("text"): break
    if r["outcome"]=="no path":
        if r.get("nearest") and r.get("offset",9999)<1500:
            r=go(*r["nearest"]); print("near", r["outcome"], r["state"].get("pos"))
        else: break
film()
```

### Turn 1831 · 13:02:04

These stairs lead up to the vault, so I'll go back down and follow the road southwest around the castle wall.

```python
for t in [(25200,9900),(24370,10536)]:
    r=go(*t); s=r["state"]
    print(t, r["outcome"], s.get("pos"), s.get("exits"), s.get("text"), r.get("nearest"), r.get("why"))
for i in range(6):
    done=False
    for d in ("west","southwest"):
        r=walk(d,distance=3500); s=r["state"]
        print(d, r["outcome"], s.get("pos"), s.get("exits"), s.get("text"), r.get("nearest"), r.get("why"))
        if s.get("text"): done=True;break
        if r["outcome"]!="no path": break
    else: break
    if done: break
film()
```

### Turn 1832 · 13:02:20

I found Hop and Leon by the big gate, so I'll follow their scene.

```python
for i in range(4):
    r=scene(3000)
    print(r["outcome"], r.get("log"), r["state"].get("text"), r["state"].get("pos"))
    if r["outcome"] not in ("quiet","gap","field","limit"): break
s=screen()
print(s.get("place"), s.get("exits"), s.get("candidates"))
```

> Well, if it isn’t Claude.  
> Well, I am the unbeatable Champion, after all!  
> But what all is going on here?  
> An overflowing red light...  
> Pokémon Dynamaxing without a Power Spot?  
> I’m not sure... What’s going on?  
> any time and we’d have no way of knowing.  
> The chairman called for me.  
> relationship to the Dynamax phenomenon.  
> Did the chairman know anything?  
> our energy, apparently.  
> He’s left everything to that executive lady.  
> We just don’t have enough data.  
> into things, too, Sonia.  
> Darkest Day, after all.  
> Darkest Day are connected?!  
> Yeah, we’ll help!  

### Turn 1833 · 13:03:09

I'll offer to help and follow the scene to its end.

```python
r=pick("Yeah, we’ll help!")
print(r["outcome"])
for i in range(4):
    r=scene(3000)
    print(r["outcome"], r["state"].get("text"), r["state"].get("pos"))
    if r["outcome"] not in ("quiet","gap","limit"): break
s=screen()
print(s.get("pos"), s.get("place"), s.get("exits"), s.get("candidates"))
```

> Yeah, we’ll help!  
> Thanks! I appreciate the thought.  
> join me in the greatest final match ever.  
> everybody’s future safe.  
> your way through the Gym Challenge!  
> You’re the unbeatable Champion, after all, eh?  
> Gran, there’s something I want to look into.  
> You’ll help me, right?  
> Looks like we all know what we need to do.  
> meet again at the Champion Cup!  
> defeat that Piers once and for all!  
> Claude? Raihan’s a tough nut to crack!  

### Turn 1834 · 13:03:54

The scene has ended on a black screen, so once the picture is back I'll walk north through the big gate to the Stadium.

```python
wait(90)
s=screen(); print(s.get("pos"), s.get("text"), s.get("exits"), s.get("candidates"))
if not s.get("text"):
    r=walk("north",distance=4000); s=r["state"]
    print(r["outcome"], s.get("pos"), s.get("exits"), s.get("text"), r.get("nearest"), r.get("why"))
film()
```

> Hey, this is the final Gym!  

### Turn 1835 · 13:04:05

I've gone through the Stadium entrance, and there is another Pokémon Center right outside; now I'll see what's inside.

```python
wait(120)
s=screen(); print(s.get("pos"), s.get("place"), s.get("text"), s.get("exits"), s.get("candidates"))
r=scene(1500); print(r["outcome"], r.get("log"))
s=screen(); print(s.get("pos"), s.get("text"), s.get("exits"), s.get("candidates"))
```

### Turn 1836 · 13:04:18

I'll speak to the receptionists at the desk on the left to register for the Gym Challenge.

```python
r=follow(240,222,185,152)
print(r["outcome"], r["state"].get("pos"), r["state"].get("text"))
s=screen(); print(s.get("candidates"), s.get("exits"))
film()
```

> Raihan is just too strong! Does anyone stand a chance?  

### Turn 1837 · 13:04:23

The speech bubble hid the desk, so I'll walk up the hall until I'm level with it.

```python
r=go(1420,2500)
print(r["outcome"], r["state"].get("pos"))
r=go(1100,2400)
print(r["outcome"], r["state"].get("pos"), r["state"].get("text"))
film()
```

> Raihan is just too strong! Does anyone stand a chance?  

### Turn 1838 · 13:04:33

I'm standing at the counter, so I'll face the receptionist and talk to her.

```python
stick(-1,0,4); wait(6)
press("A"); wait(30)
s=screen(); print(s.get("text"))
if s.get("text"):
    r=scene(2500); print(r["outcome"], r.get("log"), r["state"].get("text"), r["state"].get("pos"))
```

> Welcome to the uniform shop!  
> Are you looking for anything in particular?  

### Turn 1839 · 13:04:42

That's only the uniform shop. I'll leave it and walk to the bright doorway at the end of the hall.

```python
press("B"); wait(40)
r=scene(600); print(r["outcome"], r.get("log"), r["state"].get("text"))
s=screen()
if not s.get("text"):
    r=go(1420,2250); print(r["outcome"], r["state"].get("pos"))
    r=walk("north",distance=2500); s=r["state"]
    print(r["outcome"], s.get("pos"), s.get("text"), s.get("exits"), r.get("why"))
    if s.get("text"):
        r=scene(2500); print(r["outcome"], r.get("log"), r["state"].get("text"))
film()
```

> Are you all done shopping for now?  

### Turn 1840 · 13:04:50

I'll answer Yes to close the shop and walk to the far end of the hall.

```python
press("A"); wait(60)
s=screen(); print(s.get("text"))
if s.get("text"):
    r=scene(600); print(r["outcome"], r.get("log"), r["state"].get("text"))
s=screen()
if not s.get("text"):
    r=go(1420,2250); print(r["outcome"], r["state"].get("pos"))
    r=walk("north",distance=2500); s=r["state"]
    print(r["outcome"], s.get("pos"), s.get("text"), s.get("exits"), r.get("why"))
    if s.get("text"):
        r=scene(2500); print(r["outcome"], r.get("log"), r["state"].get("text"))
film()
```

> Are you all done shopping for now?  
> Thanks for coming by!  
> I can’t wait! Raihan’s match is coming up!  

### Turn 1841 · 13:05:15

A Gym guide is blocking the doorway right next to me, so I'll talk to him.

```python
r=go(1530,1180,talk=True)
print(r["outcome"], r["state"].get("pos"), r["state"].get("text"))
wait(25)
s=screen(); print(s.get("text"))
if not s.get("text"):
    stick(1,0.3,4); wait(5); press("A"); wait(30); s=screen(); print(s.get("text"))
if s.get("text"):
    for i in range(3):
        r=scene(3000); print(r["outcome"], r.get("log"), r["state"].get("text"), r["state"].get("pos"))
        if r["outcome"]!="quiet": break
```

> I can’t wait! Raihan’s match is coming up!  
> The long Gym Challenge is nearing its end, I see.  
> leader, the dragon user Raihan?  
> Maybe another time...  

### Turn 1842 · 13:05:25

The team is at full health, so I'll accept the challenge.

```python
r=pick("You bet I am!"); print(r["outcome"])
for i in range(4):
    r=scene(3000); print(r["outcome"], r.get("log"), r["state"].get("text"), r["state"].get("pos"))
    if r["outcome"]!="quiet": break
    wait(60)
s=screen(); print(s.get("place"), s.get("exits"), s.get("candidates"))
film()
```

> leader, the dragon user Raihan?  
> Maybe another time...  
> change into your uniform.  
> victories. I feel your determination.  
> Now, head to where all the Gym Trainers await...  
> No, not the stadium, but the vault!  

### Turn 1843 · 13:05:46

The Gym mission is loading, so I'll wait and follow whatever comes next.

```python
wait(150)
for i in range(3):
    r=scene(3000); print(r["outcome"], r.get("log"), r["state"].get("text"), r["state"].get("pos"))
    if r["outcome"]!="quiet": break
    wait(60)
s=screen(); print(s.get("pos"), s.get("place"), s.get("exits"), s.get("candidates"))
film()
```

> Let’s see, how many Gym Challengers are left?  
> Huh... Not even ten, eh?  
> All right then.  
> Time to explain the great Raihan’s Gym mission!  
> The rules are simple!  
> that I personally trained—in Double Battles!  
> The Gym Challenge is meant to be, well...  
> challenging, wouldn’t you say?  
> who can make it this far.  
> and your Pokémon should be capable of!  
> That’s probably more than enough out of me.  
> Time for someone else to take the spotlight!  
> Come on, Sebastian! You’ll be first!  
> Leader Raihan has taught me two things!  
> First, that Dragon types are ferociously powerful!  
> battlefield to fully utilize that power!  
> You are challenged by Gym Trainer Sebastian!  

### Turn 1844 · 13:06:24

The first double battle is starting; I'll see what Sebastian sends out before choosing anything.

```python
r=battle_wait()
print(r)
s=screen(); print(s)
film(200)
```

> You are challenged by Gym Trainer Sebastian!  
> Gym Trainer Sebastian sent out Pelipper and Sliggoo!  
> Go! Clay and Talon!  
> Talon is exerting its pressure!  
> It started to rain!  

### Turn 1845 · 13:07:06

In the rain a Water move could knock out Clay in one hit, so I'll swap Clay for Buoy, who resists Water, and then see Talon's options.

```python
r=pick("Pokémon"); print(r["outcome"]); wait(45)
for i in range(4):
    press("DOWN"); wait(12)
s=screen(); print(s.get("cursor"), s.get("text"))
if s.get("cursor") and s["cursor"][0]=="Buoy":
    press("A"); wait(25)
    r=pick("Swap Pokémon"); print(r["outcome"]); wait(40)
    r=battle_wait(); print(r["outcome"], r["state"].get("text"), r["state"].get("cursor"))
```

> The Pokémon can’t use any held items.  
> By putting pressure on the opposing Pokémon, it raises their PP usage.  
> It cannot be knocked out with one hit. One-hit KO moves cannot knock it out, either.  
> Powers up Fire-type moves when the Pokémon’s HP is low.  
> The Pokémon is oblivious, and that keeps it from being infatuated or falling for taunts.  

### Turn 1846 · 13:07:31

Now it's Talon's turn: Drill Peck on Sliggoo, which has the weaker Defense.

```python
r=move("Drill Peck"); print(r["outcome"], r["state"].get("text"), r["state"].get("cursor"))
s=screen(); print(s.get("cursor"))
film(60)
```

### Turn 1847 · 13:07:40

The cursor is on Sliggoo, so I'll confirm and watch the turn.

```python
press("A"); wait(20)
r=battle_wait(); print(r["outcome"], r["state"].get("text"), r["state"].get("hp_bar_percent"), r["state"].get("cursor"))
```

> Clay, come back!  
> Talon used Drill Peck!  
> The opposing Pelipper used Tailwind!  
> The Tailwind blew from behind the opposing team!  
> The opposing Sliggoo used Water Pulse!  
> It’s not very effective...  

### Turn 1848 · 13:08:11

Pelipper's Tailwind makes their side faster, but Talon's next hit should finish Sliggoo. Buoy will use Body Slam on Pelipper.

```python
r=move("Body Slam"); print(r["outcome"])
s=screen(); print(s.get("cursor"), s.get("text"))
if s.get("cursor") and abs(s["cursor"][1]-368)<30 and s["cursor"][0].startswith("P_"):
    press("RIGHT"); wait(12); s=screen(); print(s.get("cursor"))
    if s["cursor"][1]<450 and s["cursor"][2 if len(s["cursor"])>2 else 1]:
        press("A"); wait(30)
        r=move("Drill Peck"); print(r["outcome"], r["state"].get("cursor"))
```

### Turn 1849 · 13:08:19

I'll move the cursor to Pelipper, confirm, and then aim Talon at Sliggoo.

```python
def cur():
    s=screen(); return s.get("cursor") or ["",0,0]
press("RIGHT"); wait(12); c=cur(); print(c)
if c[1]>900 and abs(c[2]-368)<30:
    press("A"); wait(30)
    r=move("Drill Peck"); print(r["outcome"])
    c=cur(); print(c)
    if r["outcome"]=="choice" and c[1]<700 and abs(c[2]-368)<30:
        press("A"); wait(20)
        r=battle_wait(); print(r["outcome"], r["state"].get("text"), r["state"].get("hp_bar_percent"), r["state"].get("cursor"))
```

> The opposing Pelipper used Supersonic!  
> Buoy became confused!  
> The opposing Sliggoo used Dragon Pulse!  
> Talon used Drill Peck!  
> The opposing Sliggoo fainted!  
> Your Pokémon gained Exp. Points!  
> Talon grew to Lv. 46!  
> Sage grew to Lv. 41!  
> Buoy is confused!  
> Buoy used Body Slam!  

### Turn 1850 · 13:09:27

Sliggoo is down and Talon grew to Lv46. Both of mine will attack Pelipper now, even though Buoy is confused.

```python
def cur():
    s=screen(); return s.get("cursor") or ["",0,0]
r=move("Body Slam"); print(r["outcome"], r["state"].get("cursor"), [t[0] for t in (r["state"].get("text") or [])][-10:])
film(40)
```

### Turn 1851 · 13:09:35

The cursor is already on Pelipper, so I'll confirm and give Talon the same target.

```python
def cur():
    s=screen(); return s.get("cursor") or ["",0,0]
press("A"); wait(30)
r=move("Drill Peck"); print(r["outcome"])
c=cur(); print(c)
if r["outcome"]=="choice" and c[1]>900 and abs(c[2]-368)<30:
    press("A"); wait(20)
    r=battle_wait(); print(r["outcome"], r["state"].get("text"), r["state"].get("hp_bar_percent"), r["state"].get("cursor"))
```

### Turn 1852 · 13:09:47

For Talon the cursor starts on the empty slot, so I'll move it right to Pelipper and confirm.

```python
def cur():
    s=screen(); return s.get("cursor") or ["",0,0]
press("RIGHT"); wait(12); c=cur(); print(c)
if c[1]>900 and abs(c[2]-368)<30:
    press("A"); wait(20)
    r=battle_wait(); print(r["outcome"], r["state"].get("text"), r["state"].get("hp_bar_percent"), r["state"].get("cursor"))
```

> The opposing Pelipper used Air Slash!  
> Talon used Drill Peck!  
> Buoy snapped out of its confusion!  
> Buoy used Body Slam!  
> The opposing Pelipper is paralyzed!  
> It may be unable to move!  

### Turn 1853 · 13:10:18

Buoy is down to 56 and Air Slash did 67. I'll use a Hyper Potion on Buoy first while Talon finishes Pelipper.

```python
def cur():
    s=screen(); return s.get("cursor") or ["",0,0]
r=use_item("Hyper Potion","Buoy"); print(r.get("outcome"), r.get("reason"))
s=screen(); print(s.get("text"), s.get("cursor"))
if (s.get("cursor") or [""])[0]=="Fight":
    r=move("Drill Peck"); print(r["outcome"])
    c=cur(); print(c)
    if r["outcome"]=="choice" and c[1]<700:
        press("RIGHT"); wait(12); c=cur(); print(c)
    if r["outcome"]=="choice" and c[1]>900 and abs(c[2]-368)<30:
        press("A"); wait(20)
        r=battle_wait(); print(r["outcome"], r["state"].get("text"), r["state"].get("hp_bar_percent"), r["state"].get("cursor"))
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
> Buoy had its HP restored.  
> Talon used Drill Peck!  
> The opposing Pelipper fainted!  
> Your Pokémon gained Exp. Points!  
> Ember grew to Lv. 47!  
> You defeated Gym Trainer Sebastian!  
> Doubles... There’s a lot to think about with them.  
> It makes them difficult, but fun, too!  
> You got 4,320 for winning!  

### Turn 1854 · 13:11:23

Sebastian is beaten with nobody lost. I'll follow the dialogue and see if I get control before the next trainer.

```python
r=scene(1500); print(r["outcome"], r.get("log"), r["state"].get("text"), r["state"].get("pos"), r["state"].get("place"))
film()
```

> Time to face the second Trainer!  
> Come on, Camilla!  

### Turn 1855 · 13:11:51

I have control here. Next is probably a sun team with Fire types, so I'll swap Talon for Clay, top up Buoy, and then talk to Camilla in front of me.

```python
r=swap("Talon","Clay"); print(r.get("outcome"), r.get("order"), r.get("reason"))
if r.get("outcome")=="done":
    r=use_item("Super Potion","Buoy"); print(r.get("outcome"), r.get("used"), r.get("reason"))
    print([(p["name"],p["level"],p["hp"],p["max_hp"],p["status"]) for p in (r.get("party") or [])])
s=screen(); print(s.get("pos"), s.get("text"), s.get("candidates"))
```

> Defeat the Gym Trainers at the vault!  
> Which Pokémon do you want to swap with?  
> A spray-type medicine for treating wounds. It can be used to restore 20 HP to a single Pokémon.  
> A medicine that can be used to revive a single Pokémon that has fainted. It also restores half of the Pokémon’s max HP.  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> Which Pokémon will you use it on?  

### Turn 1856 · 13:12:39

The party order had already reset, so Talon is now leading. I'll swap Talon with Buoy so that Buoy and Clay lead, then talk to Camilla.

```python
r=swap("Talon","Buoy"); print(r.get("outcome"), r.get("order"), r.get("reason"))
if r.get("outcome")=="done" and r["order"][:2]==["Buoy","Clay"]:
    press("A"); wait(30)
    for i in range(3):
        r=scene(2000); print(r["outcome"], r.get("log"), r["state"].get("text"))
        if r["outcome"]!="quiet": break
    if r["outcome"]=="battle":
        r=battle_wait(); print(r["outcome"], r["state"].get("text"), r["state"].get("cursor"))
```

> Defeat the Gym Trainers at the vault!  
> Which Pokémon do you want to swap with?  

### Turn 1857 · 13:13:12

Pressing A did nothing, so I'll take a step towards Camilla and try again.

```python
stick(0,1,8); wait(6); press("A"); wait(30)
s=screen(); print(s.get("text"), s.get("pos"))
if s.get("text"):
    for i in range(3):
        r=scene(2000); print(r["outcome"], r.get("log"), r["state"].get("text"))
        if r["outcome"]!="quiet": break
    if r["outcome"]=="battle":
        r=battle_wait(); print(r["outcome"], r["state"].get("text"), r["state"].get("cursor"))
```

### Turn 1858 · 13:13:19

Camilla is still a little further ahead, so I'll keep walking north until I reach her.

```python
r=walk("north",distance=600); print(r["outcome"], r["state"].get("pos"), r["state"].get("text"))
s=screen()
if not s.get("text"):
    press("A"); wait(30); s=screen()
print(s.get("text"), s.get("pos"))
if s.get("text"):
    for i in range(3):
        r=scene(2000); print(r["outcome"], r.get("log"), r["state"].get("text"))
        if r["outcome"]!="quiet": break
    if r["outcome"]=="battle":
        r=battle_wait(); print(r["outcome"], r["state"].get("text"), r["state"].get("cursor"))
```

### Turn 1859 · 13:13:29

I walked around her and she's behind me now, so I'll go back up to her and talk.

```python
stick(0,-1,20); wait(6)
s=screen(); print(s.get("pos"), s.get("text"))
if not s.get("text"):
    press("A"); wait(30); s=screen()
print(s.get("text"), s.get("pos"))
if not s.get("text"):
    r=go(1122,1150,talk=True); print(r["outcome"], r["state"].get("pos")); wait(30); s=screen(); print(s.get("text"))
if s.get("text"):
    for i in range(3):
        r=scene(2000); print(r["outcome"], r.get("log"), r["state"].get("text"))
        if r["outcome"]!="quiet": break
    if r["outcome"]=="battle":
        r=battle_wait(); print(r["outcome"], r["state"].get("text"), r["state"].get("cursor"))
```

> what role each of your opponent’s Pokémon play.  
> You are challenged by Gym Trainer Camilla!  
> Gym Trainer Camilla sent out Ninetales and Turtonator!  
> Go! Buoy and Clay!  
> The sunlight turned harsh!  

### Turn 1860 · 13:14:02

Turtonator is slower than both of mine. Clay's High Horsepower should nearly knock it out, and Buoy's Brine doubles once it's under half HP, so both go for Turtonator.

```python
def cur():
    s=screen(); return s.get("cursor") or ["",0,0]
def target(left):
    c=cur()
    if left and c[1]>900: press("LEFT"); wait(12); c=cur()
    if (not left) and c[1]<900: press("RIGHT"); wait(12); c=cur()
    print(c)
    return abs(c[2]-368)<30 and ((c[1]<900)==left)
r=move("Brine"); print(r["outcome"])
if r["outcome"]=="choice" and target(True):
    press("A"); wait(30)
    r=move("High Horsepower"); print(r["outcome"])
    if r["outcome"]=="choice" and target(True):
        press("A"); wait(20)
        r=battle_wait(); print(r["outcome"], r["state"].get("text"), r["state"].get("hp_bar_percent"), r["state"].get("cursor"))
```

> The opposing Ninetales used Will-O-Wisp!  
> Clay was burned!  
> Clay used High Horsepower!  
> It’s super effective!  
> Buoy used Brine!  
> The opposing Turtonator used Rock Tomb!  
> Buoy’s Speed fell!  
> Clay was hurt by its burn!  

### Turn 1861 · 13:14:53

The burn halves Clay's attack, but High Horsepower and a doubled Brine together should still finish Turtonator.

```python
def cur():
    s=screen(); return s.get("cursor") or ["",0,0]
def target(left):
    c=cur()
    if left and c[1]>900: press("LEFT"); wait(12); c=cur()
    if (not left) and c[1]<900: press("RIGHT"); wait(12); c=cur()
    print(c)
    return abs(c[2]-368)<30 and ((c[1]<900)==left)
r=move("Brine"); print(r["outcome"])
if r["outcome"]=="choice" and target(True):
    press("A"); wait(30)
    r=move("High Horsepower"); print(r["outcome"])
    if r["outcome"]=="choice" and target(True):
        press("A"); wait(20)
        r=battle_wait(); print(r["outcome"], r["state"].get("text"), r["state"].get("hp_bar_percent"), r["state"].get("cursor"))
```

> The opposing Turtonator set a shell trap!  
> The opposing Ninetales used Flamethrower!  
> Clay used High Horsepower!  
> It’s super effective!  
> The opposing Turtonator fainted!  
> Your Pokémon gained Exp. Points!  
> Buoy grew to Lv. 45!  
> Clay grew to Lv. 45!  
> Buoy used Brine!  
> Clay was hurt by its burn!  

### Turn 1862 · 13:16:00

Turtonator is down, but Clay has 56 HP and Ninetales' Flamethrower just did 72. Buoy will keep using Brine while I swap Clay for Ember, who resists Fire.

```python
def cur():
    s=screen(); return s.get("cursor") or ["",0,0]
def target(left):
    c=cur()
    if left and c[1]>900: press("LEFT"); wait(12); c=cur()
    if (not left) and c[1]<900: press("RIGHT"); wait(12); c=cur()
    print(c)
    return abs(c[2]-368)<30 and ((c[1]<900)==left)
r=move("Brine"); print(r["outcome"])
if r["outcome"]=="choice" and target(False):
    press("A"); wait(30)
    r=pick("Pokémon"); wait(45)
    for i in range(6):
        if cur()[0]=="Ember": break
        press("DOWN"); wait(12)
    print(cur())
    if cur()[0]=="Ember":
        press("A"); wait(25)
        r=pick("Swap Pokémon"); wait(30)
        r=battle_wait(); print(r["outcome"], r["state"].get("text"), r["state"].get("hp_bar_percent"), r["state"].get("cursor"))
```

> The Pokémon is oblivious, and that keeps it from being infatuated or falling for taunts.  
> The Pokémon can’t use any held items.  
> It cannot be knocked out with one hit. One-hit KO moves cannot knock it out, either.  
> Powers up Fire-type moves when the Pokémon’s HP is low.  
> Clay, come back!  
> The opposing Ninetales used Flamethrower!  
> It’s not very effective...  
> Buoy used Brine!  
> It’s super effective!  

### Turn 1863 · 13:16:56

Ninetales is at 39%, so a doubled Brine should finish it, with Ember's Double Kick landing first.

```python
def cur():
    s=screen(); return s.get("cursor") or ["",0,0]
def target(left):
    c=cur()
    if left and c[1]>900: press("LEFT"); wait(12); c=cur()
    if (not left) and c[1]<900: press("RIGHT"); wait(12); c=cur()
    print(c)
    return abs(c[2]-368)<30 and ((c[1]<900)==left)
r=move("Brine"); print(r["outcome"])
if r["outcome"]=="choice" and target(False):
    press("A"); wait(30)
    r=move("Double Kick"); print(r["outcome"])
    if r["outcome"]=="choice" and target(False):
        press("A"); wait(20)
        r=battle_wait(); print(r["outcome"], r["state"].get("text"), r["state"].get("hp_bar_percent"), r["state"].get("cursor"))
        if r["outcome"]=="field":
            r=scene(1500); print(r["outcome"], r.get("log"), r["state"].get("text"))
```

> Ember used Double Kick!  
> The Pokémon was hit 2 times!  
> The opposing Ninetales used Disable!  
> Ember’s Double Kick was disabled!  
> Buoy used Brine!  
> It’s super effective!  
> The opposing Ninetales fainted!  
> Your Pokémon gained Exp. Points!  
> You defeated Gym Trainer Camilla!  
> You got 4,320 for winning!  
> have were well-earned!  
> You’ve made it to the third and last Trainer!  
> Your moment to shine, Aria!  

### Turn 1864 · 13:18:10

Camilla is beaten too. Hail is likely next, so I'll lead with Ember for an Ice type and Talon for the dragon, and heal Ember with a Super Potion.

```python
r=use_item("Super Potion","Ember"); print(r.get("outcome"), r.get("used"), r.get("reason"))
r=swap("Buoy","Ember"); print(r.get("outcome"), r.get("order"), r.get("reason"))
r=swap("Clay","Talon"); print(r.get("outcome"), r.get("order"), r.get("reason"))
s=screen(); print(s.get("pos"), s.get("text"))
```

> Defeat the Gym Trainers at the vault!  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> Which Pokémon will you use it on?  
> Which Pokémon do you want to swap with?  

### Turn 1865 · 13:19:16

Ember and Talon are in front. I'll walk right up to Aria and talk to her.

```python
stick(0,1,25); wait(6)
press("A"); wait(30); s=screen(); print(s.get("text"), s.get("pos"))
if s.get("text"):
    for i in range(3):
        r=scene(2000); print(r["outcome"], r.get("log"), r["state"].get("text"))
        if r["outcome"]!="quiet": break
    if r["outcome"]=="battle":
        r=battle_wait(); print(r["outcome"], r["state"].get("text"), r["state"].get("cursor"))
```

> support the other?  
> Let me see what your strategy is!  
> You are challenged by Gym Trainer Aria!  
> Gym Trainer Aria sent out Abomasnow and Hakamo-o!  
> Go! Ember and Talon!  
> Talon is exerting its pressure!  
> It started to hail!  

### Turn 1866 · 13:19:54

It's Hakamo-o and Abomasnow, as I hoped. Flame Charge never misses and hits Abomasnow for four times the damage, and Talon's Drill Peck goes at Hakamo-o.

```python
def cur():
    s=screen(); return s.get("cursor") or ["",0,0]
def target(left):
    c=cur()
    if left and c[1]>900: press("LEFT"); wait(12); c=cur()
    if (not left) and c[1]<900: press("RIGHT"); wait(12); c=cur()
    print(c)
    return abs(c[2]-368)<30 and ((c[1]<900)==left)
r=move("Flame Charge"); print(r["outcome"])
if r["outcome"]=="choice" and target(False):
    press("A"); wait(30)
    r=move("Drill Peck"); print(r["outcome"])
    if r["outcome"]=="choice" and target(True):
        press("A"); wait(20)
        r=battle_wait(); print(r["outcome"], r["state"].get("text"), r["state"].get("hp_bar_percent"), r["state"].get("cursor"))
```

> Ember used Flame Charge!  
> It’s super effective!  
> Ember’s Speed rose!  
> The opposing Abomasnow fainted!  
> Your Pokémon gained Exp. Points!  
> Dojo grew to Lv. 46!  
> Talon used Drill Peck!  
> The opposing Hakamo-o fainted!  
> Talon grew to Lv. 47!  
> You defeated Gym Trainer Aria!  
> just brings out their strength even more!  
> You got 4,320 for winning!  

### Turn 1867 · 13:21:01

Both went down in one turn, and that clears the Gym trainers. I'll follow the scene after it.

```python
for i in range(4):
    r=scene(2500); print(r["outcome"], r.get("log"), r["state"].get("text"), r["state"].get("pos"), r["state"].get("place"))
    if r["outcome"]!="quiet": break
    wait(60)
film(300)
```

> Nice one, Claude!  
> You’ve completed my Gym mission!  
> Come on. Time to head to the Gym Stadium.  
> You’ve earned the right to face me yourself!  

### Turn 1868 · 13:21:44

I'll check the team here in the stadium tunnel before walking out to Raihan.

```python
r=party()
print(r)
```

> Challenge the Gym Leader at Hammerlocke Stadium!  

### Turn 1869 · 13:22:04

The team is intact. I'll cure and heal Clay, top up Buoy, put Clay and Dojo in front, and save.

```python
a=use_item("Burn Heal","Clay");print(a.get("outcome"),a.get("reason"),a.get("used"))
b=use_item("Hyper Potion","Clay");print(b.get("outcome"),b.get("reason"),b.get("used"))
c=use_item("Super Potion","Buoy");print(c.get("outcome"),c.get("reason"),c.get("used"))
print(swap("Ember","Clay"))
print(swap("Talon","Dojo"))
press("X");wait(25);press("R");wait(45);press("A");wait(130)
print(screen())
```

> Challenge the Gym Leader at Hammerlocke Stadium!  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> A spray-type medicine for treating burns. It can be used to heal a single Pokémon suffering from a burn.  
> Which Pokémon will you use it on?  
> Clay’s burn was healed!  
> A spray-type medicine for treating poisoning. It can be used to lift the effects of being poisoned from a single Pokémon.  
> A spray-type medicine to wake the sleeping. It can be used to rouse a single Pokémon from the clutches of sleep.  
> A spray-type medicine for treating paralysis. It can be used to free a single Pokémon that has been paralyzed.  
> A spray-type medicine for treating wounds. It can be used to restore 120 HP to a single Pokémon.  

### Turn 1870 · 13:23:00

Clay is healed. The Bag stayed open, so I'll use one more Hyper Potion on Buoy here, then back out, swap and save.

```python
press("UP");s=wait(12)
print(s.get("cursor"))
if (s.get("cursor") or [""])[0]=="Buoy":
    press("A");wait(60);press("A");wait(40)
for i in range(8):
    s=screen()
    if not s.get("text"): break
    press("B");wait(30)
print(swap("Ember","Clay"))
print(swap("Talon","Dojo"))
press("X");wait(25);press("R");wait(45);press("A");wait(130)
print(screen())
```

> A spray-type medicine for treating wounds. It can be used to restore 120 HP to a single Pokémon.  
> Which Pokémon will you use it on?  

### Turn 1871 · 13:23:04

The cursor is on Buoy, so I'll confirm now and then do the swaps and the save.

```python
press("A");wait(60)
for i in range(8):
    s=screen()
    if not s.get("text"): break
    press("B");wait(35)
print(swap("Ember","Clay"))
print(swap("Talon","Dojo"))
press("X");wait(25);press("R");wait(45);press("A");wait(130)
print(screen())
```

> Which Pokémon will you use it on?  
> A spray-type medicine for treating wounds. It can be used to restore 120 HP to a single Pokémon.  
> Challenge the Gym Leader at Hammerlocke Stadium!  
> Which Pokémon do you want to swap with?  
> Now saving your Pokémon adventure... Don’t turn off the power.  
> You saved your progress!  

### Turn 1872 · 13:24:09

The team is healed, the order is set and the game is saved. Now I'll walk out onto the pitch and into the battle with Raihan.

```python
print(walk("north",distance=6000))
for i in range(4):
    r=scene(3000)
    print(r.get("outcome"),r.get("log"))
    if r.get("outcome")!="quiet": break
print(screen())
```

> Finally, a challenger made it!  
> I’ve been waiting for someone to battle...  
> Though I’ve got to admit I didn’t think it’d be you!  
> Pokémon Trainer that Leon saw promise in.  
> And you aim to defeat Leon...  
> have to show you!  
> weather. He also seeks two-on-two battles!  
> a foe like him!  
> You are challenged by Gym Leader Raihan!  

### Turn 1873 · 13:24:42

The Raihan battle is starting, so I'll follow the intro to the first command screen and read Clay's moves.

```python
r=battle_wait();print(r.get("outcome"))
s=screen();print(s.get("text"),s.get("cursor"))
if not any("Fight" in str(t[0]) for t in (s.get("text") or [])):
    r=battle_wait();print(r.get("outcome"))
print(moves())
```

> You are challenged by Gym Leader Raihan!  
> Gym Leader Raihan sent out Gigalith and Flygon!  
> Go! Clay and Dojo!  
> A sandstorm kicked up!  
> Let the winds blow!  
> Stream forward, Sandstorm!  

### Turn 1874 · 13:25:18

The opponents are Gigalith and Flygon, as expected. Clay and Dojo will both attack Gigalith so it goes down before it can act.

```python
def aim():
    s=screen();c=s.get("cursor")
    for i in range(4):
        if c and c[1]>900 and c[2]<600: return True
        press("RIGHT");wait(12);s=screen();c=s.get("cursor")
        if c and c[2]>=600: press("UP");wait(12);c=screen().get("cursor")
    return bool(c and c[1]>900 and c[2]<600)
r=move("High Horsepower");print(r.get("outcome"),screen().get("cursor"))
ok=aim();print(ok,screen().get("cursor"))
if ok:
    press("A");wait(30)
    r=move("Brick Break");print(r.get("outcome"),screen().get("cursor"))
    ok=aim();print(ok,screen().get("cursor"))
    if ok:
        press("A");wait(20)
        r=battle_wait();print(r)
```

> The opposing Flygon used Crunch!  
> It’s super effective!  
> Clay’s Defense fell!  
> Dojo used Brick Break!  
> Clay used High Horsepower!  
> The opposing Gigalith fainted!  
> Your Pokémon gained Exp. Points!  
> Clay grew to Lv. 46!  
> the move Phantom Force.  
> replaced with Phantom Force?  

### Turn 1875 · 13:26:19

Gigalith fell in one turn. Clay takes Phantom Force in place of Iron Defense, and I'll carry on to the next decision.

```python
r=pick("Forget an old move");wait(40);print(screen().get("text"))
r=pick("Iron Defense");wait(20);print(r.get("outcome"),screen().get("text"))
r=pick("Yes");wait(30)
r=battle_wait();print(r.get("outcome"),screen().get("text"),screen().get("cursor"))
```

> replaced with Phantom Force?  
> The user fiercely attacks the target using its entire body.  
> The user hardens its body’s surface like iron, sharply raising its Defense stat.  
> and learn Phantom Force?  
> Clay forgot Iron Defense!  
> And it learned Phantom Force instead!  
> Sage grew to Lv. 42!  
> Dojo is buffeted by the sandstorm!  
> Gym Leader Raihan sent out Sandaconda!  

### Turn 1876 · 13:27:11

Clay would faint to another Crunch, so I'll switch in Buoy for Clay and have Dojo hit Flygon with Brick Break.

```python
r=pick("Pokémon");wait(45)
for i in range(6):
    c=screen().get("cursor")
    if c and c[0]=="Buoy": break
    press("DOWN");wait(12)
c=screen().get("cursor");print(c)
if c and c[0]=="Buoy":
    press("A");wait(25)
    print(pick("Swap Pokémon").get("outcome"));wait(30)
    r=move("Brick Break");print(r.get("outcome"));c=screen().get("cursor");print(c)
    if c and c[1]>900: press("LEFT");wait(12);c=screen().get("cursor")
    if c and c[1]<900 and c[2]<600:
        press("A");wait(20)
        r=battle_wait();print(r.get("outcome"),screen().get("text"),screen().get("cursor"))
```

> The Pokémon can’t use any held items.  
> It cannot be knocked out with one hit. One-hit KO moves cannot knock it out, either.  
> By putting pressure on the opposing Pokémon, it raises their PP usage.  
> The Pokémon is oblivious, and that keeps it from being infatuated or falling for taunts.  
> Clay, come back!  
> The opposing Flygon used Crunch!  
> Buoy’s Defense fell!  
> Dojo used Brick Break!  
> The opposing Sandaconda used Glare!  
> Dojo is paralyzed!  
> It may be unable to move!  
> Buoy is buffeted by the sandstorm!  
> Dojo is buffeted by the sandstorm!  

### Turn 1877 · 13:28:23

Buoy's Defense is down and both foes could knock it out together. Talon comes in to take the Crunch, and Dojo goes for Flygon again.

```python
r=pick("Pokémon");wait(45)
for i in range(6):
    c=screen().get("cursor")
    if c and c[0]=="Talon": break
    press("DOWN");wait(12)
c=screen().get("cursor");print(c)
if c and c[0]=="Talon":
    press("A");wait(25)
    print(pick("Swap Pokémon").get("outcome"));wait(30)
    r=move("Brick Break");print(r.get("outcome"));c=screen().get("cursor");print(c)
    if c and c[1]>900: press("LEFT");wait(12);c=screen().get("cursor")
    if c and c[1]<900 and c[2]<600:
        press("A");wait(20)
        r=battle_wait();print(r.get("outcome"),screen().get("text"),screen().get("cursor"))
```

> The Pokémon is oblivious, and that keeps it from being infatuated or falling for taunts.  
> It cannot be knocked out with one hit. One-hit KO moves cannot knock it out, either.  
> By putting pressure on the opposing Pokémon, it raises their PP usage.  
> Buoy, come back!  
> Talon is exerting its pressure!  
> The opposing Flygon used Breaking Swipe!  
> It’s not very effective on Talon.  
> Talon’s Attack fell!  
> Dojo’s Attack fell!  
> The opposing Sandaconda used Earth Power!  
> Dojo used Brick Break!  
> Dojo is buffeted by the sandstorm!  

### Turn 1878 · 13:29:36

Dojo is down to 30 HP and must leave. Talon attacks the weakened Flygon with Drill Peck while Buoy replaces Dojo.

```python
r=move("Drill Peck");print(r.get("outcome"));c=screen().get("cursor");print(c)
if c and c[1]>900: press("LEFT");wait(12);c=screen().get("cursor")
if c and c[1]<900 and c[2]<600:
    press("A");wait(30)
    r=pick("Pokémon");wait(45)
    for i in range(7):
        c=screen().get("cursor")
        if c and c[0]=="Buoy": break
        press("DOWN");wait(12)
    c=screen().get("cursor");print(c)
    if c and c[0]=="Buoy":
        press("A");wait(25)
        print(pick("Swap Pokémon").get("outcome"));wait(30)
        r=battle_wait();print(r.get("outcome"),screen().get("text"),screen().get("cursor"))
```

> By putting pressure on the opposing Pokémon, it raises their PP usage.  
> It cannot be knocked out with one hit. One-hit KO moves cannot knock it out, either.  
> The Pokémon is oblivious, and that keeps it from being infatuated or falling for taunts.  
> Dojo, come back!  
> The opposing Flygon used Breaking Swipe!  
> It’s not very effective on Talon.  
> Talon’s Attack fell!  
> Buoy’s Attack fell!  
> Talon used Drill Peck!  
> The opposing Sandaconda used Glare!  
> Talon is paralyzed!  
> It may be unable to move!  
> Buoy is buffeted by the sandstorm!  

### Turn 1879 · 13:30:43

Flygon is nearly out. Talon finishes it with Drill Peck while Buoy gets a Hyper Potion to stay clear of a double hit.

```python
r=move("Drill Peck");print(r.get("outcome"));c=screen().get("cursor");print(c)
if c and c[1]>900: press("LEFT");wait(12);c=screen().get("cursor")
if c and c[1]<900 and c[2]<600:
    press("A");wait(30)
    r=use_item("Hyper Potion","Buoy");print(r.get("outcome"),r.get("reason"))
    s=screen();print(s.get("text"),s.get("cursor"))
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
> Buoy had its HP restored.  
> The opposing Sandaconda used Protect!  
> The opposing Sandaconda protected itself!  
> The opposing Flygon used Thunder Punch!  
> It’s super effective!  
> Talon used Drill Peck!  
> The opposing Flygon fainted!  
> Your Pokémon gained Exp. Points!  
> Ember grew to Lv. 48!  
> The sandstorm subsided.  
> Gym Leader Raihan sent out Duraludon!  

### Turn 1880 · 13:32:30

Duraludon will Gigantamax now. I'll use this turn on healing: Talon's action restores Clay on the bench and Buoy's action restores Buoy.

```python
r=use_item("Hyper Potion","Clay");print(r.get("outcome"),r.get("reason"))
wait(20);s=screen();print(s.get("text"),s.get("cursor"))
if any("Fight"==t[0] for t in (s.get("text") or [])):
    r=use_item("Hyper Potion","Buoy");print(r.get("outcome"),r.get("reason"))
    s=screen();print(s.get("text"),s.get("cursor"))
```

> A spray-type medicine for treating wounds. It can be used to restore 120 HP to a single Pokémon.  
> Which Pokémon will you use it on?  
> You used a Hyper Potion.  
> Buoy had its HP restored.  
> Clay had its HP restored.  
> Bring the storm!  
> My partner will send everyone in the stadium flying!  
> Let’s do it... Time for our G-Max Depletion!  
> The dragon’s roar will cut right through you!  
> The opposing Duraludon used G-Max Depletion!  
> Talon’s PP was reduced!  
> The opposing Sandaconda used Fire Fang!  
> It’s super effective!  

### Turn 1881 · 13:34:06

G-Max Depletion took 130 from Buoy. I'll stall out the Gigantamax by healing both, since that keeps each above the worst double hit.

```python
r=use_item("Hyper Potion","Talon");print(r.get("outcome"),r.get("reason"))
wait(20);s=screen();print(s.get("cursor"))
if any("Fight"==t[0] for t in (s.get("text") or [])):
    r=use_item("Hyper Potion","Buoy");print(r.get("outcome"),r.get("reason"))
    s=screen();print(s.get("text"),s.get("cursor"))
```

> A spray-type medicine for treating wounds. It can be used to restore 120 HP to a single Pokémon.  
> Which Pokémon will you use it on?  
> You used a Hyper Potion.  
> Buoy had its HP restored.  
> Talon had its HP restored.  
> The opposing Sandaconda used Protect!  
> The opposing Sandaconda protected itself!  
> The opposing Duraludon used G-Max Depletion!  
> Talon’s PP was reduced!  

### Turn 1882 · 13:35:08

This is the last Gigantamax turn. Clay comes in for Talon at full HP, and Buoy heals once more to absorb the Depletion.

```python
r=pick("Pokémon");wait(45)
for i in range(7):
    c=screen().get("cursor")
    if c and c[0]=="Clay": break
    press("DOWN");wait(12)
c=screen().get("cursor");print(c)
if c and c[0]=="Clay":
    press("A");wait(25)
    print(pick("Swap Pokémon").get("outcome"));wait(30)
    r=use_item("Hyper Potion","Buoy");print(r.get("outcome"),r.get("reason"))
    s=screen();print(s.get("text"),s.get("cursor"))
```

> By putting pressure on the opposing Pokémon, it raises their PP usage.  
> The Pokémon is oblivious, and that keeps it from being infatuated or falling for taunts.  
> It cannot be knocked out with one hit. One-hit KO moves cannot knock it out, either.  
> The Pokémon can’t use any held items.  
> A spray-type medicine for treating wounds. It can be used to restore 120 HP to a single Pokémon.  
> Which Pokémon will you use it on?  
> Talon, come back!  
> You used a Hyper Potion.  
> Buoy had its HP restored.  
> The opposing Duraludon used G-Max Depletion!  
> The opposing Sandaconda used Fire Fang!  
> Clay was burned!  
> Clay was hurt by its burn!  

### Turn 1883 · 13:36:43

The Gigantamax has ended, but Clay is burned. Clay Dynamaxes for the extra HP and hits Duraludon with Max Quake, while Buoy heals and keeps drawing the attacks.

```python
r=max_move("High Horsepower");print(r.get("outcome"),r.get("reason"));c=screen().get("cursor");print(c)
if c and c[1]>900: press("LEFT");wait(12);c=screen().get("cursor");print(c)
if c and c[1]<900 and c[2]<600:
    press("A");wait(30)
    s=screen();print(s.get("cursor"))
    r=use_item("Hyper Potion","Buoy");print(r.get("outcome"),r.get("reason"))
    s=screen();print(s.get("text"),s.get("cursor"))
```

> A spray-type medicine for treating wounds. It can be used to restore 120 HP to a single Pokémon.  
> Which Pokémon will you use it on?  
> You used a Hyper Potion.  
> Buoy had its HP restored.  
> The opposing Sandaconda used Protect!  
> The opposing Sandaconda protected itself!  
> The opposing Duraludon used Breaking Swipe!  
> Clay’s Attack fell!  
> Buoy’s Attack fell!  
> Clay used Max Quake!  
> It’s super effective!  
> Clay’s Sp. Def rose!  
> Buoy’s Sp. Def rose!  
> Clay was hurt by its burn!  

### Turn 1884 · 13:38:21

Clay is at 108 and could just fall to a double hit, so Buoy's action goes to a Hyper Potion on Clay while Clay repeats Max Quake on Duraludon.

```python
r=max_move("High Horsepower",1);print(r.get("outcome"),r.get("reason"));c=screen().get("cursor");print(c)
if c and c[1]>900: press("LEFT");wait(12);c=screen().get("cursor");print(c)
if c and c[1]<900 and c[2]<600:
    press("A");wait(30)
    r=use_item("Hyper Potion","Clay");print(r.get("outcome"),r.get("reason"))
    s=screen();print(s.get("text"),s.get("cursor"))
```

> A spray-type medicine for treating wounds. It can be used to restore 120 HP to a single Pokémon.  
> Which Pokémon will you use it on?  
> You used a Hyper Potion.  
> Clay had its HP restored.  
> The opposing Duraludon used Stone Edge!  
> The opposing Sandaconda used Earth Power!  
> Clay used Max Quake!  
> It’s super effective!  
> Clay’s Sp. Def rose!  
> Buoy’s Sp. Def rose!  
> Clay was hurt by its burn!  

### Turn 1885 · 13:39:21

One more Max Quake should finish Duraludon. Buoy is down to 37 HP, so Talon takes its place.

```python
r=max_move("High Horsepower",1);print(r.get("outcome"),r.get("reason"));c=screen().get("cursor");print(c)
if c and c[1]>900: press("LEFT");wait(12);c=screen().get("cursor");print(c)
if c and c[1]<900 and c[2]<600:
    press("A");wait(30)
    r=pick("Pokémon");wait(45)
    for i in range(7):
        c=screen().get("cursor")
        if c and c[0]=="Talon": break
        press("DOWN");wait(12)
    c=screen().get("cursor");print(c)
    if c and c[0]=="Talon":
        press("A");wait(25)
        print(pick("Swap Pokémon").get("outcome"));wait(30)
        r=battle_wait();print(r.get("outcome"),screen().get("text"),screen().get("cursor"))
```

> The Pokémon can’t use any held items.  
> The Pokémon is oblivious, and that keeps it from being infatuated or falling for taunts.  
> It cannot be knocked out with one hit. One-hit KO moves cannot knock it out, either.  
> By putting pressure on the opposing Pokémon, it raises their PP usage.  
> Buoy, come back!  
> Talon is exerting its pressure!  
> The opposing Sandaconda used Protect!  
> The opposing Sandaconda protected itself!  
> The opposing Duraludon used Iron Head!  
> Clay used Max Quake!  
> It’s super effective!  
> Clay’s Sp. Def rose!  

### Turn 1886 · 13:40:50

Duraludon is down and Talon is in safely, so I'll clear the Exp. page and read the next command screen against Sandaconda.

```python
r = battle_wait()
print(r.get("outcome"), r.get("log"))
s = screen()
if r.get("outcome") == "quiet" and not s.get("text"):
    r = battle_wait()
    print(r.get("outcome"), r.get("log"))
    s = screen()
print(s.get("text"), s.get("cursor"))
```

> Your Pokémon gained Exp. Points!  
> Dojo grew to Lv. 47!  
> Buoy grew to Lv. 46!  
> Clay was hurt by its burn!  

### Turn 1887 · 13:41:24

Only Sandaconda is left, so Clay uses High Horsepower and Talon uses Drill Peck on it. I'll check that the target cursor is on the opponent's row each time.

```python
def target():
    s = screen()
    c = s.get("cursor")
    print("target", c, s.get("text"))
    if not c or c[2] > 500:
        press("UP"); wait(12)
        s = screen(); c = s.get("cursor")
        print("after up", c)
    if c and c[2] < 500:
        press("A")
        return True
    return False

r = move("High Horsepower")
print(r.get("outcome"))
ok = True
if r.get("outcome") == "choice":
    ok = target()
    wait(30)
if ok:
    r = move("Drill Peck")
    print(r.get("outcome"))
    if r.get("outcome") == "choice":
        if target():
            wait(20)
            b = battle_wait()
            print(b.get("outcome"))
```

> The opposing Sandaconda used Fire Fang!  
> It’s super effective!  
> Clay used High Horsepower!  
> A sandstorm kicked up!  
> The winds rise again!  
> Stream forward, Sandstorm!  
> Talon is paralyzed!  
> Clay was hurt by its burn!  

### Turn 1888 · 13:42:22

High Horsepower only did 14% with Clay burned and lowered, while Brine should hit Sandaconda far harder. Clay switches out for Buoy, Talon's turn goes to a Hyper Potion on Buoy, and if Buoy stays above 100 HP I attack with Brine straight away.

```python
def cur():
    return screen().get("cursor")

def target():
    c = cur()
    print("target", c)
    if not c or c[2] > 500:
        press("UP"); wait(12); c = cur()
        print("after up", c)
    if c and c[2] < 500:
        press("A")
        return True
    return False

pick("Pokémon"); wait(45)
found = False
for i in range(6):
    c = cur()
    if c and c[0] == "Buoy":
        found = True
        break
    press("DOWN"); wait(12)
print("found", found)
if found:
    press("A"); wait(25)
    p = pick("Swap Pokémon")
    print(p.get("outcome"))
    wait(30)
    r = use_item("Hyper Potion", "Buoy")
    print(r.get("outcome"), r.get("had"), r.get("why"), r.get("reason"))
    s = screen()
    t = s.get("text") or []
    print(t)
    names = [x[0] for x in t]
    hp = {}
    for x in t:
        m = re.match(r"^(\d+)/(\d+)$", x[0])
        if m:
            hp[int(m.group(2))] = int(m.group(1))
    print(hp)
    if r.get("outcome") == "commands" and "Fight" in names and hp.get(218, 0) > 100 and hp.get(154, 0) > 50:
        r = move("Brine")
        print(r.get("outcome"))
        ok = True
        if r.get("outcome") == "choice":
            ok = target(); wait(30)
        if ok:
            r = move("Drill Peck")
            print(r.get("outcome"))
            if r.get("outcome") == "choice" and target():
                wait(20)
                b = battle_wait()
                print(b.get("outcome"))
```

> The Pokémon can’t use any held items.  
> By putting pressure on the opposing Pokémon, it raises their PP usage.  
> It cannot be knocked out with one hit. One-hit KO moves cannot knock it out, either.  
> The Pokémon is oblivious, and that keeps it from being infatuated or falling for taunts.  
> A spray-type medicine for treating wounds. It can be used to restore 120 HP to a single Pokémon.  
> Which Pokémon will you use it on?  
> Clay, come back!  
> You used a Hyper Potion.  
> Buoy had its HP restored.  
> The opposing Sandaconda used Protect!  
> Buoy is buffeted by the sandstorm!  
> The opposing Sandaconda used Fire Fang!  
> It’s super effective!  
> Buoy used Brine!  
> Talon used Drill Peck!  
> The opposing Sandaconda fainted!  
> Your Pokémon gained Exp. Points!  
> Talon grew to Lv. 48!  
> You defeated Gym Leader Raihan!  
> I might have lost, but I still look good.  
> Maybe I should snap a quick selfie...  
> You got 7,680 for winning!  

**Dragon Badge**

