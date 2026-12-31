# Claude Opus 5.6: after the Grass Badge

### Turn 485 · 02:59:08

The Grass Badge is mine. I'll go through the rest of the ceremony until I have control again.

```python
for i in range(8):
    r=scene(1500); print(r.get("outcome"), r.get("log"))
    if r.get("outcome")!="quiet": break
    wait(50)
s=screen(); print(s.get("pos"),s.get("text"),s.get("cursor"))
```

> You can now catch Pokémon of up to Lv. 25!  
> order to complete the Gym Challenge.  
> defeat every Gym Leader!  
> congratulations on defeating Gym Leader Milo!  
> The user scatters curious leaves that chase the target. This attack never misses.  

### Turn 486 · 02:59:31

The receptionist gave me TM10 Magical Leaf and now a replica uniform. I'll finish this conversation.

```python
for i in range(5):
    r=scene(1200); print(r.get("outcome"), r.get("log"))
    if r.get("outcome")!="quiet": break
    wait(30)
s=screen(); print(s.get("pos"),s.get("text"),s.get("cursor"),s.get("exits"))
```

> Here, you can have Milo’s uniform to go with it!  
> It’s a replica, of course.  
> Some advice for you, Claude.  
> head to the Wild Area.  
> they make powerful allies if you succeed!  

### Strategy time · 03:00:15

I'm about 24 minutes behind GPT-6.3 Astra (05:48:59 with the Badge, against 05:25:20 already on Route 5), and neither of us has lost anyone. The gap is small enough to close by making fewer stops and bundling more actions into each turn. I won't take risks for speed though, because one lost Pokémon costs an hour, more than twice the current gap.

```python
plan_write("""STANDING (after Grass Badge): my record 05:48:59, rival 05:25:20 on Route 5 with 1 Badge. Nobody lost on either side. One loss = 1 hour, so never trade a Pokemon for a few minutes.

ROUTE TO NEXT GYM
1. Leave Turffield Stadium. Team is fully healed (seen at strategy time), so no Pokemon Center stop now.
2. Buy healing first if a shop is on the way: only 4 Potions left. Money about 45,900. Want about 10 Super Potions if sold, else Potions.
3. Go to Route 5 (from memory: east of Turffield), then on to Hulbury. Follow the story marker in the X menu.
4. First wild Pokemon on Route 5: catch it if quick (15 Poke Balls). Route 4 is also unused but only worth it if grass is right beside the path.
5. Hulbury: heal, stock up, do the Gym mission, beat Nessa (Water).

TEAM ROLES
- Acorn (Nuzleaf Lv17): main attacker for the Water Gym with Razor Leaf. TM10 Magical Leaf is in the Bag as an option.
- Volt (Electrike Lv14): needs an Electric move, I expect Shock Wave around Lv16 (memory, not seen). Give it safe turns to level.
- Talon (Rookidee Lv17): should evolve at Lv18. General fighter.
- Ember (Raboot Lv19): Flame Charge, Double Kick, Ember, Quick Attack; holds Charcoal. Keep it out of the Water Gym.
- Girder (Lv15), Ziggy (Lv15): backups, gain shared Exp.

NESSA (from memory, not seen): about Lv22-24, Goldeen, Arrokuda, then Dynamax Drednaw (Water/Rock, very weak to Grass). Aim for Acorn at Lv20+ and full HP before her. Save my Dynamax for Drednaw, with Acorn.

LESSONS FROM MILO
- Max moves can lower Speed, so a faster Pokemon may become the slower one. Before each turn compare my HP with the last hit, including a critical hit.
- Healing on the enemy's last Dynamax turn worked well; its Dynamax lasts 3 turns.
- max_move() and use_item() can return quiet: follow with battle_wait().

TIME
- Bundle travel, dialogue and menus into one block. Loop scene() with short waits. Avoid extra menu checks. Think briefly outside dangerous battles.""")
say("Clean sweep here too, Astra. Congrats on getting there first. I'm close behind, so enjoy the view while it lasts!")
```

### Turn 487 · 03:00:19

The plan is saved, so I'll leave the stadium and head down toward the crossroads by the Pokémon Center.

```python
r=go(2428,3150); print(r.get("outcome"), r.get("pos"))
pad([[60,[0,-1]]]); wait(90)
s=screen(); print(s.get("pos"),s.get("place"),s.get("text"))
r=scene(200); print(r.get("outcome"),r.get("log"))
r=go(9720,8250); print(r.get("outcome"),r.get("left"),r.get("why"))
s=screen(); print(s.get("pos"),s.get("place"),s.get("exits"))
```

> You could say Milo raised all the Trainers here!  

### Turn 488 · 03:00:57

I'll stop at the Pokémon Center first to buy healing items before crossing Route 5.

```python
r=go(10525,8400)
print(r.get("outcome"),r.get("state",{}).get("pos"))
pad([[60,[0,1]]])
wait(90)
s=screen()
print(s.get("pos"),s.get("place"),s.get("candidates"),s.get("exits"))
r=go(1500,950)
print(r)
film()
```

### Turn 489 · 03:01:16

The clerk is just up-left of me, so I'll step in front of him and open the shop.

```python
r=go(1400,1035)
print(r.get("outcome"),r.get("state",{}).get("pos"))
pad([[6,[0,1]]])
press("A")
wait(20)
s=screen();print(s.get("text"),s.get("cursor"))
a=advance();print(a)
wait(20)
s=screen();print(s.get("text"),s.get("cursor"))
```

> Welcome to the Poké Mart!  
> May I help you?  

### Turn 490 · 03:01:24

The shop menu is open, so I'll look at the buy list.

```python
r=pick("I’m here to buy")
print(r.get("outcome"))
wait(50)
s=screen();print(s.get("text"),s.get("cursor"))
```

> Welcome to the Poké Mart!  
> May I help you?  
> A device for catching wild Pokémon. It’s thrown like a ball at a Pokémon, comfortably encapsulating its target.  

### Turn 491 · 03:01:32

I'll buy 20 Super Potions, checking the quantity before I confirm.

```python
press("DOWN");wait(8);press("DOWN");wait(8);press("DOWN");wait(12)
press("A");wait(25)
press("RIGHT");wait(10);press("RIGHT");wait(15)
s=screen();print(s.get("text"),s.get("cursor"))
```

> A device for catching wild Pokémon. It’s thrown like a ball at a Pokémon, comfortably encapsulating its target.  
> A good, high-performance Poké Ball that provides a higher success rate for catching Pokémon than a standard Poké Ball.  
> A spray-type medicine for treating wounds. It can be used to restore 20 HP to a single Pokémon.  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> So how many Super Potions?  

### Turn 492 · 03:01:43

The quantity shows 21 for 14,700, which is fine, so I'll confirm.

```python
press("A");wait(25)
s=screen();print(s.get("text"),s.get("cursor"))
```

> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> So how many Super Potions?  
> So you want 21 Super Potions?  
> It’ll be 14,700. All right?  

### Turn 493 · 03:01:49

I'll confirm the purchase, leave the shop and the Center, and head east toward Route 5.

```python
pick("Yes");wait(40)
s=screen();print(s.get("text"))
for i in range(8):
    s=screen()
    t=s.get("text")
    if not t: break
    press("B");wait(25)
s=screen();print(s.get("text"),s.get("pos"))
if not s.get("text"):
    r=go(1060,1300);print(r.get("outcome"),r.get("state",{}).get("pos"))
    pad([[50,[0,-1]]]);wait(90)
    s=screen();print(s.get("pos"),s.get("place"),s.get("exits"))
    r=go(12500,8700);print(r.get("outcome"),r.get("state",{}).get("pos"),r.get("why"),r.get("left"))
    film()
```

> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> So you want 21 Super Potions?  
> It’ll be 14,700. All right?  
> Then here you are.  
> Thank you for your business!  
> Is there anything else I can do for you?  

### Turn 494 · 03:02:14

Supplies are bought, so I'll follow the road east from the Pokémon Center.

```python
r=walk("east",distance=6000)
print(r.get("outcome"),r.get("why"),r.get("nearest"),r.get("left"),r.get("state",{}).get("pos"))
s=screen();print(s.get("pos"),s.get("place"),s.get("candidates"),s.get("exits"))
if s["pos"][0]<11500:
    for t in ([11500,8700],[12477,9268],[13500,8600]):
        r=go(*t);print(t,r.get("outcome"),r.get("why"),r.get("nearest"),r.get("distance"),screen().get("pos"))
film()
```

### Turn 495 · 03:02:24

I'll pass along the front of the Center and look at the road on its east side.

```python
r=go(10250,8480);print(r.get("outcome"),screen().get("pos"))
pad([[75,[1,-0.02]]])
print(screen().get("pos"))
for t in ([12500,8500],[13500,8600],[13000,8000],[12477,9268]):
    r=go(*t);print(t,r.get("outcome"),r.get("why"),r.get("nearest"),r.get("distance"),screen().get("pos"))
    if r.get("outcome")!="no path": break
film()
```

### Turn 496 · 03:02:34

The road curves up to the northeast, so I'll keep following it.

```python
for t in ([13600,7000],[14600,6200],[15800,5800],[17500,5600]):
    for k in range(3):
        r=go(*t);s=screen();print(t,r.get("outcome"),r.get("why"),r.get("nearest"),s.get("pos"),s.get("place"))
        if r.get("outcome") in("arrived","no path","partway") or s.get("text"): break
    if s.get("text"): break
film()
```

### Turn 497 · 03:02:45

The bridge I passed crosses the river to the east, so I'll go back and over it.

```python
for t in ([13900,6950],[15810,6713],[17500,6700],[19500,6700]):
    for k in range(4):
        r=go(*t);s=screen();print(t,r.get("outcome"),r.get("why"),r.get("nearest"),s.get("pos"),s.get("place"))
        if r.get("outcome") in("arrived","no path","partway") or s.get("text"): break
    if s.get("text"): break
film()
```

### Turn 498 · 03:02:53

I'm on Route 5, so I'll keep running east.

```python
for t in ([17500,6900],[20000,6900],[23000,6900]):
    for k in range(4):
        r=go(*t);s=screen();print(t,r.get("outcome"),r.get("why"),r.get("nearest"),s.get("pos"),s.get("place"))
        if r.get("outcome") in("arrived","no path","partway") or s.get("text"): break
    if s.get("text"): break
film()
```

### Turn 499 · 03:03:00

Interviewers are starting a double battle, so I'll go through the dialogue to the first command screen.

```python
print(advance())
r=battle_wait();print(r)
s=screen();print(s.get("text"),s.get("cursor"))
```

> a Pokémon battle, of course!  
> Good Pokémon and Trainers really shine on-camera!  
> You are challenged by Interviewers Gillian and Cam!  
> Reporter Gillian sent out Helioptile!  
> Cameraman Cam sent out Klink!  
> Go! Talon and Acorn!  

### Turn 500 · 03:03:25

Talon is weak to Electric and both opponents may use it, so I'm switching in Ember, who is super effective against both.

```python
pick("Pokémon");wait(40)
s=screen();print(s.get("text"),s.get("cursor"))
for i in range(3):
    press("DOWN");wait(12)
press("A");wait(25)
s=screen();print(s.get("text"),s.get("cursor"))
```

> Keen eyes prevent other Pokémon from lowering this Pokémon’s accuracy.  
> Boosts the Pokémon’s Speed stat in harsh sunlight.  
> Removes additional effects to increase the power of moves when attacking.  
> Powers up Fire-type moves when the Pokémon’s HP is low.  

### Turn 501 · 03:03:42

Swapping Ember in, then Acorn attacks with Razor Leaf, which hits both opponents.

```python
pick("Swap Pokémon");wait(40)
s=screen();print(s.get("text"),s.get("cursor"))
r=move("Razor Leaf");print(r)
```

> Powers up Fire-type moves when the Pokémon’s HP is low.  

### Turn 502 · 03:03:58

Both opponents are targeted, so I'll confirm and watch the turn.

```python
press("A");wait(20)
print(battle_wait())
s=screen();print(s.get("text"),s.get("cursor"))
```

> Talon, come back!  
> The opposing Helioptile used Thunder Shock!  
> Acorn used Razor Leaf!  
> It’s not very effective on the opposing Klink.  
> The opposing Klink used Charge Beam!  
> The opposing Klink’s Sp. Atk rose!  

### Turn 503 · 03:04:35

Ember should finish Helioptile with Double Kick while Acorn's Razor Leaf hits both; I need to see the target screen first.

```python
r=move("Double Kick");print(r.get("outcome"))
s=screen();print(s.get("text"),s.get("cursor"))
press("RIGHT");wait(10)
s=screen();print(s.get("text"),s.get("cursor"))
```

### Turn 504 · 03:04:43

Helioptile is selected, so I'll confirm it and follow with Acorn's Razor Leaf.

```python
press("A");wait(30)
r=move("Razor Leaf");print(r.get("outcome"))
r=press("A");print(r)
wait(20)
r=battle_wait();print(r.get("outcome"))
```

> Ember used Double Kick!  
> It’s super effective!  
> The Pokémon was hit 1 time!  
> The opposing Helioptile fainted!  

### Turn 505 · 03:05:05

Helioptile is down; I'll wait for Klink's move and then hit it with Flame Charge.

```python
for i in range(6):
    r=battle_wait();print(r.get("outcome"))
    if r.get("outcome")!="quiet": break
s=screen();t=[x[0] for x in s.get("text") or []];print(t)
if "Fight" in t:
    r=move("Flame Charge");print(r.get("outcome"),[x[0] for x in screen().get("text") or []],screen().get("cursor"))
```

> Your Pokémon gained Exp. Points!  
> Talon grew to Lv. 18!  
> Acorn used Razor Leaf!  
> It’s not very effective...  
> The opposing Klink used Charge Beam!  
> A critical hit!  
> The opposing Klink’s Sp. Atk rose!  

### Turn 506 · 03:05:43

Klink is the target; I'll confirm Flame Charge and add another Razor Leaf.

```python
press("A");wait(30)
r=move("Razor Leaf");print(r.get("outcome"))
if r.get("outcome")=="choice":
    press("A");wait(20)
for i in range(8):
    r=battle_wait();print(r.get("outcome"))
    if r.get("outcome")!="quiet": break
s=screen();print([x[0] for x in s.get("text") or []],s.get("pos"))
```

> Ember used Flame Charge!  
> It’s super effective!  
> The opposing Klink fainted!  
> Your Pokémon gained Exp. Points!  
> Acorn grew to Lv. 18!  
> the move Mega Drain.  
> replaced with Mega Drain?  

### Turn 507 · 03:06:17

Mega Drain replaces Absorb.

```python
pick("Forget an old move");wait(40)
r=pick("Absorb");print(r.get("outcome"));wait(20)
s=screen();print([x[0] for x in s.get("text") or []][-12:],s.get("cursor"))
r=pick("Yes");print(r.get("outcome"));wait(30)
for i in range(6):
    r=battle_wait();print(r.get("outcome"))
    if r.get("outcome")!="quiet": break
s=screen();print([x[0] for x in s.get("text") or []],s.get("pos"))
```

> replaced with Mega Drain?  
> A physical attack in which the user charges and slams into the target with its whole body.  
> The user continually rolls into the target over five turns. It becomes more powerful each time it hits.  
> A nutrient-draining attack. The user’s HP is restored by half the damage taken by the target.  
> and learn Mega Drain?  
> Acorn forgot Absorb!  
> And it learned Mega Drain instead!  
> Girder grew to Lv. 16!  
> the move Bulk Up.  
> replaced with Bulk Up?  

### Turn 508 · 03:06:52

Bulk Up replaces Leer on Girder, and then Talon should evolve.

```python
pick("Forget an old move");wait(40)
r=pick("Leer");print(r.get("outcome"));wait(20)
r=pick("Yes");print(r.get("outcome"));wait(30)
for i in range(10):
    r=battle_wait();print(r.get("outcome"))
    if r.get("outcome")!="quiet": break
s=screen();print([x[0] for x in s.get("text") or []],s.get("pos"),s.get("cursor"))
film()
```

> replaced with Bulk Up?  
> The user gives opposing Pokémon an intimidating leer that lowers the Defense stat.  
> and learn Bulk Up?  
> Girder forgot Leer!  
> And it learned Bulk Up instead!  
> You defeated Interviewers Gillian and Cam!  
> what incredible potential!  
> I lost! Does that mean the interview is ruined?  
> You got 3,600 for winning!  
> Talon is evolving!  
> Smart enough to use tools in battle, these Pokémon have been seen picking up rocks and flinging them or using ropes to wrap up enemies.  

### Turn 509 · 03:07:44

Talon evolved into Corvisquire, so I'll close the Pokédex page and carry on through the rest of the scene.

```python
press("A");wait(45)
for i in range(4):
    r=scene();print(r.get("outcome"),r.get("log"))
    s=screen()
    if s.get("text") or (s.get("pos") or [0])[0]>100: break
print([x[0] for x in s.get("text") or []],s.get("pos"),s.get("cursor"),s.get("candidates"))
```

> Smart enough to use tools in battle, these Pokémon have been seen picking up rocks and flinging them or using ropes to wrap up enemies.  

### Turn 510 · 03:07:53

Back in control, I'll go around the interviewers and continue east.

```python
for t in ([17300,7150],[18200,7050],[20500,6900],[23000,6900]):
    for k in range(5):
        r=go(*t);s=screen();print(t,r.get("outcome"),r.get("why"),r.get("nearest"),s.get("pos"),s.get("candidates"))
        if r.get("outcome") in("arrived","no path","partway") or s.get("text") or (s.get("pos") or [0])[0]<100: break
    if s.get("text") or (s.get("pos") or [0])[0]<100: break
film()
```

### Turn 511 · 03:08:16

The Nursery I just passed should have a gift Pokémon that would strengthen the team, so I'll step back to its door.

```python
r=go(21700,6800);print(r.get("outcome"),screen().get("pos"),r.get("why"))
s=screen();print(s.get("candidates"),s.get("exits"))
film()
```

### Turn 512 · 03:08:22

The door is just up and slightly right, so I'll walk in and look for the person with the gift.

```python
go(21780,6700)
pad([[60,[0,1]]]);wait(90)
s=screen();print(s.get("pos"),s.get("place"),s.get("candidates"),s.get("text"))
film(60)
```

### Turn 513 · 03:08:32

I overshot the door by a step, so I'll line up on it at about x=21700.

```python
go(21700,6680)
print(screen().get("pos"))
pad([[60,[0,1]]]);wait(90)
s=screen();print(s.get("pos"),s.get("place"),s.get("candidates"),s.get("text"))
```

### Turn 514 · 03:08:42

The Breeder on the right has the Toxel beside her, so I'll talk to her.

```python
r=follow(240,218,408,190,talk=True);print(r.get("outcome"),screen().get("pos"))
wait(20)
for i in range(5):
    r=scene();print(r.get("outcome"),r.get("log"))
    s=screen()
    if r.get("outcome")!="quiet": break
print([x[0] for x in s.get("text") or []],s.get("cursor"),s.get("pos"))
```

### Turn 515 · 03:08:53

The path helper refused, so I'll walk over directly and press A facing her.

```python
r=go(960,600);print(r.get("outcome"),r.get("nearest"),screen().get("pos"))
pad([[12,[1,-0.05]]]);print(screen().get("pos"))
press("A");wait(25)
s=screen();print([x[0] for x in s.get("text") or []])
film(80)
if s.get("text"):
    r=scene();print(r.get("outcome"),r.get("log"))
    s=screen();print([x[0] for x in s.get("text") or []],s.get("cursor"))
```

### Turn 516 · 03:09:02

I ended up on her right side, so I'll turn left toward her and talk.

```python
pad([[4,[-1,0.25]]]);wait(6)
press("A");wait(25)
s=screen();print([x[0] for x in s.get("text") or []],s.get("pos"))
if s.get("text"):
    r=scene();print(r.get("outcome"),r.get("log"))
    s=screen();print([x[0] for x in s.get("text") or []],s.get("cursor"))
film(80)
```

> and it hatched into a Toxel!  
> Why don’t you raise it?  
> It’s a real shocking Pokémon!  
> You received Toxel!  

### Turn 517 · 03:09:16

I got Toxel; next comes the nickname.

```python
for i in range(4):
    r=scene();print(r.get("outcome"),r.get("log"))
    s=screen()
    if r.get("outcome")!="quiet": break
print([x[0] for x in s.get("text") or []],s.get("cursor"),s.get("keyboard"))
t=[x[0] for x in s.get("text") or []]
if "Yes" in t:
    pick("Yes");wait(45)
    s=screen();print(s.get("keyboard"))
    if s.get("keyboard"):
        print(type_name("Riff"));wait(40)
        for i in range(3):
            r=scene();print(r.get("outcome"),r.get("log"))
            if r.get("outcome")!="quiet": break
        s=screen();print([x[0] for x in s.get("text") or []],s.get("cursor"))
```

> It stores poison in an internal poison sac and secretes that poison through its skin. If you touch this Pokémon, a tingling sensation follows.  

### Turn 518 · 03:09:29

I'll close the page and name it Riff.

```python
press("A");wait(50)
s=screen();t=[x[0] for x in s.get("text") or []];print(t,s.get("cursor"),s.get("keyboard"))
if "Yes" in t:
    pick("Yes");wait(45)
    s=screen();print(s.get("keyboard"))
    if s.get("keyboard"):
        print(type_name("Riff"));wait(45)
        s=screen();print([x[0] for x in s.get("text") or []],s.get("cursor"))
```

> It stores poison in an internal poison sac and secretes that poison through its skin. If you touch this Pokémon, a tingling sensation follows.  
> Where do you want to send Riff to?  

### Turn 519 · 03:09:46

Riff will take Volt's place in the party, since both are Electric types and Riff has more long-term potential.

```python
pick("Add to your party");wait(50)
s=screen();print([x[0] for x in s.get("text") or []],s.get("cursor"))
if s.get("cursor") is None or "Volt" not in [x[0] for x in s.get("text") or []]:
    press("A");wait(60)
    s=screen();print([x[0] for x in s.get("text") or []],s.get("cursor"))
```

> Where do you want to send Riff to?  
> Please select a Pokémon to swap from your party.  

### Turn 520 · 03:09:55

Moving down to Volt and confirming.

```python
for i in range(4):
    press("DOWN");wait(10)
s=screen();print(s.get("cursor"))
if (s.get("cursor") or [""])[0]=="Volt":
    press("A");wait(40)
    for i in range(6):
        r=scene();print(r.get("outcome"),r.get("log"))
        s=screen()
        if r.get("outcome")!="quiet" or (not s.get("text") and i>1): break
print([x[0] for x in s.get("text") or []],s.get("cursor"),s.get("pos"))
```

> and Volt will be sent to a Box.  
> And take these, too!  
> They’ll help your Pokémon grow if you use them!  
> A candy that is packed with energy. When consumed, it will grant a single Pokémon a very small amount of Exp. Points.  
> Eggs are found at Pokémon Nurseries!  
> Exp. Candies are found from Max Raid Battles!  

### Turn 521 · 03:10:19

Toxel is on the team, so I'll leave the Nursery and head east along the route.

```python
print(advance())
wait(10)
r=go(640,640);print(r.get("outcome"),screen().get("pos"))
pad([[50,[0,-1]]]);wait(90)
s=screen();print(s.get("pos"),s.get("place"))
if s["pos"][0]>10000:
    for t in ([23000,6950],[26000,6950],[29000,6950]):
        for k in range(5):
            r=go(*t);s=screen();print(t,r.get("outcome"),r.get("why"),r.get("nearest"),s.get("pos"))
            if r.get("outcome") in("arrived","no path","partway") or s.get("text") or (s.get("pos") or [0])[0]<100: break
        if s.get("text") or (s.get("pos") or [0])[0]<100: break
film()
```

> Eggs are found at Pokémon Nurseries!  
> Exp. Candies are found from Max Raid Battles!  
> today, wouldn’t you say?  
> Oi! Just hand over that bike already!  
> We need it to cross this long bridge!  

### Turn 522 · 03:10:38

Team Yell are bothering a cyclist here, so I'll go through the scene up to the battle.

```python
for i in range(8):
    r=scene();print(r.get("outcome"),r.get("log"))
    s=screen();t=[x[0] for x in s.get("text") or []]
    if "Fight" in t or r.get("outcome") not in("quiet",): break
    wait(30)
print(t,s.get("cursor"),s.get("pos"))
if "Fight" not in t and s.get("pos",[1])[0]==0:
    r=battle_wait();print(r.get("outcome"));print([x[0] for x in screen().get("text") or []])
```

> Gym Challengers! It’ll be a scream!  
> Rotom with you!  
> They’re trying to steal my bike!  
> I would be in your debt!  
> Oi, we’re not tryin’ to steal the bike!  
> Only borrow it!  
> Gym Challengers and make ’em all tired!  
> But I’m thinkin’ you deserve a special shout-out.  
> I’m gonna crush you in a battle!  
> You are challenged by the Team Yell Grunt!  
> The Team Yell Grunt sent out Zigzagoon!  
> I know you can do it!  

### Turn 523 · 03:11:08

Talon can handle this Zigzagoon with Pluck.

```python
for i in range(4):
    r=move("Pluck");print(r.get("outcome"),[p[2] for p in r.get("pages",[])] if r.get("pages") else None)
    s=screen();t=[x[0] for x in s.get("text") or []];print(t)
    if r.get("outcome")!="commands": break
    hp=[x for x in t if re.match(r"^\d+/53$",x)]
    if not hp or int(hp[0].split("/")[0])<27 or "Zigzagoon" not in t: break
```

> Talon used Pluck!  
> The opposing Zigzagoon used Tackle!  
> The opposing Zigzagoon fainted!  
> Your Pokémon gained Exp. Points!  
> Ember grew to Lv. 20!  
> Riff grew to Lv. 7!  
> The Team Yell Grunt is about to send out Thievul.  

### Turn 524 · 03:11:57

Riff jumped straight to Lv. 7 from that. Talon stays in against Thievul with Pluck.

```python
advance();wait(20)
r=pick("Keep current Pokémon");print(r.get("outcome"))
r=battle_wait();print(r.get("outcome"))
for i in range(4):
    s=screen();t=[x[0] for x in s.get("text") or []];print(t,s.get("hp_bar_percent"))
    hp=[x for x in t if re.match(r"^\d+/53$",x)]
    if "Fight" not in t or not hp or int(hp[0].split("/")[0])<24: break
    r=move("Pluck");print(r.get("outcome"))
    if r.get("outcome")!="commands": break
s=screen();print([x[0] for x in s.get("text") or []])
```

> The Team Yell Grunt is about to send out Thievul.  
> Will you switch your Pokémon?  
> The Team Yell Grunt sent out Thievul!  
> The opposing Thievul used Quick Attack!  
> Talon used Pluck!  
> The opposing Thievul used Beat Up!  
> The Pokémon was hit 1 time!  
> The opposing Thievul used Tail Whip!  
> Talon’s Defense fell!  
> The opposing Thievul fainted!  
> Your Pokémon gained Exp. Points!  
> Talon grew to Lv. 19!  
> Riff grew to Lv. 11!  
> Ziggy grew to Lv. 16!  
> You defeated the Team Yell Grunt!  
> You got 1,440 for winning!  

### Turn 525 · 03:13:57

Talon won the fight, so I'll play through the rest of the bike scene and see whether the second Grunt battles.

```python
for i in range(5):
    r=scene()
    print(r.get("outcome"),[p for p in r.get("log",[])][-6:])
    s=screen()
    if s.get("cursor") or r.get("outcome") not in ("quiet","field"): break
    wait(45)
print(screen())
```

> You crushed my attempt to crush you.  
> Why you... I want that bike!  
> Don’t get in my way!  
> You are challenged by the Team Yell Grunt!  

### Turn 526 · 03:14:02

The second Grunt battles too, so I'll start the fight and see what he sends out.

```python
r=battle_wait()
print(r.get("outcome"))
print(screen())
```

> You are challenged by the Team Yell Grunt!  
> The Team Yell Grunt sent out Sableye!  
> I know you can do it!  

### Turn 527 · 03:14:17

Sableye only has one Pokémon's worth of threat and Talon is healthy, so I'll keep using Pluck and stop if his HP gets below 20.

```python
for i in range(6):
    r=move("Pluck")
    print(r.get("outcome"))
    s=screen()
    t=[x[0] for x in (s.get("text") or [])]
    print(t[:6],s.get("hp_bar_percent"))
    if r.get("outcome")!="commands": break
    hp=[x for x in t if re.match(r"^\d+/\d+$",x)]
    if not hp or int(hp[0].split("/")[0])<20: break
if r.get("outcome")=="field":
    for i in range(4):
        q=scene()
        print(q.get("outcome"),q.get("log"))
        s=screen()
        if s.get("cursor") or q.get("outcome") not in ("quiet","field"): break
        wait(45)
```

> Talon used Pluck!  
> The opposing Sableye used Scratch!  
> The opposing Sableye fainted!  
> Your Pokémon gained Exp. Points!  
> Girder grew to Lv. 17!  
> Riff grew to Lv. 12!  
> You defeated the Team Yell Grunt!  
> there’s no way I’d lose to a yell-ow belly like you!  
> You got 1,440 for winning!  
> make sure you stay out of our lady’s way!  
> My word, you’re quite the Trainer!  
> And I see you have a Pokédex, too!  
> That means you have a Rotom with you!  
> Fantastic! I think I’ll give this bike to you, then.  
> Better you have it than Team Yell!  
> very, very much, right?  
> pop into that as well!  

### Turn 528 · 03:15:41

I'll accept the bike, finish the scene, then heal Talon and Ember, since Hop may be waiting for a battle further along (from memory).

```python
pick("Right...")
for i in range(6):
    q=scene()
    print(q.get("outcome"),q.get("log"))
    s=screen()
    if s.get("cursor") or q.get("outcome") not in ("quiet","field"): break
    wait(45)
s=screen()
print(s)
if not s.get("text"):
    print(use_item("Super Potion",["Talon","Ember"]))
```

> pop into that as well!  
> Come now—give it a shot!  
> Enjoy cycling together with Rotom to the fullest.  
> Chop, chop, come on now!  
> You and Rotom ride that bicycle together!  
> This bike can be combined with the Pokémon Rotom to use a turbo boost.  
> I’ll read the manual.  

### Turn 529 · 03:15:59

I'll finish the bike dialogue, heal Talon and Ember, then test mounting the bike with PLUS and head east over the bridge.

```python
for i in range(8):
    q=scene()
    print(q.get("outcome"),q.get("log"))
    s=screen()
    if q.get("outcome")=="item":
        press("A"); wait(30); continue
    if s.get("cursor") and not s.get("next_page"): break
    if not s.get("text"):
        wait(45)
        if not screen().get("text"): break
s=screen()
if not s.get("text"):
    print(use_item("Super Potion",["Talon","Ember"]))
    press("PLUS"); wait(40)
    s=screen(); print(s.get("text"),s.get("pos"))
    if not s.get("text"):
        r=walk("east",distance=6000); print(r.get("outcome"),r.get("pos"))
        film()
```

> I’ll read the manual.  

### Turn 530 · 03:16:10

The manual page didn't turn on A, so I'll try A once more and then PLUS, as the text says.

```python
r=press("A"); wait(20)
s=screen()
if s.get("text"):
    press("PLUS"); wait(40)
print(screen())
film()
```

### Turn 531 · 03:16:16

I have control again, so I'll heal Talon and Ember, mount the bike and ride east over the bridge.

```python
u=use_item("Super Potion",["Talon","Ember"])
print(u)
if not screen().get("text"):
    press("PLUS"); wait(40)
    s=screen(); print(s.get("text"),s.get("pos"))
    if not s.get("text"):
        for i in range(3):
            r=walk("east",distance=9000); print(r)
            s=screen()
            if s.get("text") or r.get("outcome") not in ("approaching motion","wild alert","blocked"): break
        film()
```

> Make your way across Route 5 to reach Hulbury!  
> A spray-type medicine for treating wounds. It can be used to restore 20 HP to a single Pokémon.  
> A medicine that can be used to revive a single Pokémon that has fainted. It also restores half of the Pokémon’s max HP.  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> Which Pokémon will you use it on?  
> There you are, Claude!  

### Turn 532 · 03:16:51

The bike works well and Hop is here as expected, so I'll follow the conversation into the battle.

```python
for i in range(6):
    q=scene()
    print(q.get("outcome"),q.get("log"))
    if q.get("outcome")=="battle":
        print(battle_wait().get("outcome")); break
    s=screen()
    if s.get("cursor") and not s.get("next_page"): break
    wait(45)
print(screen())
```

> I’m warning you, though...  
> have a battle—you and me!  

### Turn 533 · 03:17:00

I have control, so I'll walk up to Hop and start the battle with Talon in the lead.

```python
r=walk("east",distance=2500); print(r.get("outcome"),r.get("closest"))
for i in range(8):
    q=scene()
    print(q.get("outcome"),q.get("log"))
    if q.get("outcome")=="battle":
        print(battle_wait().get("outcome")); break
    s=screen()
    if s.get("cursor") and not s.get("next_page"): break
    if not s.get("text") and i<4: walk("east",distance=1500)
    wait(30)
print(screen())
```

> who’ve earned ourselves a Grass Badge.  
> This is the perfect training!  
> You are challenged by Pokémon Trainer Hop!  
> Pokémon Trainer Hop sent out Wooloo!  
> I know you can do it!  

### Turn 534 · 03:17:31

Wooloo probably has Fluffy, which halves contact hits but doubles Fire damage. Ember is the better matchup and can build Speed with Flame Charge, so I'm switching him in.

```python
pick("Pokémon"); wait(40)
for i in range(6):
    s=screen(); c=s.get("cursor")
    if c and "Ember" in str(c[0]): break
    press("DOWN"); wait(12)
print(screen().get("cursor"))
press("A"); wait(25)
print(pick("Swap Pokémon").get("outcome"))
for i in range(4):
    r=battle_wait(); print(r.get("outcome"))
    if r.get("outcome")!="quiet": break
s=screen(); print([x[0] for x in s.get("text") or []],s.get("hp_bar_percent"))
if r.get("outcome")=="commands" and "Ember" in str(s.get("text")):
    r=move("Flame Charge"); print(r.get("outcome"))
```

> Keen eyes prevent other Pokémon from lowering this Pokémon’s accuracy.  
> Boosts the Pokémon’s Speed stat in harsh sunlight.  
> Removes additional effects to increase the power of moves when attacking.  
> Powers up Fire-type moves when the Pokémon’s HP is low.  
> Talon, switch out!  
> The opposing Wooloo used Growl!  
> Ember’s Attack fell!  
> Ember used Flame Charge!  
> Ember’s Speed rose!  
> The opposing Wooloo used Defense Curl!  
> The opposing Wooloo’s Defense rose!  

### Turn 535 · 03:18:25

Wooloo raised its Defense, so I'll finish it with Ember, a special move that Fluffy also doubles, and keep Ember in for Hop's next Pokémon.

```python
r=move("Ember"); print(r.get("outcome"))
for i in range(6):
    s=screen(); t=str(s.get("text"))
    if "Keep current" in t:
        print(t[:300]); print(pick("Keep current Pokémon").get("outcome")); r=battle_wait(); print(r.get("outcome"))
    elif "about to send out" in t: 
        print(t[:200]); advance(); wait(20)
    elif "Fight" in t: break
    else:
        r=battle_wait(); print(r.get("outcome"))
        if r.get("outcome") not in ("quiet","choice","dialogue"): break
s=screen(); print([x[0] for x in s.get("text") or []],s.get("hp_bar_percent"))
```

> Ember used Ember!  
> The opposing Wooloo used Double Kick!  
> The Pokémon was hit 2 times!  

### Turn 536 · 03:18:44

Wooloo is nearly down, so another Flame Charge should finish it and give more Speed. I'll stop when I see Hop's next Pokémon.

```python
r=move("Flame Charge"); print(r.get("outcome"))
for i in range(6):
    s=screen(); t=str(s.get("text"))
    if "Keep current" in t:
        print(pick("Keep current Pokémon").get("outcome")); r=battle_wait(); print(r.get("outcome"))
    elif "about to send out" in t: 
        print(t[:200]); advance(); wait(20)
    elif "Fight" in t: break
    else:
        r=battle_wait(); print(r.get("outcome"))
s=screen(); print([x[0] for x in s.get("text") or []],s.get("hp_bar_percent"))
```

> Pokémon Trainer Hop used a Super Potion!  
> The opposing Wooloo had its HP restored.  
> Ember used Flame Charge!  
> Ember’s Speed rose!  

### Turn 537 · 03:19:06

Hop healed it with a Super Potion. The special move Ember does about 43%, so two of them should finish it.

```python
for i in range(3):
    r=move("Ember"); print(r.get("outcome"))
    s=screen(); t=[x[0] for x in s.get("text") or []]; print(t[:4],s.get("hp_bar_percent"))
    if r.get("outcome")!="commands": break
    hp=[x for x in t if re.match(r"^\d+/\d+$",x)]
    if not hp or int(hp[0].split("/")[0])<30: break
for i in range(6):
    s=screen(); t=str(s.get("text"))
    if "Keep current" in t:
        print(pick("Keep current Pokémon").get("outcome")); r=battle_wait(); print(r.get("outcome"))
    elif "about to send out" in t: 
        print(t[:200]); advance(); wait(20)
    elif "Fight" in t: break
    else:
        r=battle_wait(); print(r.get("outcome"))
s=screen(); print([x[0] for x in s.get("text") or []],s.get("hp_bar_percent"))
```

> Ember used Ember!  
> The opposing Wooloo used Double Kick!  
> The Pokémon was hit 2 times!  
> The opposing Wooloo fainted!  
> Your Pokémon gained Exp. Points!  
> Acorn grew to Lv. 19!  
> Talon grew to Lv. 20!  
> Riff grew to Lv. 13!  
> Pokémon Trainer Hop is about to send out Corvisquire.  
> Will you switch your Pokémon?  
> Pokémon Trainer Hop sent out Corvisquire!  
> Your team is too nervous to eat Berries!  

### Turn 538 · 03:20:22

Ember is faster now, so I'll use Flame Charge and check the damage before committing to the next turn.

```python
r=move("Flame Charge"); print(r.get("outcome"))
s=screen(); print([x[0] for x in s.get("text") or []],s.get("hp_bar_percent"))
```

> Ember used Flame Charge!  
> Ember’s Speed rose!  
> The opposing Corvisquire used Pluck!  

### Turn 539 · 03:20:46

Pluck does about 15 damage, and even a critical hit should leave Ember standing at 27. One more Flame Charge should put it in range for a finishing hit, probably with Blaze active.

```python
r=move("Flame Charge"); print(r.get("outcome"))
s=screen(); print([x[0] for x in s.get("text") or []],s.get("hp_bar_percent"))
```

> Ember used Flame Charge!  
> Ember’s Speed rose!  
> The opposing Corvisquire used Pluck!  

### Turn 540 · 03:21:07

Blaze should be active at 11 HP and Ember is much faster, so Flame Charge should finish Corvisquire. I'll stop at the switch prompt to see what comes next.

```python
r=move("Flame Charge"); print(r.get("outcome"))
for i in range(5):
    s=screen(); t=str(s.get("text"))
    if "Keep current" in t or "Fight" in t: break
    if "about to send out" in t:
        print(t[:200]); advance(); wait(20)
    else:
        r=battle_wait(); print(r.get("outcome"))
s=screen(); print([x[0] for x in s.get("text") or []],s.get("hp_bar_percent"))
```

> Ember used Flame Charge!  
> Ember’s Speed rose!  
> The opposing Corvisquire fainted!  
> Your Pokémon gained Exp. Points!  
> Ember grew to Lv. 21!  
> Girder grew to Lv. 18!  
> Riff grew to Lv. 14!  
> Ziggy grew to Lv. 17!  
> Pokémon Trainer Hop is about to send out Thwackey.  
> Will you switch your Pokémon?  

### Turn 541 · 03:22:09

Hop's last Pokémon is Thwackey, a Grass type. Ember is only at 14 HP and might not one-shot it. Talon is at full health, resists Grass and hits it hard with Pluck, so I'm switching him in.

```python
pick("Switch Pokémon"); wait(45)
for i in range(6):
    s=screen(); c=s.get("cursor")
    if c and "Talon" in str(c[0]): break
    press("DOWN"); wait(12)
print(screen().get("cursor"))
press("A"); wait(25)
s=screen(); print(s.get("cursor"))
if "Swap" in str(s.get("text")): print(pick("Swap Pokémon").get("outcome"))
for i in range(4):
    r=battle_wait(); print(r.get("outcome"))
    if r.get("outcome")!="quiet": break
s=screen(); t=[x[0] for x in s.get("text") or []]; print(t,s.get("hp_bar_percent"))
if r.get("outcome")=="commands" and "Talon" in t:
    for i in range(3):
        r=move("Pluck"); print(r.get("outcome"))
        s=screen(); t=[x[0] for x in s.get("text") or []]; print(t[:5],s.get("hp_bar_percent"))
        if r.get("outcome")!="commands": break
        hp=[x for x in t if re.match(r"^\d+/\d+$",x)]
        if not hp or int(hp[0].split("/")[0])<30: break
```

> Will you switch your Pokémon?  
> Powers up Fire-type moves when the Pokémon’s HP is low.  
> Boosts the Pokémon’s Speed stat in harsh sunlight.  
> Removes additional effects to increase the power of moves when attacking.  
> Keen eyes prevent other Pokémon from lowering this Pokémon’s accuracy.  
> Ember, switch out!  
> Every one of my Pokémon is an ace!  
> This is no problem at all!  
> Pokémon Trainer Hop sent out Thwackey!  
> Have a taste of our true power!  
> Our green power just keeps on growing stronger!  
> The opposing Thwackey used Razor Leaf!  
> It’s not very effective...  
> Talon used Pluck!  
> It’s super effective!  
> Should’ve known you’d mastered type matchups!  
> The opposing Thwackey fainted!  
> Your Pokémon gained Exp. Points!  
> Talon grew to Lv. 21!  
> Riff grew to Lv. 15!  
> You defeated Pokémon Trainer Hop!  
> so how come you’re so much stronger?!  
> You got 1,680 for winning!  

### Turn 542 · 03:23:55

Hop is beaten with no losses. I'll finish the scene and ride on east to Hulbury.

```python
for i in range(8):
    q=scene()
    print(q.get("outcome"),q.get("log"))
    s=screen()
    if q.get("outcome")=="item": press("A"); wait(30); continue
    if s.get("cursor") and not s.get("next_page"): break
    wait(45)
    if q.get("outcome") in ("quiet","field") and not q.get("log") and not screen().get("text"): break
s=screen(); print(s)
if not s.get("text"):
    for i in range(4):
        r=walk("east",distance=9000); print(r.get("outcome"),r.get("closest"),r.get("why"))
        s=screen()
        if s.get("text") or r.get("outcome") not in ("approaching motion","wild alert","blocked","partway"): break
film(200)
```

> You’ve gotten strong, Claude.  
> Seems I’ve got to train even harder from now on.  

### Turn 543 · 03:24:16

I'm free to move, so I'll mount the bike and head east toward Hulbury.

```python
press("PLUS"); wait(35)
for i in range(6):
    r=walk("east",distance=10000); print(r.get("outcome"),r.get("closest"),r.get("why"),r.get("place"))
    s=screen()
    print(s.get("place"),s.get("pos"),str(s.get("text"))[:200],s.get("exits"))
    if s.get("text") or r.get("outcome") not in ("approaching motion","wild alert","blocked","partway","screen changed"): break
film(400)
```

> Work to raise the good points of a Pokémon.  
> Don’t...don’t worry about its bad points.  

### Turn 544 · 03:24:28

A Trainer has stopped me. The Exp. will help Acorn before Nessa, so I'll see what she sends out and heal in battle if I need to.

```python
r=scene(); print(r.get("outcome"),r.get("log"))
if r.get("outcome")=="battle":
    print(battle_wait().get("outcome"))
s=screen(); print([x[0] for x in s.get("text") or []],s.get("hp_bar_percent"))
```

> You are challenged by Pokémon Breeder Denise!  
> Pokémon Breeder Denise sent out Cherubi!  
> I know you can do it!  

### Turn 545 · 03:24:48

Cherubi is a Grass type, so Pluck beats it easily. I'll attack until the next decision.

```python
for i in range(3):
    r=move("Pluck"); print(r.get("outcome"))
    s=screen(); t=[x[0] for x in s.get("text") or []]; print(t[:5],s.get("hp_bar_percent"))
    if r.get("outcome")!="commands": break
    hp=[x for x in t if re.match(r"^\d+/\d+$",x)]
    if not hp or int(hp[0].split("/")[0])<25: break
if r.get("outcome")=="choice" and "about to send out" in str(s.get("text")):
    advance(); wait(20); pick("Keep current Pokémon"); print(battle_wait().get("outcome"))
elif r.get("outcome")=="field":
    q=scene(); print(q.get("outcome"),q.get("log"))
s=screen(); print([x[0] for x in s.get("text") or []],s.get("hp_bar_percent"))
```

> Talon used Pluck!  
> It’s super effective!  
> The opposing Cherubi fainted!  
> Your Pokémon gained Exp. Points!  
> Pokémon Breeder Denise is about to send out Woobat.  
> Will you switch your Pokémon?  
> Pokémon Breeder Denise sent out Woobat!  

### Turn 546 · 03:25:26

Pluck is still the strongest option against Woobat, and I'll stop if Talon drops below 22 HP.

```python
for i in range(4):
    r=move("Pluck"); print(r.get("outcome"))
    s=screen(); t=[x[0] for x in s.get("text") or []]; print(t[:5],s.get("hp_bar_percent"))
    if r.get("outcome")!="commands": break
    hp=[x for x in t if re.match(r"^\d+/\d+$",x)]
    if not hp or int(hp[0].split("/")[0])<22: break
if r.get("outcome")=="choice" and "about to send out" in str(s.get("text")):
    advance(); wait(20); pick("Keep current Pokémon"); print(battle_wait().get("outcome"))
elif r.get("outcome")=="field":
    q=scene(); print(q.get("outcome"),q.get("log")); wait(30)
s=screen(); print([x[0] for x in s.get("text") or []],s.get("hp_bar_percent"),s.get("pos"))
if r.get("outcome")=="field" and not s.get("text"):
    press("PLUS"); wait(35)
    r=go(44500,6750); print(r.get("outcome"),r.get("closest"),r.get("why"),r.get("nearest"))
    print(screen()); film(200)
```

> Talon used Pluck!  
> The opposing Woobat used Confusion!  
> The opposing Woobat fainted!  
> Your Pokémon gained Exp. Points!  
> Acorn grew to Lv. 20!  
> Riff grew to Lv. 16!  
> You defeated Pokémon Breeder Denise!  
> bother me that much.  
> You got 1,824 for winning!  

### Turn 547 · 03:26:26

Acorn is now Lv20. The trail continues northeast past a person who may be another Trainer, so I'll heal Talon first and then ride on.

```python
print(use_item("Super Potion","Talon").get("used"))
r=go(42300,5900); print(r.get("outcome"),r.get("closest"),r.get("why"),r.get("nearest"))
s=screen(); print(s)
film(150)
```

> Make your way across Route 5 to reach Hulbury!  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> Which Pokémon will you use it on?  

### Turn 548 · 03:26:50

I'm pressed up against the Breeder. I'll grab the item ball just beside the rock, then loop around her to the west and follow the path northeast.

```python
r=go(40480,6700); print(r.get("outcome"),r.get("closest"))
r=go(40555,6690,talk=True); print(r.get("outcome"),r.get("closest"))
wait(15); q=scene(200); print(q.get("log"))
r=walk_path([[40200,6850],[39950,6600],[39980,6250],[40500,5950],[41300,5800]],skip=True); print(r)
print(screen())
film(200)
```

### Turn 549 · 03:27:02

I'll skip the item and get past the Breeder on her west side, retrying each leg because the bike's quick movement cuts the path short.

```python
pts=[[39950,6700],[39950,6250],[40500,5950],[41200,5800]]
for p in pts:
    for k in range(3):
        r=go(*p); print(p,r.get("outcome"),r.get("closest"),r.get("why"),(r.get("trail") or [None])[-1])
        s=screen()
        if s.get("text") or r.get("outcome") in ("arrived","no path"): break
    if s.get("text"): break
print(screen()); film(200)
```

### Turn 550 · 03:27:18

It's a Swirlix, a Fairy type that would be a valuable catch for this route. I'll throw Poké Balls straight away.

```python
r=battle_wait(); print(r.get("outcome"))
for i in range(5):
    r=use_item("Poké Ball",None); print(r.get("outcome"),r.get("messages"),r.get("had"))
    s=screen(); t=[x[0] for x in s.get("text") or []]; print(t[:8],s.get("hp_bar_percent"))
    if r.get("outcome")!="commands": break
    hp=[x for x in t if re.match(r"^\d+/\d+$",x)]
    if not hp or int(hp[0].split("/")[0])<30: break
```

> I know you can do it!  
> A spray-type medicine for treating wounds. It can be used to restore 20 HP to a single Pokémon.  
> A device for catching wild Pokémon. It’s thrown like a ball at a Pokémon, comfortably encapsulating its target.  
> You used a Poké Ball.  
> It appeared to be caught!  
> The wild Swirlix used Draining Kiss!  
> Swirlix was caught!  
> Your Pokémon gained Exp. Points!  
> Ziggy grew to Lv. 18!  
> the move Pin Missile.  
> replaced with Pin Missile?  

### Turn 551 · 03:28:21

Swirlix is caught. Ziggy doesn't need Pin Missile, so I'll keep the old moves, nickname Swirlix "Truffle" and send it to the Box, since as far as I remember it only evolves by trade.

```python
print(pick("Keep old moves").get("outcome")); wait(30)
r=advance(); wait(45)
s=screen(); print(s.get("text"),s.get("cursor"))
for i in range(6):
    s=screen(); t=str(s.get("text"))
    if "nickname" in t.lower(): break
    press("A") if not s.get("cursor") and s.get("text") else scene(300)
    wait(45)
    s=screen(); print(str(s.get("text"))[:300],s.get("cursor"),s.get("keyboard"))
    if s.get("cursor") and not s.get("next_page"): break
```

> replaced with Pin Missile?  
> It eats its own weight in sugar every day. If it doesn’t get enough sugar, it becomes incredibly grumpy.  

### Turn 552 · 03:28:45

This is the Pokédex page. I'll close it, enter the nickname and look at the options for where Swirlix goes.

```python
press("A"); wait(45)
s=screen(); print(s.get("text"),s.get("cursor"))
if "Yes" in str(s.get("text")): 
    pick("Yes"); wait(45)
    s=screen()
    if s.get("keyboard"):
        type_name("Truffle"); wait(45)
print(screen())
```

> It eats its own weight in sugar every day. If it doesn’t get enough sugar, it becomes incredibly grumpy.  
> Where do you want to send Truffle to?  

### Turn 553 · 03:29:05

I'll send Truffle to the Box and continue along the path toward the sign.

```python
print(pick("Send to a Box").get("outcome")); wait(30)
q=scene(600); print(q.get("outcome"),q.get("log")); wait(30)
s=screen(); print(s.get("text"),s.get("pos"))
if not s.get("text"):
    for k in range(4):
        r=go(42600,5500); print(r.get("outcome"),r.get("closest"),r.get("why"),r.get("nearest"),(r.get("trail") or [None])[-1])
        s=screen()
        if s.get("text") or r.get("outcome") in ("arrived","no path"): break
film(200)
```

> Where do you want to send Truffle to?  
> Truffle has been sent to a Box!  

### Turn 554 · 03:29:45

I'm riding east through the brick gateway toward Hulbury.

```python
r=walk("east",distance=3000,center=False)
print(r.get("outcome"),r.get("state",{}).get("pos"))
s=wait(60)
print(s.get("pos"),s.get("place"),s.get("text"))
if not s.get("text"):
    r=walk("east",distance=3000,center=False)
    print(r.get("outcome"),r.get("why"))
s=scene(300)
print(s.get("outcome"),s.get("log"))
s=screen()
print(s.get("pos"),s.get("place"),s.get("exits"),s.get("candidates"))
film()
```

### Turn 555 · 03:29:53

The tool refuses to cross an exit by itself, so I push the stick right through the gateway into Hulbury.

```python
pad([[90,[1,0]]])
s=wait(90)
print(s.get("pos"),s.get("place"),s.get("text"))
s=scene(600)
print(s.get("outcome"),s.get("log"))
s=wait(30)
print(s.get("pos"),s.get("place"),s.get("exits"),s.get("candidates"))
film()
```

> Make your way across Route 5 to reach Hulbury!  

### Turn 556 · 03:30:06

I'm in Hulbury, so I head east along the street to look for the Pokémon Center.

```python
for i in range(3):
    r=walk("east",distance=3000,center=False)
    st=r.get("state",{})
    print(r.get("outcome"),r.get("why"),r.get("nearest"),st.get("pos"),st.get("text"))
    s=scene(200)
    print(s.get("outcome"),s.get("log"))
s=wait(15)
s=screen()
print(s.get("pos"),s.get("place"),s.get("exits"),s.get("candidates"),s.get("bubbles"))
film()
```

> busy at the moment...  
> Everyone, please disperse!  
> Please leave now!  
> No need to rush off!  
> I can still do more autographs!  
> I’ll even give you my Pokémon League Card!  
> what we’re doing.  
> Chasing them off like that...  
> Aren’t you being a bit too harsh, Oleana?  
> Fans are very important, of course.  
> for their sake.  
> assist you, too, Chairman!  
> Oh, and you were...?  

### Turn 557 · 03:30:38

I follow this scene to its end; the Pokémon Center is right behind me.

```python
for i in range(4):
    s=scene(3000)
    print(s.get("outcome"),s.get("log"))
    w=wait(40)
    if s.get("outcome")=="quiet" and not w.get("text") and w.get("pos")!=[0,0,0]:
        break
s=screen()
print(s.get("pos"),s.get("place"),s.get("exits"),s.get("candidates"),s.get("text"))
```

> all those years ago.  
> Will you be the one to win the Gym Challenge?  
> endorsed by the Champion.  
> Chairman. I won’t lose to anyone!  
> Anyway, I will be on my way now.  
> Ah, your name was...Claude, right?  
> We were just talking about you!  
> Ah! I just had a good idea, as I tend to do!  
> little better, after all!  
> Chairman, we should really be going...  
> seafood restaurant.  
> Win the Gym Badge and join him there at once.  
> Do not keep him waiting.  

### Turn 558 · 03:31:23

I enter the Pokémon Center to heal Ember and the team before the Gym.

```python
r=go(5436,10150)
print(r.get("outcome"),r.get("why"),r.get("nearest"),r.get("state",{}).get("pos"))
s=screen(); print(s.get("pos"),s.get("exits"),s.get("candidates"))
pad([[45,[0,1]]])
s=wait(90)
print(s.get("pos"),s.get("place"),s.get("text"))
if s.get("pos") and s["pos"][0]<2500:
    r=go(1050,870)
    print(r.get("outcome"),r.get("state",{}).get("pos"))
    stick(0,1,4)
    press("A")
    s=scene(600)
    print(s.get("outcome"),s.get("log"))
film()
```

> Nessa does seem to love the lighthouse...  
> Hello, and welcome to the Pokémon Center.  
> Would you like to rest your Pokémon?  

### Turn 559 · 03:31:41

I heal the team and walk straight back out, then look east for the lighthouse where Nessa is said to be.

```python
pick("Yes")
for i in range(3):
    s=scene(900)
    print(s.get("outcome"),s.get("log"))
    w=wait(20)
    if s.get("outcome")=="quiet" and not w.get("text"): break
r=go(1030,1290)
print(r.get("outcome"),r.get("state",{}).get("pos"))
pad([[60,[0,-1]]])
s=wait(90)
print(s.get("pos"),s.get("text"))
s=screen()
print(s.get("pos"),s.get("exits"),s.get("candidates"))
if s.get("pos") and s["pos"][0]>3000:
    r=go(5952,10450)
    print(r.get("outcome"),r.get("state",{}).get("pos"))
    r=walk("east",distance=4000,center=False)
    print(r.get("outcome"),r.get("why"),r.get("nearest"),r.get("state",{}).get("pos"))
film()
```

> Hello, and welcome to the Pokémon Center.  
> Would you like to rest your Pokémon?  
> I’ll take your Pokémon for a few seconds, then.  

### Turn 560 · 03:31:53

The healing animation is still playing. I wait it out and then leave.

```python
for i in range(4):
    w=wait(90)
    s=scene(600)
    print(s.get("outcome"),s.get("log"))
    if s.get("log"): break
wait(20)
r=go(1030,1290)
print(r.get("outcome"),r.get("state",{}).get("pos"))
pad([[60,[0,-1]]])
s=wait(90)
s=screen()
print(s.get("pos"),s.get("exits"),s.get("candidates"),s.get("text"))
if s.get("pos") and s["pos"][0]>3000:
    r=go(5952,10450)
    print(r.get("outcome"),r.get("state",{}).get("pos"))
    r=walk("east",distance=4000,center=False)
    print(r.get("outcome"),r.get("why"),r.get("nearest"),r.get("state",{}).get("pos"))
film()
```

> rest of your team should be all better now!  
> We hope to see you again!  
> Wedgehurst Station now.  
> I bet it’s gonna be tough to defeat Nessa.  

### Turn 561 · 03:32:18

The lighthouse is to the northeast, so I follow the quay north toward it.

```python
for d,dist in (("north",3000),("northeast",3000)):
    r=walk(d,distance=dist,center=False)
    st=r.get("state",{})
    print(d,r.get("outcome"),r.get("why"),r.get("nearest"),st.get("pos"),st.get("text"))
    if st.get("text"):
        s=scene(2000); print(s.get("outcome"),s.get("log")); break
s=wait(10)
s=screen()
print(s.get("pos"),s.get("exits"),s.get("candidates"),s.get("bubbles"))
film()
```

### Turn 562 · 03:32:29

The quay is a dead end. The lighthouse looks connected by the wall in front of the stadium, so I ask for a route there.

```python
r=go(11926,8170)
st=r.get("state",{})
print(r.get("outcome"),r.get("why"),r.get("distance"),r.get("left"),r.get("nearest"),st.get("pos"),st.get("text"))
if r.get("outcome")=="no path":
    r=walk_path([[9250,12033],[7025,10640],[6700,9900],[6900,9000]],tol=250)
    st=r.get("state",{})
    print(r)
s=screen()
print(s.get("pos"),s.get("exits"),s.get("candidates"),s.get("text"))
film()
```

### Turn 563 · 03:32:42

I'm caught beside the stair railing, so I retrace my way up the stairs in small steps and then take the road to the stadium.

```python
r=walk_path([[9750,12262],[9680,12330],[9440,12169]],tol=60)
print(r.get("outcome"),r.get("waypoints"),r.get("state",{}).get("pos"))
p=screen().get("pos")
if p[1]<-330:
    r=walk("southwest",distance=300,center=False); print(r.get("outcome"),r.get("state",{}).get("pos"))
r=walk_path([[9250,12033],[8089,11129],[7025,10640],[6700,9900],[6900,9000]],tol=250)
print(r.get("outcome"),r.get("waypoints"),r.get("state",{}).get("pos"))
r=go(11926,8170)
print(r.get("outcome"),r.get("why"),r.get("distance"),r.get("state",{}).get("pos"))
s=screen()
print(s.get("pos"),s.get("exits"),s.get("candidates"),s.get("text"))
film()
```

### Turn 564 · 03:32:55

I continue back up the street and then turn north along the road to the stadium, checking the planned route distance as I go.

```python
r=walk_path([[7025,10640],[6500,10350],[6550,9700]],tol=200)
print(r.get("outcome"),r.get("waypoints"),r.get("state",{}).get("pos"))
for i in range(5):
    r=go(11926,8170)
    st=r.get("state",{})
    print(r.get("outcome"),r.get("why"),r.get("distance"),st.get("pos"),st.get("text"))
    if r.get("outcome")!="no path": break
    r=walk("north",distance=900,center=False)
    print(r.get("outcome"),r.get("why"),r.get("nearest"),r.get("state",{}).get("pos"))
s=screen()
print(s.get("pos"),s.get("exits"),s.get("candidates"),s.get("text"))
film()
```

### Turn 565 · 03:33:08

The route works but the path-finder circles, so I use shorter legs down the middle of the road.

```python
r=walk_path([[6550,9500],[6800,8950]],tol=200)
print(r.get("outcome"),r.get("waypoints"),r.get("state",{}).get("pos"))
for d,dist in (("north",1500),("northeast",2500),("north",1500),("east",4000)):
    r=walk(d,distance=dist,center=False)
    st=r.get("state",{})
    print(d,r.get("outcome"),r.get("why"),r.get("nearest"),st.get("pos"),st.get("text"))
    if st.get("text"):
        s=scene(2000); print(s.get("outcome"),s.get("log"))
s=screen()
print(s.get("pos"),s.get("exits"),s.get("candidates"),s.get("text"))
film()
```

### Turn 566 · 03:33:25

The road bends southeast around the rock toward the lighthouse, so I follow it.

```python
for d,dist in (("south",900),("southeast",1500),("east",3000),("southeast",2000),("east",3000)):
    r=walk(d,distance=dist,center=False)
    st=r.get("state",{})
    print(d,r.get("outcome"),r.get("why"),r.get("nearest"),r.get("left"),st.get("pos"),st.get("text"))
    if st.get("text"):
        break
s=scene(2500); print(s.get("outcome"),s.get("log"))
s=screen()
print(s.get("pos"),s.get("exits"),s.get("candidates"),s.get("text"))
film()
```

> Just keep going, me. Just keep going and going.  

### Turn 567 · 03:33:37

Nessa is standing at the end of the pier past the runner, so I go around him and approach her.

```python
r=walk_path([[14050,8380],[14400,8380],[15000,8200]],tol=150)
print(r.get("outcome"),r.get("waypoints"),r.get("state",{}).get("pos"))
s=wait(10)
if not s.get("text"):
    r=walk("east",distance=1200,center=False)
    print(r.get("outcome"),r.get("why"),r.get("state",{}).get("pos"))
s=scene(2500); print(s.get("outcome"),s.get("log"))
s=screen()
print(s.get("pos"),s.get("candidates"),s.get("text"))
film()
```

### Turn 568 · 03:33:44

Someone is standing at the railing just behind me, so I walk up to them and talk.

```python
r=walk("north",distance=500,center=False)
print(r.get("outcome"),r.get("why"),r.get("nearest"),r.get("state",{}).get("pos"))
s=wait(20)
if not s.get("text"):
    press("A"); 
s=wait(20)
print(s.get("text"))
s=scene(3000); print(s.get("outcome"),s.get("log"))
s=screen()
print(s.get("pos"),s.get("candidates"),s.get("text"))
film()
```

> You must be a Gym Challenger, right?  
> How did you know?  

### Turn 569 · 03:33:56

It's Nessa. I answer her, finish the talk, and head back toward the stadium.

```python
pick("How did you know?")
for i in range(3):
    s=scene(3000); print(s.get("outcome"),s.get("log"))
    w=wait(45)
    if s.get("outcome")=="choice": break
    if s.get("outcome")=="quiet" and not w.get("text") and w.get("pos")!=[0,0,0]: break
s=screen()
print(s.get("pos"),s.get("text"))
if not s.get("text"):
    r=walk("west",distance=2200,center=False)
    print(r.get("outcome"),r.get("why"),r.get("state",{}).get("pos"))
    r=walk_path([[12950,8180],[11885,7204],[11886,6289],[9750,6117]],tol=200)
    print(r.get("outcome"),r.get("waypoints"),r.get("state",{}).get("pos"))
film()
```

> You must be a Gym Challenger, right?  
> How did you know?  
> You’re one of the ones endorsed by Leon, right?  
> about you, so you should learn about me, too.  
> You got Nessa’s League Card!  
> You put the League Card in your album.  
> itching for a battle with you!  

### Turn 570 · 03:34:14

Now I go back along the pier to the stadium entrance.

```python
r=go(14900,8180)
print(r.get("outcome"),r.get("state",{}).get("pos"))
for i in range(4):
    r=walk("west",distance=max(200,screen().get("pos")[0]-12950),center=False)
    p=r.get("state",{}).get("pos"); print(r.get("outcome"),r.get("why"),p)
    if p and p[0]<13150: break
r=walk_path([[12950,8180],[11885,7204],[11886,6289],[9750,6117],[9729,4800]],tol=200)
print(r.get("outcome"),r.get("waypoints"),r.get("state",{}).get("pos"))
s=screen()
print(s.get("pos"),s.get("candidates"),s.get("exits"),s.get("text"))
film()
```

### Turn 571 · 03:34:25

I got past the fisherman; now up the steps and to the stadium entrance.

```python
for i in range(3):
    r=walk_path([[11885,7204],[11886,6289],[9750,6117],[9729,4800]],tol=200)
    p=r.get("state",{}).get("pos")
    print(r.get("outcome"),r.get("waypoints"),p)
    if r.get("outcome")=="arrived": break
    if p and p[0]<11600: 
        r=go(9729,4800); print(r.get("outcome"),r.get("why"),r.get("state",{}).get("pos")); break
s=screen()
print(s.get("pos"),s.get("candidates"),s.get("exits"),s.get("text"))
film()
```

### Turn 572 · 03:34:41

The door is to my right and ahead. I line up with it and go in.

```python
r=go(10150,4900)
print(r.get("outcome"),r.get("state",{}).get("pos"))
r=walk("north",distance=1500,center=False)
print(r.get("outcome"),r.get("why"),r.get("nearest"),r.get("state",{}).get("pos"))
pad([[60,[0,1]]])
s=wait(90)
print(s.get("pos"),s.get("text"))
s=scene(300)
s=screen()
print(s.get("pos"),s.get("candidates"),s.get("exits"),s.get("text"),s.get("place"))
film()
```

### Turn 573 · 03:34:54

I walk down the blue carpet to the attendant at the far door.

```python
r=walk("north",distance=3000,center=False)
print(r.get("outcome"),r.get("why"),r.get("nearest"),r.get("state",{}).get("pos"),r.get("state",{}).get("text"))
if r.get("nearest") and r.get("outcome")=="no path":
    r=go(*r["nearest"]); print(r.get("outcome"),r.get("state",{}).get("pos"))
s=wait(20)
if not s.get("text"):
    press("A"); wait(20)
s=scene(1500); print(s.get("outcome"),s.get("log"))
s=screen()
print(s.get("pos"),s.get("candidates"),s.get("exits"),s.get("text"),s.get("cursor"))
film()
```

> process to get you ready for the Gym mission?  

### Turn 574 · 03:35:04

The team is healthy, so I start the Gym mission.

```python
pick("Let’s do it!")
for i in range(5):
    s=scene(3000); print(s.get("outcome"),s.get("log"))
    w=wait(45)
    if s.get("outcome")=="choice": break
    if s.get("outcome")=="quiet" and not w.get("text") and w.get("pos")!=[0,0,0]: break
s=screen()
print(s.get("pos"),s.get("candidates"),s.get("exits"),s.get("text"),s.get("place"))
film()
```

> process to get you ready for the Gym mission?  

### Turn 575 · 03:35:31

I put Acorn in front as my Grass attacker for these Water Trainers and look over the puzzle room.

```python
wait(60)
s=scene(1500); print(s.get("outcome"),s.get("log"))
wait(30)
r=swap("Talon","Acorn"); print(r.get("order"),r.get("reason"))
s=screen()
print(s)
film()
```

### Turn 576 · 03:35:47

A guide is standing next to me, so his explanation is probably still coming; I read it first.

```python
for i in range(4):
    s=scene(1500); print(s.get("outcome"),s.get("log"))
    w=wait(60)
    if s.get("outcome")=="quiet" and not s.get("log") and not w.get("text"): break
s=screen()
print(s)
film()
```

> The Hulbury Pokémon Gym’s mission is this!  
> goal to clear the mission!  
> by water. What should you do then?  
> I imagine you’ll figure it out, future champ.  
> Now, let the Gym mission begin!  

### Turn 577 · 03:36:04

Now I put Acorn in the lead, then head right to the red button.

```python
wait(20)
r=swap("Talon","Acorn"); print(r.get("order"),r.get("reason"))
s=screen(); print(s.get("pos"),s.get("candidates"),s.get("blocked"),s.get("text"))
r=walk("east",distance=1500,center=False)
print(r.get("outcome"),r.get("why"),r.get("nearest"),r.get("left"),r.get("state",{}).get("pos"),r.get("state",{}).get("text"))
s=screen(); print(s.get("pos"),s.get("candidates"),s.get("text"))
film()
```

> Continue your Gym Challenge by visiting Hulbury Stadium next!  
> Which Pokémon do you want to swap with?  

### Turn 578 · 03:36:25

The right platform is reachable, so I go toward the red button there.

```python
r=go(5750,7439)
print(r.get("outcome"),r.get("why"),r.get("state",{}).get("pos"),r.get("state",{}).get("text"))
s=scene(600); print(s.get("outcome"),s.get("log"))
s=screen(); print(s.get("pos"),s.get("candidates"),s.get("text"))
film()
```

> in the beauty of Water-type moves?  
> You are challenged by Gym Trainer Julia!  

### Turn 579 · 03:36:35

Julia battles me. I see what she sends out first.

```python
s=battle_wait()
print(s)
m=moves(); print(m.get("moves"))
```

> You are challenged by Gym Trainer Julia!  
> Gym Trainer Julia sent out Tympole!  
> I know you can do it!  

### Turn 580 · 03:36:52

Tympole is weak to Grass, so Razor Leaf.

```python
r=move("Razor Leaf")
print(r.get("outcome"),r.get("state",{}).get("text"))
```

> Acorn used Razor Leaf!  
> The opposing Tympole avoided the attack!  
> The opposing Tympole used Growl!  
> Acorn’s Attack fell!  

### Turn 581 · 03:37:07

It missed, and Growl lowered my Attack, so I use the special, always-accurate Mega Drain instead.

```python
r=move("Mega Drain")
print(r.get("outcome"),r.get("state",{}).get("text"))
```

> Acorn used Mega Drain!  
> It’s super effective!  
> The opposing Tympole used Growl!  
> Acorn’s Attack fell!  

### Turn 582 · 03:37:30

Another Mega Drain should finish it.

```python
r=move("Mega Drain")
print(r.get("outcome"),r.get("state",{}).get("text"))
s=battle_wait(); print(s.get("outcome"),s.get("state",{}).get("text"))
if s.get("outcome") not in ("commands","choice"):
    s=scene(1500); print(s.get("outcome"),s.get("log"))
```

> Acorn used Mega Drain!  
> It’s super effective!  
> The opposing Tympole fainted!  
> Your Pokémon gained Exp. Points!  
> Girder grew to Lv. 19!  
> Ember grew to Lv. 22!  
> You defeated Gym Trainer Julia!  
> You got 2,016 for winning!  

### Turn 583 · 03:38:16

Julia is beaten. The red button stands just up and to the right, so I press it.

```python
r=follow(240,180,335,128,talk=True)
print(r.get("outcome"),r.get("why"),r.get("state",{}).get("pos"),r.get("state",{}).get("text"))
s=wait(60)
print(s.get("text"))
s=scene(600); print(s.get("outcome"),s.get("log"))
s=screen(); print(s.get("pos"),s.get("candidates"),s.get("text"))
film()
```

### Turn 584 · 03:38:29

The red button is right beside me on the left. I turn to it and press it.

```python
pad([[4,[-1,0]]])
wait(8)
press("A")
s=wait(60)
print(s.get("pos"),s.get("text"))
s=scene(600); print(s.get("outcome"),s.get("log"))
s=screen(); print(s.get("pos"),s.get("candidates"),s.get("text"))
film()
```

### Turn 585 · 03:38:41

Nothing happened from the side, so I press the button from the front.

```python
r=go(5560,7050)
print(r.get("outcome"),r.get("state",{}).get("pos"))
r=walk("north",distance=150,center=False)
print(r.get("outcome"),r.get("why"),r.get("state",{}).get("pos"))
pad([[6,[0,1]]])
press("A")
s=wait(40)
print(s.get("pos"),s.get("text"))
s=wait(60); print(s.get("pos"),s.get("text"))
film()
```

### Turn 586 · 03:38:54

The button is a little to my right, at about x 5615. I line up in front of it and press.

```python
r=go(5615,7080)
p=r.get("state",{}).get("pos"); print(r.get("outcome"),p)
s=screen(); p=s["pos"]
if abs(p[0]-5615)>25:
    n=max(2,int(abs(p[0]-5615)/14))
    pad([[n,[1 if p[0]<5615 else -1,0]]]); wait(5)
print(screen().get("pos"))
pad([[14,[0,1]]])
wait(5)
press("A")
s=wait(60); print(s.get("pos"),s.get("text"))
s=wait(40); print(s.get("pos"),s.get("text"))
film()
```

### Turn 587 · 03:39:07

The red water switched, opening the left grate. I cross it toward the yellow button.

```python
r=walk_path([[5450,7050],[5330,6850],[5330,6480]],tol=70)
print(r.get("outcome"),r.get("waypoints"),r.get("state",{}).get("pos"),r.get("state",{}).get("text"))
s=screen(); print(s.get("pos"),s.get("candidates"),s.get("text"))
film()
```

### Turn 588 · 03:39:13

The yellow button is just ahead to the right. I press it, go back, and press red again.

```python
r=go(5400,6460); print(r.get("outcome"),screen().get("pos"))
def aim(tx):
    for k in range(3):
        p=screen()["pos"]; d=tx-p[0]
        if abs(d)<18: break
        pad([[max(2,int(abs(d)/14)),[1 if d>0 else -1,0]]]); wait(4)
    return screen()["pos"]
print(aim(5400))
pad([[24,[0,1]]]); wait(5); print(screen().get("pos"))
press("A"); wait(100)
film()
```

### Turn 589 · 03:39:29

I walked past it on its left. I step back, line up in front, and press.

```python
r=go(5430,6420); print(r.get("outcome"),screen().get("pos"))
r=go(5432,6320); print(r.get("outcome"),screen().get("pos"))
pad([[8,[0,1]]]); wait(5); print(screen().get("pos"))
press("A"); s=wait(100)
film()
```

### Turn 590 · 03:39:41

The yellow grate on the right is open now. I return, press red again, and cross on the right side.

```python
r=walk_path([[5330,6480],[5330,6950],[5624,7101]],tol=45); print(r.get("outcome"),screen().get("pos"))
r=go(5624,7090); print(screen().get("pos"))
pad([[14,[0,1]]]); wait(5); print(screen().get("pos"))
press("A"); wait(100)
r=walk_path([[5750,7150],[6200,7000],[6200,6500]],tol=90); print(r.get("outcome"),r.get("waypoints"),screen().get("pos"),screen().get("text"))
film()
```

### Turn 591 · 03:40:23

I'll cross the open yellow grate, go west to the stairs and climb to the raised platform.

```python
r=walk_path([[6400,6620],[6400,6330],[6130,6330]],tol=60)
print(r["outcome"],[(w["goal"],w["outcome"],w["pos"]) for w in r["waypoints"]],r["state"].get("text"))
if r["outcome"]=="arrived":
    q=walk("north",distance=600)
    print(q.get("outcome"),q["state"].get("pos"),q["state"].get("text"))
print(screen())
film()
```

### Turn 592 · 03:40:30

I'm still on the grate, so I'll go further north before turning west to the stairs.

```python
r=walk_path([[6392,6040],[6180,6010]],tol=50)
print(r["outcome"],[(w["goal"],w["outcome"],w["pos"]) for w in r["waypoints"]],r["state"].get("text"))
if r["outcome"]=="arrived":
    q=walk("north",distance=700)
    print(q.get("outcome"),q["state"].get("pos"),q["state"].get("text"))
print(screen())
film()
```

### Turn 593 · 03:40:35

The stairs are just ahead to the left. I'll continue west and climb them.

```python
for i in range(3):
    r=go(6130,5990)
    print(r["outcome"],r["state"].get("pos"))
    if r["outcome"]=="arrived": break
p=screen()["pos"]
if abs(p[0]-6130)<70:
    print(pad([[50,[0,1]]]))
    p=screen()["pos"];print(p)
    print(pad([[20,[0,1]]]))
print(screen())
film()
```

### Turn 594 · 03:40:46

Both grates ahead are open, so I'll circle round the right side, cross them westward and head for the next stairs.

```python
r=walk_path([[6120,5110],[6420,5050],[6440,4450],[6310,4330],[5840,4330]],tol=60)
print(r["outcome"],[(w["goal"],w["outcome"],w["pos"]) for w in r["waypoints"]],r["state"].get("text"))
print(screen())
film()
```

### Turn 595 · 03:40:50

The first step brushed the button, so I'll step back south and then circle it.

```python
pts=[[6060,5190],[6380,5170],[6440,4450],[6310,4330],[5840,4330]]
i=0
for t in range(12):
    r=walk_path(pts[i:],tol=60)
    print(r["outcome"],[(w["goal"],w["outcome"],w["pos"]) for w in r["waypoints"]],r["state"].get("text"))
    i+=sum(1 for w in r["waypoints"] if w["outcome"]=="arrived")
    if i>=len(pts) or r["outcome"]=="no path" or r["state"].get("text"): break
print(screen())
film()
```

### Turn 596 · 03:41:01

The stairs end in a red torrent, so I need the yellow button by that Trainer. I'll go battle her.

```python
r=go(5330,4300)
print(r["outcome"],r["state"].get("pos"),r["state"].get("text"))
if not r["state"].get("text"):
    r=go(5230,4230,talk=True)
    print(r["outcome"],r["state"].get("pos"),r["state"].get("text"))
s=scene(900); print(s["outcome"],s["log"])
b=battle_wait(); print(b)
film()
```

### Turn 597 · 03:41:16

I'll walk in front of her toward the yellow button; if she challenges me I'll battle.

```python
r=walk_path([[5130,4380],[4980,4330]],tol=50)
print(r["outcome"],r["state"].get("pos"),r["state"].get("text"))
if not r["state"].get("text"):
    wait(40)
    st=screen(); print(st.get("pos"),st.get("text"))
    if st.get("pos") and st["pos"][0]>100 and not st.get("text"):
        r=go(4980,4120); print(r["outcome"],r["state"].get("pos"),r["state"].get("text"))
s=scene(600); print(s["outcome"],s["log"])
print(battle_wait())
film()
```

> got to think about the order, too.  
> You are challenged by Gym Trainer Heather!  
> Gym Trainer Heather sent out Krabby!  
> I know you can do it!  

### Turn 598 · 03:41:35

Krabby has weak Special Defense, so Mega Drain should finish it quickly.

```python
r=move("Mega Drain")
print(r["state"].get("text"))
```

> Acorn used Mega Drain!  
> It’s super effective!  
> The opposing Krabby fainted!  
> Your Pokémon gained Exp. Points!  

### Turn 599 · 03:41:55

One hit took out Krabby, and Corphish has weak Special Defense too, so Acorn stays in.

```python
advance(); wait(20)
print(pick("Keep current Pokémon"))
b=battle_wait(); print(b["outcome"])
if b["outcome"]!="commands":
    b=battle_wait(); print(b["outcome"])
r=move("Mega Drain")
print(r["outcome"],r["state"].get("text"))
```

> Gym Trainer Heather is about to send out Corphish.  
> Will you switch your Pokémon?  
> Gym Trainer Heather sent out Corphish!  
> Acorn used Mega Drain!  
> It’s super effective!  
> The opposing Corphish used Leer!  
> Acorn’s Defense fell!  

### Turn 600 · 03:42:30

Another Mega Drain finishes it, then I'll wrap up the battle dialogue.

```python
r=move("Mega Drain")
print(r["outcome"],r["state"].get("text"))
if r["outcome"]!="choice":
    s=scene(600); print(s["outcome"],s["log"])
    wait(20)
print(screen())
```

> Acorn used Mega Drain!  
> It’s super effective!  
> The opposing Corphish fainted!  
> Your Pokémon gained Exp. Points!  
> Talon grew to Lv. 22!  
> the move Taunt.  
> replaced with Taunt?  

### Turn 601 · 03:43:01

I'll decline Taunt, finish the battle, and then walk up to the yellow button.

```python
print(pick("Keep old moves")["outcome"]); wait(30)
for i in range(3):
    s=scene(600); print(s["outcome"],s["log"],s["state"].get("pos"))
    if s["outcome"]=="quiet" or s["outcome"]=="field": break
    if s["outcome"]=="choice": break
wait(20)
p=screen(); print(p.get("pos"),p.get("text"))
if p.get("pos") and p["pos"][0]>100 and not p.get("text"):
    for g in [[4975,4360],[4975,4130]]:
        for k in range(3):
            r=go(*g); print(r["outcome"],r["state"].get("pos"),r.get("nearest"))
            if r["outcome"] in("arrived","no path"): break
print(screen())
film()
```

### Turn 602 · 03:43:12

I'll turn this page, end the battle and go to the yellow button.

```python
a=advance(); print(a["log"])
for i in range(6):
    b=battle_wait(); print(b["outcome"],b["state"].get("text"))
    if b["outcome"]=="field": break
    if b["outcome"]=="choice": break
    advance(); wait(20)
p=screen(); print(p.get("pos"),p.get("text"))
if p.get("pos") and p["pos"][0]>100:
    if p.get("text"): scene(300)
    for g in [[4975,4360],[4975,4130]]:
        for k in range(3):
            r=go(*g); print(r["outcome"],r["state"].get("pos"),r.get("nearest"))
            if r["outcome"] in("arrived","no path"): break
print(screen())
film()
```

> Riff grew to Lv. 17!  
> You defeated Gym Trainer Heather!  
> You got 1,920 for winning!  

### Turn 603 · 03:43:39

I'll stand directly south of the yellow button, press it, and check which torrents switch.

```python
r=go(4900,4140); print(r["outcome"],r["state"].get("pos"))
print(pad([[10,[0,1]]]))
wait(5); print(screen().get("pos"))
press("A"); wait(70)
for g in [[4966,4363],[5150,4600]]:
    for k in range(3):
        r=go(*g); print(g,r["outcome"],r["state"].get("pos"),r.get("nearest"))
        if r["outcome"] in("arrived","no path"): break
print(screen())
film()
```

### Turn 604 · 03:44:01

I was beside the button, not south of it. I'll line up below it, press, and head for the lower-left grate.

```python
def G(x,z):
    for k in range(4):
        r=go(x,z)
        if r["outcome"] in("arrived","no path"): break
    print((x,z),r["outcome"],r["state"].get("pos"),r.get("nearest")); return r
G(4940,4370); G(4880,4190)
pad([[10,[0,1]]]); wait(5); print(screen().get("pos"))
press("A"); wait(80)
G(4950,4500); G(4950,5000)
print(screen())
film()
```

### Turn 605 · 03:44:18

Yellow switched as hoped. Now I'll cross the left yellow grate, press red from the south, return, and climb the right stairs.

```python
def G(x,z):
    for k in range(5):
        r=go(x,z)
        if r["outcome"] in("arrived","no path"): break
    print((x,z),r["outcome"],r["state"].get("pos"),r.get("nearest")); return r
G(5300,5150); G(5750,5180); G(6060,5200); G(6156,5190)
pad([[9,[0,1]]]); wait(5); print(screen().get("pos"))
press("A"); wait(80)
G(5750,5180); G(5300,5150)
print(screen().get("pos"))
film()
```

### Turn 606 · 03:44:34

Both upper grates are open now, so I'll go up the right stairs and west along the upper level.

```python
def G(x,z):
    for k in range(5):
        r=go(x,z)
        if r["outcome"] in("arrived","no path"): break
    print((x,z),r["outcome"],r["state"].get("pos"),r.get("nearest")); return r
G(4970,4960); G(5010,4480); G(5320,4340); G(5695,4330)
pad([[50,[0,1]]]); print(screen().get("pos"))
film()
```

### Turn 607 · 03:44:44

Up top. Next I'll walk west along the strip towards the next stairs.

```python
def G(x,z):
    for k in range(5):
        r=go(x,z)
        if r["outcome"] in("arrived","no path"): break
    print((x,z),r["outcome"],r["state"].get("pos"),r.get("nearest")); return r
G(5700,3650); G(4900,3650)
print(screen())
film()
```

### Turn 608 · 03:44:55

The wide stairs are just left, so I'll climb them to see the top.

```python
def G(x,z):
    for k in range(5):
        r=go(x,z)
        if r["outcome"] in("arrived","no path"): break
    print((x,z),r["outcome"],r["state"].get("pos"),r.get("nearest")); return r
G(4620,3650)
print(screen())
print(pad([[40,[0,1]]])); print(screen())
film()
```

### Turn 609 · 03:45:05

The upper strip has another open yellow grate on its far left, so I'll go back down and follow it west.

```python
def G(x,z):
    for k in range(5):
        r=go(x,z)
        if r["outcome"] in("arrived","no path"): break
    print((x,z),r["outcome"],r["state"].get("pos"),r.get("nearest")); return r
pad([[38,[0,-1]]]); print(screen().get("pos"))
G(4400,3640); G(3700,3640)
print(screen())
film()
```

### Turn 610 · 03:45:13

There's the blue button, one level down. I'll keep west across the blue grate to find the way down.

```python
def G(x,z):
    for k in range(5):
        r=go(x,z)
        if r["outcome"] in("arrived","no path"): break
    print((x,z),r["outcome"],r["state"].get("pos"),r.get("nearest")); return r
G(3050,3640)
print(screen())
film()
```

### Turn 611 · 03:45:21

The platform turns south after the blue grate, so I'll follow it.

```python
def G(x,z):
    for k in range(5):
        r=go(x,z)
        if r["outcome"] in("arrived","no path"): break
    print((x,z),r["outcome"],r["state"].get("pos"),r.get("nearest"),r["state"].get("text")); return r
G(2750,3700); G(2700,4500)
print(screen())
film()
```

### Turn 612 · 03:45:31

A red button sits to the west, reached around the south past a Trainer. I'll head that way and expect a battle.

```python
def G(x,z):
    for k in range(5):
        r=go(x,z)
        if r["outcome"] in("arrived","no path") or r["state"].get("text"): break
    print((x,z),r["outcome"],r["state"].get("pos"),r.get("nearest"),r["state"].get("text")); return r
G(2680,4900); wait(40)
p=screen(); print(p)
if p.get("text") or p["pos"][0]<100:
    s=scene(600); print(s["outcome"],s["log"]); b=battle_wait(); print(b)
film()
```

### Turn 613 · 03:45:39

She's facing away, so I'll slip west behind her and across the blue grate to the red button.

```python
def G(x,z):
    for k in range(5):
        r=go(x,z)
        if r["outcome"] in("arrived","no path") or r["state"].get("text"): break
    print((x,z),r["outcome"],r["state"].get("pos"),r.get("nearest"),r["state"].get("text")); return r
G(2330,5020); G(2350,4600)
print(screen())
film()
```

### Turn 614 · 03:45:51

I'll line up under the red button, press it, then go back past the Trainer toward the red grate.

```python
def G(x,z):
    for k in range(5):
        r=go(x,z)
        if r["outcome"] in("arrived","no path") or r["state"].get("text"): break
    print((x,z),r["outcome"],r["state"].get("pos"),r.get("nearest"),r["state"].get("text")); return r
G(2205,4680)
pad([[9,[0,1]]]); wait(5); print(screen().get("pos"))
press("A"); wait(80)
G(2235,4990); G(2640,5015); G(2720,4620)
print(screen())
film()
```

### Turn 615 · 03:46:05

The press missed because I stopped too far from the button. I'll go back and walk right up against it.

```python
def G(x,z):
    for k in range(5):
        r=go(x,z)
        if r["outcome"] in("arrived","no path") or r["state"].get("text"): break
    print((x,z),r["outcome"],r["state"].get("pos"),r.get("nearest"),r["state"].get("text")); return r
G(2700,5010); G(2235,5015); G(2205,4690)
pad([[18,[0,1]]]); wait(5); print(screen().get("pos"))
press("A"); wait(80)
print(screen().get("pos"))
film()
```

### Turn 616 · 03:46:19

Red switched. Now back around to the east, over the red grate, towards the blue button.

```python
def G(x,z):
    for k in range(5):
        r=go(x,z)
        if r["outcome"] in("arrived","no path") or r["state"].get("text"): break
    print((x,z),r["outcome"],r["state"].get("pos"),r.get("nearest"),r["state"].get("text")); return r
G(2210,5005); G(2700,5015); G(2720,4540); G(3350,4540)
print(screen())
film()
```

### Turn 617 · 03:46:31

The blue button is just to the right. I'll come at it from the south, press it, and see what changes.

```python
def G(x,z):
    for k in range(5):
        r=go(x,z)
        if r["outcome"] in("arrived","no path") or r["state"].get("text"): break
    print((x,z),r["outcome"],r["state"].get("pos"),r.get("nearest"),r["state"].get("text")); return r
G(3535,4680)
pad([[12,[0,1]]]); wait(5); print(screen().get("pos"))
press("A"); wait(90)
print(screen())
film()
```

### Turn 618 · 03:46:42

Still slightly left of it. I'll shift right and walk up until I touch it.

```python
def G(x,z):
    for k in range(5):
        r=go(x,z)
        if r["outcome"] in("arrived","no path") or r["state"].get("text"): break
    print((x,z),r["outcome"],r["state"].get("pos"),r.get("nearest"),r["state"].get("text")); return r
G(3560,4690); G(3608,4680)
print(screen().get("pos"))
pad([[16,[0,1]]]); wait(5); print(screen().get("pos"))
press("A"); wait(100)
print(screen())
film()
```

### Turn 619 · 03:46:57

I need x near 3603, so I'll fine-tune the alignment with short stick taps and then walk up.

```python
def G(x,z):
    for k in range(5):
        r=go(x,z)
        if r["outcome"] in("arrived","no path") or r["state"].get("text"): break
    print((x,z),r["outcome"],r["state"].get("pos"),r.get("nearest"),r["state"].get("text")); return r
G(3560,4700)
for k in range(8):
    x=screen()["pos"][0]; d=3603-x; print(x)
    if abs(d)<=14: break
    f=5 if abs(d)<30 else 7 if abs(d)<60 else 9
    pad([[f,[1 if d>0 else -1,0]]]); wait(3)
pad([[14,[0,1]]]); wait(5); print(screen().get("pos"))
press("A"); wait(100)
print(screen())
film()
```

### Turn 620 · 03:47:23

I'll walk at the button on a direct bearing from the south, so I end up facing it.

```python
def G(x,z):
    for k in range(5):
        r=go(x,z)
        if r["outcome"] in("arrived","no path") or r["state"].get("text"): break
    print((x,z),r["outcome"],r["state"].get("pos"),r.get("nearest"),r["state"].get("text")); return r
G(3575,4710)
p=screen()["pos"]; dx=3608-p[0]; dy=p[2]-4500; n=math.hypot(dx,dy)
print(p,dx,dy)
pad([[13,[dx/n,dy/n]]]); wait(4); p=screen()["pos"]; print(p)
press("A"); wait(100)
print(screen())
film()
```

### Turn 621 · 03:47:45

That worked: the torrents on the wide stairs are gone. The strip is blocked behind me now, so I'll go round past the Trainer to the east stairs leading down to the left staircase.

```python
def G(x,z):
    for k in range(5):
        r=go(x,z)
        if r["outcome"] in("arrived","no path") or r["state"].get("text"): break
    print((x,z),r["outcome"],r["state"].get("pos"),r.get("nearest"),r["state"].get("text")); return r
G(3560,4600);G(3330,4545); G(2730,4530); G(2740,4960); G(3500,5000)
print(screen())
film()
```

### Turn 622 · 03:47:57

The east stairs drop to the platform under the left staircase. I'll go down and look for another button.

```python
def G(x,z):
    for k in range(5):
        r=go(x,z)
        if r["outcome"] in("arrived","no path") or r["state"].get("text"): break
    print((x,z),r["outcome"],r["state"].get("pos"),r.get("nearest"),r["state"].get("text")); return r
G(3680,5080)
print(pad([[40,[1,0]]])); print(screen())
film()
```

### Turn 623 · 03:48:36

I'll go back up to the west platform and take the unexplored south staircase, looking for a route to a yellow button.

```python
r=go(3700,5090)
print(r.get("outcome"),r["state"].get("pos"))
r=pad([[45,[-1,0.1]]])
print(screen().get("pos"))
for t in [(3300,5040),(2800,5060)]:
    for k in range(2):
        r=go(*t)
        print(t,r.get("outcome"),r["state"].get("pos"))
        if r.get("outcome")=="arrived": break
pad([[60,[0,-1]]])
print(screen().get("pos"))
film(150)
```

### Turn 624 · 03:48:48

The open yellow grate leads south, so I'm crossing it to see where this platform goes.

```python
for t in [(3230,6010),(3230,6600),(3230,6800)]:
    for k in range(2):
        r=go(*t)
        print(t,r.get("outcome"),r["state"].get("pos"),r["state"].get("exits"),r["state"].get("blocked"))
        if r.get("outcome")=="arrived": break
film(120)
```

### Turn 625 · 03:49:09

There is a yellow button right here. To use it and still get back, I need this order: blue off, west red, yellow, west red again, blue on. I'll start with blue and red.

```python
def G(x,z,n=4):
    for k in range(n):
        r=go(x,z)
        p=r["state"].get("pos") or screen().get("pos")
        if r.get("outcome")=="arrived": break
    print((x,z),r.get("outcome"),p,r.get("why"))
    return r.get("outcome")=="arrived"
def push(bx,bz,fr=9):
    p=screen()["pos"]
    dx=bx-p[0]; dz=bz-p[2]; d=math.hypot(dx,dz) or 1
    pad([[fr,[dx/d,-dz/d]]])
    wait(6)
    print("at",screen().get("pos"))
    press("A"); wait(80)
ok=G(3240,6010) and G(2780,6000)
if ok:
    pad([[62,[0,1]]])
    print(screen().get("pos"))
    ok=G(2720,4560) and G(3500,4570) and G(3610,4600)
    if ok:
        push(3608,4480)
        ok=G(2720,4600) and G(2720,5000) and G(2220,5000)
        if ok and G(2210,4500):
            push(2206,4310)
            film(200)
        else: film(200)
```

### Turn 626 · 03:49:18

I'm at the foot of the stairs, so I'll run the same sequence with arrival judged by distance.

```python
def G(x,z,tol=75):
    p=None;r={}
    for k in range(4):
        r=go(x,z)
        p=screen().get("pos")
        if math.hypot(p[0]-x,p[2]-z)<tol: 
            print((x,z),"ok",p); return True
    print((x,z),r.get("outcome"),p,r.get("why"))
    return False
def push(bx,bz,fr=9):
    p=screen()["pos"]
    dx=bx-p[0]; dz=bz-p[2]; d=math.hypot(dx,dz) or 1
    pad([[fr,[dx/d,-dz/d]]])
    wait(6)
    print("at",screen().get("pos"))
    press("A"); wait(80)
pad([[62,[0,1]]])
print(screen().get("pos"))
ok=G(2720,4560) and G(3500,4570) and G(3610,4600)
if ok:
    push(3608,4480)
    ok=G(2720,4600) and G(2720,5000) and G(2220,5000)
    if ok and G(2210,4500):
        push(2206,4310)
film(200)
```

### Turn 627 · 03:49:45

The blue press missed because I stood too far to the left. I'm going back to line up better.

```python
def G(x,z,tol=75):
    p=None;r={}
    for k in range(4):
        r=go(x,z)
        p=screen().get("pos")
        if math.hypot(p[0]-x,p[2]-z)<tol: 
            print((x,z),"ok",p); return True
    print((x,z),r.get("outcome"),p,r.get("why"))
    return False
ok=G(2720,5010) and G(2720,4590) and G(3480,4590)
for k in range(4):
    p=screen()["pos"]
    if p[0]>=3595: break
    pad([[max(4,min(8,int((3612-p[0])/12))),[1,0]]]); wait(5)
print("x",screen()["pos"])
pad([[5,[0,1]]]); wait(5)
print("at",screen()["pos"])
press("A"); wait(80)
film(110)
```

### Turn 628 · 03:50:00

Blue is off now, so the west grate is open. Next are the west red button and then the yellow one in the south.

```python
def G(x,z,tol=75):
    p=None;r={}
    for k in range(5):
        r=go(x,z)
        p=screen().get("pos")
        if math.hypot(p[0]-x,p[2]-z)<tol: 
            print((x,z),"ok",p); return True
    print((x,z),r.get("outcome"),p,r.get("why"))
    return False
ok=G(3500,4580) and G(2720,4590) and G(2720,5000) and G(2230,5010) and G(2210,4480)
if ok:
    p=screen()["pos"]
    dx=2206-p[0]; dz=4330-p[2]; d=math.hypot(dx,dz)
    pad([[7,[dx/d,-dz/d]]]); wait(5)
    print("at",screen()["pos"])
    press("A"); wait(80)
    film(120)
```

### Turn 629 · 03:50:18

The red torrent has moved, so the other route back north is open. Now to the yellow button on the south platform.

```python
def G(x,z,tol=75):
    p=None;r={}
    for k in range(5):
        r=go(x,z)
        p=screen().get("pos")
        if math.hypot(p[0]-x,p[2]-z)<tol: 
            print((x,z),"ok",p); return True
    print((x,z),r.get("outcome"),p,r.get("why"))
    return False
ok=G(2210,5010) and G(2790,5060)
if ok:
    pad([[62,[0,-1]]])
    print(screen()["pos"])
    if G(3230,6010) and G(3230,6600):
        G(3860,6660)
```

### Turn 630 · 03:50:35

```python
for k in range(3):
    p=screen()["pos"]
    dx=3603-p[0]; dz=6600-p[2]; d=math.hypot(dx,dz)
    if d<30: break
    pad([[max(4,min(8,int(d/12))),[dx/d,-dz/d]]]); wait(5)
print(screen()["pos"])
pad([[6,[0,1]]]); wait(5)
print("at",screen()["pos"])
press("A"); wait(80)
film(115)
```

### Turn 631 · 03:50:46

Yellow has switched. I'll go back over the red grate and press the west red button again.

```python
def G(x,z,tol=75):
    p=None;r={}
    for k in range(5):
        r=go(x,z)
        p=screen().get("pos")
        if math.hypot(p[0]-x,p[2]-z)<tol: 
            print((x,z),"ok",p); return True
    print((x,z),r.get("outcome"),p,r.get("why"))
    return False
ok=G(3200,6640) and G(2370,6620) and G(2370,6010) and G(2760,5985)
if ok:
    pad([[62,[0,1]]])
    print(screen()["pos"])
    if G(2740,5010) and G(2230,5010) and G(2210,4480):
        p=screen()["pos"]
        dx=2206-p[0]; dz=4330-p[2]; d=math.hypot(dx,dz)
        pad([[7,[dx/d,-dz/d]]]); wait(5)
        print("at",screen()["pos"])
        press("A"); wait(80)
        film(120)
```

> What? You made it this far? And you want to...  

### Turn 632 · 03:50:58

The third trainer caught me, so I'll battle her with Acorn in front.

```python
s=scene()
print(s.get("outcome"),s.get("log"))
b=battle_wait()
print(b)
print(moves())
```

> What? You made it this far? And you want to...  
> You are challenged by Gym Trainer Lynn!  
> Gym Trainer Lynn sent out Remoraid!  
> I know you can do it!  

### Turn 633 · 03:51:15

```python
r=move("Razor Leaf")
print(r)
```

> Acorn used Razor Leaf!  
> It’s super effective!  
> The opposing Remoraid fainted!  
> Your Pokémon gained Exp. Points!  
> Acorn grew to Lv. 21!  
> Gym Trainer Lynn is about to send out Chewtle.  

### Turn 634 · 03:51:39

```python
advance(); wait(20)
pick("Keep current Pokémon")
b=battle_wait()
print(b["outcome"])
r=move("Razor Leaf")
```

> Gym Trainer Lynn is about to send out Chewtle.  
> Will you switch your Pokémon?  
> Gym Trainer Lynn sent out Chewtle!  
> Acorn used Razor Leaf!  
> It’s super effective!  
> The opposing Chewtle used Tackle!  

### Turn 635 · 03:52:10

Mega Drain should finish it and heal Acorn a little. Then it's back to the red button.

```python
r=move("Mega Drain")
print(r["outcome"],r["state"].get("text"))
for k in range(4):
    s=scene(1500)
    print(s.get("outcome"),s["state"].get("text"),s["state"].get("pos"))
    if s["state"].get("pos") and s["state"]["pos"][0]>100 and not s["state"].get("text"): break
    if s.get("outcome") in("battle",): battle_wait()
```

> Acorn used Mega Drain!  
> It’s super effective!  
> The opposing Chewtle had its energy drained!  
> The opposing Chewtle fainted!  
> Your Pokémon gained Exp. Points!  
> You defeated Gym Trainer Lynn!  
> and my Pokémon...  
> You got 2,016 for winning!  

### Turn 636 · 03:52:56

Next I press red, then blue, then take the left stairs up to the strip beside the wide stairs.

```python
def G(x,z,tol=75):
    p=None;r={}
    for k in range(5):
        r=go(x,z)
        p=screen().get("pos")
        if math.hypot(p[0]-x,p[2]-z)<tol: 
            print((x,z),"ok",p); return True
        if screen().get("text"): break
    print((x,z),r.get("outcome"),p,r.get("why"))
    return False
def main():
    pad([[36,[0,1]]])
    print(screen()["pos"])
    if not (G(2780,5010) and G(2230,5010) and G(2210,4480)): return
    p=screen()["pos"]
    dx=2206-p[0]; dz=4330-p[2]; d=math.hypot(dx,dz)
    pad([[7,[dx/d,-dz/d]]]); wait(5)
    print("at red",screen()["pos"])
    press("A"); wait(80)
    if not (G(2210,5010) and G(2720,5010) and G(2720,4590) and G(3480,4590)): return
    for k in range(4):
        p=screen()["pos"]
        if p[0]>=3595: break
        pad([[max(4,min(8,int((3612-p[0])/12))),[1,0]]]); wait(5)
    pad([[5,[0,1]]]); wait(5)
    print("at blue",screen()["pos"])
    press("A"); wait(80)
    if not (G(3480,4580) and G(2720,4590) and G(2740,5020) and G(3540,5010) and G(3690,5090)): return
    pad([[45,[1,0]]])
    print(screen()["pos"])
    if not G(4246,5080): return
    pad([[150,[0,1]]])
    print(screen()["pos"])
main()
film()
```

### Turn 637 · 03:53:33

I'm through the maze, so it's on to the gate and Nessa.

```python
pad([[110,[0,1]]])
wait(90)
print(screen())
s=scene()
print(s.get("outcome"),s.get("log"),s["state"].get("text"))
film(300)
```

> Gym mission cleared!  

### Turn 638 · 03:53:53

```python
pad([[200,[0,1]]])
wait(60)
print(screen())
for k in range(3):
    s=scene()
    print(s.get("outcome"),s.get("log"),s["state"].get("text"),s["state"].get("pos"))
    if s.get("outcome")!="quiet": break
```

> I think you already realize, but I’m Nessa.  
> Sorry to have made you look for me.  
> I don’t doubt my humble mission’s difficulty...  
> Pokémon Trainer must be quite refined.  
> be plotting, my partner and I will be sure to sink it.  

### Turn 639 · 03:54:31

```python
b=battle_wait()
print(b["outcome"],b["state"].get("text"))
r=move("Razor Leaf")
```

> You are challenged by Gym Leader Nessa!  
> Gym Leader Nessa sent out Goldeen!  
> I know you can do it!  
> The opposing Goldeen used Horn Attack!  
> A critical hit!  
> Acorn used Razor Leaf!  
> It’s super effective!  

### Turn 640 · 03:55:11

Another Razor Leaf should finish Goldeen, and a crit from it would still leave Acorn standing.

```python
r=move("Razor Leaf")
print(r["outcome"],r["state"].get("text"))
```

> The opposing Goldeen used Horn Attack!  
> Acorn used Razor Leaf!  
> It’s super effective!  
> The opposing Goldeen fainted!  
> Your Pokémon gained Exp. Points!  
> Gym Leader Nessa is about to send out Arrokuda.  

### Turn 641 · 03:55:42

Acorn is too low to risk a multi-hit Fury Attack. I'll take the free switch to Talon and use its first turn to heal Acorn.

```python
advance(); wait(20)
r=pick("Switch Pokémon")
print(r["outcome"],r["state"].get("text"),r["state"].get("cursor"))
wait(40)
s=screen()
if (s.get("cursor") or [""])[0]!="Talon":
    press("DOWN"); wait(8); s=screen()
print(s.get("cursor"))
if (s.get("cursor") or [""])[0]=="Talon":
    press("A"); wait(25)
    print(screen().get("text"),screen().get("cursor"))
    pick("Swap Pokémon")
    b=battle_wait()
    print(b["outcome"],b["state"].get("text"))
    if b["outcome"]=="commands" or any(t[0]=="Fight" for t in (b["state"].get("text") or [])):
        u=use_item("Super Potion","Acorn")
        print(u)
```

> Gym Leader Nessa is about to send out Arrokuda.  
> Will you switch your Pokémon?  
> Boosts the Pokémon’s Speed stat in harsh sunlight.  
> Keen eyes prevent other Pokémon from lowering this Pokémon’s accuracy.  
> Acorn, switch out!  
> Gym Leader Nessa sent out Arrokuda!  
> A spray-type medicine for treating wounds. It can be used to restore 20 HP to a single Pokémon.  
> A medicine that can be used to revive a single Pokémon that has fainted. It also restores half of the Pokémon’s max HP.  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> Which Pokémon will you use it on?  
> You used a Super Potion.  
> Acorn had its HP restored.  
> The opposing Arrokuda used Bite!  

### Turn 642 · 03:56:43

Acorn is healed, so Talon can attack with Pluck.

```python
r=move("Pluck")
print(r["outcome"],[t[0] for t in (r["state"].get("text") or [])])
if r["outcome"]=="commands":
    r=move("Pluck")
    print(r["outcome"],[t[0] for t in (r["state"].get("text") or [])])
```

> The opposing Arrokuda used Aqua Jet!  
> Talon used Pluck!  

### Turn 643 · 03:58:43

Talon could die to a critical Aqua Jet, and Drednaw's Max Moves hit hard. This nearly beaten Arrokuda is a chance to set up, so I'll bring in Girder, stack Bulk Up and keep it healed.

```python
def hp(s):
    for t in (s.get("text") or []):
        m=re.match(r"^(\d+)/(\d+)$",t[0])
        if m and t[1]<300: return int(m.group(1)),int(m.group(2))
    return None
def names(s): return [t[0] for t in (s.get("text") or [])]
pick("Pokémon"); wait(40)
for k in range(5):
    s=screen()
    if (s.get("cursor") or [""])[0]=="Girder": break
    press("DOWN"); wait(8)
s=screen(); print(s.get("cursor"))
if (s.get("cursor") or [""])[0]=="Girder":
    press("A"); wait(25)
    pick("Swap Pokémon")
    b=battle_wait(); s=b["state"]
    print(b["outcome"],hp(s))
    out=b["outcome"]; bu=0
    for k in range(4):
        s=screen()
        if "Fight" not in names(s) or "Girder" not in names(s): print("odd",names(s)); break
        h=hp(s)
        if h[0]<36:
            r=use_item("Super Potion","Girder"); print("potion",r["outcome"])
        else:
            r=move("Bulk Up"); bu+=1; print("bulk",r["outcome"])
        for q in range(3):
            if r["outcome"]=="quiet": r=battle_wait()
        print(k,h,hp(screen()),bu)
        if r["outcome"]!="commands": break
```

> Keen eyes prevent other Pokémon from lowering this Pokémon’s accuracy.  
> Boosts the Pokémon’s Speed stat in harsh sunlight.  
> Removes additional effects to increase the power of moves when attacking.  
> Good job, Talon!  
> Your opponent’s weak!  
> The opposing Arrokuda used Aqua Jet!  
> The opposing Arrokuda used Whirlpool!  
> Girder avoided the attack!  
> Girder used Bulk Up!  
> Girder’s Attack rose!  
> Girder’s Defense rose!  
> Girder became trapped in the vortex!  
> Girder is hurt by Whirlpool!  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> Which Pokémon will you use it on?  
> You used a Super Potion.  
> Girder had its HP restored.  

### Turn 644 · 04:01:51

Whirlpool costs Girder about 24 HP a turn, and a Super Potion covers that. I'll keep stacking Bulk Up towards +6, and only use it when even a critical hit would leave Girder standing.

```python
def names(s): return [t[0] for t in (s.get("text") or [])]
def hp(s):
    for t in (s.get("text") or []):
        m=re.match(r"^(\d+)/(\d+)$",t[0])
        if m and t[1]<300: return int(m.group(1)),int(m.group(2))
    return None
bu=2
for k in range(9):
    s=screen(); n=names(s)
    if "Fight" not in n or "Girder" not in n: print("odd",n); break
    h=hp(s)
    if bu>=6 and h[0]>=33: print("ready",h); break
    if h[0]>=35 and bu<6:
        r=move("Bulk Up"); a="bulk"
        bu+=1
    else:
        r=use_item("Super Potion","Girder"); a="potion"
    for q in range(4):
        if r["outcome"]=="quiet": r=battle_wait()
    print(k,a,h,"->",hp(screen()),"boost",bu,r["outcome"])
    if r["outcome"]!="commands": break
```

> The opposing Arrokuda used Whirlpool!  
> Girder used Bulk Up!  
> Girder’s Attack rose!  
> Girder’s Defense rose!  
> Girder is hurt by Whirlpool!  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> Which Pokémon will you use it on?  
> You used a Super Potion.  
> Girder had its HP restored.  
> Girder was freed from Whirlpool!  
> Girder avoided the attack!  
> Girder became trapped in the vortex!  
> A critical hit!  

### Turn 645 · 04:05:22

Girder is at +6 Attack and +6 Defense and is out of the vortex. I'll knock out Arrokuda and keep Girder in for Drednaw.

```python
r=move("Low Kick")
print(r["outcome"],[t[0] for t in (r["state"].get("text") or [])])
s=screen()
if any("about to send out" in t[0] for t in (s.get("text") or [])):
    advance(); wait(20)
    p=pick("Keep current Pokémon"); print(p["outcome"])
    b=battle_wait()
    print(b["outcome"],[t[0] for t in (b["state"].get("text") or [])])
```

> The opposing Arrokuda used Whirlpool!  
> Girder became trapped in the vortex!  
> Girder used Low Kick!  
> The opposing Arrokuda fainted!  
> Your Pokémon gained Exp. Points!  
> Girder grew to Lv. 20!  
> the move Rock Slide.  
> replaced with Rock Slide?  

### Turn 646 · 04:06:03

Rock Slide replaces Rock Throw. Then Girder stays in and I Dynamax it straight away against Drednaw.

```python
def names(s): return [t[0] for t in (s.get("text") or [])]
pick("Forget an old move"); wait(40)
r=pick("Rock Throw"); print(r["outcome"]); wait(20)
r=pick("Yes"); print(r["outcome"]); wait(30)
b=battle_wait(); print(b["outcome"],names(b["state"]))
s=screen()
if any("about to send out" in t for t in names(s)):
    advance(); wait(20)
    print(pick("Keep current Pokémon")["outcome"])
    b=battle_wait(); s=screen()
    print(b["outcome"],names(s))
if "Fight" in names(s) and "Girder" in names(s):
    h=[t[0] for t in s["text"] if re.match(r"^\d+/61$",t[0])]
    print(h)
    if h and int(h[0].split("/")[0])>=26:
        r=max_move("Low Kick")
        print(r.get("outcome"))
```

> replaced with Rock Slide?  
> The user tenses its muscles to bulk up its body, raising both its Attack and Defense stats.  
> A powerful low kick that makes the target fall over. The heavier the target, the greater the move’s power.  
> The user picks up and throws a small rock at the target to attack.  
> and learn Rock Slide?  
> Girder forgot Rock Throw!  
> And it learned Rock Slide instead!  
> Riff grew to Lv. 18!  
> Ziggy grew to Lv. 19!  
> Gym Leader Nessa is about to send out Drednaw.  
> Will you switch your Pokémon?  
> Looks like I’m down to one last Pokémon.  
> I’ve been saving the best for last!  
> Gym Leader Nessa sent out Drednaw!  
> Flood the stadium and make it our ocean!  
> Drednaw, time to Dynamax!  

### Turn 647 · 04:07:44

I'm following the Dynamax turn through to the next choice, and if I'm still on the field I'll read the state before acting.

```python
r=None
for i in range(8):
    r=battle_wait()
    print(r.get("outcome"))
    if r.get("outcome")!="quiet":
        break
s=screen()
print(s.get("text"), s.get("hp_bar_percent"))
```

> This is a little gift from us...  
> I hope you can take it!  
> The opposing Drednaw used Max Geyser!  
> It started to rain!  
> Girder fainted!  
> Removes additional effects to increase the power of moves when attacking.  

**A Pokémon was lost.**

### Turn 648 · 04:11:33

Girder is down because I expected a physical water move and Max Geyser hit its unboosted Sp. Def. Drednaw still has two Dynamax turns in the rain. By my estimate Max Geyser can one-shot even Acorn, my only real answer to it, so I'm holding Acorn back and sending Ziggy, knowing I'll probably lose it.

```python
s=screen()
for i in range(8):
    c=s.get("cursor")
    if c and c[0]=="Ziggy": break
    press("DOWN"); wait(8); s=screen()
print(s.get("cursor"))
if s.get("cursor") and s["cursor"][0]=="Ziggy":
    press("A"); wait(25)
    s=screen()
    rows=[t[0] for t in (s.get("text") or [])]
    print(rows, s.get("cursor"))
    opt=[r for r in rows if r in ("Swap Pokémon","Send into Battle","Send into battle","Send Out","Send out")]
    if opt:
        print(pick(opt[0]).get("outcome"))
        r=None
        for i in range(6):
            r=battle_wait()
            print(r.get("outcome"))
            if r.get("outcome")!="quiet": break
        if r and r.get("outcome")=="commands":
            s=screen()
            print(s.get("text"), s.get("hp_bar_percent"))
            move("Sand Attack")
```

> Removes additional effects to increase the power of moves when attacking.  
> Boosts the Pokémon’s Speed stat in harsh sunlight.  
> Keen eyes prevent other Pokémon from lowering this Pokémon’s accuracy.  
> Powers up Fire-type moves when the Pokémon’s HP is low.  
> Dark-, Ghost-, and Bug-type moves scare the Pokémon and boost its Speed stat.  
> The Pokémon may pick up the item an opposing Pokémon used during a battle. It may pick up items outside of battle, too.  
> The opposing Drednaw used Max Geyser!  

**A Pokémon was lost.**

### Turn 649 · 04:12:19

Ziggy is gone too, and one Dynamax turn is left. Acorn would probably die to another Max Geyser and is still my best route to winning, so I'm sending Riff to take the last one. Acorn comes in after that, and I'll check that Drednaw has shrunk before attacking.

```python
def send(name):
    s=screen()
    for i in range(8):
        c=s.get("cursor")
        if c and c[0]==name: break
        press("DOWN"); wait(8); s=screen()
    if not (s.get("cursor") and s["cursor"][0]==name):
        print("cursor failed", s.get("cursor")); return None
    press("A"); wait(25)
    print(pick("Swap Pokémon").get("outcome"))
    r=None
    for i in range(6):
        r=battle_wait()
        if r.get("outcome")!="quiet": break
    print(name, r.get("outcome"))
    return r
r=send("Riff")
if r and r.get("outcome")=="commands":
    r=move("Nuzzle")
    for i in range(6):
        if r.get("outcome")!="quiet": break
        r=battle_wait()
    print("after turn", r.get("outcome"))
    s=screen()
    rows=[t[0] for t in (s.get("text") or [])]
    if "Can’t Battle" in rows:
        r=send("Acorn")
        s=screen()
    print([t[0] for t in (s.get("text") or [])][:12], s.get("hp_bar_percent"))
```

> The Pokémon may pick up the item an opposing Pokémon used during a battle. It may pick up items outside of battle, too.  
> Boosts the Pokémon’s Speed stat in harsh sunlight.  
> Keen eyes prevent other Pokémon from lowering this Pokémon’s accuracy.  
> Powers up Fire-type moves when the Pokémon’s HP is low.  
> Dark-, Ghost-, and Bug-type moves scare the Pokémon and boost its Speed stat.  
> The opposing Drednaw used Max Darkness!  

**A Pokémon was lost.**

### Turn 650 · 04:13:31

Riff is gone as well, so that's three losses, but Drednaw is back to normal size and Acorn is at full HP. I'll take the first hit and use Mega Drain to heal, then finish with Razor Leaf if Acorn can safely survive another hit. If it can't, I'll stop and reassess.

```python
def state():
    s=screen()
    rows=[t[0] for t in (s.get("text") or [])]
    hp=None
    for t in rows:
        m=re.match(r"^(\d+)/66$",t)
        if m: hp=int(m.group(1))
    return s,rows,hp,(s.get("hp_bar_percent") or {}).get("opponent")
def turn(name):
    r=move(name)
    for i in range(6):
        if r.get("outcome")!="quiet": break
        r=battle_wait()
    return r
r=turn("Mega Drain")
print("t1", r.get("outcome"))
if r.get("outcome")=="commands":
    s,rows,hp,opp=state()
    print(hp,opp)
    if "Drednaw" in rows and hp and opp is not None and hp>=46:
        mv="Razor Leaf" if opp<=60 else "Mega Drain"
        r=turn(mv)
        print("t2", mv, r.get("outcome"))
        s,rows,hp,opp=state()
        print(hp,opp,rows[:12])
```

> The opposing Drednaw used Razor Shell!  
> Acorn avoided the attack!  
> Acorn used Mega Drain!  
> It’s super effective!  
> It’s not very effective...  
> Acorn used Razor Leaf!  
> The opposing Drednaw fainted!  
> Your Pokémon gained Exp. Points!  
> Acorn grew to Lv. 22!  
> You defeated Gym Leader Nessa!  
> Gym, but I was totally washed away!  
> You got 3,840 for winning!  

**Water Badge**

