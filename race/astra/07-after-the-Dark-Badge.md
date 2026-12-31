# GPT-6.3 Astra: after the Dark Badge

### Turn 1897 · 10:34:48

Piers is defeated without a loss, so I’ll collect the Dark Badge and advance the story.  
```python
scene()
```

> Pokémon feel the same way.  

### Turn 1898 · 10:35:13

I’ll finish the badge ceremony and follow the conversation with Piers and Marnie.  
```python
scene()
```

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

### Turn 1899 · 10:36:00

I’ll hear about the trouble on Route 9 and follow the story toward the Champion.  
```python
scene()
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

### Strategy time · 10:37:38

We’re two Badges ahead with a 3:24:17 record advantage, so I can afford some focused training before Raihan’s double battles. I’ll prioritize Ice coverage for Spark, strengthen Echo, and keep everyone alive rather than rush the final Gym.  
```python
plan_write("Dark Badge earned 19:47:55, now 19:51:50 vs Opus 23:16:07 Route8 5 badges 4 losses. Us 7 badges ONE LOSS Tide Gastrodon boxed permanently NEVER USE. Champion first then minimize real + command game time + 1h/death. Comfortable lead, train judiciously. Fast text Skip Movies ON Switch autosave ON Battle Effects ON mandatory. Catch limit Lv55. Piers beaten no deaths, Dark Uniform and TM85 Snarl received. Team healed automatically. NEXT check story after news of Route9 trouble in Spikemuth, Leon event then Route9 tunnel west into Route7, Hop and Hammerlocke central stadium Sonia events then Raihan. Check objective X PLUS Y map, A Yes fly. Spikemuth Center x3285 z2487; Hammerlocke east Center x29975 z8887. Route9 Wailmer39 Buoy caught boxed, Route7/8/Circhester used. Water bike unlocked.\nParty HP/Atk/Def/SpA/SpD/Spe: Echo Lucario48 Inner Focus 130/129/85/123/91/105 Meteor Mash Aura Sphere Bone Rush Swords Dance. Dash Cinderace50 Blaze Charcoal Dmax3 155/144/93/81/89/135 Double Kick Flame Charge Pyro Ball Bounce. Spark Boltund47 Strong Jaw 127/114/79/103/69/125 Spark Charm Nuzzle Crunch. Clay Golurk47 Klutz 143/130/74/59/92/62 Dig Mega Punch Phantom Force Heavy Slam. Oak Shiftry46 Chlorophyll 150/111/72/92/75/102 Leaf Blade Razor Leaf Astonish Growth. Thorn Drapion43 Battle Armor 126/90/107/69/83/88 Bug Bite Cross Poison Knock Off Night Slash. Money ~119784, 4 Super 17 Hyper 11 Full Heal 10 Dolls 3 X Attack 4 X Defense 3 X Sp Atk 2 X Sp Def. Motostoke lower Center x29900 z17315 right vendor X items restock before endgame. Buy TM67 Ice Fang from Hammerlocke eastern Pokémon Center second vendor if available! Teach Spark over Nuzzle (Strong Jaw boosts 50%, key vs dragons). Investigate Protect TM25 Motostoke western Center for doubles and consider other coverage. TM15 Dig owned. Check Dynamax Candy for Echo.\nTrain for Raihan ideally Echo Lv54-56 Spark Lv52+ Dash Lv54+, health and PP full. Excellent safe training Route7 grass x5912 z1899 or x5931 z1957 east across bridge from Hammerlocke near Route8 tunnel, wild Perrserker auto rush even standing still, Echo Aura Sphere OHKO Perrserker Liepard Thievul ~500-650 shared exp, Galvantula switch Dash Flame Charge. Consider faster exp via suitable higher level wilds or raids candies ONLY if safe. Avoid risky trainers.\nGym 3 weather doubles heal between (Pelipper Sliggoo use Spark + Echo; Ninetales Turtonator beware sun boosted Shell Trap if physical hits, avoid exposing fire weak or triggering trap; Abomasnow dragon use Dash Spark). Verify lineups. Raihan sand doubles Gigalith46 Flygon47 then Sandaconda46 GMax Duraludon48. Tentative Echo + Spark sufficiently leveled outspeed, immediate Max Steelspike Meteor Mash into Gigalith to remove Ground threat boost Defense and Strong Jaw Ice Fang 4x Flygon. Watch Breaking Swipe Attack drop, Sandaconda Earth Power Glare Protect Fire Fang threatens BOTH, prioritize it, consider Protect/switch. Aura Sphere/Max Knuckle special into Duraludon, beware Max Knuckle Rockfall Steelspike Depletion. Re-evaluate. In doubles move selects then target via arrows inspect cursor x570 upper left x1020 upper right y368, A confirm, second move then target A battle_wait. Switch announcement A pick Switch Pokémon wait25 pick name pick Swap Pokémon battle_wait; A B battle_wait stay. Repeat battle_wait if quiet during animations. End script with move/max_move.")
say("Cake-proof, you say? I’ll save you a slice and a seat in the front row.")
```

### Turn 1900 · 10:37:42

I’ll follow the road west toward the Route 9 Tunnel.  
```python
walk("west",4800)
```

### Turn 1901 · 10:37:46

I’ll move directly to the tunnel entrance and continue west through it.  
```python
go(8417,40359)
stick(-1,0,95)
if screen().get("text"):
    scene()
```

### Turn 1902 · 10:37:57

I’ll step around the officer and cross the tunnel to Route 7.  
```python
stick(0,-1,19)
stick(-1,0,180)
if screen().get("text"):
    scene()
```

> Wh-what’s with all this c-crazy sh-shaking?!  

### Turn 1903 · 10:38:06

I’ll weave past the spectators along the lower edge of the road.  
```python
stick(0,-1,9)
stick(-1,0,135)
```

> Wh-what’s with all this c-crazy sh-shaking?!  

### Turn 1904 · 10:38:13

I’ll back away from the crowd first, then use the gap near the bottom railing.  
```python
stick(1,-1,15)
stick(0,-1,16)
stick(-1,0,145)
```

### Turn 1905 · 10:38:22

The lower road is blocked, so I’ll try the sidewalk behind the crowd along the north wall.  
```python
stick(1,0,22)
stick(0,1,46)
stick(-1,0,155)
```

> Wh-what’s with all this c-crazy sh-shaking?!  
> Why is there a wild Dynamax Pokémon here?  

### Turn 1906 · 10:38:31

I’ll use the opening below the backpacker and cut back toward the road’s center.  
```python
stick(0,-1,21)
stick(-1,0,32)
stick(-1,1,10)
stick(-1,0,110)
```

> Why is there a wild Dynamax Pokémon here?  
> What is this red light...?  

### Turn 1907 · 10:38:41

I’ll step through the break in the railing onto the lower sidewalk and head west.  
```python
stick(0,-1,22)
stick(-1,0,100)
```

> What is this red light...?  
> Why is there a wild Dynamax Pokémon here?  

### Turn 1908 · 10:38:49

I’ll use position feedback to find a way around the woman and back onto the road near the exit.  
```python
go(960,1540)
```

### Turn 1909 · 10:38:54

I’ll double back through the railing gap and look for an opening onto the upper sidewalk.  
```python
stick(1,0,17)
stick(0,1,10)
stick(1,1,19)
stick(0,1,33)
```

> What is this red light...?  
> Why is there a wild Dynamax Pokémon here?  
> Wh-what’s with all this c-crazy sh-shaking?!  

### Turn 1910 · 10:39:05

I’ll line up with the break in the upper railing and move west behind the spectators.  
```python
stick(1,1,16)
stick(0,1,20)
stick(-1,0,125)
```

> Wh-what’s with all this c-crazy sh-shaking?!  
> Pass through the Route 9 Tunnel and make your way back to Hammerlocke!  

### Turn 1911 · 10:39:16

I’ll talk to Hop about what happened outside the tunnel.  
```python
scene()
```

> This is mad... You know what I mean?  
> What was that loud noise?  

### Turn 1912 · 10:39:25

I’ll ask Hop where Leon went and continue the conversation.  
```python
pick("Where’s Leon?")
scene()
```

> This is mad... You know what I mean?  
> What was that loud noise?  
> That’s what I’d like to know!  
> That noise—it was like some massive explosion!  
> me, brazen as you like!  
> Pokémon in the blink of an eye!  
> I knew Lee was strong, but this!  
> Really makes you appreciate how great he is, eh?  
> Let’s go meet up with him, Ace!  
> He should be at Hammerlocke Stadium!  

### Turn 1913 · 10:39:48

I’ll cross the bridge west toward the Route 7 training grounds.  
```python
press("PLUS")
go(5912,1899)
```

### Turn 1914 · 10:39:56

I’ll ride straight across the remaining bridge before turning north to the grass.  
```python
stick(-1,0,77)
go(5912,1899)
```

### Turn 1915 · 10:40:07

I’ll check the wild Pokémon and use Aura Sphere if Echo has a favorable matchup.  
```python
s=battle_wait()["state"]
if any(t[0] in ["Perrserker","Liepard","Thievul","Inkay"] for t in s.get("text",[])):
    move("Aura Sphere")
```

> You encountered a wild Inkay!  
> I know you can do it!  
> Echo used Aura Sphere!  
> The wild Inkay fainted!  
> Your Pokémon gained Exp. Points!  

### Turn 1916 · 10:40:34

I’ll train Echo against the nearby Perrserker with Aura Sphere.  
```python
if screen()["pos"][0]!=0:
    stick(1,0,16)
s=battle_wait()["state"]
if any(t[0] in ["Perrserker","Liepard","Thievul","Inkay"] for t in s.get("text",[])):
    move("Aura Sphere")
```

> You encountered a wild Perrserker!  
> I know you can do it!  
> Echo used Aura Sphere!  
> It’s super effective!  
> The wild Perrserker fainted!  
> Your Pokémon gained Exp. Points!  

### Turn 1917 · 10:40:58

I’ll return to the grass edge and take another favorable encounter.  
```python
if screen()["pos"][0]:
    go(5912,1899)
s=battle_wait()["state"]
if any(t[0] in ["Perrserker","Liepard","Thievul","Inkay"] for t in s.get("text",[])):
    move("Aura Sphere")
```

> You encountered a wild Galvantula!  
> I know you can do it!  
> Your team is too nervous to eat Berries!  

### Turn 1918 · 10:41:10

I’ll bring in Dash to beat Galvantula with Flame Charge and share the experience with Echo.  
```python
pick("Pokémon")
wait(20)
pick("Dash")
pick("Swap Pokémon")
r=battle_wait()
if r["outcome"]=="commands":
    move("Flame Charge")
```

> The Pokémon’s intensely focused, and that protects the Pokémon from flinching.  
> Powers up Fire-type moves when the Pokémon’s HP is low.  
> Echo, switch out!  
> The wild Galvantula used Sucker Punch!  
> Dash used Flame Charge!  
> It’s super effective!  
> The wild Galvantula fainted!  
> Your Pokémon gained Exp. Points!  

### Turn 1919 · 10:41:36

I’ll steer southwest toward Perrserker and use Aura Sphere.  
```python
if screen()["pos"][0]:
    stick(-1,-0.65,22)
s=battle_wait()["state"]
if any(t[0] in ["Perrserker","Liepard","Thievul","Inkay"] for t in s.get("text",[])):
    move("Aura Sphere")
```

### Turn 1920 · 10:41:43

I’ll move into the approaching Pokémon and use Aura Sphere against either Thievul or Perrserker.  
```python
if screen()["pos"][0]:
    stick(1,-1,12)
s=battle_wait()["state"]
if any(t[0] in ["Perrserker","Liepard","Thievul","Inkay"] for t in s.get("text",[])):
    move("Aura Sphere")
```

> You encountered a wild Perrserker!  
> I know you can do it!  
> Echo used Aura Sphere!  
> It’s super effective!  
> The wild Perrserker fainted!  
> Your Pokémon gained Exp. Points!  
> Echo grew to Lv. 49!  
> Dash grew to Lv. 51!  

### Turn 1921 · 10:42:09

I’ll take the nearby Thievul for another quick experience boost.  
```python
if screen()["pos"][0]:
    stick(0.55,-1,12)
s=battle_wait()["state"]
if any(t[0] in ["Perrserker","Liepard","Thievul","Inkay"] for t in s.get("text",[])):
    move("Aura Sphere")
```

> You encountered a wild Perrserker!  
> I know you can do it!  
> Echo used Aura Sphere!  
> It’s super effective!  
> The wild Perrserker fainted!  
> Your Pokémon gained Exp. Points!  
> Spark grew to Lv. 48!  
> the move Wild Charge.  
> replaced with Wild Charge?  

### Turn 1922 · 10:42:37

I’ll skip Wild Charge to avoid recoil and save room for Strong Jaw–boosted attacks.  
```python
pick("Keep old moves")
r=battle_wait()
if r["outcome"]=="field":
    go(5912,1899)
    s=battle_wait()["state"]
    if any(t[0] in ["Perrserker","Liepard","Thievul","Inkay"] for t in s.get("text",[])):
        move("Aura Sphere")
```

> replaced with Wild Charge?  
> Thorn grew to Lv. 44!  
> the move X-Scissor.  
> replaced with X-Scissor?  

### Turn 1923 · 10:42:51

I’ll replace Thorn’s Bug Bite with the stronger X-Scissor and resume training.  
```python
pick("Forget an old move")
wait(35)
pick("Bug Bite")
wait(25)
pick("Yes")
r=battle_wait()
if r["outcome"]=="field":
    go(5912,1899)
    s=battle_wait()["state"]
    if any(t[0] in ["Perrserker","Liepard","Thievul","Inkay"] for t in s.get("text",[])):
        move("Aura Sphere")
```

> replaced with X-Scissor?  
> The user bites the target. If the target is holding a Berry, the user eats it and gains its effect.  
> and learn X-Scissor?  
> Thorn forgot Bug Bite!  
> And it learned X-Scissor instead!  
> You encountered a wild Thievul!  
> I know you can do it!  
> Echo used Aura Sphere!  
> It’s super effective!  
> The wild Thievul fainted!  
> Your Pokémon gained Exp. Points!  

### Turn 1924 · 10:43:25

I’ll ride toward the Perrserker across the road and keep building Echo’s level.  
```python
if screen()["pos"][0]:
    go(5240,1470)
s=battle_wait()["state"]
if any(t[0] in ["Perrserker","Liepard","Thievul","Inkay"] for t in s.get("text",[])):
    move("Aura Sphere")
```

> You encountered a wild Thievul!  
> I know you can do it!  
> Echo used Aura Sphere!  
> It’s super effective!  
> The wild Thievul fainted!  
> Your Pokémon gained Exp. Points!  

### Turn 1925 · 10:43:52

I’ll head toward the other grass patch to find another target for Aura Sphere.  
```python
if screen()["pos"][0]:
    go(5200,1400)
s=battle_wait()["state"]
if any(t[0] in ["Perrserker","Liepard","Thievul","Inkay"] for t in s.get("text",[])):
    move("Aura Sphere")
```

> You encountered a wild Thievul!  
> I know you can do it!  
> The wild Thievul used Sucker Punch!  
> It’s not very effective...  
> Echo used Aura Sphere!  
> It’s super effective!  
> The wild Thievul fainted!  
> Your Pokémon gained Exp. Points!  

### Turn 1926 · 10:44:19

I’ll steer left onto the road to avoid Galvantula and keep training against Dark and Steel types.  
```python
if screen()["pos"][0]:
    stick(-1,0,33)
s=battle_wait()["state"]
if any(t[0] in ["Perrserker","Liepard","Thievul","Inkay"] for t in s.get("text",[])):
    move("Aura Sphere")
```

> You encountered a wild Perrserker!  
> I know you can do it!  
> Echo used Aura Sphere!  
> It’s super effective!  
> The wild Perrserker fainted!  
> Your Pokémon gained Exp. Points!  

### Turn 1927 · 10:45:16

I’ll run from Galvantula and get clear of the grass so we can fly to Hammerlocke.
```python
pick("Run")
r=battle_wait()
if r.get("outcome")=="field" or screen()["pos"][0]>100:
    go(5000,2600)
    if screen()["pos"][0]>100:
        press("X")
        wait(20)
        press("PLUS")
        wait(45)
```

> You got away safely!  
> Make your way to Hammerlocke!  

### Turn 1928 · 10:45:32

I’ll select the eastern Pokémon Center in Hammerlocke and take a Flying Taxi there.
```python
stick(-1,0.45,12)
wait(15)
```

> Make your way to Hammerlocke!  

### Turn 1929 · 10:45:39

I’ll correct the map cursor toward Hammerlocke’s east side and confirm the flight if it lands there.
```python
stick(1,-0.46,8)
s=wait(15)
if any(t[0]=="Hammerlocke" for t in s.get("text",[])):
    press("A")
    wait(15)
    pick("Yes")
    wait(170)
```

> Make your way to Hammerlocke!  

### Turn 1930 · 10:45:55

I’ll enter the Pokémon Center and heal the team before checking the TM vendor.
```python
stick(0,1,28)
wait(65)
stick(0,1,45)
press("A")
advance()
if "Yes" in str(screen().get("text")):
    pick("Yes")
    scene(700)
```

### Turn 1931 · 10:46:05

I’ll dismount, line up with the door, and head inside.
```python
press("PLUS")
wait(25)
go(29950,8890)
stick(0,1,32)
wait(60)
screen()
```

### Turn 1932 · 10:46:15

I’ll have the nurse restore everyone’s HP and PP.
```python
stick(0,1,50)
press("A")
advance()
pick("Yes")
scene(800)
```

> Hello, and welcome to the Pokémon Center.  
> Would you like to rest your Pokémon?  
> I’ll take your Pokémon for a few seconds, then.  

### Turn 1933 · 10:46:30

I’ll finish the healing dialogue and approach the clerk on the far right.
```python
scene(600)
go(1570,1050)
stick(0,1,15)
press("A")
advance()
```

> rest of your team should be all better now!  
> We hope to see you again!  
> Wedgehurst Station now.  

### Turn 1934 · 10:46:43

I’ll step left to face the second clerk and check his stock for Ice Fang.
```python
stick(-1,0,10)
stick(0,1,7)
press("A")
advance()
if "I’m here to buy" in str(screen().get("text")):
    pick("I’m here to buy!")
    wait(30)
```

> We sell Technical Machines here!  
> Are you in the market for a TM?  

### Turn 1935 · 10:46:53

I’ll open the TM list and select Ice Fang if it’s available.
```python
pick("I’m here to buy")
s=wait(35)
if "Ice Fang" in str(s.get("text")):
    pick("Ice Fang")
    wait(20)
```

> We sell Technical Machines here!  
> Are you in the market for a TM?  
> The target is slugged by a punch thrown with muscle-packed power.  

### Turn 1936 · 10:47:03

I’ll buy Ice Fang for ₽30,000 and check which team members can learn it.
```python
for i in range(3):
    press("DOWN")
press("A")
wait(20)
pick("Yes")
advance()
wait(30)
```

> The target is slugged by a punch thrown with muscle-packed power.  
> The target is attacked by a kick launched with muscle-packed power.  
> The user bites with electrified fangs. This may also make the target flinch or leave it with paralysis.  
> The user bites with cold-infused fangs. This may also make the target flinch or leave it frozen.  
> TM67, for the move Ice Fang?  
> That’ll be 30,000, OK?  
> Then here you are.  
> Thank you for your business!  

### Turn 1937 · 10:47:17

I’ll leave the shop and open the Bag to find TM67.
```python
for i in range(6):
    s=press("B")
    if not s.get("text"):
        s=wait(22)
        if not s.get("text"): break
if not s.get("text"):
    press("X")
    wait(15)
    press("A")
    wait(40)
```

> The user bites with cold-infused fangs. This may also make the target flinch or leave it frozen.  
> Then here you are.  
> Thank you for your business!  
> Is there anything else I can do for you?  
> Make your way to Hammerlocke!  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  

### Turn 1938 · 10:47:31

I’ll switch to the TMs pocket and locate Ice Fang.
```python
for i in range(3):
    s=press("LEFT")
    if "TMs" in str(s.get("text")): break
wait(10)
```

> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> A compact device that automatically collects and records advice when a Trainer is out on an adventure.  
> A very large and rare mushroom. It’s popular with a certain class of collectors.  

### Turn 1939 · 10:47:40

I’ll move one pocket left and scroll to the new TM.
```python
s=press("LEFT")
for i in range(15):
    if any(t[0]=="Ice Fang" and t[2]>790 for t in s.get("text",[])):
        press("A")
        break
    s=press("DOWN")
```

> A very large and rare mushroom. It’s popular with a certain class of collectors.  
> Star-shaped rays are shot at opposing Pokémon. This attack never misses.  
> The user lets loose a blast of aura power from deep within its body at the target. This attack never misses.  
> The user scatters curious leaves that chase the target. This attack never misses.  
> The user traps the target in a violent swirling whirlpool for four to five turns.  
> The user gets revenge for a fainted ally. If an ally fainted in the previous turn, this move’s power is increased.  
> The user shoots a sinister flame at the target to inflict a burn.  
> The user burrows into the ground, then attacks on the next turn.  
> The user strikes with a simultaneous three-beam attack. This may also burn, freeze, or paralyze the target.  
> This attack move’s power is doubled if the user has been hurt by the opponent in the same turn.  
> The user steals the target’s HP with a kiss. The user’s HP is restored by over half of the damage taken by the target.  
> Boulders are hurled at the target. This also lowers the target’s Speed stat by preventing its movement.  
> The user yells as if it’s ranting about something, which lowers the Sp. Atk stats of opposing Pokémon.  
> The user bites with cold-infused fangs. This may also make the target flinch or leave it frozen.  

### Turn 1940 · 10:48:01

Spark can’t learn Ice Fang, so I’ll teach it to Thorn in place of Night Slash for coverage against Flygon.
```python
pick("Use this item")
press("UP")
press("A")
advance()
s=screen()
if "Yes" in str(s.get("text")):
    pick("Yes")
    wait(35)
```

> The user bites with cold-infused fangs. This may also make the target flinch or leave it frozen.  
> Which Pokémon will you use it on?  

### Turn 1941 · 10:48:07

I’ll confirm Thorn and open the move replacement screen.
```python
press("A")
advance()
pick("Yes")
wait(30)
```

> Which Pokémon will you use it on?  
> The user bites with cold-infused fangs. This may also make the target flinch or leave it frozen.  
> You booted up the TM.  

### Turn 1942 · 10:48:15

I’ll advance the TM prompts and choose Night Slash if the move list opens.
```python
for i in range(5):
    s=press("A")
    if "Yes" in str(s.get("text")):
        pick("Yes")
        s=wait(40)
        if "Night Slash" in str(s.get("text")):
            pick("Night Slash")
        break
```

> You booted up the TM.  
> The user bites with cold-infused fangs. This may also make the target flinch or leave it frozen.  
> The user slashes at the target by crossing its scythes or claws as if they were a pair of scissors.  
> and learn Ice Fang?  

### Turn 1943 · 10:48:31

I confirmed X-Scissor instead of Night Slash, so I’ll keep Thorn’s new Ice Fang for now and head toward the stadium.
```python
for i in range(8):
    s=press("B")
    if not s.get("text"):
        s=wait(25)
        if not s.get("text"): break
if not s.get("text"):
    go(1030,1350)
    stick(0,-1,22)
    wait(65)
```

> The user bites with cold-infused fangs. This may also make the target flinch or leave it frozen.  
> Thorn forgot X-Scissor!  
> And it learned Ice Fang instead!  
> Make your way to Hammerlocke!  

### Turn 1944 · 10:48:50

I’ll ride west through Hammerlocke to meet Leon and Sonia near the stadium.
```python
press("PLUS")
wait(15)
go(23800,9280)
if screen().get("text"):
    scene()
```

### Turn 1945 · 10:48:56

I’ll steer onto the main street and follow it west.
```python
stick(-1,-0.45,35)
walk("west",6500)
scene(1800)
```

### Turn 1946 · 10:49:03

I’ll ride left under the arch and watch for the story event.
```python
pad([[3,[-1,0],"B"],[170,[-1,0]]])
scene(2400)
```

### Turn 1947 · 10:49:15

I’ll follow the road downhill past the stairs toward the central plaza.
```python
pad([[23,[-1,-0.7]],[135,[-1,0]]])
scene(2400)
```

### Turn 1948 · 10:49:24

I’ll use the map’s Next Destination shortcut to fly directly to central Hammerlocke.
```python
press("X")
wait(16)
press("PLUS")
wait(65)
press("Y")
s=wait(30)
if "Go There" in str(s.get("text")):
    press("A")
    wait(15)
    pick("Yes")
    wait(150)
```

> Make your way to Hammerlocke!  

### Turn 1949 · 10:49:49

I’ll turn right from the Center and ride north through the stadium arch.
```python
pad([[26,[1,-0.2]],[90,[0,1]]])
scene(3000)
```

> Well, if it isn’t Ace.  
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

### Turn 1950 · 10:50:43

I’ll tell Hop we’ll help and hear what Leon wants us to do next.
```python
pick("Yeah, we’ll help!")
scene(3000)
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
> Ace? Raihan’s a tough nut to crack!  

### Turn 1951 · 10:51:32

I’ll finish Hop’s send-off and put Spark beside Echo for the first double battle against Pelipper and Sliggoo.
```python
r=scene(1400)
if not screen().get("text"):
    swap("Dash","Spark")
```

> Continue your Gym Challenge by heading to Hammerlocke Stadium!  
> Which Pokémon do you want to swap with?  

### Turn 1952 · 10:51:56

I’ll walk straight across the bridge and into Hammerlocke Stadium.
```python
stick(0,1,180)
wait(65)
scene(900)
```

> Hey, this is the final Gym!  

### Turn 1953 · 10:52:10

I’ll approach the Gym attendant ahead and register for Raihan’s mission.
```python
go(1640,2430)
press("A")
scene(900)
```

> Hey, Ace! Show us what you can do!  

### Turn 1954 · 10:52:24

I’ll head to the attendant standing directly in front of the bright stadium entrance.
```python
go(1480,1280,talk=True)
scene(900)
```

> Hey, Ace! Show us what you can do!  

### Turn 1955 · 10:52:35

I’ll step closer, speak to the attendant, and accept the Gym Challenge.
```python
stick(0,1,13)
press("A")
scene(900)
if "Yes" in str(screen().get("text")):
    pick("Yes")
    scene(3000)
```

> The long Gym Challenge is nearing its end, I see.  
> leader, the dragon user Raihan?  
> Maybe another time...  

### Turn 1956 · 10:52:44

I’ll confirm we’re ready and follow the attendant to Raihan’s Gym mission.
```python
pick("You bet I am!")
for i in range(3):
    r=scene(3000)
    if r.get("outcome")!="quiet": break
    wait(60)
```

> leader, the dragon user Raihan?  
> Maybe another time...  
> change into your uniform.  
> victories. I feel your determination.  
> Now, head to where all the Gym Trainers await...  
> No, not the stadium, but the vault!  

### Turn 1957 · 10:53:08

I’ll listen to Raihan’s instructions and get ready for the first Vault battle.
```python
scene(3000)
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

### Turn 1958 · 10:53:44

I’ll have Echo ready Meteor Mash against Sliggoo’s weaker physical defense.
```python
battle_wait()
move("Meteor Mash")
```

> You are challenged by Gym Trainer Sebastian!  
> Gym Trainer Sebastian sent out Pelipper and Sliggoo!  
> Go! Echo and Spark!  
> It started to rain!  

### Turn 1959 · 10:54:11

I’ll confirm Sliggoo for Echo and select Spark’s Electric attack for Pelipper’s quadruple weakness.
```python
press("A")
move("Spark")
```

### Turn 1960 · 10:54:21

I’ll target Pelipper on the right and see how both attacks land.
```python
press("RIGHT")
press("A")
r=battle_wait()
if r.get("outcome")=="commands":
    move("Aura Sphere")
```

> Spark used Spark!  
> It’s super effective!  
> The opposing Pelipper fainted!  
> Your Pokémon gained Exp. Points!  
> Echo used Meteor Mash!  
> The opposing Sliggoo fainted!  
> You defeated Gym Trainer Sebastian!  
> Doubles... There’s a lot to think about with them.  
> It makes them difficult, but fun, too!  
> You got 4,320 for winning!  

### Turn 1961 · 10:55:08

I’ll finish the post-battle dialogue and bring in fire-resistant Dash for the next trainer’s sun team.
```python
scene(1500)
if not screen().get("text"):
    swap("Echo","Dash")
```

> Time to face the second Trainer!  
> Come on, Camilla!  
> Defeat the Gym Trainers at the vault!  
> Which Pokémon do you want to swap with?  

### Turn 1962 · 10:55:45

I’ll check the team and supplies before deciding how to handle Turtonator’s sun-boosted Shell Trap.
```python
strategy_time("Camilla sun double next, consider teaching Snarl to Dash and Spark to reduce both opposing special attacks, avoid Shell Trap, use X Sp Def. Raihan needs new plan since Spark cannot learn Ice Fang, only Thorn can.")
```

### Turn 1963 · 10:55:48

I’ll pause in the Vault to review our options before challenging Camilla.
```python
wait(15)
```

### Turn 1964 · 10:55:56

I’ll open the Bag to teach Spark Snarl, which can weaken both opponents without triggering Shell Trap.
```python
press("X")
s=wait(15)
if s.get("cursor",["",0])[1]<750:
    press("RIGHT")
press("A")
s=wait(35)
if "TM67" in str(s.get("text")):
    s=press("UP")
if "TM85" in str(s.get("text")):
    press("A")
    pick("Use this item")
    pick("Spark")
```

> Defeat the Gym Trainers at the vault!  
> The user bites with cold-infused fangs. This may also make the target flinch or leave it frozen.  
> The user yells as if it’s ranting about something, which lowers the Sp. Atk stats of opposing Pokémon.  
> Which Pokémon will you use it on?  
> You booted up the TM.  

### Turn 1965 · 10:56:12

I’ll replace Nuzzle with Snarl, keeping Charm and Crunch for later battles.
```python
press("A")
press("A")
s=wait(18)
if "Nuzzle" in str(s.get("text")):
    pick("Nuzzle")
    s=wait(12)
    if "forget Nuzzle" in str(s.get("text")):
        pick("Yes")
        wait(70)
        for i in range(7):
            s=press("B")
            if not s.get("text"):
                s=wait(25)
                if not s.get("text"): break
```

> The user yells as if it’s ranting about something, which lowers the Sp. Atk stats of opposing Pokémon.  
> You booted up the TM.  
> The user throws an electrically charged tackle at the target. This may also leave the target with paralysis.  

### Turn 1966 · 10:56:21

I’ll select the third move, Nuzzle, and verify the prompt before confirming.
```python
press("DOWN")
press("DOWN")
s=press("A")
if "forget Nuzzle" in str(s.get("text")):
    pick("Yes")
    wait(85)
    for i in range(7):
        s=press("B")
        if not s.get("text"):
            s=wait(25)
            if not s.get("text"): break
```

> The user throws an electrically charged tackle at the target. This may also leave the target with paralysis.  
> The user gazes at the target rather charmingly, making it less wary. This harshly lowers the target’s Attack stat.  
> The user attacks by nuzzling its electrified cheeks against the target. This also leaves the target with paralysis.  
> and learn Snarl?  
> The user yells as if it’s ranting about something, which lowers the Sp. Atk stats of opposing Pokémon.  
> Spark forgot Nuzzle!  
> And it learned Snarl instead!  
> Defeat the Gym Trainers at the vault!  

### Turn 1967 · 10:56:44

I’ll challenge Camilla and check her opening pair before committing to an attack.
```python
stick(0,1,16)
press("A")
scene(1200)
if screen().get("pos",[1])[0]==0:
    battle_wait()
```

> what role each of your opponent’s Pokémon play.  
> You are challenged by Gym Trainer Camilla!  
> Gym Trainer Camilla sent out Ninetales and Turtonator!  
> Go! Dash and Spark!  
> The sunlight turned harsh!  

### Turn 1968 · 10:57:12

I’ll use the harsh sunlight to power up Dash’s Pyro Ball against Ninetales despite its Fire resistance.
```python
move("Pyro Ball")
```

### Turn 1969 · 10:57:19

I’ll target Ninetales on the right and have Spark use Snarl to weaken both opponents.
```python
press("RIGHT")
press("A")
move("Snarl")
```

### Turn 1970 · 10:57:34

I’ll confirm Snarl and check the damage and Special Attack drops before our next turn.
```python
press("A")
battle_wait()
```

> The opposing Turtonator set a shell trap!  
> Dash used Pyro Ball!  
> It’s not very effective...  
> Spark used Snarl!  
> The opposing Turtonator’s Sp. Atk fell!  
> The opposing Ninetales fainted!  
> Your Pokémon gained Exp. Points!  
> Spark grew to Lv. 49!  
> Echo grew to Lv. 50!  
> Oak grew to Lv. 47!  
> The opposing Turtonator used Shell Trap!  
> The opposing Turtonator’s shell trap didn’t work!  

### Turn 1971 · 10:58:36

I’ll boost Dash’s Attack while Spark keeps chipping away with Snarl, avoiding Shell Trap until we can finish Turtonator.
```python
use_item("X Attack","Dash")
```

> A medicine that can be used to revive a single Pokémon that has fainted. It also restores half of the Pokémon’s max HP.  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> A spray-type medicine for treating poisoning. It can be used to lift the effects of being poisoned from a single Pokémon.  
> A spray-type medicine for treating burns. It can be used to heal a single Pokémon suffering from a burn.  
> A spray-type medicine for treating wounds. It can be used to restore 120 HP to a single Pokémon.  
> A spray-type medicine for treating paralysis. It can be used to free a single Pokémon that has been paralyzed.  
> A spray-type medicine to wake the sleeping. It can be used to rouse a single Pokémon from the clutches of sleep.  
> A spray-type medicine that is broadly effective. It can be used to heal all the status conditions of a single Pokémon.  
> A device for catching wild Pokémon. It’s thrown like a ball at a Pokémon, comfortably encapsulating its target.  
> An item that sharply boosts the Attack stat of a Pokémon during a battle. It wears off once the Pokémon is withdrawn.  
> Which Pokémon will you use it on?  

### Turn 1972 · 10:59:03

I’ll have Spark use Snarl again to lower Turtonator’s Special Attack without setting off its trap.
```python
move("Snarl")
```

### Turn 1973 · 10:59:12

I’ll confirm Snarl and have Dash use Bounce next so Spark can weaken Turtonator again before Dash lands.
```python
press("A")
r=battle_wait()
if r.get("outcome")=="commands":
    move("Bounce")
```

> You used an X Attack.  
> Dash’s Attack rose sharply!  
> Spark used Snarl!  
> The opposing Turtonator’s Sp. Atk fell!  
> The opposing Turtonator used Rock Tomb!  
> It’s super effective!  
> Dash’s Speed fell!  

### Turn 1974 · 10:59:51

Rock Tomb made Dash slower than Spark, so I’ll switch to Double Kick to finish Turtonator immediately after Snarl.
```python
press("B")
move("Double Kick")
```

### Turn 1975 · 10:59:58

I’ll lock in Double Kick and have Spark use Snarl first.
```python
press("A")
move("Snarl")
```

### Turn 1976 · 11:00:09

I’ll resolve the turn and heal Dash with a Super Potion if we win.
```python
press("A")
r=battle_wait()
if r.get("outcome")=="field":
    wait(50)
    scene(1200)
    if not screen().get("text"):
        use_item("Super Potion","Dash")
```

> Spark used Snarl!  
> The opposing Turtonator’s Sp. Atk fell!  
> Dash used Double Kick!  
> The Pokémon was hit 2 times!  
> The opposing Turtonator fainted!  
> Your Pokémon gained Exp. Points!  
> Clay grew to Lv. 48!  
> You defeated Gym Trainer Camilla!  
> You got 4,320 for winning!  
> have were well-earned!  
> You’ve made it to the third and last Trainer!  
> Your moment to shine, Aria!  
> Defeat the Gym Trainers at the vault!  
> The user yells as if it’s ranting about something, which lowers the Sp. Atk stats of opposing Pokémon.  
> A very large and rare mushroom. It’s popular with a certain class of collectors.  
> A compact device that automatically collects and records advice when a Trainer is out on an adventure.  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> Which Pokémon will you use it on?  

### Turn 1977 · 11:01:32

I’ll challenge Aria and prepare Pyro Ball if she leads with Abomasnow.
```python
stick(0,1,16)
press("A")
scene(1200)
if screen().get("pos",[1])[0]==0:
    battle_wait()
    if "Abomasnow" in str(screen().get("text")):
        move("Pyro Ball")
```

> support the other?  
> Let me see what your strategy is!  
> You are challenged by Gym Trainer Aria!  
> Gym Trainer Aria sent out Abomasnow and Hakamo-o!  
> Go! Dash and Spark!  
> It started to hail!  

### Turn 1978 · 11:02:12

I’ll switch to Flame Charge for its perfect accuracy against Abomasnow’s quadruple Fire weakness.
```python
press("B")
move("Flame Charge")
```

### Turn 1979 · 11:02:23

I’ll send Flame Charge into Abomasnow and use Charm to halve Hakamo-o’s Attack.
```python
press("RIGHT")
press("A")
move("Charm")
```

### Turn 1980 · 11:02:37

I’ll confirm Charm on Hakamo-o and follow up with super-effective Bounce if Abomasnow goes down.
```python
press("A")
r=battle_wait()
if r.get("outcome")=="commands" and "Abomasnow" not in str(r.get("state",{}).get("text")):
    move("Bounce")
```

> Dash used Flame Charge!  
> It’s super effective!  
> Dash’s Speed rose!  
> The opposing Abomasnow fainted!  
> Your Pokémon gained Exp. Points!  
> Spark used Charm!  
> The opposing Hakamo-o’s Attack harshly fell!  
> The opposing Hakamo-o used Noble Roar!  
> Dash’s Attack fell!  

### Turn 1981 · 11:03:51

I’ll have Dash use Bounce for super-effective damage against Hakamo-o.
```python
move("Bounce")
```

### Turn 1982 · 11:03:58

I’ll confirm Hakamo-o as Dash’s target and have Spark use Crunch for extra damage.
```python
press("A")
move("Crunch")
```

### Turn 1983 · 11:04:10

I’ll confirm Crunch and repeat it while Dash comes down from Bounce.
```python
press("A")
for i in range(3):
    b=battle_wait()
    if b["outcome"]!="quiet": break
s=screen()
if s.get("cursor",[""])[0]=="Fight":
    move("Crunch")
```

> Dash used Bounce!  
> Dash sprang up!  
> Spark used Crunch!  
> It’s not very effective...  
> The opposing Hakamo-o used Brick Break!  
> Dash avoided the attack!  
> Dash is buffeted by the hail!  
> Spark is buffeted by the hail!  

### Turn 1984 · 11:04:42

I’ll confirm Crunch, then follow the post-battle dialogue if Hakamo-o falls.
```python
press("A")
for i in range(3):
    b=battle_wait()
    if b["outcome"]!="quiet": break
if b["outcome"]=="commands":
    move("Double Kick")
else:
    scene()
```

> Dash used Bounce!  
> It’s super effective!  
> The opposing Hakamo-o fainted!  
> Your Pokémon gained Exp. Points!  
> Dash grew to Lv. 52!  
> You defeated Gym Trainer Aria!  
> just brings out their strength even more!  
> You got 4,320 for winning!  
> You’ve completed my Gym mission!  
> Come on. Time to head to the Gym Stadium.  
> You’ve earned the right to face me yourself!  

### Strategy time · 11:09:40

Aria is down, and our three-and-a-half-hour lead gives us room to prioritize a deathless Raihan battle. I’ll lead with Oak and Echo, checking whether Oak can boost Echo’s special attack before committing to Dynamax, with a coordinated attack on Gigalith as the fallback.
```python
plan_write("20:46:05 vs Opus 24:14:56 Circhester 5 badges 4 losses. Us 7 badges ONE LOSS Tide Gastrodon permanently boxed NEVER USE. Champion first then minimize real + command game time + 1h/death. Fast text Skip Movies ON Switch autosave ON Battle Effects ON mandatory. Hammerlocke Gym Mission all three doubles won (Aria last). Next heal Dash and Spark with Super Potions if needed, swap Oak first and Echo second for Raihan. Stadium x1481 z3631 registration x1480 z1170, proceed north. Hammerlocke central Center x18946 z12581 east Center x29975 z8887. X PLUS Y map objective A Yes fly. After Raihan badge check story toward Wyndon via Hammerlocke train Route10. Restock X items at Motostoke lower Center x29900 z17315 right vendor before endgame.\nParty HP/Atk/Def/SpA/SpD/Spe before Aria: Dash Cinderace now52 Blaze Charcoal Dmax3 161/~151/97/84/92/141 Double Kick Flame Charge Pyro Ball 4/5 Bounce. Spark Boltund49 Strong Jaw 132/120/83/107/73/130 Spark Charm Snarl Crunch (CANNOT learn Ice Fang). Echo Lucario50 Inner Focus 136/135/89/128/97/110 Meteor Mash 9/10 Aura Sphere Bone Rush Swords Dance. Clay Golurk48 Klutz 146/135/77/60/95/63 Dig Mega Punch Phantom Force Heavy Slam. Oak Shiftry47 Chlorophyll 153/114/74/94/78/104 Leaf Blade Razor Leaf Astonish Growth. Thorn Drapion44 Battle Armor 129/93/110/70/85/90 Ice Fang Cross Poison Knock Off Night Slash. ₽98424 3 Super 17 Hyper 11 Full Heal 10 Dolls 2 X Attack 4 X Defense 3 X Sp Atk 2 X Sp Def. Route7 grass x5912 z1899 wild Perrserker Liepard Thievul rush into Echo Aura Sphere OHKO for safe training if needed, flee Galvantula.\nRaihan doubles Gigalith46 Sand Stream Rock Blast Sand Tomb Stealth Rock possibly Body Press + Flygon47 Breaking Swipe Crunch Thunder Punch Sandstorm then Sandaconda46 Glare Protect Fire Fang Earth Power then GMax Duraludon48 Dragon Steel Fighting Rock physical. Lead Oak LEFT Echo RIGHT full HP. Turn1 first Oak's command Bag Battle Items X Sp. Atk try targeting ECHO manually (avoid use_item if won't handle doubles). If works Echo Dynamax Max Knuckle special Aura Sphere into Gigalith OHKO even in sand, +1 Attack team. Turn2 +2 SpA Max Knuckle into Sandaconda with Oak Leaf Blade (Protect possible), leave Flygon alive, then +2 Max Knuckle into GMax Duraludon likely OHKO low SpD, finish Flygon. Breaking Swipe only lowers physical Attack. If X item cannot target Echo cancel and instead turn1 Oak Leaf Blade AND Echo Max Knuckle (Aura Sphere) into Gigalith combined KO, +1 Attack team. Turn2 double target Sandaconda with Leaf Blade and Max Steelspike (Meteor Mash) for Defense boost, watch Protect. Keep Echo healthy for Duraludon special Max Knuckle/Aura Sphere, +0 SpA may need 2 hits, consider switch Oak out if in danger vs GMax. Adapt to actual results. Avoid any sacrifice. In doubles move selects then target arrows inspect cursor x570 upper left x1020 upper right y368 A confirm then second move target A battle_wait. Repeat battle_wait if quiet. End block with move/max_move. Switch announcement A pick Switch Pokémon wait25 pick name pick Swap Pokémon battle_wait; A B battle_wait stay.")
```

### Turn 1985 · 11:09:44

I’ll heal our reserves and put Oak and Echo in the lead for Raihan.
```python
use_item("Super Potion",["Dash","Spark"])
swap("Oak","Dash")
swap("Echo","Spark")
```

> Challenge the Gym Leader at Hammerlocke Stadium!  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> Which Pokémon will you use it on?  
> Which Pokémon do you want to swap with?  

### Turn 1986 · 11:10:58

I’ll walk through the tunnel and challenge Raihan for our eighth Badge.
```python
stick(0,1,180)
scene()
```

> Finally, a challenger made it!  
> I’ve been waiting for someone to battle...  
> Though I’ve got to admit I didn’t think it’d be you!  
> Pokémon Trainer that Leon saw promise in.  
> And you aim to defeat Leon...  
> have to show you!  
> weather. He also seeks two-on-two battles!  
> a foe like him!  

### Turn 1987 · 11:11:31

I’ll check Raihan’s leads and open the Bag to see how X items work in this double battle.
```python
for i in range(3):
    b=battle_wait()
    if b["outcome"]!="quiet": break
if b["outcome"]=="commands":
    pick("Bag")
    wait(22)
```

> You are challenged by Gym Leader Raihan!  
> Gym Leader Raihan sent out Gigalith and Flygon!  
> Go! Oak and Echo!  
> A sandstorm kicked up!  
> Let the winds blow!  
> Stream forward, Sandstorm!  
> A medicine that can be used to revive a single Pokémon that has fainted. It also restores half of the Pokémon’s max HP.  

### Turn 1988 · 11:12:09

I’ll inspect the X Sp. Atk entry for a target choice.
```python
press("RIGHT")
s=press("RIGHT")
if any(t[0]=="X Sp. Atk" for t in s.get("text",[])):
    pick("X Sp. Atk")
```

> A medicine that can be used to revive a single Pokémon that has fainted. It also restores half of the Pokémon’s max HP.  
> A device for catching wild Pokémon. It’s thrown like a ball at a Pokémon, comfortably encapsulating its target.  
> An item that sharply boosts the Attack stat of a Pokémon during a battle. It wears off once the Pokémon is withdrawn.  

### Turn 1989 · 11:12:18

I’ll avoid risking an X item on the wrong Pokémon and have Oak use Leaf Blade on Gigalith.
```python
press("B")
wait(22)
move("Leaf Blade")
```

> An item that sharply boosts the Attack stat of a Pokémon during a battle. It wears off once the Pokémon is withdrawn.  

### Turn 1990 · 11:12:31

I’ll target Gigalith with Leaf Blade and Dynamax Echo for Max Steelspike to raise both allies’ Defense.
```python
press("RIGHT")
press("A")
max_move("Meteor Mash")
```

### Turn 1991 · 11:12:47

I’ll direct Max Steelspike at Gigalith and watch how Raihan responds.
```python
press("RIGHT")
press("A")
for i in range(4):
    b=battle_wait()
    if b["outcome"]!="quiet": break
```

> The opposing Flygon used Breaking Swipe!  
> It’s not very effective on Echo.  
> Oak’s Attack fell!  
> Echo’s Attack fell!  
> Echo used Max Steelspike!  
> It’s super effective!  
> Oak’s Defense rose!  
> Echo’s Defense rose!  
> Oak used Leaf Blade!  
> The opposing Gigalith fainted!  
> Your Pokémon gained Exp. Points!  
> Thorn grew to Lv. 45!  
> Oak is buffeted by the sandstorm!  
> Gym Leader Raihan sent out Sandaconda!  

### Turn 1992 · 11:14:14

I’ll have Oak use Leaf Blade on Sandaconda while Echo prepares to offset Breaking Swipe with Max Knuckle.
```python
move("Leaf Blade")
```

### Turn 1993 · 11:14:22

I’ll confirm Sandaconda and use Echo’s special Max Knuckle, which isn’t weakened by Flygon’s Attack drops.
```python
press("A")
max_move("Aura Sphere",2)
```

### Turn 1994 · 11:14:35

I’ll aim Max Knuckle at Sandaconda to try to eliminate it before it can attack.
```python
press("RIGHT")
press("A")
for i in range(4):
    b=battle_wait()
    if b["outcome"]!="quiet": break
```

> The opposing Flygon used Breaking Swipe!  
> It’s not very effective on Echo.  
> Oak’s Attack fell!  
> Echo’s Attack fell!  
> Echo used Max Knuckle!  
> Oak’s Attack rose!  
> Echo’s Attack rose!  
> Oak used Leaf Blade!  
> It’s super effective!  
> The opposing Sandaconda fainted!  
> Your Pokémon gained Exp. Points!  
> Spark grew to Lv. 50!  
> Oak is buffeted by the sandstorm!  
> Gym Leader Raihan sent out Duraludon!  

### Turn 1995 · 11:15:40

I’ll switch Oak out for Thorn, whose Battle Armor prevents critical hits and whose Ice Fang threatens Flygon.
```python
pick("Pokémon")
wait(25)
pick("Thorn")
pick("Swap Pokémon")
wait(25)
```

> Boosts the Pokémon’s Speed stat in harsh sunlight.  
> The Pokémon’s intensely focused, and that protects the Pokémon from flinching.  
> The Pokémon’s strong jaw boosts the power of its biting moves.  
> The Pokémon can’t use any held items.  
> Powers up Fire-type moves when the Pokémon’s HP is low.  
> Hard armor protects the Pokémon from critical hits.  

### Turn 1996 · 11:15:59

I’ll use Echo’s final Max Knuckle against Duraludon’s low Special Defense.
```python
max_move("Aura Sphere",2)
```

### Turn 1997 · 11:16:07

I’ll confirm Duraludon as the target and check both allies’ health after the exchange.
```python
press("A")
for i in range(7):
    b=battle_wait()
    if b["outcome"]!="quiet": break
```

> Oak, come back!  
> Bring the storm!  
> My partner will send everyone in the stadium flying!  
> The opposing Flygon used Thunder Punch!  
> Echo used Max Knuckle!  
> It’s super effective!  
> Thorn’s Attack rose!  
> Echo’s Attack rose!  
> The opposing Duraludon fainted!  
> Your Pokémon gained Exp. Points!  
> Echo grew to Lv. 51!  
> Oak grew to Lv. 48!  
> Thorn is buffeted by the sandstorm!  

### Turn 1998 · 11:17:42

Echo knocked out Gigantamax Duraludon in one hit, so I’ll have Thorn use Ice Fang against Flygon’s quadruple weakness.
```python
move("Ice Fang")
```

### Turn 1999 · 11:17:48

I’ll confirm Ice Fang and add Echo’s reliable Aura Sphere to finish Flygon.
```python
press("A")
move("Aura Sphere")
```

### Turn 2000 · 11:17:58

I’ll move the cursor left onto Flygon, confirm Aura Sphere, and follow the victory scene if we win.
```python
press("LEFT")
press("A")
for i in range(5):
    b=battle_wait()
    if b["outcome"]!="quiet": break
if b["outcome"]!="commands":
    scene()
```

> The opposing Flygon used Breaking Swipe!  
> It’s not very effective on Echo.  
> Thorn’s Attack fell!  
> Echo’s Attack fell!  
> Echo used Aura Sphere!  
> Thorn used Ice Fang!  
> It’s super effective!  
> The opposing Flygon fainted!  
> Your Pokémon gained Exp. Points!  
> You defeated Gym Leader Raihan!  
> I might have lost, but I still look good.  
> Maybe I should snap a quick selfie...  
> You got 7,680 for winning!  
> In the aftermath of the furious battle...  
> clears after a storm.  
> What can I possibly say?  
> Calling myself Leon’s rival?  
> who can’t even claim the title of Champion!  
> Overconfident in both myself and my team!  
> I’ll give you what you want, then.  
> The proof of your victory—the Dragon Badge!  

**Dragon Badge**

