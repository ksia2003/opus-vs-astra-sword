# GPT-6.3 Astra: after the Fairy Badge

### Turn 1331 · 07:28:56

We’ve earned the Fairy Badge without losing a teammate, so I’ll collect the remaining rewards and return to the lobby.  
```python
scene()
```

> You can now catch Pokémon of up to Lv. 45!  
> Take this TM with you, too.  
> A little bonus from this old lady.  
> The user steals the target’s HP with a kiss. The user’s HP is restored by over half of the damage taken by the target.  

### Turn 1332 · 07:29:09

I’ll accept the Fairy Uniform and finish Opal’s farewell.  
```python
scene()
```

> Lastly, here’s a little something for humoring me.  
> This might help add a little more pink to you!  
> time to step out of the spotlight.  
> You received a TM from Leader Opal, yes?  
> The next Gym waits for you in Circhester.  

### Strategy time · 07:29:58

Five Badges and no losses give us a comfortable lead, but Gordie’s Rock types call for a different approach than another Cinderace sweep. I’ll build up Oak, Tide, and Echo on the way to Circhester and prioritize a safe Water-type Dynamax finish.

```python
plan_write("Fairy Badge 13:11:00, now 13:12:55 vs Opus 17:41:06 Route 6 3 badges 4 losses. Us 5 Badges ZERO losses. Champion first, then minimize real+command game time +1h per death. No level caps. Fast text, Switch, autosave ON, Battle Effects ON mandatory. Catch limit 45. All previous plan completed. Opal beaten Dash X Sp Def X Attack Hyper Potion Pyro Ball Weezing Max Flare Togekiss Mawile Alcremie OHKOs. TM87 Draining Kiss Fairy Uniform. Team autohealed after Badge incl PP. Currently Ballonlea Stadium, exit south, accept Opal escort to Hammerlocke. Ballonlea Center x3940 z9332. Fly X PLUS, Bike PLUS B boost.\nTeam full HP/Atk/Def/SpA/SpD/Spe: Dash male Cinderace 41 Blaze Charcoal Dmax3 128/114/75/66/72/107 Double Kick Flame Charge Pyro Ball Quick Attack. Oak Shiftry 36 Chlorophyll 119/83/55/72/59/77 Leaf Blade Razor Leaf Astonish Growth; reminder Sucker Punch Extrasensory etc never Explosion. Spark Boltund 36 Strong Jaw 98/83/59/79/53/93 Spark Charm Nuzzle Crunch. Echo Lucario 35 Inner Focus 97/90/61/90/67/75 Metal Claw Aura Sphere Counter Quick Attack. Tide blue Gastrodon 34 Sticky Hold 122/74/57/75/56/35 Muddy Water Recover Water Pulse Ancient Power. Thorn Skorupi 34 81/40/70/34/50/48 evolves 40 declined Toxic. Box Riff Linoone 24 Pickup Flint Vesper Hazel Maple Earl Sinistea 35. ₽53340 Big Mushroom 13 Super 10 Hyper Potions 11 Poké Dolls 3 Antidotes 5 Burn Heals 4 Paralyze Heals 3 Awakenings 16 Poké 2 Premier 8 Great 6 X Attack 4 X Defense 3 X Sp Atk 2 X Sp Def. Motostoke lower Center x29900 z17315 right vendor X items; restock as needed esp X Defense and X Sp Atk. Buy Ultra Balls Full Heals if available. Heal liberally.\nNEXT Hammerlocke head east, Bede/Opal scene, Sonia/Leon, Hop battle Route 7 lead Dash Pyro Ball Trevenant, expect Heatmor (Tide), Snorlax, Boltund, Rillaboom. Consider X Defense and X Attack vs safe target. Heal Center. Route 7 east then north Route 8 ruins, Steamdrift Way to Circhester. Catch first eligible nickname when safe. Beware wild strong mons, guaranteed Poké Dolls. Avoid risky doubles incl sand Excadrill/Tyranitar on Route 8. Train Oak to 41+, Tide 42+, Echo 40+ using favorable wild battles and trainers. Consider TMs ground/steel, seek Earth Power or Dig, Steel STAB Iron Head or Flash Cannon for Echo. Circhester Rock Gym Gordie: detector puzzle pits. Barbaracle 40 Shell Smash dangerous, Oak lead Leaf Blade OHKO 4x ensure outspeed. Shuckle 40 weak but tricky Power Split/Rock Tomb, Stonjourner 41 high physical damage low SpDef, GMax Coalossal 42 Steam Engine 4x weak Water/Ground. Plan Tide vs Shuckle set up X Defense x2-3 X Sp Atk x2 heal then Dynamax Max Geyser sweep incl rain vs Coalossal; reassess if different order/Power Split. Check moves/risks, don't expose Dash to Rock. Controls repeat scene through gaps, battle_wait after quiet max_move, switch announcement A B battle_wait stay, A pick Switch Pokémon wait25 pick name pick Swap Pokémon battle_wait. Move ends block. Strategy time after badge.")
say("Five badges, five good stories. Hope the next stretch treats you kindly!")
```

### Turn 1333 · 07:30:01

I’ll leave Ballonlea Stadium and see if Opal offers to take us to Hammerlocke.  
```python
walk("south",2400)
scene()
```

> He was really strong!  
> I’ve got a few errands to run in Hammerlocke.  
> Care to join me for the journey?  
> you’ll need to get to Hammerlocke, too, after all.  

### Turn 1334 · 07:30:18

I’ll accept Opal’s invitation and travel with her to Hammerlocke.  
```python
pick("With pleasure!")
scene()
```

> you’ll need to get to Hammerlocke, too, after all.  
> They say two’s company, after all.  
> Return to Hammerlocke!  
> Hammerlocke—always such a dusty town.  

### Turn 1335 · 07:30:35

I’ll ride east across Hammerlocke toward the stadium and Route 7.  
```python
press("PLUS")
walk("east",13000)
scene()
```

> Squilili squililili!  

### Turn 1336 · 07:30:47

I’ll follow the road south around the corner, then turn east toward central Hammerlocke.  
```python
go(14900,12500)
```

### Turn 1337 · 07:30:54

I’ll ride southeast along the shops toward the stadium plaza.  
```python
go(21500,14600)
scene()
```

> Challenger status revoked?  
> Can you really afford to waste time like this?  

### Turn 1338 · 07:31:18

I’ll tell Bede I have time to listen and see what Opal has in mind for him.  
```python
pick("Of course!")
scene()
```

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

### Turn 1339 · 07:32:22

I’ll continue east through Hammerlocke toward Route 7.  
```python
walk("east",11000)
scene()
```

### Turn 1340 · 07:32:29

I’ll get back on the bike and ride east past the houses.  
```python
press("PLUS")
go(30500,12100)
scene()
```

### Turn 1341 · 07:32:40

I’ll follow the road northeast toward the stairs and Pokémon Center.  
```python
go(27300,9200)
scene()
```

> Heya! The Badge collecting going well?  
> The sword and shield...  
> Are you kidding me?!  
> What was that?!  
> Hammerlocke Stadium shook...  
> You mean, like where you can Dynamax?  

### Turn 1342 · 07:33:14

I’ll ask Sonia whether she’s detected a place where Pokémon can Dynamax.  
```python
pick("You mean, like where you can Dynamax?")
scene()
```

> when it’s possible to Dynamax!  
> You felt the shaking, right?  
> Seems Chairman Rose is testing something again.  
> right in the middle of Hammerlocke!  
> Is that so? I can make sure the chairman knows.  
> You’ll just get lost, Leon. I’m going, too!  
> quaking to the adults.  
> Head to Circhester and get that Gym Badge!  

### Turn 1343 · 07:33:48

I’ll hear what Hop has to say before heading out of town.  
```python
scene()
```

### Turn 1344 · 07:33:53

I’ll continue along the main road toward the east gate.  
```python
go(32000,9200)
scene()
```

### Turn 1345 · 07:33:58

I’ll follow the bend past the station to reach the eastern stretch of road.  
```python
go(29000,9250)
scene()
```

> First that forest, then that mad quiz...  
> I’ve been lost in every sense of the word!  
> Come with me to Route 7!  
> I could use a bit of competition to motivate me!  

### Turn 1346 · 07:34:13

I’ll follow Hop east to Route 7 with Dash leading the team.  
```python
walk("east",5700)
```

### Turn 1347 · 07:34:17

I’ll ride straight right through the eastern gate.  
```python
press("PLUS")
stick(1,0,180)
```

> Challenge the next Gym at Circhester Stadium!  

### Turn 1348 · 07:34:27

I’ll cross the bridge to meet Hop for our next battle.  
```python
stick(1,0,140)
scene()
battle_wait()
```

> All right, Ace!  
> enough to catch up to Lee...  
> No! Not just catch up! If I want to surpass him!  
> So I think you know what’s coming, mate...  
> Let me try out my latest in a battle against you!  
> You are challenged by Pokémon Trainer Hop!  
> Pokémon Trainer Hop sent out Trevenant!  
> I know you can do it!  
> can go with my latest and greatest team!  

### Turn 1349 · 07:35:03

I’ll use Pyro Ball to knock out Hop’s Trevenant before it can disrupt Dash.  
```python
move("Pyro Ball")
```

> Dash used Pyro Ball!  
> It’s super effective!  
> The way you battle...  
> You know, it kind of reminds me of Lee!  
> The opposing Trevenant fainted!  
> Your Pokémon gained Exp. Points!  
> Tide grew to Lv. 35!  
> Pokémon Trainer Hop is about to send out Snorlax.  

### Turn 1350 · 07:35:43

I’ll keep Dash in and use an X Attack to power up Double Kick against Snorlax.  
```python
press("A")
press("B")
battle_wait()
use_item("X Attack",None)
```

> Pokémon Trainer Hop is about to send out Snorlax.  
> Will you switch your Pokémon?  
> Pokémon Trainer Hop sent out Snorlax!  
> A medicine that can be used to revive a single Pokémon that has fainted. It also restores half of the Pokémon’s max HP.  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> A spray-type medicine for treating poisoning. It can be used to lift the effects of being poisoned from a single Pokémon.  
> A spray-type medicine for treating burns. It can be used to heal a single Pokémon suffering from a burn.  
> A spray-type medicine for treating wounds. It can be used to restore 120 HP to a single Pokémon.  
> A spray-type medicine for treating paralysis. It can be used to free a single Pokémon that has been paralyzed.  
> A spray-type medicine to wake the sleeping. It can be used to rouse a single Pokémon from the clutches of sleep.  
> A device for catching wild Pokémon. It’s thrown like a ball at a Pokémon, comfortably encapsulating its target.  
> An item that sharply boosts the Attack stat of a Pokémon during a battle. It wears off once the Pokémon is withdrawn.  
> You used an X Attack.  
> Dash’s Attack rose sharply!  
> The opposing Snorlax used Body Slam!  

### Turn 1351 · 07:36:32

I’ll use the boosted Double Kick to hit Snorlax’s Fighting weakness twice.  
```python
move("Double Kick")
```

> Dash used Double Kick!  
> It’s super effective!  
> The Pokémon was hit 2 times!  
> The opposing Snorlax used Body Slam!  

### Turn 1352 · 07:37:01

I’ll finish Snorlax with Flame Charge to give Dash a Speed boost for the next matchup.  
```python
move("Flame Charge")
```

> Pokémon Trainer Hop used a Hyper Potion!  
> The opposing Snorlax had its HP restored.  
> Dash used Flame Charge!  
> Dash’s Speed rose!  

### Turn 1353 · 07:37:23

Hop’s Hyper Potion kept Snorlax standing, but Double Kick should comfortably finish it now.  
```python
move("Double Kick")
```

> Dash used Double Kick!  
> It’s super effective!  
> The Pokémon was hit 1 time!  
> The opposing Snorlax fainted!  

### Turn 1354 · 07:37:40

I’ll check Hop’s next Pokémon before deciding whether to keep Dash in at 49 HP.  
```python
battle_wait()
```

> Your Pokémon gained Exp. Points!  
> Pokémon Trainer Hop is about to send out Boltund.  

### Turn 1355 · 07:37:51

I’ll keep Dash’s Attack and Speed boosts and restore his HP with a Hyper Potion before taking on Boltund.  
```python
press("A")
press("B")
battle_wait()
use_item("Hyper Potion","Dash")
```

> Pokémon Trainer Hop is about to send out Boltund.  
> Will you switch your Pokémon?  
> Pokémon Trainer Hop sent out Boltund!  
> An item that sharply boosts the Attack stat of a Pokémon during a battle. It wears off once the Pokémon is withdrawn.  
> A Berry to be consumed by Pokémon. If a Pokémon holds one, it can recover from paralysis on its own in battle.  
> A medicine that can be used to revive a single Pokémon that has fainted. It also restores half of the Pokémon’s max HP.  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> A spray-type medicine for treating poisoning. It can be used to lift the effects of being poisoned from a single Pokémon.  
> A spray-type medicine for treating burns. It can be used to heal a single Pokémon suffering from a burn.  
> A spray-type medicine for treating wounds. It can be used to restore 120 HP to a single Pokémon.  
> Which Pokémon will you use it on?  
> You used a Hyper Potion.  
> Dash had its HP restored.  
> The opposing Boltund used Crunch!  

### Turn 1356 · 07:38:37

I’ll use the more accurate Flame Charge now that Dash’s Attack is doubled.  
```python
move("Flame Charge")
```

> Dash used Flame Charge!  
> Dash’s Speed rose!  
> The opposing Boltund fainted!  
> Your Pokémon gained Exp. Points!  
> Dash grew to Lv. 42!  
> Echo grew to Lv. 36!  
> the move Bone Rush.  
> replaced with Bone Rush?  

### Turn 1357 · 07:39:14

I’ll have Echo learn Bone Rush in place of Counter for Ground coverage without needing to take a hit first.  
```python
pick("Forget an old move")
wait(30)
press("DOWN")
press("DOWN")
```

> replaced with Bone Rush?  
> The target is raked with steel claws. This may also raise the user’s Attack stat.  
> The user lets loose a blast of aura power from deep within its body at the target. This attack never misses.  
> A retaliation move that counters any physical attack, inflicting double the damage taken.  

### Turn 1358 · 07:39:27

I’ll confirm Counter as the move to forget and check Hop’s next choice.  
```python
press("A")
s=wait(25)
if any(t[0]=="Yes" for t in s.get("text",[])):
    pick("Yes")
battle_wait()
```

> A retaliation move that counters any physical attack, inflicting double the damage taken.  
> and learn Bone Rush?  
> Echo forgot Counter!  
> And it learned Bone Rush instead!  
> Pokémon Trainer Hop is about to send out Rillaboom.  

### Turn 1359 · 07:39:44

I’ll keep Dash in and use boosted Flame Charge against Rillaboom’s Fire weakness.  
```python
press("A")
press("B")
battle_wait()
move("Flame Charge")
```

> Pokémon Trainer Hop is about to send out Rillaboom.  
> Will you switch your Pokémon?  
> Pokémon Trainer Hop sent out Rillaboom!  
> Dash used Flame Charge!  
> It’s super effective!  
> Dash’s Speed rose!  
> The opposing Rillaboom fainted!  
> Your Pokémon gained Exp. Points!  
> Spark grew to Lv. 37!  
> Pokémon Trainer Hop is about to send out Heatmor.  

### Turn 1360 · 07:40:24

I’ll switch to Tide for the Fire resistance and use Water Pulse against Heatmor.  
```python
press("A")
pick("Switch Pokémon")
wait(25)
pick("Tide")
pick("Swap Pokémon")
s=battle_wait()
if s["outcome"]=="commands" and any(t[0]=="Tide" for t in s["state"]["text"]):
    move("Water Pulse")
```

> Pokémon Trainer Hop is about to send out Heatmor.  
> Will you switch your Pokémon?  
> Powers up Fire-type moves when the Pokémon’s HP is low.  
> Boosts the Pokémon’s Speed stat in harsh sunlight.  
> The Pokémon’s strong jaw boosts the power of its biting moves.  
> The Pokémon’s intensely focused, and that protects the Pokémon from flinching.  
> Items held by the Pokémon are stuck fast and cannot be removed by other Pokémon.  
> Dash, switch out!  
> these situations!  
> Pokémon Trainer Hop sent out Heatmor!  
> The opposing Heatmor used Slash!  
> Tide used Water Pulse!  
> It’s super effective!  
> A critical hit!  

### Turn 1361 · 07:41:18

I’ll use Water Pulse again to finish Heatmor and win the battle.  
```python
move("Water Pulse")
```

> The opposing Heatmor used Slash!  
> Tide used Water Pulse!  
> It’s super effective!  
> The opposing Heatmor fainted!  
> Your Pokémon gained Exp. Points!  
> Oak grew to Lv. 37!  
> You defeated Pokémon Trainer Hop!  
> get my own head straight as their Trainer...  
> You got 4,440 for winning!  

### Turn 1362 · 07:41:54

I’ll finish talking with Hop and check whether Dash and Tide need healing before we explore Route 7.  
```python
scene()
party()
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

### Turn 1363 · 07:42:20

Hop healed everyone, so I’ll head east and look for the turn north to Route 8.  
```python
go(7200,4100)
```

### Turn 1364 · 07:42:28

I’ll take on the Trainer who stopped us and check her lead Pokémon.  
```python
scene()
s=battle_wait()
if s["outcome"]=="commands" and any(t[0] in ["Ribombee","Vespiquen"] for t in s["state"]["text"]):
    move("Pyro Ball")
```

> my partner Pokémon!  
> You are challenged by Model Mila!  
> Model Mila sent out Ribombee!  
> I know you can do it!  
> Dash used Pyro Ball!  
> It’s super effective!  
> The opposing Ribombee fainted!  
> Your Pokémon gained Exp. Points!  
> Tide grew to Lv. 36!  
> Thorn grew to Lv. 35!  
> Model Mila is about to send out Vespiquen.  

### Turn 1365 · 07:43:24

I’ll keep Dash in and use Pyro Ball to get past Vespiquen’s high Defense.  
```python
press("A")
press("B")
battle_wait()
move("Pyro Ball")
```

> Model Mila is about to send out Vespiquen.  
> Will you switch your Pokémon?  
> Model Mila sent out Vespiquen!  
> The opposing Vespiquen is exerting its pressure!  
> Dash used Pyro Ball!  
> It’s super effective!  
> The opposing Vespiquen fainted!  
> Your Pokémon gained Exp. Points!  
> You defeated Model Mila!  
> off the appeal of your partner Pokémon.  
> You got 4,320 for winning!  

### Turn 1366 · 07:44:07

I’ll head north along the path toward the stone arch and watch for our first Route 7 encounter.  
```python
go(5540,950)
```

### Turn 1367 · 07:44:35

I’ll weaken our Route 7 encounter with Flame Charge before trying to catch it.  
```python
move("Flame Charge")
```

> The wild Liepard used Sucker Punch!  
> Dash used Flame Charge!  
> A critical hit!  
> Dash’s Speed rose!  

### Turn 1368 · 07:44:55

Liepard barely survived that critical hit, so I’ll throw a Great Ball now.  
```python
press("X")
press("A")
battle_wait()
```

> A good, high-performance Poké Ball that provides a higher success rate for catching Pokémon than a standard Poké Ball.  
> You used a Great Ball.  

### Turn 1369 · 07:46:04

I’ll advance to Liepard’s nickname prompt and name him Onyx.
Liepard is caught, so I’ll nickname him Onyx and send him to the Box.

```python
advance()
wait(90)
advance()
```

> Your Pokémon gained Exp. Points!  

### Turn 1370 · 07:46:13

I’ll finish the experience and Pokédex screens to reach the naming choice.
```python
press("A")
scene(450)
```

> Don’t be fooled by its gorgeous fur and elegant figure. This is a moody and vicious Pokémon.  

### Turn 1371 · 07:46:34

I’ll name Liepard Onyx and keep the current party together.
```python
press("A")
wait(45)
pick("Yes")
wait(35)
type_name("Onyx")
wait(45)
pick("Send to a Box")
```

> Don’t be fooled by its gorgeous fur and elegant figure. This is a moody and vicious Pokémon.  
> Where do you want to send Onyx to?  
> Onyx has been sent to a Box!  

### Turn 1372 · 07:46:56

I’ll heal Dash and head north toward Route 8.
```python
wait(75)
use_item("Super Potion","Dash")
go(5540,950)
```

> Onyx has been sent to a Box!  

### Turn 1373 · 07:47:04

I’ll dismiss the Box confirmation, then heal Dash and ride north.
```python
press("A")
wait(95)
use_item("Super Potion","Dash")
go(5540,950)
```

> Onyx has been sent to a Box!  
> Challenge the next Gym at Circhester Stadium!  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> Which Pokémon will you use it on?  

### Turn 1374 · 07:47:27

I’ll follow the dirt path toward the stone arch, keeping clear of the grass.
```python
walk_path([[5200,2420],[5530,1620],[6920,1250]])
```

> You encountered a wild Perrserker!  

### Turn 1375 · 07:47:31

I’ll use Pyro Ball against Perrserker for some useful team experience.
```python
move("Pyro Ball")
```

> I know you can do it!  

### Turn 1376 · 07:47:35

I’ll select Pyro Ball once the battle menu is ready.
```python
battle_wait()
move("Pyro Ball")
```

> Dash used Pyro Ball!  
> It’s super effective!  
> The wild Perrserker fainted!  
> Your Pokémon gained Exp. Points!  
> Dash grew to Lv. 43!  
> Echo grew to Lv. 37!  

### Turn 1377 · 07:48:40

I’ll follow the path north and check whether the trainer by the arch challenges us.
```python
walk_path([[5100,2430],[5390,1500],[6760,1250]])
scene(400)
```

> You encountered a wild Perrserker!  
> I know you can do it!  

### Turn 1378 · 07:48:44

I’ll run from this second Perrserker to conserve Pyro Ball and move north immediately.
```python
pick("Run")
battle_wait()
walk_path([[5100,2430],[5390,1500],[6760,1250]])
```

> You got away safely!  

### Turn 1379 · 07:48:56

I’ll take on the trainer who spotted us and check his lead.
```python
scene(750)
battle_wait()
```

> the same...anytime, anywhere.  
> You are challenged by Cabbie Bruce!  
> Cabbie Bruce sent out Corvisquire!  
> I know you can do it!  

### Turn 1380 · 07:49:15

I’ll use Flame Charge to damage Corvisquire while saving our last Pyro Ball.
```python
move("Flame Charge")
```

> Dash used Flame Charge!  
> A critical hit!  
> Dash’s Speed rose!  
> The opposing Corvisquire fainted!  
> Your Pokémon gained Exp. Points!  
> Spark grew to Lv. 38!  
> Cabbie Bruce is about to send out Rufflet.  

### Turn 1381 · 07:49:44

I’ll switch to Spark and use his namesake Electric attack against Rufflet.
```python
press("A")
pick("Switch Pokémon")
wait(25)
pick("Spark")
pick("Swap Pokémon")
battle_wait()
move("Spark")
```

> Cabbie Bruce is about to send out Rufflet.  
> Will you switch your Pokémon?  
> Powers up Fire-type moves when the Pokémon’s HP is low.  
> Boosts the Pokémon’s Speed stat in harsh sunlight.  
> The Pokémon’s strong jaw boosts the power of its biting moves.  
> Dash, switch out!  
> Cabbie Bruce sent out Rufflet!  
> Spark used Spark!  
> It’s super effective!  
> The opposing Rufflet fainted!  
> Your Pokémon gained Exp. Points!  
> You defeated Cabbie Bruce!  
> loneliness seem to follow...  
> You got 4,320 for winning!  

### Turn 1382 · 07:50:34

I’ll head northeast through the arch into the ruins.
```python
walk_path([[5360,1680],[6500,1000],[6680,-700]])
```

### Turn 1383 · 07:50:38

I’ll line up with the arch by hand and run straight through it.
```python
stick(1,1,32)
stick(0,1,135)
```

> Challenge the next Gym at Circhester Stadium!  

### Turn 1384 · 07:50:50

I’ll put Tide in front for the ruins’ Rock and Ground types, then check the nearby item.
```python
swap("Dash","Tide")
approach(70,talk=True)
advance()
```

> Challenge the next Gym at Circhester Stadium!  
> Which Pokémon do you want to swap with?  

### Turn 1385 · 07:51:14

I’ll leave the item beyond the wall and take the west turn toward the first ladder.
```python
walk_path([[3870,9470],[3000,9470]])
```

### Turn 1386 · 07:51:18

I’ll go west down the stairs to see where the lower path leads.
```python
stick(0,-1,8)
stick(-1,0,77)
```

### Turn 1387 · 07:51:25

I’ll head north toward the wild Golett for our Route 8 encounter.
```python
stick(0.24,1,54)
battle_wait()
```

> You encountered a wild Golett!  
> I know you can do it!  

### Turn 1388 · 07:51:41

I’ll try a Great Ball at full health rather than risk knocking Golett out with Water Pulse.
```python
press("X")
press("A")
battle_wait()
```

> A good, high-performance Poké Ball that provides a higher success rate for catching Pokémon than a standard Poké Ball.  
> You used a Great Ball.  
> The Pokémon broke free!  
> The wild Golett used Mega Punch!  

### Turn 1389 · 07:51:59

I’ll use Water Pulse once to improve our catching odds, accepting the risk of a knockout.
```python
move("Water Pulse")
```

> Tide used Water Pulse!  
> It’s super effective!  
> The wild Golett became confused!  
> The wild Golett is confused!  

### Turn 1390 · 07:52:24

I’ll throw another Great Ball if Golett survives confusion and Tide can safely take another hit.
```python
s=battle_wait()["state"]
if s.get("hp_bar_percent",{}).get("own",0)>52 and s.get("cursor",[""])[0]=="Fight":
    press("X")
    press("A")
    battle_wait()
```

> The wild Golett used Heavy Slam!  
> It’s not very effective...  
> A good, high-performance Poké Ball that provides a higher success rate for catching Pokémon than a standard Poké Ball.  
> You used a Great Ball.  

### Turn 1391 · 07:52:43

I’ll check whether the ball held and advance through any experience gains.
```python
battle_wait()
```

> Golett was caught!  
> Your Pokémon gained Exp. Points!  
> They were sculpted from clay in ancient times. No one knows why, but some of them are driven to continually line up boulders.  

### Turn 1392 · 07:53:04

I’ll nickname Golett Clay, keep it in reserve, and heal Tide before we continue.
```python
press("A")
wait(45)
pick("Yes")
wait(30)
type_name("Clay")
wait(30)
pick("Send to a Box")
press("A")
wait(95)
use_item("Super Potion","Tide")
```

> They were sculpted from clay in ancient times. No one knows why, but some of them are driven to continually line up boulders.  
> Where do you want to send Clay to?  
> Clay has been sent to a Box!  
> Challenge the next Gym at Circhester Stadium!  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> Which Pokémon will you use it on?  
> You encountered a wild Gurdurr!  
> I know you can do it!  

### Turn 1393 · 07:53:58

I’ll use a Poké Doll to escape Gurdurr safely and head for the ladder.
```python
battle_wait()
use_item("Poké Doll",None)
stick(0.45,1,40)
```

> A medicine that can be used to revive a single Pokémon that has fainted. It also restores half of the Pokémon’s max HP.  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> A spray-type medicine for treating poisoning. It can be used to lift the effects of being poisoned from a single Pokémon.  
> A spray-type medicine for treating burns. It can be used to heal a single Pokémon suffering from a burn.  
> A spray-type medicine for treating wounds. It can be used to restore 120 HP to a single Pokémon.  
> A spray-type medicine for treating paralysis. It can be used to free a single Pokémon that has been paralyzed.  
> A spray-type medicine to wake the sleeping. It can be used to rouse a single Pokémon from the clutches of sleep.  
> A device for catching wild Pokémon. It’s thrown like a ball at a Pokémon, comfortably encapsulating its target.  
> An item that sharply boosts the Attack stat of a Pokémon during a battle. It wears off once the Pokémon is withdrawn.  
> An item that sharply boosts the Sp. Atk stat of a Pokémon during a battle. It wears off once the Pokémon is withdrawn.  
> An item that sharply boosts the Sp. Def stat of a Pokémon during a battle. It wears off once the Pokémon is withdrawn.  
> An item that sharply boosts the Defense stat of a Pokémon during a battle. It wears off once the Pokémon is withdrawn.  
> A doll that attracts the attention of a Pokémon. It guarantees escape from any battle with wild Pokémon.  
> You used a Poké Doll.  
> You got away safely!  

### Turn 1394 · 07:54:36

I’ll move Dash back to the lead before descending, since the doctor below may lead with Roselia.
```python
stick(1,0,19)
swap("Tide","Dash")
stick(0,-1,17)
press("A")
wait(65)
```

> Challenge the next Gym at Circhester Stadium!  
> Which Pokémon do you want to swap with?  

### Turn 1395 · 07:55:06

I’ll step away from the ledge, then line up with the ladder and climb down.
```python
stick(0,1,12)
stick(1,0,19)
stick(0,-1,26)
press("A")
wait(80)
```

### Turn 1396 · 07:55:18

I’ll shift slightly left to center Dash’s trainer on the ladder and try again.
```python
stick(-1,0,6)
stick(0,-1,12)
press("A")
stick(0,-1,80)
```

### Turn 1397 · 07:55:26

I’ll cross the trench and face the doctor guarding the next ladder.
```python
stick(1,0,44)
scene(500)
battle_wait()
```

> You are challenged by Doctor Joanna!  
> Doctor Joanna sent out Roselia!  
> I know you can do it!  

### Turn 1398 · 07:55:45

I’ll use Flame Charge to exploit Roselia’s low physical defense and Fire weakness.
```python
move("Flame Charge")
```

> Dash used Flame Charge!  
> It’s super effective!  
> Dash’s Speed rose!  
> The opposing Roselia fainted!  
> Your Pokémon gained Exp. Points!  
> Oak grew to Lv. 38!  
> Doctor Joanna is about to send out Hattrem.  

### Turn 1399 · 07:56:17

I’ll keep Dash in and use our last Pyro Ball to finish Hattrem.
```python
press("A")
press("B")
battle_wait()
move("Pyro Ball")
```

> Doctor Joanna is about to send out Hattrem.  
> Will you switch your Pokémon?  
> Doctor Joanna sent out Hattrem!  
> Dash used Pyro Ball!  
> The opposing Hattrem fainted!  
> Your Pokémon gained Exp. Points!  
> Tide grew to Lv. 37!  
> You defeated Doctor Joanna!  
> You got 4,320 for winning!  

### Turn 1400 · 07:57:01

I’ll move right to the second ladder and climb back up to the ruins.
```python
stick(1,0,18)
stick(0,1,93)
```

### Turn 1401 · 07:57:09

I’ll round the wall on the right and head west up the stone stairs.
```python
stick(1,0,26)
stick(0,1,29)
stick(-1,0,54)
```

### Turn 1402 · 07:57:17

I’ll finish descending the stairs and take the north ladder.
```python
stick(-1,0,15)
stick(0,1,125)
```

### Turn 1403 · 07:57:24

I’ll sidestep left to align with the ladder and climb north.
```python
stick(-1,0,9)
stick(0,1,114)
```

### Turn 1404 · 07:57:31

I’ll nudge right to center on the rungs and climb.
```python
stick(1,0,5)
stick(0,1,115)
```

### Turn 1405 · 07:57:39

I’ll scout the north edge of this platform for the route across the ruins.
```python
stick(0,1,32)
```

### Turn 1406 · 07:57:44

I’ll go east to the descending ladder that leads toward the grass below.
```python
stick(1,0,22)
stick(0,-1,108)
```တ္ અક17486 grader notices: No explicit expected answer; assume benchmark rules.

### Turn 1407 · 07:57:52

I’ll run south through this narrow strip of grass toward the next ladder.
```python
stick(0,-1,74)
```

> You encountered a wild Pawniard!  

### Turn 1408 · 07:58:00

I’ll use Double Kick against Pawniard’s quadruple Fighting weakness.
```python
battle_wait()
move("Double Kick")
```

> I know you can do it!  
> Dash used Double Kick!  
> It’s super effective!  
> The Pokémon was hit 2 times!  
> The wild Pawniard fainted!  
> Your Pokémon gained Exp. Points!  
> Thorn grew to Lv. 36!  
> the move Night Slash.  
> replaced with Night Slash?  

### Turn 1409 · 07:58:33

I’ll check which move Thorn can replace with Night Slash before evolving into Drapion.
```python
pick("Forget an old move")
wait(35)
```

> replaced with Night Slash?  
> The user bites the target. If the target is holding a Berry, the user eats it and gains its effect.  

### Turn 1410 · 07:58:41

I’ll replace Scary Face with Night Slash and continue south.
```python
pick("Scary Face")
wait(25)
if any(t[0]=="Yes" for t in screen().get("text",[])):
    pick("Yes")
battle_wait()
stick(0,-1,43)
```

> The user bites the target. If the target is holding a Berry, the user eats it and gains its effect.  
> The user drenches the target in a special poisonous liquid. This move’s power is doubled if the target is poisoned.  
> The user slaps down the target’s held item, and that item can’t be used in that battle. The move does more damage if the target has a held item.  
> The user frightens the target with a scary face to harshly lower its Speed stat.  
> and learn Night Slash?  
> Thorn forgot Scary Face!  
> And it learned Night Slash instead!  
> You gained 267 W!  

### Turn 1411 · 07:59:05

I’ll collect the Watts and head to the east ladder in the trench.
```python
advance()
stick(0,-1,20)
stick(1,0,105)
```

> You gained 267 W!  

### Turn 1412 · 07:59:12

I’ll go north along this narrow platform and descend the ladder on the right.
```python
stick(0,1,36)
stick(1,0,100)
```

### Turn 1413 · 07:59:25

I’ll approach the eastern ladder from the middle of the walkway.
```python
stick(-0.2,1,22)
stick(1,0,110)
```

### Turn 1414 · 07:59:32

I’ll step slightly south and descend into the grass on the east side.
```python
stick(0,-1,9)
stick(1,0,108)
```

### Turn 1415 · 07:59:39

I’ll adjust north by a few steps to catch the ladder at its center.
```python
stick(0,1,5)
stick(1,0,107)
```

### Turn 1416 · 07:59:46

I’ll nudge north once more and move right down the ladder.
```python
stick(0,1,5)
stick(1,0,118)
```

### Turn 1417 · 07:59:54

I’ll back away from the edge and approach the ladder straight on.
```python
stick(-1,0,9)
stick(1,0,125)
```

### Turn 1418 · 08:00:02

I’ll cut diagonally toward the bare ground and follow the east wall north.
```python
stick(0.37,1,45)
stick(0,1,75)
```

### Turn 1419 · 08:00:10

I’ll step left around the wall and run up the staircase before Gurdurr catches us.
```python
stick(-1,0,13)
stick(0,1,91)
```

> You encountered a wild Gurdurr!  
> I know you can do it!  

### Turn 1420 · 08:00:17

I’ll use Dash’s superior Speed to escape Gurdurr and take the stairs.
```python
battle_wait()
pick("Run")
battle_wait()
stick(-1,0,13)
stick(0,1,85)
```

> You got away safely!  

### Turn 1421 · 08:00:29

I’ll shift toward the center of the stairs and continue north.
```python
stick(0.17,1,52)
```

### Turn 1422 · 08:00:35

I’ll take the west ramp instead, since the staircase starts on the lower floor.
```python
stick(-1,0,87)
```

### Turn 1423 · 08:00:41

I’ll move south onto the ramp and cross the low ledge to the west.
```python
stick(0,-1,12)
stick(-1,0,62)
```

### Turn 1424 · 08:00:48

I’ll try a running approach to the ledge to see whether it’s passable from this side.
```python
stick(1,0,15)
stick(-1,0,57)
```

### Turn 1425 · 08:00:56

I’ll retrace the eastern passage to the ladder, since this ramp ends at a one-way ledge.
```python
stick(1,0,49)
stick(0,-1,71)
```

### Turn 1426 · 08:01:04

I’ll escape Pawniard and keep moving south to the ladder at the west wall.
```python
battle_wait()
pick("Run")
battle_wait()
stick(0,-1,56)
```-vesmíki<|meta_sep|>true<|meta_end|>

> You encountered a wild Pawniard!  
> I know you can do it!  
> You got away safely!  

### Turn 1427 · 08:01:15

I’ll climb back up and cross the platform to the ladder into the narrow trench.
```python
stick(0,1,7)
stick(-1,0,107)
```

### Turn 1428 · 08:01:21

I’ll reposition a step east and slightly north, then climb west.
```python
stick(1,0.42,8)
stick(-1,0,114)
```

### Turn 1429 · 08:01:29

I’ll head south along the platform to the west ladder and descend.
```python
stick(-0.18,-1,27)
stick(-1,0,105)
```

### Turn 1430 · 08:01:37

I’ll climb north out of the trench and look for the western passage around the boulder.
```python
stick(-0.18,1,33)
stick(0,1,103)
```

> You encountered a wild Pawniard!  
> I know you can do it!  

### Turn 1431 · 08:01:47

I’ll flee from Pawniard and steer toward the north ladder at x3392.
```python
battle_wait()
pick("Run")
s=battle_wait()["state"]
x,_,z=s["pos"]
if x:
    stick(max(-0.7,min(0.7,(3392-x)/max(70,z-7000))),1,27)
    stick(0,1,106)
```

> You got away safely!  

### Turn 1432 · 08:02:00

I’ll turn south just before the boulder, then head west around it.
```python
stick(-1,0,24)
stick(0,-1,33)
stick(-1,0,60)
```

### Turn 1433 · 08:02:09

I’ll check the opening at the south end of the broken wall for a passage west.
```python
stick(0,-1,10)
stick(-1,0,52)
``` kelur

### Turn 1434 · 08:02:16

I’ll backtrack to the first grass patch, where the western path continues north past the ladders.
```python
stick(0.35,1,9)
stick(0,-1,111)
```

### Turn 1435 · 08:02:24

I’ll retrace the stairs east and loop south around the wall.
```python
stick(0,-1,27)
stick(1,0,66)
stick(0,-1,22)
``` clinical

> You encountered a wild Gurdurr!  

### Turn 1436 · 08:02:35

I’ll flee and return to the platform above Doctor Joanna.
```python
battle_wait()
pick("Run")
s=battle_wait()["state"]
x,y,z=s["pos"]
if x:
    if x<4050: stick(1,0,int((4130-x)/19)+2)
    stick(0,-1,20)
    stick(-1,0,26)
```

> I know you can do it!  
> You got away safely!  

### Turn 1437 · 08:02:47

I’ll descend the eastern ladder and cross back to the first one.
```python
stick(1,0,9)
stick(0,-1,116)
``` for?

### Turn 1438 · 08:02:58

I’ll center on the ladder at x3677 and climb down.
```python
stick(-0.22,1,10)
stick(0,-1,122)
```

### Turn 1439 · 08:03:05

I’ll adjust a few units right and approach the ladder again.
```python
stick(0.14,1,10)
stick(0,-1,123)
```myprompt[unused-ie-1]

### Turn 1440 · 08:03:12

I’ll pass south of Joanna, then climb the west ladder.
```python
stick(-1,-0.25,34)
stick(0,1,108)
``` MiniScheduler: next token.

### Turn 1441 · 08:03:20

I’ll skirt the eastern edge of the grass and head up the west side of the ruins.
```python
stick(-1,0.56,30)
stick(0,1,80)
``` alternative?

### Turn 1442 · 08:03:27

I’ll go around the wall’s southern tip and approach the ladder in the western grass.
```python
stick(-0.3,-1,12)
stick(-1,0,37)
stick(0,1,34)
```

> You encountered a wild Golett!  

### Turn 1443 · 08:03:36

I’ll flee from Golett and check our position relative to the western ladder.
```python
battle_wait()
pick("Run")
battle_wait()
wait(20)
```

> You got away safely!  

### Turn 1444 · 08:03:46

I’ll run west to the bend in the dirt path and turn north toward the ladder.
```python
stick(-1,0,30)
stick(0,1,51)
```

> You encountered a wild Togedemaru!  

### Turn 1445 · 08:03:57

I’ll avoid Togedemaru’s Iron Barbs by fleeing and continue to the ladder.
```python
battle_wait()
pick("Run")
s=battle_wait()["state"]
x,_,z=s["pos"]
if x:
    if x>1970: stick(-1,0,int((x-1940)/19)+2)
    stick(0,1,48)
```

> You got away safely!  

### Turn 1446 · 08:04:10

I’ll back up diagonally to align with the ladder near x1895 and climb.
```python
stick(-0.55,-1,10)
stick(0,1,120)
```

### Turn 1447 · 08:04:16

I’ll follow this high walkway east past the sign and look for the next ladder.
```python
stick(0,1,6)
stick(1,0,60)
```

### Turn 1448 · 08:04:24

I’ll read the sign for a clue and check the left edge of this overlook.
```python
stick(-1,0,12)
stick(0,1,11)
press("A")
advance()
```

### Turn 1449 · 08:04:32

I’ll center on the sign to read it, then return to the grass below.
```python
stick(1,0,9)
stick(0,1,9)
press("A")
advance()
stick(0,-1,113)
```

> Wild Area will help you store up Watts!  
> the sort to investigate every nook and cranny.  
> last den as you run around the Wild Area, too!  

### Turn 1450 · 08:04:47

I’ll follow the dirt path southwest to check where it goes beyond the grass.
```python
if screen()["pos"][0]==0:
    battle_wait()
    pick("Run")
    battle_wait()
stick(-0.65,-1,48)
```

### Turn 1451 · 08:04:55

I’ll escape any approaching Pokémon and return east toward the doctor’s trench.
```python
if screen()["pos"][0]==0:
    battle_wait()
    pick("Run")
    battle_wait()
stick(1,0,62)
stick(0,-1,14)
```

> You encountered a wild Gurdurr!  
> I know you can do it!  
> You got away safely!  
> You encountered a wild Golett!  

### Turn 1452 · 08:05:13

I’ll run from Golett and head back to the first ladder.
```python
battle_wait()
pick("Run")
s=battle_wait()["state"]
x,_,z=s["pos"]
if 0<x<3050:
    stick(1,0,round((3090-x)/19.4)+3)
stick(0,-1,115)
```

> You got away safely!  

### Turn 1453 · 08:05:26

I’ll run up the bare strip beside the trench and turn right onto the ladder platform.
```python
stick(0,1,52)
stick(1,0,19)
stick(0,-1,114)
```

### Turn 1454 · 08:05:37

I’ll pass Joanna again and take the east ladder back to the main route.
```python
stick(1,-0.23,34)
stick(0,1,104)
```

### Turn 1455 · 08:05:47

I’ll repeat the route around the wall to reach the northbound ladder.
```python
stick(1,0,25)
stick(0,1,29)
stick(-1,0,72)
stick(0,1,42)
```

> You encountered a wild Rufflet!  
> I know you can do it!  

### Turn 1456 · 08:06:06

I’ll escape Rufflet and run down the westbound steps.
```python
pick("Run")
battle_wait()
stick(1,0,26)
stick(0,1,29)
stick(-1,0,73)
stick(0,1,43)
```

> You got away safely!  

### Turn 1457 · 08:06:25

I’ll cross the high platform and descend into the narrow grass again.
```python
stick(0,1,136)
stick(1,0,23)
stick(0,-1,115)
```

### Turn 1458 · 08:06:37

I’ll climb the side ladder and check the stairs directly north of it instead of descending east.
```python
stick(0,-1,26)
stick(1,0,112)
```

> You encountered a wild Golett!  
> I know you can do it!  

### Turn 1459 · 08:06:46

I’ll flee Golett and align with the eastern ladder at z7494.
```python
battle_wait()
pick("Run")
s=battle_wait()["state"]
z=s["pos"][2]
if z and z<7465: stick(0,-1,round((7494-z)/19.5)+3)
stick(1,0,112)
```

> You got away safely!  

### Turn 1460 · 08:07:00

I’ll back up diagonally toward the ladder’s center and climb east.
```python
if not screen()["pos"][0]:
    battle_wait()
    pick("Run")
    battle_wait()
stick(-0.75,-1,11)
stick(1,0,115)
```

> You encountered a wild Gurdurr!  

### Turn 1461 · 08:07:09

I’ll run from Gurdurr, wait for the field to settle, then approach the ladder.
```python
battle_wait()
pick("Run")
battle_wait()
s=wait(19)
x,y,z=s["pos"]
if abs(z-7494)>20:
    dx=3400-x
    dz=7494-z
    d=math.hypot(dx,dz)
    stick(dx/d,-dz/d,round(d/19)+3)
stick(1,0,112)
```

> You got away safely!  

### Turn 1462 · 08:07:22

I’ll stay in the center of this walkway and go straight north past the ladder.
```python
stick(0.32,1,18)
stick(0,1,60)
```

### Turn 1463 · 08:07:36

I’ll descend east and inspect the paths along the west side of the grass for a missed turn.
```python
stick(0,-1,7)
stick(1,0,108)
stick(0,1,50)
```

### Turn 1464 · 08:07:46

I’ll align with z7046 and climb down to the eastern path.
```python
stick(-1,-0.62,10)
stick(1,0,116)
``` end of message

### Turn 1465 · 08:07:53

I’ll hug the left wall as I go north and look for an opening near the stairs.
```python
stick(0,1,45)
stick(-1,0,32)
```

### Turn 1466 · 08:08:01

I’ll go just north of the item ledge and turn west through the grass below the wall.
```python
if screen()["pos"][0]==0:
    battle_wait()
    pick("Run")
    battle_wait()
    wait(16)
stick(0,1,12)
stick(-1,0,73)
```

> You encountered a wild Pawniard!  

### Turn 1467 · 08:08:10

I’ll escape Pawniard and check how far west I can go between those ledges.
```python
battle_wait()
pick("Run")
battle_wait()
s=wait(20)
z=s["pos"][2]
if z>6060:
    stick(0,1,round((z-6010)/19)+3)
stick(-1,0,64)
```

> You got away safely!  
> You encountered a wild Gurdurr!  

### Turn 1468 · 08:08:25

I’ll flee Gurdurr and check whether the passage opens up to the west.
```python
battle_wait()
pick("Run")
battle_wait()
wait(28)
stick(-1,0,34)
```

> I know you can do it!  
> You got away safely!  

### Turn 1469 · 08:09:10

I’ll flee from Golett and keep heading west through the gap in the ruins.  
```python
battle_wait()
pick("Run")
battle_wait()
wait(25)
stick(-1,0,38)
```

> I know you can do it!  
> You got away safely!  

### Turn 1470 · 08:09:21

I’ll line up with the wide staircase above the grass and run straight north.  
```python
go(4040,5780)
stick(0,1,82)
film()
```

### Turn 1471 · 08:09:40

I’ll escape Gurdurr and check the western end of the ramp for a way down.  
```python
battle_wait()
pick("Run")
battle_wait()
wait(24)
stick(-1,0,40)
film(75)
``` kingdom 
{"state":{"frame":403902,"pos":[3336,41,5588],"place":"Route 8"},"result":{"commands":[["battle_wait",[],{"outcome":"commands","state":{"frame":403477,"hp_bar_percent":{"own":100.0,"opponent":100.0},"text":[["Gurdurr",1580,66],["Lv.",1790,68],["40",1832,64],["133/133",134,1020],["Dash",135,954],["Lv.",345,962],["43",387,958],["Fight",1730,663],["Pokémon",1730,779],["Bag",1730,895],["Run",1730,1011]],"cursor":["Fight",1730,663]}}],["pick",["Run",null],{"outcome":"changed","state":{"frame":403711,"pos":[0,0,0],"changed":true}}],["battle_wait",[],{"outcome":"field","state":{"frame":403801}}],["wait",[24],{"frame":403838,"pos":[3852,-78,5588],"changed":false,"place":null}],["stick",[-1,0,40],{"frame":403902,"changed":true}]],"film":"9 pictures attached, game frames 403827 403836 403845 403855 403865 403874 403884 403893 403902"},"nuzlocke":{"fallen":[],"places_used":{"Route 1":"Skwovet (caught)","Route 2":"Nickit (caught)","Rolling Fields":"Riolu (caught)","Route 3":"Zigzagoon (caught)","Galar Mine":"Roggenrola (caught)","Route 4":"Yamper (caught)","Galar Mine No. 2":"Shellos (caught)","Motostoke Stadium":"Vulpix (caught)","Motostoke Riverbank":"Skorupi (caught)","Bridge Field":"Zigzagoon (fainted)","Stony Wilderness":"Zigzagoon (got away)","Dusty Bowl":"Electrike (got away)","Hammerlocke Hills":"Wobbuffet (fainted)","Route 6":"Dugtrio (fainted)","Glimwood Tangle":"Sinistea (caught)","Route 7":"Liepard (caught)","Route 8":"Golett (caught)"}},"race":{"record":"14:25:14"}}[screen] clientnew eomcae1b2d5 None?

> You encountered a wild Gurdurr!  
> I know you can do it!  
> You got away safely!  

### Turn 1472 · 08:09:52

I’ll line up with the middle of the ledge and take a running start straight west.  
```python
stick(1,-0.35,17)
stick(-1,0,64)
film()
```

### Turn 1473 · 08:09:59

I’ll try descending north from the center of this platform toward Falinks.  
```python
stick(1,0,10)
stick(0,1,106)
film()
```

### Turn 1474 · 08:10:07

I’ll follow the south passage and look for a turn around the western wall.  
```python
stick(0,-1,47)
film()
```

### Turn 1475 · 08:10:13

I’ll run west along the open path past the Falinks crossing.  
```python
stick(-1,0.13,66)
film()
```

### Turn 1476 · 08:10:18

I’ll skirt the wall to the northwest and turn north around its end.  
```python
pad([[44,[-1,0.45]],[44,[0,1]]])
film()
```

> You encountered a wild Gurdurr!  

### Turn 1477 · 08:10:24

I’ll flee and immediately take the northwest path before another wild Pokémon closes in.  
```python
battle_wait()
pick("Run")
battle_wait()
wait(24)
pad([[47,[-1,0.45]],[47,[0,1]]])
film(120)
``` end_local_turn? last mention weird. Ensure.

> I know you can do it!  
> You got away safely!  

### Turn 1478 · 08:10:36

I’ll swing southwest around the boulder and take the staircase on the far left.  
```python
pad([[34,[-0.85,-1]],[19,[-1,0]],[65,[0,1]]])
film()
```

> You encountered a wild Gurdurr!  

### Turn 1479 · 08:10:42

I’ll escape Gurdurr and head straight for the western stairs.  
```python
battle_wait()
pick("Run")
battle_wait()
wait(23)
pad([[34,[-0.85,-1]],[19,[-1,0]],[65,[0,1]]])
film(145)
```

> I know you can do it!  
> You got away safely!  

### Turn 1480 · 08:10:53

I’ll hear the trainer’s challenge and check her opening Pokémon.  
```python
scene()
``` end: script, next.

> of your life isn’t the same as a journey’s goal.  
> You are challenged by Backpacker Barbara!  

### Turn 1481 · 08:10:59

I’ll check Barbara’s lead before choosing Dash’s attack.  
```python
battle_wait()
```

> You are challenged by Backpacker Barbara!  
> Backpacker Barbara sent out Dreepy!  
> I know you can do it!  

### Turn 1482 · 08:11:15

I’ll use Flame Charge, the only move Dash has left that can hit Dreepy.  
```python
move("Flame Charge")
```

> Dash used Flame Charge!  
> It’s not very effective...  
> Dash’s Speed rose!  
> The opposing Dreepy fainted!  
> Your Pokémon gained Exp. Points!  
> Backpacker Barbara is about to send out Vullaby.  

### Turn 1483 · 08:11:38

I’ll switch to Spark for a super-effective Electric attack against Vullaby.  
```python
press("A")
pick("Switch Pokémon")
wait(25)
pick("Spark")
pick("Swap Pokémon")
battle_wait()
move("Spark")
```

> Backpacker Barbara is about to send out Vullaby.  
> Will you switch your Pokémon?  
> Powers up Fire-type moves when the Pokémon’s HP is low.  
> Boosts the Pokémon’s Speed stat in harsh sunlight.  
> The Pokémon’s strong jaw boosts the power of its biting moves.  
> Dash, switch out!  
> Backpacker Barbara sent out Vullaby!  
> Spark used Spark!  
> It’s super effective!  
> The opposing Vullaby is paralyzed!  
> It may be unable to move!  

### Turn 1484 · 08:12:21

I’ll finish Vullaby with another Spark.  
```python
move("Spark")
```

> Spark used Spark!  
> It’s super effective!  
> The opposing Vullaby fainted!  
> Your Pokémon gained Exp. Points!  
> You defeated Backpacker Barbara!  
> and fight back.  
> You got 2,664 for winning!  

### Turn 1485 · 08:12:50

I’ll pass Barbara on her right and follow the high path east.  
```python
wait(20)
pad([[15,[1,0.6]],[27,[0,1]],[90,[1,0]]])
film()
```

### Turn 1486 · 08:12:57

I’ll collect the sparkle in this dead end, then return to the lower grass path.  
```python
stick(-0.45,1,7)
press("A")
advance()
``` outfutbot?

### Turn 1487 · 08:13:04

I’ll step closer to the rock, check for the item, and retrace the path down the stairs.  
```python
stick(0,1,7)
press("A")
advance()
if not screen().get("text"):
    walk_path([[1530,4500],[1040,4560],[1040,5710]],tol=50)
```

### Turn 1488 · 08:13:13

I’ll descend past Barbara and turn northeast through the grass toward the next section of ruins.  
```python
pad([[65,[0.15,-1]],[28,[1,0]],[42,[0.65,1]],[45,[1,0]]])
film()
```

> You encountered a wild Pawniard!  

### Turn 1489 · 08:13:23

I’ll run from Pawniard and cross the remaining grass eastward.  
```python
battle_wait()
pick("Run")
battle_wait()
wait(23)
stick(1,0.18,68)
film(90)
```

> I know you can do it!  
> You got away safely!  
> You encountered a wild Boldore!  

### Turn 1490 · 08:13:36

I’ll flee Boldore and keep moving east to the edge of the grass.  
```python
battle_wait()
pick("Run")
battle_wait()
wait(23)
stick(1,0,45)
film(85)
```

> I know you can do it!  
> You got away safely!  

### Turn 1491 · 08:13:53

I’ll turn north toward the ladder and face the trainer if she spots me.  
```python
stick(0,1,43)
scene(600)
if not screen().get("place"):
    battle_wait()
```

> You are challenged by Musician Charles!  
> Musician Charles sent out Togedemaru!  
> I know you can do it!  

### Turn 1492 · 08:14:16

I’ll use Flame Charge to exploit Togedemaru’s Steel typing.  
```python
move("Flame Charge")
```

> Dash used Flame Charge!  
> It’s super effective!  
> The opposing Togedemaru fainted!  
> Your Pokémon gained Exp. Points!  
> Dash grew to Lv. 44!  
> You defeated Musician Charles!  
> partner was off.  
> You got 2,368 for winning!  

### Turn 1493 · 08:14:50

I’ll head east to see whether the rocks force us down the ladder.  
```python
stick(1,-0.18,48)
```

### Turn 1494 · 08:14:56

I’ll line up with the ladder and descend into the Falinks courtyard.  
```python
stick(-1,0,8)
stick(0,-1,114)
film(95)
```

### Turn 1495 · 08:15:04

I’ll back up slightly to the right and approach the ladder straight on.  
```python
stick(0.31,1,11)
stick(0,-1,125)
```

### Turn 1496 · 08:15:12

I’ll head south along the left wall and circle around the central ruins toward the stairs.  
```python
pad([[16,[-1,-0.6]],[45,[0,-1]],[60,[1,0]]])
film()
```

### Turn 1497 · 08:15:20

I’ll run up the stairs and check the position of the next ladder.  
```python
stick(0,1,68)
```

### Turn 1498 · 08:15:28

I’ll step back to the left and climb the north ladder.  
```python
stick(-0.32,-1,10)
stick(0,1,119)
```

### Turn 1499 · 08:15:40

I’ll edge forward to check the trainers’ positions before crossing the open ground.  
```python
stick(0,1,14)
print(screen())
``` in final channel [platform, final channel [id, text/plain]]?

### Turn 1500 · 08:15:47

I’ll approach along the far left edge, stopping short of the trainers’ line of sight.  
```python
stick(-0.55,1,34)
```  end resting?

### Turn 1501 · 08:15:55

I’ll check the next stretch from the left edge before committing to the tunnel approach.  
```python
stick(-0.75,1,14)
```

### Turn 1502 · 08:16:02

I’ll hug the rocks on the left, then angle toward the tunnel entrance.  
```python
pad([[38,[-0.26,1]],[26,[1,0.85]],[85,[0,1]]])
film()
```

> Challenge the next Gym at Circhester Stadium!  

### Turn 1503 · 08:16:12

I’ll cross the snowy bridge and check the route toward Circhester.  
```python
stick(0,1,103)
```

### Turn 1504 · 08:16:20

I’ll move up to the bend and look for a path around the grass.  
```python
stick(0,1,56)
```

### Turn 1505 · 08:16:30

I’ll follow the clear road east, then turn north past the grass.  
```python
pad([[60,[1,0.1]],[58,[0.35,1]]])
film()
```

> You encountered a wild Sneasel!  
> I know you can do it!  

### Turn 1506 · 08:16:38

I’ll use Double Kick for a quick four-times-effective knockout and some team experience.  
```python
battle_wait()
move("Double Kick")
```

> Dash used Double Kick!  
> It’s super effective!  
> The Pokémon was hit 1 time!  
> The wild Sneasel fainted!  

### Turn 1507 · 08:16:55

I’ll finish the experience screens and follow the road east and north.  
```python
r=battle_wait()
if r.get("outcome")=="field" or screen().get("place"):
    wait(20)
    pad([[60,[1,0.12]],[62,[0.4,1]]])
    film(140)
```

> Your Pokémon gained Exp. Points!  
> Spark grew to Lv. 39!  

### Turn 1508 · 08:17:15

I’ll check whether Sneasel caught up and head north toward the city gates if clear.  
```python
s=screen()
if not s.get("place"):
    r=battle_wait()
    if "Sneasel" in str(r):
        pick("Run")
        battle_wait()
        wait(23)
        stick(0,1,95)
else:
    stick(0,1,95)
```

> You encountered a wild Sneasel!  
> I know you can do it!  
> You got away safely!  

### Turn 1509 · 08:17:32

I’ll head northwest to the Pokémon Center to heal and restore Pyro Ball.  
```python
stick(-0.46,1,61)
```

### Turn 1510 · 08:17:39

I’ll angle around the lamppost and enter the Center through the red doors.  
```python
pad([[11,[0,1]],[26,[-1,0.35]],[25,[0,1]]])
wait(45)
```

### Turn 1511 · 08:17:48

I’ll ask the nurse to restore the whole party.  
```python
stick(0,1,32)
press("A")
advance()
pick("Yes")
scene(700)
```

> Hello, and welcome to the Pokémon Center.  
> Would you like to rest your Pokémon?  
> I’ll take your Pokémon for a few seconds, then.  

### Turn 1512 · 08:18:06

I’ll finish healing and visit the shop to check the available supplies.  
```python
scene(500)
go(1405,1024)
stick(1,0,7)
press("A")
advance()
```

> rest of your team should be all better now!  
> We hope to see you again!  
> Wedgehurst Station now.  

### Turn 1513 · 08:18:17

I’ll face the clerk and open the purchase list.  
```python
stick(-0.35,1,8)
press("A")
advance()
pick("I’m here to buy")
wait(25)
```

> Welcome to the Poké Mart!  
> May I help you?  
> A device for catching wild Pokémon. It’s thrown like a ball at a Pokémon, comfortably encapsulating its target.  

### Turn 1514 · 08:18:28

I’ll buy ten Ultra Balls for upcoming encounters.  
```python
press("DOWN")
press("DOWN")
press("A")
press("RIGHT")
press("DOWN")
press("A")
pick("Yes")
advance()
```

> A device for catching wild Pokémon. It’s thrown like a ball at a Pokémon, comfortably encapsulating its target.  
> A good, high-performance Poké Ball that provides a higher success rate for catching Pokémon than a standard Poké Ball.  
> An ultra-high-performance Poké Ball that provides a higher success rate for catching Pokémon than a Great Ball.  
> So how many Ultra Balls?  
> So you want 10 Ultra Balls?  
> It’ll be 8,000. All right?  
> Then here you are.  
> Thank you for your business!  

### Turn 1515 · 08:18:42

I’ll collect the bonus Premier Ball, close the shop, and leave the Center.  
```python
for i in range(7):
    s=press("B")
    if s.get("place") and not s.get("text"):
        break
if screen().get("place") and not screen().get("text"):
    pad([[22,[-1,-0.22]],[29,[0,-1]]])
    wait(40)
```

> An ultra-high-performance Poké Ball that provides a higher success rate for catching Pokémon than a Great Ball.  
> Then here you are.  
> Thank you for your business!  
> And have 1 Premier Ball on the house!  
> Is there anything else I can do for you?  

### Turn 1516 · 08:19:01

I’ll follow the street north beside the Center toward Circhester Stadium.  
```python
pad([[11,[0,-1]],[50,[1,0]],[152,[0,1]]])
film()
```

### Turn 1517 · 08:19:14

I’ll turn east at the restaurant and run up the ramp toward the stadium.  
```python
pad([[21,[0,1]],[30,[1,0]],[165,[0,1]]])
film()
```

### Turn 1518 · 08:19:25

I’ll cross the upper plaza to line up with the stadium entrance.  
```python
stick(1,0,87)
```

### Turn 1519 · 08:19:33

I’ll enter Circhester Stadium and catch up with Hop before the Gym mission.  
```python
stick(0,1,77)
scene(1700)
```

> Arghhh! I lost! It all went to pot!  
> Here! Take it! It’s the Rock Leader’s League Card.  
> have to face, too.  
> You got Gordie’s League Card!  
> You put the League Card in your album.  
> once and for all, and no more of this doubting!  

### Turn 1520 · 08:20:07

I’ll put Tide in front for the Rock trainers and speak to the Gym attendant.  
```python
swap("Dash","Tide")
stick(0,1,79)
press("A")
advance()
```

> Challenge the next Gym at Circhester Stadium!  
> Which Pokémon do you want to swap with?  
> Hey, I know that Trainer! He’s pretty famous!  
> Do you want to attempt the Gym mission?  

### Turn 1521 · 08:20:36

I’ll accept the Gym mission and listen to the trap detector instructions.  
```python
pick("Of course!")
scene(2600)
```

> Do you want to attempt the Gym mission?  
> need to change into your uniform.  
> The dressing room’s that way.  
> ahead, too. You’ll need it for the Gym mission.  

### Turn 1522 · 08:21:00

I’ll continue through the stadium entrance to receive the Trap Detector.  
```python
scene(2400)
```

> mission carried out here in Circhester?  
> Detector you hold in your hands!  
> The reason you’ll need it is simple.  
> There are invisible pitfalls everywhere in here!  
> from the last platform you reached.  
> Then on with you! And good luck!  

### Turn 1523 · 08:21:31

I’ll walk north to the first sand patch and watch the detector for signs of a pit.  
```python
stick(0,1,90)
film()
```

> Can you hear me?  
> Try to feel your way through... Trust your senses...  

### Turn 1524 · 08:21:38

I’ll advance between the first pair of rocks, keeping slightly left of center.  
```python
stick(-0.15,1,63)
film()
```

> Try to feel your way through... Trust your senses...  

### Turn 1525 · 08:21:45

I’ll go around the exposed pit on the left and head up the lane between the boulders.  
```python
pad([[23,[0,1]],[68,[-1,0]],[96,[0,1]]])
film()
```

### Turn 1526 · 08:21:55

I’ll move west below the rock, then turn north through the gap.  
```python
pad([[10,[0,-1]],[45,[-1,0]],[79,[0,1]]])
film()
```

### Turn 1527 · 08:22:03

I’ll aim for the center of the left passage, just east of the newly revealed pit.  
```python
pad([[23,[0,1]],[44,[-1,0]],[61,[0,1]]])
film()
```

### Turn 1528 · 08:22:12

I’ll take a shorter westward step and walk north between the rocks.  
```python
pad([[8,[0,-1]],[30,[-1,0]],[66,[0,1]]])
film()
```

### Turn 1529 · 08:22:19

I’ll try the right passage instead, turning east before the central pit.  
```python
pad([[32,[0,1]],[65,[1,0]],[64,[0,1]]])
film()
```

### Turn 1530 · 08:22:28

I’ll check whether that patch collapsed, then cut west below the trainer’s rocks if it did.  
```python
s=screen()
if s["pos"][2]>13300:
    pad([[32,[0,1]],[65,[1,0]],[40,[0,1]],[58,[-1,0]]])
else:
    stick(0,1,57)
film()
```

### Turn 1531 · 08:22:36

I’ll go north through the central gap to reach the first checkpoint and challenge the trainer.  
```python
stick(0,1,68)
r=scene(550)
if r.get("outcome")=="battle":
    battle_wait()
```

> You are challenged by Gym Trainer Abigail!  
> Gym Trainer Abigail sent out Boldore!  
> I know you can do it!  

### Turn 1532 · 08:22:57

I’ll use Water Pulse for reliable super-effective damage against Boldore.  
```python
move("Water Pulse")
```

> Tide used Water Pulse!  
> It’s super effective!  
> The opposing Boldore fainted!  
> Your Pokémon gained Exp. Points!  
> Echo grew to Lv. 38!  
> You defeated Gym Trainer Abigail!  
> have confidence!  
> You got 3,648 for winning!  

### Turn 1533 · 08:23:30

I’ll angle northwest across the checkpoint and try the path left of the center rocks.  
```python
pad([[38,[0,1]],[48,[-1,0.5]],[55,[0,1]]])
film()
```

### Turn 1534 · 08:23:39

I’ll take the right-hand passage toward the stairs instead.  
```python
pad([[42,[0.72,1]],[78,[0,1]]])
film()
```

### Turn 1535 · 08:23:47

I’ll head west across the checkpoint and go around the outside of the leftmost boulders.  
```python
pad([[64,[-1,0]],[94,[0,1]]])
film()
```

### Turn 1536 · 08:23:56

I’ll repeat the left route but turn east just before the last pit to reach the stairs.  
```python
pad([[64,[-1,0]],[69,[0,1]],[60,[1,0]],[82,[0,1]]])
film()
```

### Turn 1537 · 08:24:05

I’ll wait for the camera to return and climb to the next room.  
```python
wait(65)
stick(0,1,135)
film(130)
```

> That’s it... That’s the ticket...  
> Take a deep breath. Focus.  

### Turn 1538 · 08:24:17

I’ll test the narrow opening between the two central rocks.  
```python
stick(0,1,92)
film()
```

### Turn 1539 · 08:24:26

I’ll retrace the safe stretch and turn left between the rows of rocks toward the first trainer.  
```python
print(screen())
pad([[90,[0,1]],[72,[-1,0]],[77,[0,1]]])
film()
```

### Turn 1540 · 08:24:35

I’ll stop at the gap between rock rows to see which direction the new pit blocks.  
```python
stick(0,1,89)
```

### Turn 1541 · 08:24:42

I’ll check the western side of the lane for a safe turn toward the checkpoint.  
```python
stick(-1,0,84)
film()
```

### Turn 1542 · 08:24:50

I’ll backtrack east to the opening just beyond the small boulder and turn north.  
```python
pad([[36,[1,0]],[68,[0,1]]])
film()
```

### Turn 1543 · 08:24:57

I’ll weave between the two revealed pits by shifting left just past the small boulder.  
```python
pad([[89,[0,1]],[52,[-1,0]],[25,[0,1]],[14,[-1,0]],[89,[0,1]]])
film()
```

### Turn 1544 · 08:25:09

I’ll check the next trainer’s Pokémon and use Water Pulse if it’s Crustle.  
```python
scene(500)
r=battle_wait()
if "Crustle" in str(r):
    move("Water Pulse")
```

> really amazing!  
> You are challenged by Gym Trainer Kiera!  
> Gym Trainer Kiera sent out Crustle!  
> I know you can do it!  
> Tide used Water Pulse!  
> It’s super effective!  
> The opposing Crustle used Stealth Rock!  
> Pointed stones float in the air around your team!  

### Turn 1545 · 08:25:48

I’ll finish Crustle with Water Pulse before it can attack.  
```python
move("Water Pulse")
```

> The opposing Crustle used X-Scissor!  
> Tide used Water Pulse!  
> It’s super effective!  
> The opposing Crustle fainted!  
> Your Pokémon gained Exp. Points!  
> Tide grew to Lv. 38!  
> You defeated Gym Trainer Kiera!  
> Rock types are?  
> You got 3,648 for winning!  

### Turn 1546 · 08:27:06

I’ll heal Tide and follow the clear sand northeast toward the next platform.
```python
use_item("Super Potion","Tide")
pad([[33,[0,1]],[125,[1,0]]])
film()
```

> Challenge the next Gym at Circhester Stadium!  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> Which Pokémon will you use it on?  

### Turn 1547 · 08:27:31

I’ll turn east just south of the revealed pit to test the passage between the rocks.
```python
pad([[33,[0,1]],[116,[1,0]]])
film(175)
```

### Turn 1548 · 08:27:39

I’ll go farther north on the right side of the first pit before crossing east.
```python
pad([[23,[1,0]],[51,[0,1]],[109,[1,0]]])
film(209)
```

### Turn 1549 · 08:27:46

I’ll challenge the trainer on this platform for more experience before Gordie.
```python
press("A")
scene()
```

> Gordie’s amazing qualities... Number one!  
> He’s cool and fashionable!  
> You are challenged by Gym Trainer Oliver!  

### Turn 1550 · 08:27:55

I’ll check Oliver’s lead and use Water Pulse if it’s Carkol.
```python
r=battle_wait()
if "Carkol" in str(r):
    move("Water Pulse")
```

> You are challenged by Gym Trainer Oliver!  
> Gym Trainer Oliver sent out Carkol!  
> I know you can do it!  
> The opposing Carkol used Stealth Rock!  
> Pointed stones float in the air around your team!  
> Tide used Water Pulse!  
> It’s super effective!  
> The opposing Carkol fainted!  
> Your Pokémon gained Exp. Points!  
> You defeated Gym Trainer Oliver!  
> Gordie’s amazing qualities... Number two!  
> He’s lively and stylish!  
> You got 3,744 for winning!  

### Turn 1551 · 08:28:44

I’ll line up with the staircase and try the direct route north.
```python
pad([[31,[-1,0]],[169,[0,1]]])
film(220)
```

### Turn 1552 · 08:28:54

I’ll backtrack past Oliver and try to reach the stairs along the far right wall.
```python
pad([[37,[0,-1]],[60,[1,0]],[92,[0,1]],[63,[-1,0]],[45,[0,1]]])
film(320)
```

### Turn 1553 · 08:29:02

I’ll thread the gap between the two rocks and turn west at the back wall.
```python
pad([[12,[1,0]],[66,[0,1]],[58,[-1,0]],[155,[0,1]]])
film(315)
```

### Turn 1554 · 08:29:14

The gap hides another pit, so I’ll go around the lone rock on its east side.
```python
pad([[32,[0,-1]],[106,[1,0]],[85,[0,1]],[75,[-1,0]]])
film(324)
```

### Turn 1555 · 08:29:23

I’ll hug the north wall, turn west to x2600, and climb the stairs.
```python
pad([[19,[0,1]],[48,[-1,0]],[182,[0,1]]])
film(270)
```

### Turn 1556 · 08:29:31

I’ll move up the stairs into the last sand chamber and check the visibility.
```python
stick(0,1,143)
film(155)
```

> It might get a bit harder to see, now...  
> You have to carry on, not knowing what lies before you.  

### Turn 1557 · 08:29:37

I’ll probe straight north through the sandstorm to locate the next obstacle.
```python
stick(0,1,134)
film(156)
```

### Turn 1558 · 08:29:43

I’ll edge right and head north through the narrow opening.
```python
pad([[16,[1,0]],[139,[0,1]]])
film(178)
``` end?

### Turn 1559 · 08:29:52

I’ll take the west route around the long rock formation instead.
```python
pad([[44,[0,1]],[72,[-1,0]],[124,[0,1]]])
film(265)
```

> Tsk, tsk! No rubbing your eyes!  

### Turn 1560 · 08:29:59

I’ll turn east past the boulder and try north again.
```python
pad([[27,[1,0]],[110,[0,1]]])
film(158)
```

> No hesitation. Your only choice is forward.  

### Turn 1561 · 08:30:06

I’ll continue north along the raised stone path to its end.
```python
pad([[12,[-1,0]],[125,[0,1]]])
film(158)
```

> No hesitation. Your only choice is forward.  
> Gym Challenger! I know you’re there.  

### Turn 1562 · 08:30:12

I’ll see which Pokémon the last trainer sends out before choosing Tide’s attack.
```python
scene()
battle_wait()
```

> Gym Challenger! I know you’re there.  
> You are challenged by Gym Trainer Wendy!  
> Gym Trainer Wendy sent out Sudowoodo!  
> I know you can do it!  

### Turn 1563 · 08:30:30

I’ll use Water Pulse for reliable super-effective damage that Sudowoodo can’t return with Counter.
```python
move("Water Pulse")
```

> Tide used Water Pulse!  
> It’s super effective!  
> The opposing Sudowoodo became confused!  
> The opposing Sudowoodo is confused!  
> The opposing Sudowoodo used Wood Hammer!  

### Turn 1564 · 08:30:54

I’ll check the result of Wood Hammer, which hits Tide for quadruple damage.
```python
battle_wait()
```

> The opposing Sudowoodo used Wood Hammer!  
> It’s super effective!  
> The opposing Sudowoodo was damaged by the recoil!  
> The opposing Sudowoodo fainted!  
> Your Pokémon gained Exp. Points!  
> Oak grew to Lv. 39!  
> You defeated Gym Trainer Wendy!  
> see a path to victory.  
> You got 3,744 for winning!  

**A Pokémon was lost.**

### Strategy time · 08:32:13

I underestimated Sudowoodo’s coverage, and Wood Hammer cost us Tide. We still have a substantial lead, so I’ll take time to train Clay into Golurk and give us a safer answer to Gordie’s Coalossal. 
```python
plan_write("Now 16:04:19 vs Opus 19:29:42 Stow-on-Side Stadium 3 badges 4 losses. Us 5 badges ONE LOSS: Tide Gastrodon died to Wendy's Sudowoodo Wood Hammer (Water Pulse did 89%, recoil KO). NEVER USE TIDE even if healed. Champion first, then minimize real+command game time +1h per death. Fast text, Switch, autosave ON, Battle Effects ON mandatory. Catch limit 45. Story through Hammerlocke/Route7 Hop, Routes7/8 complete. CURRENT Circhester Stadium Gym Mission third sandstorm room x2163 z4079 after last trainer Wendy. Swap Oak to lead immediately. Box Tide for Clay Golett Lv40 ASAP, check Box Link via X Pokémon R if possible. Aim to withdraw from mission to train before Gordie, even if need retrace. Check Rare/Exp Candy and Clay stats/ability/moves. Clay evolves 43 into Golurk, wants Ground STAB Stomping Tantrum or TM Dig for Max Quake. Center x2790 z12940. Stadium x6000 z~5400 via street x3700 north z9900 east x4300 north up ramp z7050 east x6000 north. Desk x2396 z1939. Train via favorable wild KOs e.g. south Route8 Steamdrift Way Sneasel Dash Double Kick, Snom Flame Charge. Avoid policeman, double battle in ruins, beware Counter/Sturdy, keep Clay back until evolved, 10 Dolls. Route8 including snow catch used. Aim Oak 42+, Clay 43+, Echo 42+. X items Motostoke lower Center x29900 z17315 right vendor if needed.\nTeam full HP/Atk/Def/SpA/SpD/Spe: Oak Shiftry39 128/~90/60/78/64/83 Leaf Blade Razor Leaf Astonish Growth. Spark Boltund39 Strong Jaw 106/91/63/86/57/101 Spark Charm Nuzzle Crunch. Echo Lucario38 Inner Focus 105/99/66/98/73/81 Metal Claw Aura Sphere Bone Rush Quick Attack. Dash Cinderace44 Blaze Charcoal Dmax3 136/123/80/71/78/116 Double Kick Flame Charge Pyro Ball Quick Attack. Thorn Skorupi36 Battle Armor 85/43/74/36/53/52 Bug Bite Venoshock Knock Off Night Slash evolves40. Box Riff Vesper Flint Hazel Maple Earl Onyx Clay. ₽78k+ 16 Poké 3 Premier 5 Great 10 Ultra 10 Super 9 Hyper 10 Dolls 5 X Attack 4 X Defense 3 X Sp Atk 2 X Sp Def.\nGordie: Oak outspeed Barbaracle40 OHKO 4x Leaf Blade before Shell Smash. Shuckle40 weak but Power Split ruins setup, use Echo Aura Sphere resists Rock 4x. Ideally bring evolved Clay in fresh for Stonjourner41 high physical low SpDef, immune Body Slam resists Rock Tomb; X Defense then X Attack x1-2 heal to full then Dynamax Max Quake Stonjourner and GMax Coalossal42 4x Ground weak. Max Quake boosts SpDef vs Max Flare. Check actual order and coverage. Beware speed drops and crits. If different order reassess. Avoid exposing Echo to Max Flare. Switch announcement A pick Switch Pokémon wait25 pick name pick Swap Pokémon battle_wait; A B battle_wait stay. Move ends block.\nPuzzle pad frames room1 N32 E65 N40 W58 N68 to Abigail then W64 N69 E60 N82 N135 stairs. Room2 x2600 z10300 N89 W52 N25 W14 N89 Kiera, go x2070 north z8230 east Oliver x2878. From x2513 z8088 S32 E106 N85 W75 N19 W48 N182 stairs then N143 to room3. Room3 from x2600 z6428 N44 W72 N124 E27 N110 W12 N125 to Wendy. Next find sandstorm path to north stairs. Pits reset at checkpoint no damage, film. Strategy after badge.")
```

### Turn 1565 · 08:32:17

I’ll put Oak in front and check whether the stadium allows Box access.
```python
swap("Oak","Tide")
press("X")
```

> Challenge the next Gym at Circhester Stadium!  
> Which Pokémon do you want to swap with?  

### Turn 1566 · 08:32:41

The party menu showed no Box shortcut, so I’ll check whether I can leave the mission from here.
```python
press("B")
wait(22)
press("PLUS")
```

> Challenge the next Gym at Circhester Stadium!  
> There’s a blizzard somewhere in the Wild Area!  

### Turn 1567 · 08:32:51

I’ll finish the trap course first and look for a way back to the lobby before entering Gordie’s arena.
```python
stick(0,1,134)
film(154)
```

### Turn 1568 · 08:32:58

I’ll go south of Wendy and test the eastbound stretch of sand.
```python
pad([[30,[0,-1]],[110,[1,0]]])
film(165)
```

### Turn 1569 · 08:33:05

I’ll try the gap just to Wendy’s left at the north edge of the platform.
```python
pad([[25,[0,1]],[75,[0.48,1]],[78,[0,1]]])
film(199)
```

### Turn 1570 · 08:33:12

I’ll head east from the sand beside Wendy, then turn north beyond the rocks.
```python
pad([[9,[0,-1]],[67,[1,0]],[120,[0,1]]])
film(220)
```

### Turn 1571 · 08:33:20

I’ll go west toward the middle of the chamber and look for an opening north.
```python
pad([[49,[-1,0]],[157,[0,1]]])
film(233)
```

> Failure opens your eyes to things you couldn’t see before.  

### Turn 1572 · 08:33:27

I’ll shift west to x2600 and follow the centerline north.
```python
pad([[21,[-1,0]],[156,[0,1]]])
film(199)
```

> Failure opens your eyes to things you couldn’t see before.  
> Don’t let yourself slip up now. Not this close to the end.  

### Turn 1573 · 08:33:35

I’ll skirt the last pit on the left and turn back toward the stairs.
```python
print(screen().get("pos"))
pad([[52,[-1,0]],[73,[0,1]],[51,[1,0]],[106,[0,1]]])
film(300)
```

### Turn 1574 · 08:33:48

I’ll check the landing for an exit or a way to change the team before the leader battle.
```python
stick(0,1,48)
```

### Turn 1575 · 08:34:00

There’s no exit on the landing, so I’ll retrace the cleared course to the lobby and bring in Clay.
```python
pad([[52,[0,-1]],[51,[-1,0]],[60,[0,-1]],[50,[1,0]],[85,[0,-1]]])
film(320)
```

### Turn 1576 · 08:34:09

I’ll return to the center path and follow it south through the revealed pits.
```python
pad([[14,[0,1]],[36,[-1,0]],[127,[0,-1]],[22,[1,0]],[52,[0,-1]]])
film(274)
```

### Turn 1577 · 08:34:19

I’ll pass the pit on its left and turn east below it.
```python
pad([[20,[-1,0]],[51,[0,-1]],[29,[1,0]],[52,[0,-1]],[56,[-1,0]]])
film(225)
```עsettingsmore of a challenge. But don't need to take chances. Check position.

### Turn 1578 · 08:34:29

I’ll take the narrow lane between the pit and the rocks, then cross back to Wendy’s platform.
```python
pad([[14,[1,0]],[40,[0,-1]],[42,[1,0]],[30,[0,-1]],[68,[-1,0]],[104,[0,-1]]])
film(317)
```

### Turn 1579 · 08:34:39

I’ll loop around the pit’s east end and cross west to the stone path.
```python
pad([[34,[1,0]],[26,[0,-1]],[91,[-1,0]],[148,[0,-1]]])
film(320)
```

### Turn 1580 · 08:34:48

I’ll reverse the west-wall route to reach the stairs down to room two.
```python
pad([[12,[1,0]],[57,[0,-1]],[30,[-1,0]],[36,[0,-1]],[56,[1,0]],[109,[0,-1]]])
film(319)
```

### Turn 1581 · 08:34:57

I’ll go north around this boulder, turn east and descend the stairs.
```python
pad([[28,[0,1]],[35,[1,0]],[175,[0,-1]],[59,[1,0]]])
film(320)
```

### Turn 1582 · 08:35:12

I’ll go a little farther north to clear the rock before turning toward the stairs.
```python
pad([[40,[0,1]],[35,[1,0]],[180,[0,-1]]])
film(277)
```

### Turn 1583 · 08:35:23

I’ll go around the east side of room two and cross west past Oliver.
```python
pad([[6,[0,1]],[72,[1,0]],[14,[0,-1]],[34,[1,0]],[47,[0,-1]],[114,[-1,0]]])
film(310)
```

### Turn 1584 · 08:35:35

I’ll go all the way to the east wall before turning south past those pits.
```python
pad([[62,[1,0]],[42,[0,-1]],[93,[-1,0]],[15,[0,1]],[65,[-1,0]]])
film(300)
```

### Turn 1585 · 08:35:44

I’ll step below Oliver, cross the top of his platform, and head southwest toward Kiera’s checkpoint.
```python
pad([[12,[0,-1]],[42,[-1,0]],[14,[0,1]],[58,[-1,0]],[45,[0,-1]]])
film(195)
```

### Turn 1586 · 08:35:52

I’ll follow the safe zigzag south to the first staircase.
```python
pad([[19,[-1,0]],[48,[0,-1]],[18,[1,0]],[26,[0,-1]],[54,[1,0]],[132,[0,-1]]])
film(317)
```

### Turn 1587 · 08:36:02

I’ll descend to room one and follow the west side around the pits.
```python
pad([[102,[0,-1]],[62,[-1,0]],[70,[0,-1]],[62,[1,0]]])
film(315)
```

### Turn 1588 · 08:36:12

I’ll round the pit on the left and return to Abigail’s platform.
```python
pad([[20,[-1,0]],[38,[0,-1]],[68,[1,0]],[61,[0,-1]]])
film(208)
``` endf more d6d8e7?

### Turn 1589 · 08:36:21

I’ll go east around the last barrier and head south to the mission entrance.
```python
pad([[10,[0,1]],[61,[1,0]],[42,[0,-1]],[65,[-1,0]],[118,[0,-1]]])
film(318)
```

### Turn 1590 · 08:36:31

I’ll take the exit stairs and confirm that I want to leave for now.
```python
pad([[13,[-1,0]],[94,[0,-1]]])
advance()
```

> Did you need something?  
> What was the mission?  

### Turn 1591 · 08:36:41

I’ll withdraw so I can box Tide and train the team before Gordie.
```python
pick("I want to withdraw")
r=scene()
if "Yes" in str(r["state"].get("text",[])):
    pick("Yes")
    scene()
```

> Did you need something?  
> What was the mission?  
> time you give the mission a try. So, are you sure?  
> Then I look forward to your next attempt!  
> without pushing yourself at least a little.  

### Turn 1592 · 08:36:56

I’ll leave the stadium and open the Pokémon Boxes from the field.
```python
stick(0,-1,120)
wait(42)
press("X")
press("A")
wait(30)
press("R")
wait(38)
```

> Hey, I know that Trainer! He’s pretty famous!  
> Challenge the next Gym at Circhester Stadium!  
> You can keep extra Pokémon in your Pokémon Boxes. You’ve got your own Boxes in the Pokémon storage system, which you can access at the Rotom Information terminals (Rotomi) found in Pokémon Centers everywhere. You can retrieve Pokémon from your Boxes at any Rotomi you visit, too!  

### Turn 1593 · 08:37:14

I’ll dismiss the tutorial and inspect Clay in the second row of Box 1.
```python
press("B")
press("DOWN")
press("RIGHT")
wait(18)
```

> You can keep extra Pokémon in your Pokémon Boxes. You’ve got your own Boxes in the Pokémon storage system, which you can access at the Rotom Information terminals (Rotomi) found in Pokémon Centers everywhere. You can retrieve Pokémon from your Boxes at any Rotomi you visit, too!  

### Turn 1594 · 08:37:25

I’ll move Clay into Tide’s party slot and check Clay’s stats and moves.
```python
press("A")
pick("Move")
press("LEFT")
r=press("LEFT")
if "Tide" in str(r.get("cursor")) or r.get("cursor",["",900])[1]<430:
    press("A")
    wait(18)
    press("PLUS")
```

> What do you want to do with Clay?  

### Turn 1595 · 08:37:42

I’ll check the Bag for training candy and TM Dig, since Clay currently has no Ground attack.
```python
press("B")
wait(35)
press("B")
wait(25)
press("RIGHT")
press("A")
wait(25)
for i in range(5):
    r=press("RIGHT")
    if "Other Items" in str(r.get("text",[])): break
```

> Challenge the next Gym at Circhester Stadium!  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> A device for catching wild Pokémon. It’s thrown like a ball at a Pokémon, comfortably encapsulating its target.  
> An item that sharply boosts the Attack stat of a Pokémon during a battle. It wears off once the Pokémon is withdrawn.  
> A Berry to be consumed by Pokémon. If a Pokémon holds one, it can recover from paralysis on its own in battle.  
> An item to be held by a Pokémon. A Pokémon holding this peculiar stone is prevented from evolving.  

### Turn 1596 · 08:38:02

I’ll check who can learn Dig, which becomes Max Quake while Dynamaxed.
```python
press("RIGHT")
wait(15)
```

> An item to be held by a Pokémon. A Pokémon holding this peculiar stone is prevented from evolving.  
> Star-shaped rays are shot at opposing Pokémon. This attack never misses.  

### Turn 1597 · 08:38:11

I’ll select TM15 Dig and check Clay’s compatibility.
```python
for _ in range(6):
    press("DOWN")
r=screen()
if any(t=="Dig" and y==848 for t,x,y in r["text"]):
    press("A")
```

> Star-shaped rays are shot at opposing Pokémon. This attack never misses.  
> The user scatters curious leaves that chase the target. This attack never misses.  
> The user traps the target in a violent swirling whirlpool for four to five turns.  
> The user gets revenge for a fainted ally. If an ally fainted in the previous turn, this move’s power is increased.  
> The user shoots a sinister flame at the target to inflict a burn.  
> The user burrows into the ground, then attacks on the next turn.  

### Turn 1598 · 08:38:23

I’ll teach Clay Dig in place of Mega Punch, keeping Iron Defense for physical opponents.
```python
pick("Use this item")
wait(18)
press("DOWN")
press("A")
advance()
if "Yes" in str(screen().get("text",[])):
    pick("Yes")
    wait(42)
```

> The user burrows into the ground, then attacks on the next turn.  
> Which Pokémon will you use it on?  

### Turn 1599 · 08:38:31

I’ll confirm Clay and select Mega Punch to forget.
```python
press("A")
advance()
if "Yes" in str(screen().get("text",[])):
    pick("Yes")
    wait(45)
    pick("Mega Punch")
```

> The user burrows into the ground, then attacks on the next turn.  
> Which Pokémon will you use it on?  

### Turn 1600 · 08:38:37

I’ll retry the selection by name to confirm Clay as the recipient.
```python
pick("Clay")
advance()
if "Yes" in str(screen().get("text",[])):
    pick("Yes")
    wait(45)
    pick("Mega Punch")
```

> Which Pokémon will you use it on?  
> The user burrows into the ground, then attacks on the next turn.  
> You booted up the TM.  

### Turn 1601 · 08:38:43

I’ll advance the TM prompts and agree to replace a move.
```python
for i in range(5):
    r=press("A")
    r=wait(25)
    if "Yes" in str(r.get("text",[])):
        pick("Yes")
        wait(46)
        pick("Mega Punch")
        break
```

> You booted up the TM.  
> The user burrows into the ground, then attacks on the next turn.  
> The user hardens its body’s surface like iron, sharply raising its Defense stat.  

### Turn 1602 · 08:39:02

I replaced Iron Defense rather than Mega Punch, so I’ll keep X Defense handy and close the Bag to start training.
```python
for i in range(8):
    r=press("B")
    if not r.get("text"):
        r=wait(25)
        if not r.get("text"): break
```

> The user burrows into the ground, then attacks on the next turn.  
> Clay forgot Iron Defense!  
> And it learned Dig instead!  

### Turn 1603 · 08:39:50

I’ll put Dash in front and head south to train the team before challenging Gordie.
```python
swap("Dash","Oak")
press("PLUS")
walk_path([[6000,7050],[4300,7050],[4300,9900],[3700,9900],[3700,13600]])
```

> Challenge the next Gym at Circhester Stadium!  
> Which Pokémon do you want to swap with?  

### Turn 1604 · 08:40:34

I’ll ride past the Pokémon Center toward the southern exit to Route 8.
```python
go(3700,14900)
```

### Turn 1605 · 08:41:54

I’ll continue south from the restaurant toward Route 8.
```python
go(3700,14900)
```

### Turn 1606 · 08:41:59

I’ll steer straight down the street manually to bypass the false movement alert.
```python
pad([[4,[0,-1],"B"],[157,[0,-1]]])
```

> The Gym Challenge is reaching its end.  

### Turn 1607 · 08:42:07

I’ll veer right around the pedestrian and continue south.
```python
pad([[21,[0.9,-0.55]],[171,[0,-1]]])
```

### Turn 1608 · 08:42:15

I’ll move left of the fountain railing and take the stairs down to the city entrance.
```python
go(3580,14600)
```

### Turn 1609 · 08:42:21

I’ll give the pedestrian more clearance and ride south.
```python
pad([[14,[-1,0]],[144,[0,-1]]])
```

### Turn 1610 · 08:42:32

I’ll scout the snowy grass for Ice types Dash can knock out quickly.
```python
stick(0,-1,44)
```

### Turn 1611 · 08:42:42

I’ll enter the grass below the policeman to start training.
```python
stick(1,-0.32,38)
battle_wait()
```

> training partner.  
> You are challenged by Police Officer Bobby!  
> Police Officer Bobby sent out Arcanine!  
> I know you can do it!  
> Dash’s Attack fell!  

### Turn 1612 · 08:43:08

I’ll use an X Attack to reverse Intimidate and boost Dash for both of Bobby’s Pokémon.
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
> A device for catching wild Pokémon. It’s thrown like a ball at a Pokémon, comfortably encapsulating its target.  
> An item that sharply boosts the Attack stat of a Pokémon during a battle. It wears off once the Pokémon is withdrawn.  
> You used an X Attack.  
> Dash’s Attack rose sharply!  
> The opposing Arcanine used Extreme Speed!  
> Dash is buffeted by the hail!  
> The opposing Arcanine is buffeted by the hail!  

### Turn 1613 · 08:43:51

I’ll use Double Kick for reliable damage without risking a Pyro Ball miss.
```python
move("Double Kick")
```

> Dash used Double Kick!  
> A critical hit!  
> The Pokémon was hit 2 times!  
> The opposing Arcanine used Fire Fang!  
> It’s not very effective...  
> Dash is buffeted by the hail!  
> The opposing Arcanine is buffeted by the hail!  

### Turn 1614 · 08:44:24

I’ll finish Arcanine with Quick Attack.
```python
move("Quick Attack")
```

> The opposing Arcanine used Extreme Speed!  
> Dash used Quick Attack!  
> The opposing Arcanine fainted!  
> Your Pokémon gained Exp. Points!  
> Dash is buffeted by the hail!  
> Police Officer Bobby is about to send out Boltund.  

### Turn 1615 · 08:44:52

I’ll keep Dash in and use Blaze-boosted Flame Charge for an accurate knockout against Boltund.
```python
press("A")
press("B")
battle_wait()
move("Flame Charge")
```

> Police Officer Bobby is about to send out Boltund.  
> Will you switch your Pokémon?  
> Police Officer Bobby sent out Boltund!  
> Dash used Flame Charge!  
> The opposing Boltund fainted!  
> Your Pokémon gained Exp. Points!  
> Spark grew to Lv. 40!  
> Thorn grew to Lv. 37!  
> You defeated Police Officer Bobby!  
> compete! Good luck in the future!  
> You got 4,440 for winning!  

### Turn 1616 · 08:45:45

I’ll restore Dash’s HP before taking on any wild Pokémon.
```python
use_item("Hyper Potion","Dash")
```

> Challenge the next Gym at Circhester Stadium!  
> A medicine that can be used to revive a single Pokémon that has fainted. It also restores half of the Pokémon’s max HP.  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> A spray-type medicine for treating poisoning. It can be used to lift the effects of being poisoned from a single Pokémon.  
> A spray-type medicine for treating burns. It can be used to heal a single Pokémon suffering from a burn.  
> A spray-type medicine for treating wounds. It can be used to restore 120 HP to a single Pokémon.  
> Which Pokémon will you use it on?  

### Turn 1617 · 08:46:18

I’ll target the nearby Galarian Darumaka with Flame Charge for a quick knockout.
```python
stick(.28,-1,21)
r=battle_wait()
if r.get("outcome")=="commands" and any(t[0] in ("Darumaka","Snom","Snorunt") for t in r["state"]["text"]):
    move("Flame Charge")
```

### Turn 1618 · 08:46:28

I’ll turn back toward Darumaka and use Flame Charge if it engages.
```python
stick(-.68,.95,12)
wait(40)
r=battle_wait()
if r.get("outcome")=="commands" and any(t[0] in ("Darumaka","Snom","Snorunt") for t in r["state"]["text"]):
    move("Flame Charge")
```

> You encountered a wild Vanillish!  
> I know you can do it!  

### Turn 1619 · 08:46:39

I’ll use Flame Charge against Vanillish and leave the Route 8 catch at Golett.
```python
move("Flame Charge")
```

> Dash used Flame Charge!  
> It’s super effective!  
> The wild Vanillish fainted!  
> Your Pokémon gained Exp. Points!  
> Dash grew to Lv. 45!  

### Turn 1620 · 08:47:09

I’ll follow the grass west and use Flame Charge on another Ice type or Double Kick on Sneasel.
```python
stick(-1,-.21,39)
wait(48)
r=battle_wait()
if r["outcome"]=="commands":
    n=r["state"]["text"][0][0]
    if n=="Sneasel": move("Double Kick")
    elif n in ["Vanillish","Darumaka","Snorunt","Snom","Delibird"]: move("Flame Charge")
```

> You encountered a wild Sneasel!  
> I know you can do it!  
> Dash used Double Kick!  
> It’s super effective!  
> The Pokémon was hit 2 times!  
> The wild Sneasel fainted!  
> Your Pokémon gained Exp. Points!  
> Echo grew to Lv. 39!  

### Turn 1621 · 08:47:56

I’ll keep training in the grass and use Flame Charge on Sneasel too, since one hit should save time.
```python
stick(-1,-.27,43)
wait(42)
r=battle_wait()
if r["outcome"]=="commands":
    n=r["state"]["text"][0][0]
    if n in ["Vanillish","Darumaka","Snorunt","Snom","Delibird","Sneasel"]: move("Flame Charge")
``` end?

> You encountered a wild Sneasel!  
> I know you can do it!  
> Dash used Flame Charge!  
> It’s super effective!  
> The wild Sneasel fainted!  
> Your Pokémon gained Exp. Points!  

### Turn 1622 · 08:48:19

I’ll keep moving through the grass to build experience for Clay and Echo.
```python
stick(-1,-.27,45)
wait(38)
r=battle_wait()
if r["outcome"]=="commands":
    n=r["state"]["text"][0][0]
    if n in ["Vanillish","Darumaka","Snorunt","Snom","Delibird","Sneasel"]: move("Flame Charge")
```

> You encountered a wild Sneasel!  
> I know you can do it!  
> Dash used Flame Charge!  
> It’s super effective!  
> The wild Sneasel fainted!  
> Your Pokémon gained Exp. Points!  

### Turn 1623 · 08:48:43

I’ll use the steady stream of Sneasel here to keep training with Flame Charge.
```python
stick(-1,-.27,45)
r=battle_wait()
if r["outcome"]=="commands" and r["state"]["text"][0][0] in ["Vanillish","Darumaka","Snorunt","Snom","Delibird","Sneasel"]:
    move("Flame Charge")
```

> You encountered a wild Sneasel!  
> I know you can do it!  

### Turn 1624 · 08:49:02

I’ll have Dash knock out this level 39 Sneasel with Flame Charge.
```python
move("Flame Charge")
```

> Dash used Flame Charge!  
> It’s super effective!  
> The wild Sneasel fainted!  
> Your Pokémon gained Exp. Points!  

### Turn 1625 · 08:49:22

I’ll head into the northern grass for another favorable matchup.
```python
stick(-.55,1,37)
wait(65)
r=battle_wait()
if r["outcome"]=="commands" and r["state"]["text"][0][0] in ["Vanillish","Darumaka","Snorunt","Snom","Delibird","Sneasel"]:
    move("Flame Charge")
```

> You encountered a wild Sneasel!  
> I know you can do it!  

### Turn 1626 · 08:49:35

I’ll use Flame Charge again against Sneasel.
```python
move("Flame Charge")
```

> Dash used Flame Charge!  
> It’s super effective!  
> The wild Sneasel fainted!  
> Your Pokémon gained Exp. Points!  

### Turn 1627 · 08:49:52

I’ll train a little longer while I check how close the team is to leveling up.
```python
stick(1,-.42,25)
wait(90)
r=battle_wait()
if r["outcome"]=="quiet": r=battle_wait()
if r["outcome"]=="commands" and r["state"]["text"][0][0] in ["Vanillish","Darumaka","Snorunt","Snom","Delibird","Sneasel"]:
    move("Flame Charge")
```

### Turn 1628 · 08:50:06

I’ll loop back through the grass for another Ice-type battle.
```python
stick(-1,.21,35)
wait(80)
r=battle_wait()
if r["outcome"]=="quiet": r=battle_wait()
if r["outcome"]=="commands" and r["state"]["text"][0][0] in ["Vanillish","Darumaka","Snorunt","Snom","Delibird","Sneasel"]:
    move("Flame Charge")
```

> You encountered a wild Snorunt!  
> I know you can do it!  
> Dash used Flame Charge!  
> It’s super effective!  
> The wild Snorunt fainted!  
> Your Pokémon gained Exp. Points!  

### Turn 1629 · 08:50:45

I’ll ride northeast through the grass and look for one more quick knockout.
```python
stick(.91,.7,34)
wait(75)
r=battle_wait()
if r["outcome"]=="quiet": r=battle_wait()
if r["outcome"]=="commands" and r["state"]["text"][0][0] in ["Vanillish","Darumaka","Snorunt","Snom","Delibird","Sneasel"]:
    move("Flame Charge")
```

### Turn 1630 · 08:51:00

I’ll head back toward the eastern patch, where Vanillish gave the team more experience.
```python
stick(1,-.27,49)
wait(60)
r=battle_wait()
if r["outcome"]=="quiet": r=battle_wait()
if r["outcome"]=="commands" and r["state"]["text"][0][0] in ["Vanillish","Darumaka","Snorunt","Snom","Delibird","Sneasel"]:
    move("Flame Charge")
```

> You encountered a wild Snorunt!  
> I know you can do it!  
> Dash used Flame Charge!  
> It’s super effective!  
> The wild Snorunt fainted!  
> Your Pokémon gained Exp. Points!  

### Turn 1631 · 08:51:28

I’ll review whether Echo can safely handle Gordie with Dig and X items instead of spending another two levels’ worth of battles evolving Clay.
```python
strategy_time("Gordie alternate: teach Echo Lucario Dig over Quick Attack. Oak Leaf Blade Barbaracle. Echo vs Shuckle Aura Sphere, then set up X Defense and 2 X Attacks on Stonjourner to Dynamax Max Steelspike then Max Quake GMax Coalossal 4x. Evaluate Power Split, Rock Tomb speed, crit, order, and Max Flare. Clay Lv40 needs 14k more EXP via 35-42 wild Sneasels (~45 min) to evolve; worth it?")
```

### Strategy time · 08:54:26

We’re a Badge and nearly three and a half hours ahead, so I’ll spend some of that lead evolving Clay while the whole team gains experience. Golurk’s immunity to Body Slam and resistance to Rock make it a safer setup choice than Lucario, especially if Shuckle uses Power Split first.
```python
plan_write("16:37:53 vs Opus 20:06:04 Stow-on-Side 4 badges 4 losses. Us 5 badges ONE LOSS Tide Gastrodon, boxed NEVER USE. Champion first, then minimize real + command game time + 1h/death. Fast text, Switch, autosave ON, Battle Effects ON mandatory. Catch limit 45. Story through Hammerlocke/Route7 Hop, Routes7/8 complete. Circhester Gym all 4 trainers beaten, Tide died to Wendy Sudowoodo Wood Hammer. Withdrew before Gordie, boxed Tide for Clay, taught Clay TM15 Dig. Must redo puzzle. Bobby policeman Arcanine Boltund beaten. CURRENT biking Route8 Steamdrift Way x3855 z16863 in eastern grass, place says Circhester, BOTH catches used. Train here until Clay evolves Lv43 (~11.5k more exp, 30-35 KOs ~35-45 min worthwhile for whole team to gain 2-4 levels safely). Dash lead Charcoal Flame Charge 12 PP OHKOs Sneasel Vanillish Snorunt Snom Darumaka Delibird; Double Kick 28 PP OHKOs Sneasel too. Use Double Kick for Sneasel to conserve Flame Charge. Stick through grass (east patch x3900 z17000 to x4300 z16200, west x2200-3000 z17000), Sneasel often auto engage even standing. stick then wait(60); r=battle_wait(); if r['outcome']=='quiet': r=battle_wait(); if r['outcome']=='commands': n=r['state']['text'][0][0]; check species then move accordingly. Keep Clay back. After training swap Oak lead, north x3500 z15000, Center x2790 z12940 heal. Street x3600 north z9900 east x4300 north up ramp z7050 east x6000 north stadium door. Desk x2396 z1939.\nTeam full HP/Atk/Def/SpA/SpD/Spe: Dash Cinderace45 Blaze Charcoal Dmax3 140/126/83/72/79/119 Double Kick Flame Charge Pyro Ball Quick Attack. Clay Golett40 Klutz 98/68/42/35/51/34 Dig Mega Punch Shadow Ball Heavy Slam. Spark Boltund40 Strong Jaw 109/93/66/88/59/104 Spark Charm Nuzzle Crunch. Echo Lucario39 Inner Focus 107/102/68/100/74/84 Metal Claw Aura Sphere Bone Rush Quick Attack. Oak Shiftry39 Chlorophyll 128/91/60/78/63/84 Leaf Blade Razor Leaf Astonish Growth. Thorn Skorupi37 Battle Armor 87/45/77/37/55/54 Bug Bite Venoshock Knock Off Night Slash evolves40. ₽86996 16 Poké 3 Premier 5 Great 10 Ultra 10 Super 8 Hyper 10 Dolls 4 X Attack 4 X Defense 3 X Sp Atk 2 X Sp Def. Motostoke lower Center x29900 z17315 right vendor X items.\nGordie: Oak outspeed Barbaracle40 4x Leaf Blade before Shell Smash. Echo Aura Sphere Shuckle40 resists Rock 4x beware Power Split. Fresh evolved Clay vs Stonjourner41 immune Body Slam resists Rock Tomb; X Defense then X Attack x2 heal then Dynamax Max Quake Stonjourner and GMax Coalossal42 4x Ground weak. If Stonjourner first use Echo Aura Sphere on both, fresh Clay Dynamax Max Quake Coalossal. Verify order. Switch announcement A pick Switch Pokémon wait25 pick name pick Swap Pokémon battle_wait; A B battle_wait stay.\nDetector pad frames room1 N32 E65 N40 W58 N68 Abigail then W64 N69 E60 N82 N135 stairs. Room2 x2600 z10300 N89 W52 N25 W14 N89 Kiera then x2070 north z8230 east Oliver. From x2513 z8088 S32 E106 N85 W75 N19 W48 N182 stairs then N143. Room3 sandstorm x2600 z6428 N44 W72 N124 E27 N110 W12 N125 Wendy. From x2328 z4055 S9 E67 N120 then W49 N157 then W21 N156 x2600 last pit reset z2520 W52 N73 E51 N106 clears mission to final landing then stairs. Pits reset checkpoint no damage.")
say("There’s room on the stage for two, but I’m keeping the center spot warm!")
```

### Turn 1632 · 08:54:32

I’ll ride into the eastern grass and save Flame Charge PP by using Double Kick against Sneasel.
```python
stick(.69,1,29)
wait(60)
r=battle_wait()
if r["outcome"]=="quiet": r=battle_wait()
if r["outcome"]=="commands":
    n=r["state"]["text"][0][0]
    if n=="Sneasel": move("Double Kick")
    elif n in ["Vanillish","Darumaka","Snorunt","Snom","Delibird"]: move("Flame Charge")
```

### Turn 1633 · 08:54:44

I’ll ride back down the length of the grass to find another battle.
```python
pad([[28,[-.27,-1]],[22,[-.95,-.37]]])
wait(50)
r=battle_wait()
if r["outcome"]=="quiet": r=battle_wait()
if r["outcome"]=="commands":
    n=r["state"]["text"][0][0]
    if n=="Sneasel": move("Double Kick")
    elif n in ["Vanillish","Darumaka","Snorunt","Snom","Delibird"]: move("Flame Charge")
```

> You encountered a wild Snom!  
> I know you can do it!  
> Dash used Flame Charge!  
> It’s super effective!  
> The wild Snom fainted!  
> Your Pokémon gained Exp. Points!  
> Oak grew to Lv. 40!  

### Turn 1634 · 08:55:27

Oak is level 40 now, so I’ll keep working toward Clay’s evolution with another pass through the grass.
```python
stick(-1,-.25,38)
wait(50)
r=battle_wait()
if r["outcome"]=="quiet": r=battle_wait()
if r["outcome"]=="commands":
    n=r["state"]["text"][0][0]
    if n=="Sneasel": move("Double Kick")
    elif n in ["Vanillish","Darumaka","Snorunt","Snom","Delibird"]: move("Flame Charge")
```

> You encountered a wild Snorunt!  
> I know you can do it!  
> Dash used Flame Charge!  
> It’s super effective!  
> The wild Snorunt fainted!  
> Your Pokémon gained Exp. Points!  

### Turn 1635 · 08:55:57

I’ll check the far end of this patch for another Sneasel or Vanillish.
```python
pad([[16,[1,-.22]],[28,[.3,1]]])
wait(50)
r=battle_wait()
if r["outcome"]=="quiet": r=battle_wait()
if r["outcome"]=="commands":
    n=r["state"]["text"][0][0]
    if n=="Sneasel": move("Double Kick")
    elif n in ["Vanillish","Darumaka","Snorunt","Snom","Delibird"]: move("Flame Charge")
```

### Turn 1636 · 08:56:10

I’ll sweep back through the grass, keeping Dash ready for another encounter.
```python
pad([[22,[-.23,-1]],[24,[-1,-.4]]])
wait(50)
r=battle_wait()
if r["outcome"]=="quiet": r=battle_wait()
if r["outcome"]=="commands":
    n=r["state"]["text"][0][0]
    if n=="Sneasel": move("Double Kick")
    elif n in ["Vanillish","Darumaka","Snorunt","Snom","Delibird"]: move("Flame Charge")
```

> You encountered a wild Snom!  
> I know you can do it!  
> Dash used Flame Charge!  
> It’s super effective!  
> A critical hit!  
> The wild Snom fainted!  
> Your Pokémon gained Exp. Points!  

### Turn 1637 · 08:56:37

I’ll look for a three-star Max Raid that Dash can safely beat for Exp. Candy, since Snom gives Clay very little experience.
```python
press("X")
press("PLUS")
wait(40)
```

> Challenge the next Gym at Circhester Stadium!  

### Turn 1638 · 08:56:46

I’ll move the map toward the Wild Area to choose a landing spot near the dens.
```python
stick(-.52,-1,45)
```

> Challenge the next Gym at Circhester Stadium!  

### Turn 1639 · 08:56:53

I’ll aim for the Wild Area Station taxi point.
```python
stick(1,.61,15)
```

> Challenge the next Gym at Circhester Stadium!  

### Turn 1640 · 08:56:58

I’ll fly to the Meetup Spot and check for nearby raid beams.
```python
press("A")
pick("Yes")
wait(180)
```

> Challenge the next Gym at Circhester Stadium!  
> to the Meetup Spot?  

### Turn 1641 · 08:57:14

I’ll ride north into Rolling Fields and scan the horizon for active dens.
```python
pad([[5,[0,1],"B"],[98,[0,1]]])
```

### Turn 1642 · 08:57:19

I’ll turn west toward the cluster of red raid beams.
```python
walk("northwest",3800,center=True)
```

### Turn 1643 · 08:57:26

I’ll steer left of Onix and ride toward the beams beyond the trees.
```python
pad([[44,[-.46,1]],[5,[.17,1],"B"],[118,[.17,1]]])
```

> You encountered a wild Vulpix!  

### Turn 1644 · 08:57:35

I’ll run from Vulpix and get back to the raid search.
```python
battle_wait()
pick("Run")
battle_wait()
```

> I know you can do it!  
> The sunlight is harsh!  
> You got away safely!  

### Turn 1645 · 08:57:53

I’ll boost through the gap in the trees to get a clearer view of the dens.
```python
pad([[6,[0,1],"B"],[150,[0,1]]])
```

### Turn 1646 · 08:58:01

I’ll ride straight toward the nearest red beam.
```python
pad([[175,[0,1]],[6,[0,1],"B"],[80,[0,1]]])
```

### Turn 1647 · 08:58:09

I’ll approach the den on this side of the bridge.
```python
stick(0,1,120)
``` creativeamore infoNeed avoid rare one stars if so can clear?

> You encountered a wild Dwebble!  

### Turn 1648 · 08:58:18

I’ll flee from Dwebble and keep heading toward the den.
```python
battle_wait()
pick("Run")
battle_wait()
stick(0,1,74)
```

> I know you can do it!  
> You got away safely!  

### Turn 1649 · 08:58:35

I’ll run from Tympole and boost out of the grass.
```python
battle_wait()
pick("Run")
battle_wait()
pad([[6,[0,1],"B"],[78,[0,1]]])
```

> You encountered a wild Tympole!  
> I know you can do it!  
> You got away safely!  

### Turn 1650 · 08:58:55

I’ll inspect the den’s star rating and Pokémon silhouette before deciding whether to battle.
```python
stick(0,1,9)
press("A")
advance()
wait(35)
```

> There’s energy pouring out from the den!  

### Turn 1651 · 08:59:02

I’ll collect the Watts and open the raid preview.
```python
press("A")
wait(60)
press("A")
wait(65)
```

> There’s energy pouring out from the den!  
> You gained 300 W!  

### Turn 1652 · 08:59:14

I’ll skip this one-star Water raid and check the beam across the bridge.
```python
press("UP")
press("A")
wait(50)
```

### Turn 1653 · 08:59:23

I’ll skirt the lakeshore to reach the bridge entrance.
```python
pad([[24,[-1,-.08]],[95,[-.45,1]]])
```

### Turn 1654 · 08:59:29

I’ll rotate the camera to locate the bridge from the shoreline.
```python
pad([[32,[0,0],None,[1,0]]])
```

### Turn 1655 · 08:59:37

I’ll ride toward the bridge stairs, keeping the lake on my left.
```python
stick(.43,1,80)
```

### Turn 1656 · 08:59:43

I’ll circle around the railing and line up for the crossing.
```python
pad([[22,[.98,-.58]],[15,[1,.24]]])
```

### Turn 1657 · 08:59:48

I’ll ride due north along the bridge toward the far shore.
```python
walk("north",6600,center=True)
```

### Turn 1658 · 08:59:54

I’ll turn the camera left to bring the bridge back into view.
```python
pad([[32,[0,0],None,[-1,0]]])
```

### Turn 1659 · 09:00:02

I’ll angle left onto the stairs, then straighten out across the bridge.
```python
pad([[27,[-.34,1]],[192,[.1,1]]])
```

> You encountered a wild Tympole!  
> I know you can do it!  

### Turn 1660 · 09:00:10

I’ll escape Tympole and ride onto the bridge.
```python
battle_wait()
pick("Run")
battle_wait()
pad([[27,[-.34,1]],[192,[.1,1]]])
```

> You got away safely!  

### Turn 1661 · 09:00:25

I’ll pan right to find the den by the far end of the bridge.
```python
pad([[43,[0,0],None,[1,0]]])
```

### Turn 1662 · 09:00:31

I’ll turn back toward the hill to locate the nearest active den.
```python
pad([[67,[0,0],None,[-1,0]]])
film(72)
```

### Turn 1663 · 09:00:39

I’ll check the shoreline behind me before committing to the uphill beam.
```python
pad([[47,[0,0],None,[-1,0]]])
film(65)
```

### Turn 1664 · 09:00:46

I’ll ride right toward the glowing den beside the bridge and inspect it.
```python
stick(1,.45,24)
press("A")
```

### Turn 1665 · 09:00:53

I’ll turn toward the beam, collect its Watts, and check the raid.
```python
stick(-.49,1,21)
s=press("A")
if s.get("text"):
    wait(45)
    press("A")
    wait(70)
    press("A")
    wait(40)
```

> There’s energy pouring out from the den!  
> You gained 300 W!  

### Turn 1666 · 09:01:09

Both nearby dens were one-star raids, so I’ll return to Circhester for more reliable training.
```python
press("UP")
press("A")
wait(40)
press("X")
press("PLUS")
wait(45)
```

### Turn 1667 · 09:01:22

I’ll open the map and look at Route 7, where evolved Dark types should give Echo and Clay more experience per battle.
```python
press("X")
press("PLUS")
wait(50)
```

> Challenge the next Gym at Circhester Stadium!  

### Turn 1668 · 09:01:33

I’ll move the cursor to eastern Hammerlocke for quick access to Route 7.
```python
stick(.67,1,17)
```

> Challenge the next Gym at Circhester Stadium!  

### Turn 1669 · 09:01:39

I’ll adjust southwest to the Hammerlocke taxi point.
```python
stick(-.84,-1,10)
```

> Challenge the next Gym at Circhester Stadium!  

### Turn 1670 · 09:01:45

I’ll select Hammerlocke and check which Pokémon Center the taxi serves.
```python
stick(.62,.97,2)
press("A")
```

> Challenge the next Gym at Circhester Stadium!  

### Turn 1671 · 09:01:52

That’s Motostoke, so I’ll cancel and scroll north to Hammerlocke.
```python
press("B")
stick(.1,1,22)
```

> Challenge the next Gym at Circhester Stadium!  

### Turn 1672 · 09:02:03

I’ll fly to Hammerlocke’s eastern Pokémon Center to reach Route 7.
```python
s=stick(0,-1,5)
if any(t[0]=="Hammerlocke" for t in s.get("text",[])):
    press("A")
    pick("Yes")
    wait(170)
```

> Challenge the next Gym at Circhester Stadium!  

### Turn 1673 · 09:02:09

I’ll nudge the cursor down onto the Center icon and confirm the flight.
```python
stick(.33,-1,2)
press("A")
pick("Yes")
wait(165)
```

> Challenge the next Gym at Circhester Stadium!  

### Turn 1674 · 09:02:27

I’ll ride east across the bridge to Route 7’s grass.
```python
press("PLUS")
pad([[15,[0,-1]],[5,[1,0],"B"],[256,[1,0]]])
```

### Turn 1675 · 09:02:38

I’ll move north around the lamppost and continue east.
```python
pad([[13,[0,1]],[212,[1,0]]])
```

> Challenge the next Gym at Circhester Stadium!  

### Turn 1676 · 09:02:46

I’ll cross Route 7’s bridge and scout the first patch of grass.
```python
stick(1,0,163)
```

### Turn 1677 · 09:02:55

I’ll check which wild Pokémon are roaming near the model before choosing a training target.
```python
stick(1,.18,53)
```

### Turn 1678 · 09:03:03

I’ll put Echo in front to train directly against Liepard with Aura Sphere.
```python
swap("Echo","Dash")
stick(-1,.42,38)
wait(60)
r=battle_wait()
if r["outcome"]=="quiet": r=battle_wait()
if r["outcome"]=="commands" and r["state"]["text"][0][0] in ["Liepard","Perrserker","Thievul","Morpeko"]:
    move("Aura Sphere")
```

> Challenge the next Gym at Circhester Stadium!  
> Which Pokémon do you want to swap with?  
> You encountered a wild Liepard!  
> I know you can do it!  
> The wild Liepard used Nasty Plot!  
> The wild Liepard’s Sp. Atk rose sharply!  
> Echo used Aura Sphere!  
> It’s super effective!  
> The wild Liepard fainted!  
> Your Pokémon gained Exp. Points!  
> Clay grew to Lv. 41!  
> Spark grew to Lv. 41!  
> the move Charge.  
> replaced with Charge?  

### Turn 1679 · 09:04:30

I’ll keep Spark’s current moves and look for another Liepard, since that battle gave Clay 657 experience.
```python
pick("Keep old moves")
battle_wait()
wait(25)
```

> replaced with Charge?  

### Turn 1680 · 09:04:44

I’ll loop through this patch and use Aura Sphere on any Dark types Echo encounters.
```python
spin("right",69)
wait(40)
r=battle_wait()
if r["outcome"]=="quiet": r=battle_wait()
if r["outcome"]=="commands" and r["state"]["text"][0][0] in ["Liepard","Perrserker","Thievul","Morpeko","Galarian Meowth","Meowth"]:
    move("Aura Sphere")
```

> You encountered a wild Thievul!  
> I know you can do it!  
> Echo used Aura Sphere!  
> It’s super effective!  
> The wild Thievul fainted!  
> Your Pokémon gained Exp. Points!  
> Echo grew to Lv. 40!  
> the move Swords Dance.  
> replaced with Swords Dance?  

### Turn 1681 · 09:05:27

I’ll teach Echo Swords Dance over Quick Attack for physical setup and access to Max Guard.
```python
pick("Forget an old move")
wait(35)
press("UP")
```

> replaced with Swords Dance?  
> The target is raked with steel claws. This may also raise the user’s Attack stat.  
> A frenetic dance to uplift the fighting spirit. This sharply raises the user’s Attack stat.  

### Turn 1682 · 09:05:37

I’ll confirm Quick Attack as the move to forget.
```python
pick("Quick Attack")
wait(25)
if any(t[0]=="Yes" for t in screen().get("text",[])): pick("Yes")
battle_wait()
```

### Turn 1683 · 09:05:43

I’ll move up one slot manually and confirm the replacement.
```python
press("UP")
press("A")
wait(25)
if any(t[0]=="Yes" for t in screen().get("text",[])): pick("Yes")
battle_wait()
```

> The user lunges at the target at a speed that makes it almost invisible. This move always goes first.  
> and learn Swords Dance?  
> Echo forgot Quick Attack!  
> And it learned Swords Dance instead!  
> Thorn grew to Lv. 38!  

### Turn 1684 · 09:06:12

I’ll keep Echo training here with Aura Sphere while Clay gains shared experience.
```python
spin("right",100)
wait(45)
r=battle_wait()
if r["outcome"]=="quiet": r=battle_wait()
if r["outcome"]=="commands" and r["state"]["text"][0][0] in ["Liepard","Perrserker","Thievul","Morpeko","Meowth"]:
    move("Aura Sphere")
```

> You encountered a wild Galvantula!  
> I know you can do it!  
> Your team is too nervous to eat Berries!  

### Turn 1685 · 09:06:30

I’ll switch to Dash for a super-effective Flame Charge against Galvantula.
```python
pick("Pokémon")
wait(25)
pick("Dash")
pick("Swap Pokémon")
r=battle_wait()
if r["outcome"]=="commands" and any(t[0]=="Dash" for t in r["state"]["text"]): move("Flame Charge")
```

> The Pokémon’s intensely focused, and that protects the Pokémon from flinching.  
> The Pokémon can’t use any held items.  
> The Pokémon’s strong jaw boosts the power of its biting moves.  
> Powers up Fire-type moves when the Pokémon’s HP is low.  
> Echo, switch out!  
> The wild Galvantula used Slash!  
> The wild Galvantula used Sucker Punch!  
> Dash used Flame Charge!  
> It’s super effective!  
> The wild Galvantula fainted!  
> Your Pokémon gained Exp. Points!  
> Dash grew to Lv. 46!  
> the move Bounce.  
> replaced with Bounce?  

### Turn 1686 · 09:07:33

I’ll replace Quick Attack with Bounce so Dash can use Max Airstream to boost Speed in major battles.
```python
pick("Forget an old move")
wait(40)
press("UP")
s=press("UP")
if s.get("cursor",[""])[0]=="Quick Attack":
    press("A")
    wait(65)
    pick("Yes")
    battle_wait()
```

> replaced with Bounce?  
> The target is quickly kicked twice in succession using both feet.  
> The user bounces up high, then drops on the target on the second turn. This may also leave the target with paralysis.  
> The user lunges at the target at a speed that makes it almost invisible. This move always goes first.  
> and learn Bounce?  
> Dash forgot Quick Attack!  
> And it learned Bounce instead!  

### Turn 1687 · 09:09:35

I’ll use Echo’s super-effective Aura Sphere to knock out Perrserker and keep training the team.  
```python
move("Aura Sphere")
```

> Echo used Aura Sphere!  
> It’s super effective!  
> The wild Perrserker fainted!  
> Your Pokémon gained Exp. Points!  

### Turn 1688 · 09:10:05

I’ll circle in the grass for another encounter and use Aura Sphere against a Fighting-weak opponent.  
```python
spin("right",120)
wait(45)
r=battle_wait()
if r["outcome"]=="quiet": r=battle_wait()
if r["outcome"]=="commands" and r["state"]["text"][0][0] in ["Perrserker","Thievul","Liepard","Morpeko"]:
    move("Aura Sphere")
```

> You encountered a wild Perrserker!  
> I know you can do it!  
> Echo used Aura Sphere!  
> It’s super effective!  
> The wild Perrserker fainted!  
> Your Pokémon gained Exp. Points!  

### Turn 1689 · 09:10:29

I’ll keep training here, where Echo can reliably defeat Perrserker in one hit.  
```python
spin("right",120)
wait(40)
r=battle_wait()
if r["outcome"]=="quiet": r=battle_wait()
if r["outcome"]=="commands" and r["state"]["text"][0][0] in ["Perrserker","Thievul","Liepard","Morpeko"]:
    move("Aura Sphere")
```

> You encountered a wild Perrserker!  
> I know you can do it!  
> Echo used Aura Sphere!  
> It’s super effective!  
> The wild Perrserker fainted!  
> Your Pokémon gained Exp. Points!  
> Echo grew to Lv. 41!  

### Turn 1690 · 09:10:58

I’ll ride toward the visible Perrserker and use Aura Sphere if I encounter it.  
```python
stick(1,0.22,40)
wait(50)
r=battle_wait()
if r["outcome"]=="quiet": r=battle_wait()
if r["outcome"]=="commands" and r["state"]["text"][0][0] in ["Perrserker","Thievul","Liepard","Morpeko"]:
    move("Aura Sphere")
``` reverse engineered?

> You encountered a wild Perrserker!  
> I know you can do it!  
> Echo used Aura Sphere!  
> It’s super effective!  
> The wild Perrserker fainted!  
> Your Pokémon gained Exp. Points!  

### Turn 1691 · 09:11:21

I’ll search this grass patch for another favorable matchup to bring Clay closer to evolving.  
```python
spin("right",100)
wait(40)
r=battle_wait()
if r["outcome"]=="quiet": r=battle_wait()
if r["outcome"]=="commands" and r["state"]["text"][0][0] in ["Perrserker","Thievul","Liepard","Morpeko"]:
    move("Aura Sphere")
```

> You encountered a wild Perrserker!  
> I know you can do it!  
> Echo used Aura Sphere!  
> It’s super effective!  
> The wild Perrserker fainted!  
> Your Pokémon gained Exp. Points!  
> Spark grew to Lv. 42!  
> Oak grew to Lv. 41!  

### Turn 1692 · 09:11:47

I’ll let the nearby Perrserker approach and use Aura Sphere again.  
```python
spin("right",90)
wait(40)
r=battle_wait()
if r["outcome"]=="quiet": r=battle_wait()
if r["outcome"]=="commands" and r["state"]["text"][0][0] in ["Perrserker","Thievul","Liepard","Morpeko"]:
    move("Aura Sphere")
```

> You encountered a wild Perrserker!  
> I know you can do it!  
> Echo used Aura Sphere!  
> It’s super effective!  
> The wild Perrserker fainted!  
> Your Pokémon gained Exp. Points!  

### Turn 1693 · 09:12:08

I’ll stay at this productive spot and take down the next Perrserker with Aura Sphere.  
```python
wait(55)
r=battle_wait()
if r["outcome"]=="quiet": r=battle_wait()
if r["outcome"]=="commands" and r["state"]["text"][0][0] in ["Perrserker","Thievul","Liepard","Morpeko"]:
    move("Aura Sphere")
```

> You encountered a wild Perrserker!  
> I know you can do it!  
> Echo used Aura Sphere!  
> It’s super effective!  
> The wild Perrserker fainted!  
> Your Pokémon gained Exp. Points!  
> Echo grew to Lv. 42!  
> Clay grew to Lv. 42!  

### Turn 1694 · 09:12:33

Clay is one level from evolving, so I’ll keep using Echo to earn shared experience.  
```python
r=battle_wait()
if r["outcome"]=="quiet": r=battle_wait()
if r["outcome"]=="commands" and r["state"]["text"][0][0] in ["Perrserker","Thievul","Liepard","Morpeko"]:
    move("Aura Sphere")
```

> You encountered a wild Perrserker!  
> I know you can do it!  
> Echo used Aura Sphere!  
> It’s super effective!  
> The wild Perrserker fainted!  
> Your Pokémon gained Exp. Points!  
> Thorn grew to Lv. 39!  
> the move Cross Poison.  
> replaced with Cross Poison?  

### Turn 1695 · 09:12:56

I’ll replace Thorn’s Venoshock with Cross Poison, which uses its stronger physical Attack stat.  
```python
pick("Forget an old move")
wait(35)
s=press("DOWN")
if s.get("cursor",[""])[0]=="Venoshock":
    press("A")
    wait(50)
    pick("Yes")
    battle_wait()
```

> replaced with Cross Poison?  
> The user bites the target. If the target is holding a Berry, the user eats it and gains its effect.  
> The user drenches the target in a special poisonous liquid. This move’s power is doubled if the target is poisoned.  
> and learn Cross Poison?  
> Thorn forgot Venoshock!  
> And it learned Cross Poison instead!  

### Turn 1696 · 09:13:11

I’ll resume training with Echo against the next Fighting-weak wild Pokémon.  
```python
r=battle_wait()
if r["outcome"]=="field":
    spin("right",90)
    wait(40)
    r=battle_wait()
if r["outcome"]=="quiet": r=battle_wait()
if r["outcome"]=="commands" and r["state"]["text"][0][0] in ["Perrserker","Thievul","Liepard","Morpeko"]:
    move("Aura Sphere")
```

> You encountered a wild Perrserker!  
> I know you can do it!  
> Echo used Aura Sphere!  
> It’s super effective!  
> The wild Perrserker fainted!  
> Your Pokémon gained Exp. Points!  

### Turn 1697 · 09:13:41

I’ll head toward Thievul while avoiding Galvantula and use Aura Sphere on a favorable encounter.  
```python
stick(-1,-0.18,22)
wait(45)
r=battle_wait()
if r["outcome"]=="quiet": r=battle_wait()
if r["outcome"]=="commands" and r["state"]["text"][0][0] in ["Perrserker","Thievul","Liepard","Morpeko"]:
    move("Aura Sphere")
```

> You gained 267 W!  

### Turn 1698 · 09:13:49

With the Watt message cleared, I’ll ride west toward Thievul.  
```python
stick(-1,-0.12,22)
wait(45)
r=battle_wait()
if r["outcome"]=="quiet": r=battle_wait()
if r["outcome"]=="commands" and r["state"]["text"][0][0] in ["Perrserker","Thievul","Liepard","Morpeko"]:
    move("Aura Sphere")
```

> You encountered a wild Perrserker!  
> I know you can do it!  
> Echo used Aura Sphere!  
> It’s super effective!  
> The wild Perrserker fainted!  
> Your Pokémon gained Exp. Points!  

### Turn 1699 · 09:14:10

I’ll check whether another Perrserker has already approached before moving through the grass.  
```python
r=battle_wait()
if r["outcome"]=="field":
    stick(-1,-0.2,22)
    wait(40)
    r=battle_wait()
if r["outcome"]=="quiet": r=battle_wait()
if r["outcome"]=="commands" and r["state"]["text"][0][0] in ["Perrserker","Thievul","Liepard","Morpeko"]:
    move("Aura Sphere")
``` direct to=analysis code?  212? 
Receive.

### Turn 1700 · 09:14:19

I’ll steer back toward the productive grass edge near the tunnel.  
```python
go(5912,1899)
wait(50)
r=battle_wait()
if r["outcome"]=="quiet": r=battle_wait()
if r["outcome"]=="commands" and r["state"]["text"][0][0] in ["Perrserker","Thievul","Liepard","Morpeko"]:
    move("Aura Sphere")
```

### Turn 1701 · 09:14:28

I’ll target the nearby Thievul to earn another round of shared experience.  
```python
stick(0,-1,15)
wait(50)
r=battle_wait()
if r["outcome"]=="quiet": r=battle_wait()
if r["outcome"]=="commands" and r["state"]["text"][0][0] in ["Perrserker","Thievul","Liepard","Morpeko"]:
    move("Aura Sphere")
```

> You encountered a wild Galvantula!  
> I know you can do it!  

### Turn 1702 · 09:14:36

I’ll switch to Dash and use Flame Charge against Galvantula.  
```python
pick("Pokémon")
wait(25)
pick("Dash")
pick("Swap Pokémon")
r=battle_wait()
if r["outcome"]=="commands" and any(t[0]=="Dash" for t in r["state"]["text"]):
    move("Flame Charge")
```

> The Pokémon’s intensely focused, and that protects the Pokémon from flinching.  
> The Pokémon can’t use any held items.  
> The Pokémon’s strong jaw boosts the power of its biting moves.  
> Powers up Fire-type moves when the Pokémon’s HP is low.  
> Echo, switch out!  
> The wild Galvantula used Sucker Punch!  
> Dash used Flame Charge!  
> It’s super effective!  
> The wild Galvantula fainted!  
> Your Pokémon gained Exp. Points!  
> Dash grew to Lv. 47!  

### Turn 1703 · 09:15:06

I’ll pursue Thievul again now that Galvantula is out of the way.  
```python
stick(0,-1,23)
wait(45)
r=battle_wait()
if r["outcome"]=="quiet": r=battle_wait()
if r["outcome"]=="commands" and r["state"]["text"][0][0] in ["Perrserker","Thievul","Liepard","Morpeko"]:
    move("Aura Sphere")
```

> You encountered a wild Perrserker!  
> I know you can do it!  
> Echo used Aura Sphere!  
> It’s super effective!  
> The wild Perrserker fainted!  
> Your Pokémon gained Exp. Points!  
> Echo grew to Lv. 43!  

### Turn 1704 · 09:15:29

I’ll collect the Watts and continue training until Clay evolves.  
```python
advance()
wait(70)
r=battle_wait()
if r["outcome"]=="field":
    spin("right",90)
    wait(40)
    r=battle_wait()
if r["outcome"]=="quiet": r=battle_wait()
if r["outcome"]=="commands" and r["state"]["text"][0][0] in ["Perrserker","Thievul","Liepard","Morpeko"]:
    move("Aura Sphere")
```

> You gained 267 W!  
> Challenge the next Gym at Circhester Stadium!  

### Turn 1705 · 09:15:42

I’ll turn back through the tunnel to finish training on Route 7.  
```python
walk("south",1800)
wait(35)
if screen().get("place")=="Route 7":
    go(5912,1899)
    wait(80)
    r=battle_wait()
    if r["outcome"]=="quiet": r=battle_wait()
    if r["outcome"]=="commands" and r["state"]["text"][0][0] in ["Perrserker","Thievul","Liepard","Morpeko"]:
        move("Aura Sphere")
```

### Turn 1706 · 09:15:49

I’ll ride directly south through the exit and return to the eastern grass patch.  
```python
stick(0,-1,65)
wait(50)
if screen().get("place")=="Route 7":
    go(5912,1899)
    wait(80)
    r=battle_wait()
    if r["outcome"]=="quiet": r=battle_wait()
    if r["outcome"]=="commands" and r["state"]["text"][0][0] in ["Perrserker","Thievul","Liepard","Morpeko"]:
        move("Aura Sphere")
```

> Challenge the next Gym at Circhester Stadium!  
> You encountered a wild Liepard!  
> I know you can do it!  
> The wild Liepard used Sucker Punch!  
> It’s not very effective...  
> Echo used Aura Sphere!  
> It’s super effective!  
> The wild Liepard fainted!  
> Your Pokémon gained Exp. Points!  
> Spark grew to Lv. 43!  
> Oak grew to Lv. 42!  

### Turn 1707 · 09:16:25

Oak has reached level 42, so I’ll focus on getting Clay through its last few battles before evolution.  
```python
r=battle_wait()
if r["outcome"]=="field":
    go(6250,2200)
    wait(60)
    r=battle_wait()
if r["outcome"]=="quiet": r=battle_wait()
if r["outcome"]=="commands" and r["state"]["text"][0][0] in ["Perrserker","Thievul","Liepard","Morpeko"]:
    move("Aura Sphere")
```

> You encountered a wild Galvantula!  
> I know you can do it!  

### Turn 1708 · 09:16:31

I’ll bring Dash back in for another super-effective Flame Charge.  
```python
pick("Pokémon")
wait(25)
pick("Dash")
pick("Swap Pokémon")
r=battle_wait()
if r["outcome"]=="commands" and any(t[0]=="Dash" for t in r["state"]["text"]) and r["state"]["hp_bar_percent"]["own"]>30:
    move("Flame Charge")
```

> The Pokémon’s intensely focused, and that protects the Pokémon from flinching.  
> The Pokémon can’t use any held items.  
> The Pokémon’s strong jaw boosts the power of its biting moves.  
> Powers up Fire-type moves when the Pokémon’s HP is low.  
> Echo, switch out!  

### Turn 1709 · 09:16:43

I’ll check Dash’s remaining HP after the switch and finish Galvantula with Flame Charge.  
```python
r=battle_wait()
if r["outcome"]=="quiet": r=battle_wait()
if r["outcome"]=="commands" and r["state"]["hp_bar_percent"]["own"]>30:
    move("Flame Charge")
```

> The wild Galvantula used Sucker Punch!  
> Dash used Flame Charge!  
> It’s super effective!  
> The wild Galvantula fainted!  
> Your Pokémon gained Exp. Points!  

### Turn 1710 · 09:16:59

I’ll stay near the grass edge for another Perrserker and use Aura Sphere.  
```python
r=battle_wait()
if r["outcome"]=="field":
    go(6100,2190)
    wait(60)
    r=battle_wait()
if r["outcome"]=="quiet": r=battle_wait()
if r["outcome"]=="commands" and r["state"]["text"][0][0] in ["Perrserker","Thievul","Liepard","Morpeko"]:
    move("Aura Sphere")
```

> You encountered a wild Liepard!  
> I know you can do it!  
> The wild Liepard used Hone Claws!  

### Turn 1711 · 09:17:09

I’ll let Aura Sphere resolve and check the team’s experience gains.  
```python
r=battle_wait()
if r["outcome"]=="quiet": r=battle_wait()
if r["outcome"]=="field":
    wait(80)
    battle_wait()
```

> The wild Liepard’s Attack rose!  
> The wild Liepard’s accuracy rose!  
> Echo used Aura Sphere!  
> It’s super effective!  
> The wild Liepard fainted!  
> Your Pokémon gained Exp. Points!  
> You encountered a wild Liepard!  
> I know you can do it!  

### Turn 1712 · 09:17:25

I’ll use Aura Sphere to defeat this Liepard as well.  
```python
move("Aura Sphere")
```

> The wild Liepard used Sucker Punch!  
> It’s not very effective...  
> Echo used Aura Sphere!  
> It’s super effective!  
> The wild Liepard fainted!  
> Your Pokémon gained Exp. Points!  
> Clay grew to Lv. 43!  
> Clay is evolving!  

### Turn 1713 · 09:17:53

I’ll let Clay evolve into Golurk and open the map for our return to Circhester once the evolution is complete.  
```python
r=scene(1300)
if r["state"].get("place")=="Route 7":
    press("X")
    wait(20)
    press("PLUS")
    wait(40)
```

> Artillery platforms built into the walls of ancient castles served as perches from which Golurk could fire energy beams.  

### Turn 1714 · 09:18:06

I’ll close Golurk’s Pokédex entry and check for any new moves before flying back.  
```python
press("A")
r=battle_wait()
if r["outcome"]=="quiet": r=battle_wait()
if r["outcome"]=="field":
    press("X")
    wait(20)
    press("PLUS")
    wait(40)
```

> Artillery platforms built into the walls of ancient castles served as perches from which Golurk could fire energy beams.  
> Challenge the next Gym at Circhester Stadium!  

### Turn 1715 · 09:18:15

I’ll use the map’s Next Destination shortcut to locate Circhester.  
```python
press("Y")
s=wait(35)
if any(t[0]=="Circhester" for t in s.get("text",[])):
    press("A")
    wait(20)
    pick("Yes")
    wait(120)
```

> Challenge the next Gym at Circhester Stadium!  

### Turn 1716 · 09:18:31

I’ll enter the Pokémon Center and restore everyone’s HP and PP before the Gym challenge.  
```python
stick(0,1,35)
wait(35)
stick(0,1,55)
press("A")
r=advance()
if any(t[0]=="Yes" for t in r["state"].get("text",[])):
    pick("Yes")
    scene(900)
```

### Turn 1717 · 09:18:41

I’ll dismount and line up with the Center door on foot.  
```python
press("PLUS")
go(2765,12925)
stick(0,1,28)
wait(40)
```

### Turn 1718 · 09:18:51

I’ll have the nurse heal the team, then put Oak in front for Gordie’s Barbaracle.  
```python
stick(0,1,55)
press("A")
r=advance()
if any(t[0]=="Yes" for t in r["state"].get("text",[])):
    pick("Yes")
    scene(950)
    swap("Echo","Oak")
```

> Hello, and welcome to the Pokémon Center.  
> Would you like to rest your Pokémon?  
> I’ll take your Pokémon for a few seconds, then.  

### Turn 1719 · 09:19:11

I’ll finish the nurse’s dialogue, swap Oak into the lead, and head out toward the stadium.  
```python
advance()
swap("Echo","Oak")
stick(0,-1,55)
wait(30)
if screen().get("place")=="Circhester":
    walk_path([[3600,13150],[3600,9900],[4300,9900],[4300,7050],[6000,7050]])
```

> rest of your team should be all better now!  
> We hope to see you again!  
> Wedgehurst Station now.  
> Challenge the next Gym at Circhester Stadium!  
> Which Pokémon do you want to swap with?  

### Turn 1720 · 09:19:49

I’ll continue north past the restaurant and up the ramp to Circhester Stadium.  
```python
p=[[3600,9900],[4300,9900],[4300,7050],[6000,7050]]
for i in range(5):
    r=walk_path(p)
    if r["outcome"]=="arrived":
        stick(0,1,135)
        wait(35)
        break
    if r["outcome"]!="approaching motion": break
    p=p[len(r["waypoints"])-1:]
```

### Turn 1721 · 09:19:57

I’ll turn right around the restaurant and follow the uphill street to the stadium entrance.  
```python
p=[[4300,9900],[4300,7050],[6000,7050]]
for i in range(6):
    r=walk_path(p)
    if r["outcome"]=="arrived":
        stick(0,1,135)
        wait(35)
        break
    if r["outcome"] not in ["approaching motion","wild alert"]: break
    p=p[len(r["waypoints"])-1:]
```

### Turn 1722 · 09:20:06

I’ll steer manually past the restaurant sign that’s triggering the false wild alert.  
```python
stick(1,0,38)
stick(0,1,125)
r=walk_path([[4300,7050],[6000,7050]])
if r["outcome"]=="arrived":
    stick(0,1,145)
    wait(35)
```

> Hey, I know that Trainer! He’s pretty famous!  

### Turn 1723 · 09:20:26

I’ll speak to the attendant and restart Circhester’s Gym mission.  
```python
go(2396,1939,talk=True)
r=advance()
if any(t[0]=="Yes" for t in r["state"].get("text",[])):
    pick("Yes")
    scene(1100)
```

> Hey, I know that Trainer! He’s pretty famous!  
> Do you want to attempt the Gym mission?  

### Turn 1724 · 09:20:33

I’ll accept the challenge and get ready to retrace the safe path through the traps.  
```python
pick("Of course!")
r=scene(1500)
if r["outcome"]=="quiet": scene(900)
```

> Do you want to attempt the Gym mission?  
> need to change into your uniform.  
> The dressing room’s that way.  
> ahead, too. You’ll need it for the Gym mission.  
> mission carried out here in Circhester?  

### Turn 1725 · 09:21:09

I’ll skip the explanation and check where the detector course starts this time.  
```python
pick("I’m good...")
scene(1100)
```

> mission carried out here in Circhester?  
> Then on with you! And good luck!  

### Turn 1726 · 09:21:22

I’ll move north from the starting platform to the first stretch of sand.  
```python
stick(0,1,105)
wait(25)
```

> Can you hear me?  
> Try to feel your way through... Trust your senses...  

### Turn 1727 · 09:21:30

I’ll follow the remembered right-hand detour around the first traps toward Abigail.  
```python
pad([[32,[0,1]],[65,[1,0]],[40,[0,1]],[58,[-1,0]],[68,[0,1]]])
wait(40)
```

> Try to feel your way through... Trust your senses...  

### Turn 1728 · 09:21:41

Abigail stayed defeated, so I’ll skirt the rocks to the left and climb toward the second room.  
```python
pad([[64,[-1,0]],[69,[0,1]],[60,[1,0]],[82,[0,1]]])
s=wait(25)
if s["pos"][2]<11200:
    stick(0,1,110)
    wait(30)
```ימות켧

### Turn 1729 · 09:21:51

I’ll retry the left route from the checkpoint, giving the central rocks a wider berth.  
```python
pad([[69,[-1,0]],[76,[0,1]],[67,[1,0]],[85,[0,1]]])
wait(35)
film()
```

### Turn 1730 · 09:22:04

I’ll climb the stairs and follow the second room’s left-hand path toward Kiera.  
```python
s=stick(0,1,108)
s=wait(30)
if abs(s["pos"][2]-10300)<80:
    pad([[89,[0,1]],[52,[-1,0]],[25,[0,1]],[14,[-1,0]],[89,[0,1]]])
    wait(35)
```

> That’s it... That’s the ticket...  
> Take a deep breath. Focus.  

### Turn 1731 · 09:22:20

I’ll move a little east from the checkpoint before heading north around the revealed pit and across to Oliver.  
```python
pad([[22,[1,0]],[46,[0,1]],[45,[1,0]]])
wait(30)
```

### Turn 1732 · 09:22:29

I’ll cross the checkpoint and take the wide eastern detour around the traps leading to the stairs.  
```python
pad([[18,[0,-1]],[106,[1,0]],[85,[0,1]],[75,[-1,0]]])
s=wait(25)
if s["pos"][2]<7800:
    pad([[19,[0,1]],[48,[-1,0]],[182,[0,1]]])
    wait(40)
```

### Turn 1733 · 09:22:39

I’ll move closer to the north wall, then head west to line up with the stairs.  
```python
pad([[19,[0,1]],[48,[-1,0]],[182,[0,1]]])
wait(50)
```

### Turn 1734 · 09:22:50

I’ll climb to the sandstorm room and start the route along its western side.  
```python
s=stick(0,1,127)
s=wait(25)
if abs(s["pos"][2]-6428)<90:
    pad([[44,[0,1]],[78,[-1,0]],[124,[0,1]],[27,[1,0]]])
    wait(30)
```

> It might get a bit harder to see, now...  
> You have to carry on, not knowing what lies before you.  
> Tsk, tsk! No rubbing your eyes!  

### Turn 1735 · 09:23:04

I’ll continue north through the sandstorm and angle slightly west to reach Wendy’s checkpoint.  
```python
pad([[110,[0,1]],[12,[-1,0]],[125,[0,1]]])
wait(40)
```

> No hesitation. Your only choice is forward.  

### Turn 1736 · 09:23:14

I’ll step back from the rocks, cross east past Wendy, and head north through the sand.  
```python
pad([[18,[0,-1]],[88,[1,0]],[120,[0,1]]])
s=wait(30)
if s["pos"][2]<3600:
    pad([[49,[-1,0]],[157,[0,1]]])
    wait(50)
```

### Turn 1737 · 09:23:24

I’ll turn west around the boulders and follow the northbound passage.  
```python
pad([[49,[-1,0]],[157,[0,1]]])
s=wait(40)
if 2600<s["pos"][2]<3600:
    pad([[21,[-1,0]],[156,[0,1]]])
    wait(80)
```

> Failure opens your eyes to things you couldn’t see before.  

### Turn 1738 · 09:23:34

I’ll shift another step west and head straight north toward the last checkpoint.  
```python
pad([[21,[-1,0]],[156,[0,1]]])
wait(80)
```

> Don’t let yourself slip up now. Not this close to the end.  

### Turn 1739 · 09:23:45

I’ll take the western detour around the last pit and climb onto the final landing.  
```python
pad([[52,[-1,0]],[73,[0,1]],[51,[1,0]],[106,[0,1]]])
wait(55)
```

### Turn 1740 · 09:23:56

I’ll head straight up the final stairs to challenge Gordie with Oak leading.  
```python
stick(0,1,180)
r=scene(1200)
if r["outcome"]=="quiet":
    scene(900)
```

> You did...wonderfully. Just wonderfully.  

### Turn 1741 · 09:24:10

I’ll finish climbing the staircase and proceed through the mission-clear sequence.  
```python
stick(0,1,180)
wait(90)
r=scene(1200)
if r["outcome"]=="quiet": wait(90)
```

> You did...wonderfully. Just wonderfully.  
> Now, Gym Challenger. Join me on the pitch.  
> Gym mission cleared!  

### Turn 1742 · 09:24:33

I’ll walk onto the pitch and advance through Gordie’s introduction.  
```python
stick(0,1,180)
r=scene(2000)
if r["outcome"]=="quiet": scene(1200)
```

> Hey there. The name’s Gordie.  
> that my Pokémon are unbeatable!  
> So, let’s get this over with, Challenger!  
> You are challenged by Gym Leader Gordie!  

### Turn 1743 · 09:25:04

I’ll open with Oak’s Leaf Blade to exploit Barbaracle’s quadruple Grass weakness.  
```python
r=battle_wait()
if r["outcome"]=="quiet": r=battle_wait()
if r["outcome"]=="commands" and any(t[0]=="Barbaracle" for t in r["state"]["text"]):
    move("Leaf Blade")
```

> You are challenged by Gym Leader Gordie!  
> Gym Leader Gordie sent out Barbaracle!  
> I know you can do it!  
> Oak used Leaf Blade!  
> It’s super effective!  
> The opposing Barbaracle fainted!  
> Your Pokémon gained Exp. Points!  
> Echo grew to Lv. 44!  
> the move Heal Pulse.  
> replaced with Heal Pulse?  

### Turn 1744 · 09:25:51

I’ll decline Heal Pulse and check which Pokémon Gordie sends out next.  
```python
pick("Keep old moves")
battle_wait()
```

> Thorn grew to Lv. 40!  
> Gym Leader Gordie is about to send out Shuckle.  

### Turn 1745 · 09:26:13

I’ll switch to Echo and use Swords Dance to power up its super-effective Metal Claw against Shuckle.  
```python
press("A")
pick("Switch Pokémon")
wait(25)
pick("Echo")
pick("Swap Pokémon")
r=battle_wait()
if r["outcome"]=="quiet": r=battle_wait()
if r["outcome"]=="commands" and any(t[0]=="Echo" for t in r["state"]["text"]):
    move("Swords Dance")
```

> Gym Leader Gordie is about to send out Shuckle.  
> Will you switch your Pokémon?  
> Boosts the Pokémon’s Speed stat in harsh sunlight.  
> The Pokémon can’t use any held items.  
> The Pokémon’s strong jaw boosts the power of its biting moves.  
> Powers up Fire-type moves when the Pokémon’s HP is low.  
> The Pokémon’s intensely focused, and that protects the Pokémon from flinching.  
> Oak, switch out!  
> Gym Leader Gordie sent out Shuckle!  
> Echo used Swords Dance!  
> Echo’s Attack rose sharply!  
> The opposing Shuckle used Rock Tomb!  
> It’s not very effective...  
> Echo’s Speed fell!  

### Turn 1746 · 09:27:14

I’ll hit Shuckle with Echo’s boosted Metal Claw.  
```python
move("Metal Claw")
```

> Echo used Metal Claw!  
> It’s super effective!  
> The opposing Shuckle used Rock Tomb!  
> It’s not very effective...  
> Echo’s Speed fell!  

### Turn 1747 · 09:27:36

I’ll finish Shuckle with Aura Sphere so there’s no risk of a miss.  
```python
move("Aura Sphere")
```

> Echo used Aura Sphere!  
> The opposing Shuckle fainted!  
> Your Pokémon gained Exp. Points!  
> Gym Leader Gordie is about to send out Stonjourner.  

### Turn 1748 · 09:28:01

I’ll switch to Clay, whose Ghost typing blocks Body Slam, and boost its Attack for the final two opponents.  
```python
press("A")
pick("Switch Pokémon")
wait(25)
pick("Clay")
pick("Swap Pokémon")
r=battle_wait()
if r["outcome"]=="quiet": r=battle_wait()
if r["outcome"]=="commands" and any(t[0]=="Clay" for t in r["state"]["text"]):
    use_item("X Attack",None)
```

> Gym Leader Gordie is about to send out Stonjourner.  
> Will you switch your Pokémon?  
> The Pokémon’s intensely focused, and that protects the Pokémon from flinching.  
> The Pokémon can’t use any held items.  
> Echo, switch out!  
> Gym Leader Gordie sent out Stonjourner!  
> A medicine that can be used to revive a single Pokémon that has fainted. It also restores half of the Pokémon’s max HP.  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> A spray-type medicine for treating poisoning. It can be used to lift the effects of being poisoned from a single Pokémon.  
> A spray-type medicine for treating burns. It can be used to heal a single Pokémon suffering from a burn.  
> A spray-type medicine for treating wounds. It can be used to restore 120 HP to a single Pokémon.  
> A spray-type medicine for treating paralysis. It can be used to free a single Pokémon that has been paralyzed.  
> A spray-type medicine to wake the sleeping. It can be used to rouse a single Pokémon from the clutches of sleep.  
> A device for catching wild Pokémon. It’s thrown like a ball at a Pokémon, comfortably encapsulating its target.  
> An item that sharply boosts the Attack stat of a Pokémon during a battle. It wears off once the Pokémon is withdrawn.  
> You used an X Attack.  
> Clay’s Attack rose sharply!  
> The opposing Stonjourner used Wonder Room!  

### Turn 1749 · 09:29:09

Wonder Room has exposed Stonjourner’s low Special Defense, so I’ll Dynamax Clay and strike with Max Quake now.  
```python
max_move("Dig")
```

### Turn 1750 · 09:29:32

I’ll let Clay’s Dynamax transformation and Max Quake resolve, then keep Clay in against Coalossal.  
```python
for i in range(6):
    r=battle_wait()
    if r["outcome"]!="quiet": break
if any("about to send out Coalossal" in t[0] for t in r["state"].get("text",[])):
    press("A")
    pick("Keep current Pokémon")
    battle_wait()
```

> The opposing Stonjourner used Stealth Rock!  
> Pointed stones float in the air around your team!  
> Clay used Max Quake!  
> It’s super effective!  
> Clay’s Sp. Def rose!  
> The opposing Stonjourner fainted!  
> Your Pokémon gained Exp. Points!  
> Gym Leader Gordie is about to send out Coalossal.  

### Turn 1751 · 09:30:20

I’ll keep Clay in at full health and use another boosted Max Quake against Coalossal’s quadruple Ground weakness.  
```python
press("A")
pick("Keep current Pokémon")
for i in range(4):
    r=battle_wait()
    if r["outcome"]!="quiet": break
if r["outcome"]=="commands":
    max_move("Dig",1)
```

> Gym Leader Gordie is about to send out Coalossal.  
> Will you switch your Pokémon?  
> Not yet! I’m not crumbling to dust just yet.  
> We can still battle!  
> Gym Leader Gordie sent out Coalossal!  
> Like a giant mountain boulder!  

### Turn 1752 · 09:31:01

I’ll follow the Gigantamax sequence and see whether Clay’s Max Quake wins the badge.  
```python
for i in range(8):
    r=battle_wait()
    if r["outcome"]!="quiet": break
```

> Clay used Max Quake!  
> It’s super effective!  
> The opposing Coalossal fainted!  
> Your Pokémon gained Exp. Points!  
> Spark grew to Lv. 44!  
> Oak grew to Lv. 43!  
> You defeated Gym Leader Gordie!  
> I just want to climb into a hole...  
> Well, I guess it’d be more like falling from here.  
> You got 6,720 for winning!  
> Thorn is evolving!  
> Its poison is potent, but it rarely sees use. This Pokémon prefers to use physical force instead, going on rampages with its car-crushing strength.  

**Rock Badge**

