# GPT-6.3 Astra: after the Rock Badge

### Turn 1753 · 09:32:22

Clay knocked out Coalossal in one hit and Thorn evolved into Drapion, so I’ll close the Pokédex and collect the Rock Badge.  
```python
press("A")
for i in range(4):
    r=scene(1400)
    if r["outcome"]!="quiet": break
```

> Its poison is potent, but it rarely sees use. This Pokémon prefers to use physical force instead, going on rampages with its car-crushing strength.  
> That was...impressive.  
> Rules are rules. Here, take this Rock Badge.  

### Turn 1754 · 09:33:13

I’ll finish the Rock Badge ceremony and collect Gordie’s TM before leaving the stadium.  
```python
advance()
scene()
```

> You can now catch Pokémon of up to Lv. 50!  
> Oh, don’t worry about me.  
> I just need to train harder, that’s all.  

### Turn 1755 · 09:33:26

I’ll collect Rock Tomb and the uniform, then head south toward the exit.  
```python
advance()
scene()
if not screen().get('text'):
    walk('south',3000)
```

> Boulders are hurled at the target. This also lowers the target’s Speed stat by preventing its movement.  
> And here’s a special uniform!  

### Turn 1756 · 09:33:35

I’ll finish speaking with the attendant and leave the stadium.  
```python
advance()
advance()
if not screen().get('text'):
    walk("south",3000)
    scene()
```

> And here’s a special uniform!  
> means it’s extra cool!  

### Turn 1757 · 09:33:41

I’ll acknowledge the Rock Uniform and head outside to meet Sonia.  
```python
press("A")
scene()
walk("south",3000)
scene()
```

> The Rock Badge looks good on you!  
> You’re doing great, Challenger Ace!  
> I like Kabu, but I think I’ll cheer for that Trainer now!  
> tough, but you had no trouble.  
> Circhester has some really great restaurants.  
> let’s head to a restaurant to celebrate your win!  
> The name of the restaurant is Bob’s Your Uncle!  

### Strategy time · 09:34:29

We’re two Badges and over three hours ahead, so I’ll prioritize keeping the team alive rather than rushing through unfamiliar matchups. Echo will lead against Hop and Team Yell, and I’ll prepare Thorn for Malamar and Echo for Obstagoon’s Counter.  
```python
plan_write("Rock Badge earned 17:52:15, now 17:55:59 vs Opus 21:21:50 Glimwood Tangle 4 badges 4 losses. Us 6 badges ONE LOSS Tide Gastrodon boxed permanently NEVER USE. Champion first then minimize real + command game time + 1h/death. Fast text, Skip Movies ON, Switch, autosave ON, Battle Effects ON mandatory. Catch limit 50. Gordie beaten, Rock Tomb TM and uniform obtained, check location after stadium exit and Sonia. All full. NEXT swap Oak and Echo lead. Meet Sonia at Bob's Your Uncle steak restaurant red awnings Circhester western side near x3600 z9900 (sign can give false wild alert use stick manually), tapestry ancient bath Hop fight. Stadium x6000 north of z7050; to town go south z7050 west x4300 south ramp z9900 west x3600. Center x2790 z12940. Then east to Route9, Team Yell grants water bike, south through Circhester Bay to Outer Spikemuth, east Marnie side entrance then Piers Gym. Route9 unused catch; watch actual nuzlocke zone; preserve a good Water type if possible. Avoid risky doubles and Grapploct chases. Spark good vs Water but beware Ground coverage and ice/hail chips. Oak Leaf Blade for Water/Ground only if safe vs Ice. Echo Aura Sphere ice/dark. Keep healed. Before Piers aim Echo Lv47+ and Dash 49+. Great training east from Hammerlocke east Center x29975 z8887 across Route7 bridge grass x5912 z1899 beside Route8 tunnel. Perrserker auto engage, Echo Aura Sphere OHKO Perrserker Liepard Thievul ~500-650 shared exp, Galvantula switch Dash Flame Charge. Route7/8/Circhester catches used.\nTeam HP/Atk/Def/SpA/SpD/Spe: Oak Shiftry43 Chlorophyll 141/102/66/86/69/94 Leaf Blade Razor Leaf Astonish Growth. Clay Golurk43 Klutz 131 HP Dig Mega Punch Shadow Ball Heavy Slam. Spark Boltund44 Strong Jaw 119/105/72/97/64/116 Spark Charm Nuzzle Crunch. Dash Cinderace47 Blaze Charcoal Dmax3 145/134/86/76/83/125 Double Kick Flame Charge Pyro Ball Bounce. Echo Lucario44 Inner Focus 120/117/77/113/83/96 Metal Claw Aura Sphere Bone Rush Swords Dance. Thorn Drapion40 Battle Armor 118 HP Bug Bite Cross Poison Knock Off Night Slash. ₽93716 16 Poké 3 Premier 5 Great 10 Ultra 10 Super 8 Hyper 10 Dolls 3 X Attack 4 X Defense 3 X Sp Atk 2 X Sp Def. X items Motostoke lower Center x29900 z17315 right vendor, restock before endgame.\nHop Echo Aura Sphere Dubwool bypass Fluffy and Snorlax (watch Earthquake), Dash Pyro Ball Corviknight Rillaboom, Clay Dig Pincurchin if safe vs Water. Verify actual lineup. Switch announcement press A then pick Switch Pokémon wait25 pick name pick Swap Pokémon battle_wait; A then B battle_wait to stay. Repeat battle_wait when quiet during animations. move/max_move ends block. X PLUS Y objective map A Yes fly. Route9 Marnie watch Toxicroak fighting vs Echo, use Clay Dig. Piers no Dynamax: Echo Inner Focus Aura Sphere Scrafty beware Brick Break, Thorn resists Dark immune Psychic Bug Bite 4x Malamar (Contrary avoid stat drops), Echo Aura Sphere 4x Obstagoon bypass Counter/Obstruct contact drop, Clay Dig vs Skuntank beware dark moves, alternatively Echo immune Poison. Keep HP high before each. Avoid unnecessary risks.")
say("Six Badges in, and I’m still enjoying the scenery. See you in Wyndon!")
```

### Turn 1758 · 09:34:33

I’ll put Echo in front for Hop and head down the west ramp toward Bob’s Your Uncle.  
```python
swap("Oak","Echo")
walk_path([[6000,7050],[4300,7050],[4300,9900],[3600,9900]])
```

> Head to the steak restaurant in Circhester!  
> Which Pokémon do you want to swap with?  

### Turn 1759 · 09:34:57

I’ll cross the plaza to the west and descend toward the restaurant.  
```python
go(4300,7050)
go(4300,9900)
go(3600,9900)
```

> What exactly did the hero do?  

### Turn 1760 · 09:35:06

I’ll run west to the door beneath the chef sign and enter the restaurant.  
```python
stick(-1,0,57)
stick(0,1,40)
scene()
```

### Turn 1761 · 09:35:15

I’ll step slightly right to clear the railing, then go through the door.  
```python
stick(1,0,7)
stick(0,1,36)
wait(45)
scene()
```

> Got that Gym Badge, Ace?  
> Oh, hey! There you are.  
> but still no luck...  
> A new chapter in the old Galar legends?  
> A fifth tapestry!  
> An absolutely fantastic poster!  

### Turn 1762 · 09:35:46

I’ll point out the fifth tapestry and hear Sonia’s interpretation.  
```python
pick("A fifth tapestry!")
scene()
```

> A new chapter in the old Galar legends?  
> A fifth tapestry!  
> An absolutely fantastic poster!  
> What was the meaning of this picture?  
> An end to the legend?  
> Some kind of seal?  

### Turn 1763 · 09:35:56

I’ll suggest that the tapestry shows the end of the legend.  
```python
press("A")
scene()
```

> What was the meaning of this picture?  
> An end to the legend?  
> Some kind of seal?  
> they went into some kind of sleep?  
> actually two Pokémon, right?  
> That’s right! That’s my take on it, at least.  
> You remember the Pokémon we met that day?  
> Do you think...it could’ve been one of them?  
> Either the sword or the shield Pokémon?  
> You...met them?  

### Turn 1764 · 09:36:15

I’ll confirm that Hop means the Pokémon we met in the Slumbering Weald.  
```python
press("A")
scene()
```

> The mad Pokémon we ran into in the fog!  
> Don’t you think that could’ve been it?  
> me to, but this is turning out to be too much fun!  
> You’ve got to tell me more.  
> what do you want to eat? Let’s get our orders in!  

### Turn 1765 · 09:36:35

I’ll continue the conversation after dinner and follow Sonia and Hop to the Hero’s Bath.  
```python
r=scene()
if r["outcome"]=="quiet":
    wait(60)
    scene()
```

> done eating is to have a look around Circhester!  
> Let’s inspect the Hero’s Bath!  

### Turn 1766 · 09:36:44

I’ll leave the restaurant through the door at the bottom left.  
```python
go(449,1440)
stick(0, -1, 28)
scene()
```

### Turn 1767 · 09:37:01

I’ll hear what Sonia has learned about the Hero’s Bath and accept Hop’s challenge if he asks.  
```python
r=scene()
if r["outcome"]=="choice" and any(t[0]=="Yes" for t in r["state"]["text"]):
    pick("Yes")
    scene()
```

> down that evil presence, long ago.  
> I think I’ll have to look into that.  
> Perhaps...you two can become new heroes.  
> shield? Pull the other one.  
> Why don’t we show her, Ace!  
> Think we can pull off a real heroic battle?  
> Give me a minute...  

### Turn 1768 · 09:37:25

I’ll accept the battle and use Echo’s Aura Sphere if Hop opens with Dubwool.  
```python
press("A")
scene()
r=battle_wait()
if r["outcome"]=="quiet":
    r=battle_wait()
if r["outcome"]=="commands" and any("Dubwool" in t[0] for t in r["state"]["text"]):
    move("Aura Sphere")
```

> Why don’t we show her, Ace!  
> Think we can pull off a real heroic battle?  
> might just as well see what you can do.  
> so give it your best!  
> You are challenged by Pokémon Trainer Hop!  
> Pokémon Trainer Hop sent out Dubwool!  
> I know you can do it!  
> I’m counting on you, partner!  
> Echo used Aura Sphere!  
> It’s super effective!  
> Now that’s a proper move!  
> The opposing Dubwool fainted!  
> Your Pokémon gained Exp. Points!  
> Dash grew to Lv. 48!  
> Echo is buffeted by the hail!  
> Pokémon Trainer Hop is about to send out Rillaboom.  

### Turn 1769 · 09:38:34

I’ll switch to Dash and use Pyro Ball against Rillaboom.  
```python
press("A")
pick("Switch Pokémon")
wait(25)
pick("Dash")
pick("Swap Pokémon")
r=battle_wait()
if r["outcome"]=="commands" and any(t[0]=="Dash" for t in r["state"]["text"]):
    move("Pyro Ball")
```

> Pokémon Trainer Hop is about to send out Rillaboom.  
> Will you switch your Pokémon?  
> The Pokémon’s intensely focused, and that protects the Pokémon from flinching.  
> The Pokémon can’t use any held items.  
> The Pokémon’s strong jaw boosts the power of its biting moves.  
> Powers up Fire-type moves when the Pokémon’s HP is low.  
> Echo, switch out!  
> Pokémon Trainer Hop sent out Rillaboom!  
> Dash used Pyro Ball!  
> It’s super effective!  
> The opposing Rillaboom fainted!  
> Your Pokémon gained Exp. Points!  
> Clay grew to Lv. 44!  
> Dash is buffeted by the hail!  
> Pokémon Trainer Hop is about to send out Pincurchin.  

### Turn 1770 · 09:39:37

I’ll switch to Clay, who outspeeds Pincurchin and can hit it with a super-effective Dig.  
```python
press("A")
pick("Switch Pokémon")
wait(25)
pick("Clay")
pick("Swap Pokémon")
r=battle_wait()
if r["outcome"]=="commands" and any(t[0]=="Clay" for t in r["state"]["text"]):
    move("Dig")
```

> Pokémon Trainer Hop is about to send out Pincurchin.  
> Will you switch your Pokémon?  
> Powers up Fire-type moves when the Pokémon’s HP is low.  
> The Pokémon can’t use any held items.  
> Dash, switch out!  
> Pokémon Trainer Hop sent out Pincurchin!  
> Clay burrowed its way under the ground!  
> The opposing Pincurchin used Bubble Beam!  
> Clay avoided the attack!  
> The opposing Pincurchin is buffeted by the hail!  
> It’s super effective!  
> The opposing Pincurchin fainted!  
> Your Pokémon gained Exp. Points!  
> Clay is buffeted by the hail!  
> Pokémon Trainer Hop is about to send out Snorlax.  

### Turn 1771 · 09:40:41

I’ll bring Echo back in and hit Snorlax with Aura Sphere.  
```python
press("A")
pick("Switch Pokémon")
wait(25)
pick("Echo")
pick("Swap Pokémon")
r=battle_wait()
if r["outcome"]=="commands" and any(t[0]=="Echo" for t in r["state"]["text"]):
    move("Aura Sphere")
```

> Pokémon Trainer Hop is about to send out Snorlax.  
> Will you switch your Pokémon?  
> The Pokémon can’t use any held items.  
> Powers up Fire-type moves when the Pokémon’s HP is low.  
> The Pokémon’s strong jaw boosts the power of its biting moves.  
> The Pokémon’s intensely focused, and that protects the Pokémon from flinching.  
> Clay, switch out!  
> Pokémon Trainer Hop sent out Snorlax!  
> Echo used Aura Sphere!  
> It’s super effective!  
> The opposing Snorlax used Body Slam!  
> It’s not very effective...  
> Echo is buffeted by the hail!  
> The opposing Snorlax is buffeted by the hail!  

### Turn 1772 · 09:41:35

Echo is faster, so a second Aura Sphere should finish Snorlax before it can attack again.  
```python
move("Aura Sphere")
```

> Echo used Aura Sphere!  
> It’s super effective!  
> The opposing Snorlax fainted!  
> Your Pokémon gained Exp. Points!  
> Echo grew to Lv. 45!  
> Thorn grew to Lv. 41!  
> Echo is buffeted by the hail!  

### Turn 1773 · 09:42:13

I’ll switch to Dash and use Pyro Ball to take down Hop’s last Pokémon, Corviknight.  
```python
press("A")
pick("Switch Pokémon")
wait(25)
pick("Dash")
pick("Swap Pokémon")
r=battle_wait()
if r["outcome"]=="quiet":
    r=battle_wait()
if r["outcome"]=="commands" and any(t[0]=="Dash" for t in r["state"]["text"]):
    move("Pyro Ball")
```

> Pokémon Trainer Hop is about to send out Corviknight.  
> Will you switch your Pokémon?  
> The Pokémon’s intensely focused, and that protects the Pokémon from flinching.  
> Powers up Fire-type moves when the Pokémon’s HP is low.  
> Echo, switch out!  
> Think you’ve got me cornered? Not even close!  
> It’ll be the greatest when I steal this win back!  
> Pokémon Trainer Hop sent out Corviknight!  
> Your team is too nervous to eat Berries!  
> Dash used Pyro Ball!  
> It’s super effective!  
> The opposing Corviknight fainted!  
> Your Pokémon gained Exp. Points!  
> You defeated Pokémon Trainer Hop!  
> I still can’t even beat you, my true rival...  
> But I think I’m starting to see the light!  
> You got 4,920 for winning!  

### Turn 1774 · 09:43:18

I’ll finish the post-battle conversation and check whether Echo needs a Super Potion before Route 9.  
```python
r=scene()
if r["outcome"]=="quiet" and not screen().get("text"):
    p=party()
    if any(m["name"]=="Echo" and m["hp"]<110 for m in p.get("party",[])) and p.get("closed"):
        use_item("Super Potion","Echo")
```

> Thanks! You two gave a right proper battle...  
> unbeatable Leon may be in trouble!  
> things in the Slumbering Weald.  
> I’m going to keep challenging that Gym!  
> for Route 9 to take on Spikemuth next.  
> Seems like he finally shook off that gloom.  
> Leon’d worry if Hop wasn’t feeling all right.  
> As his rival, you wouldn’t like it either, right?  

### Turn 1775 · 09:43:43

I’ll heal Echo and head east along the street in front of the Hero’s Bath.  
```python
use_item("Super Potion","Echo")
go(6058,9900)
go(9700,9900)
```

> Pass through Route 9 to reach Spikemuth!  
> A spray-type medicine for treating wounds. It can be used to restore 120 HP to a single Pokémon.  
> A spray-type medicine for treating burns. It can be used to heal a single Pokémon suffering from a burn.  
> A spray-type medicine for treating poisoning. It can be used to lift the effects of being poisoned from a single Pokémon.  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> Which Pokémon will you use it on?  

### Turn 1776 · 09:44:09

I’ll ride east to the nearest reachable point by the way out of town.  
```python
press("PLUS")
go(8871,10324)
```

> The curry is what brings the rice and ingredients together.  

### Turn 1777 · 09:44:22

I’ll check where that doorway leads before continuing toward Route 9.  
```python
wait(45)
screen()
```

### Turn 1778 · 09:44:28

That’s a house, so I’ll leave and take the street south toward Circhester’s southeast exit.  
```python
stick(0,-1,19)
wait(45)
go(8250,10600)
go(8250,12800)
```

### Turn 1779 · 09:44:40

I’ll turn east at the foot of the slope and ride toward Route 9.  
```python
go(8350,13250)
press("PLUS")
walk("east",4200)
```

### Turn 1780 · 09:44:50

The salon marks a dead end, so I’ll backtrack a little and follow the road south.  
```python
go(8500,13450)
go(8500,16700)
```

### Turn 1781 · 09:44:58

I’ll ride south along Route 9 and look for a clear path past the first trainers.  
```python
go(8500,17100)
```

### Turn 1782 · 09:45:04

I’ll keep following the snowy path south toward the coast.  
```python
go(8450,20000)
```

### Turn 1783 · 09:45:10

I’ll continue south past the bridge with Echo ready for any trainers on the path.  
```python
r=go(8430,22100)
if r["state"].get("text"):
    scene()
```

### Turn 1784 · 09:45:16

I’ll follow the bend southeast, keeping clear of the tall grass.  
```python
go(9950,22750)
```

### Turn 1785 · 09:45:22

I’ll check whether the trainer below has spotted us and try to pass on her left if the way is clear.  
```python
r=scene()
if r["outcome"]=="battle":
    battle_wait()
elif not screen().get("text"):
    go(9400,23150)
    scene()
```

> with me. Are you ready for us?  
> You are challenged by Dancer Zoe!  
> Dancer Zoe sent out Darumaka!  
> I know you can do it!  

### Turn 1786 · 09:45:40

I’ll use Aura Sphere against Zoe’s Ice-type Darumaka.  
```python
move("Aura Sphere")
```

> Echo used Aura Sphere!  
> It’s super effective!  
> The opposing Darumaka fainted!  
> Your Pokémon gained Exp. Points!  
> Echo is buffeted by the hail!  
> Dancer Zoe is about to send out Bellossom.  

### Turn 1787 · 09:46:07

I’ll switch to Dash and use Pyro Ball to finish Bellossom quickly.  
```python
press("A")
pick("Switch Pokémon")
wait(25)
pick("Dash")
pick("Swap Pokémon")
r=battle_wait()
if r["outcome"]=="commands" and any(t[0]=="Dash" for t in r["state"]["text"]):
    move("Pyro Ball")
```

> Dancer Zoe is about to send out Bellossom.  
> Will you switch your Pokémon?  
> The Pokémon’s intensely focused, and that protects the Pokémon from flinching.  
> The Pokémon can’t use any held items.  
> The Pokémon’s strong jaw boosts the power of its biting moves.  
> Powers up Fire-type moves when the Pokémon’s HP is low.  
> Echo, switch out!  
> Dancer Zoe sent out Bellossom!  
> Dash used Pyro Ball!  
> It’s super effective!  
> The opposing Bellossom fainted!  
> Your Pokémon gained Exp. Points!  
> Spark grew to Lv. 45!  
> You defeated Dancer Zoe!  
> throws out moves like an elegant dance!  
> You got 2,496 for winning!  

### Turn 1788 · 09:47:10

I’ll ride around Zoe and continue down the slope toward Team Yell.  
```python
go(9420,22950)
go(9500,24650)
scene()
```

### Turn 1789 · 09:47:15

I’ll move toward the center of the path and ride south to the bay.  
```python
go(9900,25000)
scene()
```

### Turn 1790 · 09:47:22

I’ll approach the shoreline to find the bike technician and Team Yell.  
```python
go(10050,25800)
scene()
```

### Turn 1791 · 09:47:29

I’ll head east toward Team Yell and help the technician beside Drednaw.  
```python
go(11050,25380,talk=True)
scene()
```

> go on to Route 9!  
> over the water!  
> Rotom Bikes can ride on water...  
> Challenger friend!  
> Remember me? I gave you that bike!  
> and teach these ruffians a lesson or two?  
> It’s our duty to protect Drednaw!  
> about a Pokémon battle?!  

### Turn 1792 · 09:47:57

I’ll accept the grunt’s challenge and use Aura Sphere if Echo has a Fighting-type advantage.  
```python
press("A")
scene()
r=battle_wait()
if r["outcome"]=="quiet":
    r=battle_wait()
if r["outcome"]=="commands" and r["state"]["text"][0][0] in ["Linoone","Obstagoon","Pangoro","Thievul","Liepard","Scrafty","Scraggy","Mightyena","Weavile","Sneasel"]:
    move("Aura Sphere")
```

> about a Pokémon battle?!  
> I’ll send you packin’!  
> For the sake of Drednaw, of course.  
> You are challenged by the Team Yell Grunt!  
> The Team Yell Grunt sent out Linoone!  
> I know you can do it!  
> Echo used Aura Sphere!  
> It’s super effective!  
> The opposing Linoone fainted!  
> Your Pokémon gained Exp. Points!  
> Echo is buffeted by the hail!  
> The Team Yell Grunt is about to send out Pangoro.  

### Turn 1793 · 09:48:46

I’ll switch to Dash for Pyro Ball rather than risk Echo taking a super-effective Fighting attack from Pangoro.  
```python
press("A")
pick("Switch Pokémon")
wait(25)
pick("Dash")
pick("Swap Pokémon")
r=battle_wait()
if r["outcome"]=="commands" and any(t[0]=="Dash" for t in r["state"]["text"]):
    move("Pyro Ball")
```

> The Team Yell Grunt is about to send out Pangoro.  
> Will you switch your Pokémon?  
> The Pokémon’s intensely focused, and that protects the Pokémon from flinching.  
> The Pokémon can’t use any held items.  
> The Pokémon’s strong jaw boosts the power of its biting moves.  
> Powers up Fire-type moves when the Pokémon’s HP is low.  
> Echo, switch out!  
> The Team Yell Grunt sent out Pangoro!  
> The opposing Pangoro used Bullet Punch!  
> It’s not very effective...  
> Dash used Pyro Ball!  
> The opposing Pangoro fainted!  
> Your Pokémon gained Exp. Points!  
> Dash grew to Lv. 49!  
> Oak grew to Lv. 44!  
> You defeated the Team Yell Grunt!  
> I wanna go back to Spikemuth. I really do.  
> You got 3,200 for winning!  

### Turn 1794 · 09:50:03

I’ll finish the conversation with Team Yell and get the Rotom Bike’s water upgrade.  
```python
scene()
advance()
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

### Turn 1795 · 09:50:37

I’ll put Spark in front for Water types and ride south into Circhester Bay.  
```python
advance()
if not screen().get("text"):
    swap("Echo","Spark")
    press("PLUS")
    stick(0,-1,58)
```

> like a Pokémon with Swift Swim!  
> Find your way into Spikemuth!  
> Which Pokémon do you want to swap with?  

### Turn 1796 · 09:51:04

I’ll ride south through the open water to the right of the ice floe.  
```python
stick(0.12,-1,87)
```

### Turn 1797 · 09:51:11

I’ll turn west along the ice wall to find the next southbound channel.  
```python
stick(-1,-0.27,94)
```

### Turn 1798 · 09:51:16

I’ll keep west around the edge of this icy island.  
```python
stick(-1,0.12,91)
```

> You encountered a wild Wailmer!  

### Turn 1799 · 09:51:26

Wailmer is our Route 9 encounter, so I’ll use Nuzzle to paralyze it and improve our catch odds.  
```python
r=battle_wait()
if r["outcome"]=="commands":
    move("Nuzzle")
```

> I know you can do it!  
> Spark used Nuzzle!  
> It’s super effective!  
> The wild Wailmer is paralyzed!  
> It may be unable to move!  
> The wild Wailmer used Body Slam!  
> Spark is buffeted by the hail!  
> The wild Wailmer is buffeted by the hail!  

### Turn 1800 · 09:51:55

I’ll throw an Ultra Ball now rather than risk knocking Wailmer out with another hit and hail.  
```python
use_item("Ultra Ball",None)
```

> A medicine that can be used to revive a single Pokémon that has fainted. It also restores half of the Pokémon’s max HP.  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> A spray-type medicine for treating poisoning. It can be used to lift the effects of being poisoned from a single Pokémon.  
> A spray-type medicine for treating burns. It can be used to heal a single Pokémon suffering from a burn.  
> A spray-type medicine for treating wounds. It can be used to restore 120 HP to a single Pokémon.  
> A spray-type medicine for treating paralysis. It can be used to free a single Pokémon that has been paralyzed.  
> A spray-type medicine to wake the sleeping. It can be used to rouse a single Pokémon from the clutches of sleep.  
> A device for catching wild Pokémon. It’s thrown like a ball at a Pokémon, comfortably encapsulating its target.  
> A somewhat rare Poké Ball that was made as a commemorative item used to celebrate an event of some sort.  
> A good, high-performance Poké Ball that provides a higher success rate for catching Pokémon than a standard Poké Ball.  
> An ultra-high-performance Poké Ball that provides a higher success rate for catching Pokémon than a Great Ball.  
> You used an Ultra Ball.  
> Wailmer was caught!  
> Your Pokémon gained Exp. Points!  
> It shows off by spraying jets of seawater from the nostrils above its eyes. It eats a solid ton of Wishiwashi every day.  

### Turn 1801 · 09:52:50

I’ll nickname Wailmer “Buoy” and send him to the Box as a reserve Water type.  
```python
press("A")
wait(35)
pick("Yes")
wait(35)
if screen().get("keyboard"):
    type_name("Buoy")
    wait(45)
    if any(t[0]=="Send to a Box" for t in screen().get("text",[])):
        pick("Send to a Box")
        advance()
```

> It shows off by spraying jets of seawater from the nostrils above its eyes. It eats a solid ton of Wishiwashi every day.  
> Where do you want to send Buoy to?  
> Buoy has been sent to a Box!  

### Turn 1802 · 09:53:17

I’ll heal Spark before steering southwest around the rocks.  
```python
use_item("Super Potion","Spark")
stick(-1,-0.67,70)
```

> Find your way into Spikemuth!  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> Which Pokémon will you use it on?  

### Turn 1803 · 09:53:45

I’ll ride south through the narrow channel between the ice floes.  
```python
stick(0.14,-1,102)
```

### Turn 1804 · 09:53:53

Spark easily outspeeds Grapploct, so I’ll run before it can use Octolock.  
```python
battle_wait()
pick("Run")
battle_wait()
```

> You encountered a wild Grapploct!  
> I know you can do it!  
> You got away safely!  

### Turn 1805 · 09:54:10

I’ll angle southeast across the open water toward the far shore.  
```python
stick(0.55,-1,115)
```

### Turn 1806 · 09:54:16

I’ll skirt the small ice floe on its right and head south between the Wailmer.  
```python
pad([[20,[1,0]],[84,[0,-1]]])
```

### Turn 1807 · 09:54:24

I’ll steer northeast onto the snowy beach and follow it east.  
```python
pad([[38,[0.78,1]],[87,[1,0]]])
```

### Turn 1808 · 09:54:32

I’ll check this trainer’s lead and use Charm if it’s a physical Fighting type.  
```python
scene()
r=battle_wait()
if r["outcome"]=="commands" and r["state"]["text"][0][0] in ["Sawk","Throh","Pangoro","Machoke","Grapploct","Clobbopus","Gurdurr","Machamp"]:
    move("Charm")
```

> You are challenged by Black Belt Reece!  
> Black Belt Reece sent out Sawk!  
> I know you can do it!  
> Spark used Charm!  
> The opposing Sawk’s Attack harshly fell!  
> The opposing Sawk used Brick Break!  
> Spark is buffeted by the hail!  
> The opposing Sawk is buffeted by the hail!  

### Turn 1809 · 09:55:15

I’ll switch to Clay to nullify Brick Break and use Heavy Slam against the much lighter Sawk.  
```python
pick("Pokémon")
wait(30)
pick("Clay")
pick("Swap Pokémon")
r=battle_wait()
if r["outcome"]=="commands" and any(t[0]=="Clay" for t in r["state"]["text"]) and r["state"]["hp_bar_percent"]["own"]>70:
    move("Heavy Slam")
```

> The Pokémon’s strong jaw boosts the power of its biting moves.  
> The Pokémon can’t use any held items.  
> Spark, come back!  
> The opposing Sawk used Low Sweep!  
> The opposing Sawk is buffeted by the hail!  
> Clay is buffeted by the hail!  
> The opposing Sawk used Bulk Up!  
> The opposing Sawk’s Attack rose!  
> The opposing Sawk’s Defense rose!  

### Turn 1810 · 09:56:00

I’ll use Shadow Ball next to bypass Sawk’s Defense boost from Bulk Up.  
```python
r=battle_wait()
if r["outcome"]=="commands":
    move("Shadow Ball")
```

> Clay used Heavy Slam!  
> The opposing Sawk is buffeted by the hail!  
> Clay is buffeted by the hail!  
> The opposing Sawk used Bulk Up!  
> The opposing Sawk’s Attack rose!  
> The opposing Sawk’s Defense rose!  
> Clay used Shadow Ball!  
> The opposing Sawk fainted!  
> Your Pokémon gained Exp. Points!  
> Clay grew to Lv. 45!  
> Black Belt Reece is about to send out Throh.  

### Turn 1811 · 09:56:52

I’ll keep Clay in against Throh and use Dig to dodge a turn of hail and deal Ground-type damage.  
```python
press("A")
press("B")
r=battle_wait()
if r["outcome"]=="commands":
    move("Dig")
```

> Black Belt Reece is about to send out Throh.  
> Will you switch your Pokémon?  
> Black Belt Reece sent out Throh!  
> Clay burrowed its way under the ground!  
> The opposing Throh used Bulk Up!  
> The opposing Throh’s Attack rose!  
> The opposing Throh’s Defense rose!  
> The opposing Throh is buffeted by the hail!  
> The opposing Throh used Vital Throw!  
> Clay is buffeted by the hail!  

### Turn 1812 · 09:57:44

I’ll use Heavy Slam for the same effective power as Dig without the extra turn.  
```python
move("Heavy Slam")
```

> Clay used Heavy Slam!  
> The opposing Throh used Bulk Up!  
> The opposing Throh’s Attack rose!  
> The opposing Throh’s Defense rose!  
> Clay is buffeted by the hail!  

### Turn 1813 · 09:58:09

I’ll finish Throh with Shadow Ball, ignoring its two Defense boosts.  
```python
r=battle_wait()
if r["outcome"]=="commands":
    move("Shadow Ball")
```

> Clay used Shadow Ball!  
> The opposing Throh fainted!  
> Your Pokémon gained Exp. Points!  
> Echo grew to Lv. 46!  
> You defeated Black Belt Reece!  
> Hiyah! I lost! Looks like I’ll need more training!  
> You got 2,624 for winning!  

### Turn 1814 · 09:59:18

I’ll heal Spark and Clay, then ride east to look for a way south.
```python
use_item("Super Potion",["Spark","Clay"])
walk("east",3000)
```

> Find your way into Spikemuth!  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> Which Pokémon will you use it on?  

### Turn 1815 · 09:59:49

I’ll follow the shoreline southeast and then head south across the water.
```python
walk_path([[13150,32350],[13150,36000]])
```

### Turn 1816 · 09:59:53

I’ll ride south through the narrow channel toward the sign on the beach.
```python
walk("south",3800)
```

### Turn 1817 · 09:59:59

I’ll steer around the right side of the rock to avoid the Wailmer.
```python
walk_path([[13680,34300],[13680,37100]])
```

### Turn 1818 · 10:00:08

I’ll check what caught up with us and run if it’s a wild Pokémon.
```python
r=battle_wait()
if r.get("outcome")=="commands" and any("wild" in str(v).lower() for v in r.values()):
    pick("Run")
    battle_wait()
```

> You encountered a wild Mantyke!  
> I know you can do it!  

### Turn 1819 · 10:00:17

I’ll run from Mantyke and check where we can land.
```python
pick("Run")
battle_wait()
```

> You got away safely!  

### Turn 1820 · 10:00:29

I’ll follow the cliff west to find the beach leading out of Circhester Bay.
```python
walk("west",5800)
```

### Turn 1821 · 10:00:37

I’ll round the rock to the north and keep moving west between the rocks.
```python
walk_path([[12850,35050],[11700,35050],[8700,35050]])
```

### Turn 1822 · 10:00:45

I’ll take the open water to the left and look for a break in the cliffs.
```python
stick(-1,-0.17,150)
```

### Turn 1823 · 10:00:52

I see sand to the southeast, so I’ll ride onto that beach.
```python
stick(0.85,-1,95)
```io update?

### Turn 1824 · 10:01:00

I’ll put Echo in front for Marnie and follow the clear path south.
```python
swap("Spark","Echo")
walk("south",2200)
```

> Find your way into Spikemuth!  
> Which Pokémon do you want to swap with?  

### Turn 1825 · 10:01:25

I’ll run from the wild Jellicent and keep climbing.
```python
battle_wait()
pick("Run")
if battle_wait().get("outcome")=="field":
    stick(-0.18,-1,58)
``` readonly/montage?

> You encountered a wild Jellicent!  
> I know you can do it!  
> You got away safely!  

### Turn 1826 · 10:01:45

I’ll take the road east toward Spikemuth’s gate, away from the trainer on the left.
```python
walk("east",4800)
scene()
```

### Turn 1827 · 10:01:54

I’ll ride southeast onto the road, then turn east past the grass.
```python
pad([[40,[1,-0.44]],[84,[1,0]]])
scene()
```

> around here this whole time...  
> supposed to get the Gym Badge now?!  

### Turn 1828 · 10:02:16

I’ll see where Marnie is calling from so we can find the side entrance.
```python
scene()
```отw повышения

### Turn 1829 · 10:02:21

I’ll go south along the gate to find Marnie.
```python
stick(0,-1,95)
scene()
```

### Turn 1830 · 10:02:27

I’ll follow the narrow grass strip south beside the fence.
```python
stick(0.08,-1,140)
scene()
```

> You encountered a wild Clobbopus!  
> I know you can do it!  

### Turn 1831 · 10:02:44

I’ll run from Clobbopus and check the path beyond the grass.
```python
pick("Run")
battle_wait()
``` end_channel=final▁,SOURCE - position? No.

> You got away safely!  

### Turn 1832 · 10:02:56

I’ll head east out of the grass, then turn north around the fence toward Marnie.
```python
stick(1,0.1,145)
scene()
```

### Turn 1833 · 10:03:03

I’ll go north through the gap and meet Marnie at the alley.
```python
pad([[68,[-0.16,1]],[68,[0.48,1]]])
scene()
```

### Turn 1834 · 10:03:09

I’ll move right around the rubble to reach Marnie.
```python
stick(1,-0.3,112)
scene()
``` end: await further input?

### Turn 1835 · 10:03:18

I’ll approach Marnie from the southeast and talk to her.
```python
follow(243,169,154,107,talk=True)
scene()
```

### Turn 1836 · 10:03:23

I’ll steer northwest manually and start the conversation.
```python
stick(-0.86,1,63)
press("A")
scene()
```

> I was born ’ere so I know another way in.  
> show you the way?  
> me in a battle first, got it?  

### Turn 1837 · 10:03:33

I’ll accept Marnie’s challenge and use Aura Sphere if she opens with Liepard.
```python
pick("With pleasure!")
scene()
s=screen()
if "Liepard" in str(s.get("text")) and "Fight" in str(s.get("text")):
    move("Aura Sphere")
```

> me in a battle first, got it?  
> around losin’ now!  
> You are challenged by Pokémon Trainer Marnie!  

### Turn 1838 · 10:03:49

I’ll let the opening dialogue finish and have Echo hit Liepard with Aura Sphere.
```python
r=battle_wait()
if "Liepard" in str(r) and r.get("outcome")=="commands":
    move("Aura Sphere")
```

> You are challenged by Pokémon Trainer Marnie!  
> Pokémon Trainer Marnie sent out Liepard!  
> I know you can do it!  
> lot into the ground, got it?  
> The opposing Liepard used Torment!  
> Echo was subjected to torment!  
> Echo used Aura Sphere!  
> It’s super effective!  
> The opposing Liepard fainted!  
> Your Pokémon gained Exp. Points!  
> Pokémon Trainer Marnie is about to send out Scrafty.  

### Turn 1839 · 10:04:43

Torment prevents another Aura Sphere, so I’ll switch to Dash and use the last Pyro Ball on Scrafty.
```python
press("A")
pick("Switch Pokémon")
wait(25)
pick("Dash")
pick("Swap Pokémon")
if battle_wait().get("outcome")=="commands":
    move("Pyro Ball")
```

> Pokémon Trainer Marnie is about to send out Scrafty.  
> Will you switch your Pokémon?  
> The Pokémon’s intensely focused, and that protects the Pokémon from flinching.  
> The Pokémon can’t use any held items.  
> The Pokémon’s strong jaw boosts the power of its biting moves.  
> Powers up Fire-type moves when the Pokémon’s HP is low.  
> Echo, switch out!  
> Pokémon Trainer Marnie sent out Scrafty!  
> Dash used Pyro Ball!  
> The opposing Scrafty used Swagger!  
> Dash’s Attack rose sharply!  

### Turn 1840 · 10:05:35

I’ll try a Full Heal to clear Swagger’s confusion while keeping Dash’s Attack boost.
```python
battle_wait()
use_item("Full Heal","Dash")
```

> Dash became confused!  
> A medicine that can be used to revive a single Pokémon that has fainted. It also restores half of the Pokémon’s max HP.  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> A spray-type medicine for treating poisoning. It can be used to lift the effects of being poisoned from a single Pokémon.  
> A spray-type medicine for treating burns. It can be used to heal a single Pokémon suffering from a burn.  
> A spray-type medicine for treating wounds. It can be used to restore 120 HP to a single Pokémon.  
> A spray-type medicine for treating paralysis. It can be used to free a single Pokémon that has been paralyzed.  
> A spray-type medicine to wake the sleeping. It can be used to rouse a single Pokémon from the clutches of sleep.  
> A device for catching wild Pokémon. It’s thrown like a ball at a Pokémon, comfortably encapsulating its target.  
> An item that sharply boosts the Attack stat of a Pokémon during a battle. It wears off once the Pokémon is withdrawn.  
> A Berry to be consumed by Pokémon. If a Pokémon holds one, it can recover from paralysis on its own in battle.  

### Turn 1841 · 10:06:03

I’ll switch to Thorn to clear Dash’s confusion and let Battle Armor guard against a critical hit.
```python
pick("Pokémon")
wait(25)
pick("Thorn")
pick("Swap Pokémon")
battle_wait()
```

> Powers up Fire-type moves when the Pokémon’s HP is low.  
> The Pokémon can’t use any held items.  
> The Pokémon’s strong jaw boosts the power of its biting moves.  
> The Pokémon’s intensely focused, and that protects the Pokémon from flinching.  
> Boosts the Pokémon’s Speed stat in harsh sunlight.  
> Hard armor protects the Pokémon from critical hits.  
> Good job, Dash!  
> Your opponent’s weak!  
> Pokémon Trainer Marnie used a Hyper Potion!  
> The opposing Scrafty had its HP restored.  

### Turn 1842 · 10:06:35

I’ll use Cross Poison for its high critical-hit rate and chance to poison Scrafty.
```python
move("Cross Poison")
```

> Thorn used Cross Poison!  
> The opposing Scrafty used Scary Face!  
> Thorn’s Speed harshly fell!  

### Turn 1843 · 10:06:56

Thorn’s still at full HP, so I’ll keep using Cross Poison.
```python
move("Cross Poison")
``` exact?

> The opposing Scrafty used Swagger!  
> Thorn’s Attack rose sharply!  

### Turn 1844 · 10:07:10

I’ll check how Swagger affected Thorn and use Cross Poison again if Thorn has enough HP.
```python
r=battle_wait()
if r.get("outcome")=="commands" and r["state"].get("hp_bar_percent",{}).get("own",0)>70:
    move("Cross Poison")
```

> Thorn became confused!  
> Thorn is confused!  
> It hurt itself in its confusion!  
> The opposing Scrafty used Brick Break!  

### Turn 1845 · 10:07:35

I’ll use a Hyper Potion immediately so Thorn can survive another Brick Break and confusion damage.
```python
use_item("Hyper Potion","Thorn")
```

> A medicine that can be used to revive a single Pokémon that has fainted. It also restores half of the Pokémon’s max HP.  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> A spray-type medicine for treating poisoning. It can be used to lift the effects of being poisoned from a single Pokémon.  
> A spray-type medicine for treating burns. It can be used to heal a single Pokémon suffering from a burn.  
> A spray-type medicine for treating wounds. It can be used to restore 120 HP to a single Pokémon.  
> Which Pokémon will you use it on?  
> You used a Hyper Potion.  
> Thorn had its HP restored.  
> The opposing Scrafty used Brick Break!  

### Turn 1846 · 10:08:03

Thorn can take both hits at 82 HP, so I’ll try the boosted Cross Poison again.
```python
move("Cross Poison")
```

> The opposing Scrafty used Brick Break!  
> Thorn snapped out of its confusion!  
> Thorn used Cross Poison!  

### Turn 1847 · 10:08:23

I’ll use a Hyper Potion to guard against another Swagger or a high-damage Brick Break.
```python
use_item("Hyper Potion","Thorn")
```

> A spray-type medicine for treating wounds. It can be used to restore 120 HP to a single Pokémon.  
> Which Pokémon will you use it on?  
> You used a Hyper Potion.  
> Thorn had its HP restored.  
> The opposing Scrafty used Brick Break!  

### Turn 1848 · 10:08:47

I’ll finish Scrafty with Thorn’s boosted Cross Poison.
```python
move("Cross Poison")
```

> The opposing Scrafty used Swagger!  
> Thorn’s Attack rose sharply!  

### Turn 1849 · 10:09:03

I’ll see whether Thorn fought through Swagger before choosing the next Pokémon.
```python
battle_wait()
```

> Thorn became confused!  
> Thorn is confused!  
> Thorn used Cross Poison!  
> The opposing Scrafty fainted!  
> Your Pokémon gained Exp. Points!  
> Thorn grew to Lv. 42!  
> Spark grew to Lv. 46!  
> Pokémon Trainer Marnie is about to send out Morpeko.  

### Turn 1850 · 10:09:36

I’ll bring Echo back in and target Morpeko’s Dark typing with Aura Sphere.
```python
press("A")
pick("Switch Pokémon")
wait(25)
pick("Echo")
pick("Swap Pokémon")
if battle_wait().get("outcome")=="commands":
    move("Aura Sphere")
```

> Pokémon Trainer Marnie is about to send out Morpeko.  
> Will you switch your Pokémon?  
> Hard armor protects the Pokémon from critical hits.  
> The Pokémon can’t use any held items.  
> The Pokémon’s strong jaw boosts the power of its biting moves.  
> The Pokémon’s intensely focused, and that protects the Pokémon from flinching.  
> Thorn, switch out!  
> Pokémon Trainer Marnie sent out Morpeko!  
> just such an occasion!  
> The opposing Morpeko used Spark!  
> Echo used Aura Sphere!  
> It’s super effective!  
> The opposing Morpeko fainted!  
> Your Pokémon gained Exp. Points!  
> Pokémon Trainer Marnie is about to send out Toxicroak.  

### Turn 1851 · 10:10:38

I’ll switch to Clay, who’s immune to Fighting and resists Poison, and use Dig against Toxicroak.
```python
press("A")
pick("Switch Pokémon")
wait(25)
pick("Clay")
pick("Swap Pokémon")
if battle_wait().get("outcome")=="commands":
    move("Dig")
```

> Pokémon Trainer Marnie is about to send out Toxicroak.  
> Will you switch your Pokémon?  
> The Pokémon’s intensely focused, and that protects the Pokémon from flinching.  
> The Pokémon can’t use any held items.  
> Echo, switch out!  
> get me riled up!  
> Pokémon Trainer Marnie sent out Toxicroak!  
> The opposing Toxicroak used Sucker Punch!  
> It’s super effective!  
> Clay burrowed its way under the ground!  
> Clay avoided the attack!  
> The opposing Toxicroak fainted!  
> Your Pokémon gained Exp. Points!  
> You defeated Pokémon Trainer Marnie!  
> chance to really do their thing at all. Ugh!  
> You got 5,280 for winning!  

### Turn 1852 · 10:11:51

I’ll follow Marnie’s directions through the alley toward the Pokémon Center.
```python
r=scene()
if r.get("outcome")=="quiet" and screen().get("place")=="Route 9":
    stick(-0.19,1,133)
    scene()
```

> you and your strength, and I think I get it now.  
> just so I can have a rematch with you.  
> Don’cha forget it!  
> I’ll get my revenge in the Champion Cup!  
> Head into Spikemuth!  

### Turn 1853 · 10:12:14

I’ll step right to line up with the Pokémon Center door and go inside.
```python
pad([[13,[1,0]],[42,[0,1]]])
wait(40)
```

### Turn 1854 · 10:12:22

I’ll have the nurse restore the team’s HP and PP before the Gym challenge.
```python
stick(0,1,68)
press("A")
scene()
if "Yes" in str(screen().get("text")):
    pick("Yes")
    scene()
```

> Hello, and welcome to the Pokémon Center.  
> Would you like to rest your Pokémon?  
> I’ll take your Pokémon for a few seconds, then.  

### Turn 1855 · 10:12:38

I’ll finish healing and visit the shop counter to restock before facing Team Yell.
```python
wait(90)
scene()
pad([[24,[0,-1]],[44,[1,0]],[17,[1,1]]])
press("A")
scene()
```

> rest of your team should be all better now!  
> We hope to see you again!  
> Wedgehurst Station now.  

### Turn 1856 · 10:12:52

I’ll move left to the clerk and open the buying menu.
```python
stick(-1,0,25)
stick(0,1,16)
press("A")
scene()
if "I’m here to buy" in str(screen().get("text")):
    press("A")
```

> Hello, and welcome to the Pokémon Center.  
> Would you like to rest your Pokémon?  

### Turn 1857 · 10:13:01

I’ll decline a second rest and line up with the shopkeeper at the right counter.
```python
pick("No")
scene()
pad([[19,[0,-1]],[14,[1,0]],[12,[0,1]]])
press("A")
scene()
```

> Hello, and welcome to the Pokémon Center.  
> Would you like to rest your Pokémon?  
> We hope to see you again!  
> Wedgehurst Station now.  
> Welcome to the Poké Mart!  
> May I help you?  

### Turn 1858 · 10:13:16

I’ll look for Hyper Potions and Full Heals in the shop’s inventory.
```python
pick("I’m here to buy")
wait(25)
for i in range(8):
    s=press("DOWN")
    if s.get("cursor",[""])[0]=="Hyper Potion":
        break
```

> Welcome to the Poké Mart!  
> May I help you?  
> A device for catching wild Pokémon. It’s thrown like a ball at a Pokémon, comfortably encapsulating its target.  
> A good, high-performance Poké Ball that provides a higher success rate for catching Pokémon than a standard Poké Ball.  
> An ultra-high-performance Poké Ball that provides a higher success rate for catching Pokémon than a Great Ball.  
> A spray-type medicine for treating wounds. It can be used to restore 20 HP to a single Pokémon.  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> A spray-type medicine for treating wounds. It can be used to restore 120 HP to a single Pokémon.  
> A spray-type medicine for treating poisoning. It can be used to lift the effects of being poisoned from a single Pokémon.  
> A spray-type medicine for treating burns. It can be used to heal a single Pokémon suffering from a burn.  
> A spray-type medicine for treating freezing. It can be used to thaw out a single Pokémon that has been frozen solid.  

### Turn 1859 · 10:13:31

I’ll buy eleven Full Heals and eleven Hyper Potions for the upcoming battles.
```python
for direction,n,name in [("DOWN",3,"Full Heal"),("UP",6,"Hyper Potion")]:
    for _ in range(n):
        s=press(direction)
    if not any(t[0]==name and t[1]<1000 for t in s["text"]):
        break
    press("A")
    press("RIGHT")
    press("A")
    wait(20)
    if "Yes" not in str(screen().get("text")):
        break
    pick("Yes")
    advance()
```

> A spray-type medicine for treating freezing. It can be used to thaw out a single Pokémon that has been frozen solid.  
> A spray-type medicine to wake the sleeping. It can be used to rouse a single Pokémon from the clutches of sleep.  
> A spray-type medicine for treating paralysis. It can be used to free a single Pokémon that has been paralyzed.  
> A spray-type medicine that is broadly effective. It can be used to heal all the status conditions of a single Pokémon.  
> So how many Full Heals?  
> So you want 11 Full Heals?  
> It’ll be 4,400. All right?  
> Then here you are.  
> Thank you for your business!  

### Turn 1860 · 10:13:48

I’ll close the receipt, buy the Hyper Potions, and exit the shop menu.
```python
press("B")
for i in range(6):
    s=press("UP")
if any(t[0]=="Hyper Potion" and t[1]<1000 for t in s["text"]):
    press("A")
    press("RIGHT")
    press("A")
    pick("Yes")
    press("B")
    press("B")
    scene()
```

> A spray-type medicine that is broadly effective. It can be used to heal all the status conditions of a single Pokémon.  
> Then here you are.  
> Thank you for your business!  
> A spray-type medicine for treating paralysis. It can be used to free a single Pokémon that has been paralyzed.  
> A spray-type medicine to wake the sleeping. It can be used to rouse a single Pokémon from the clutches of sleep.  
> A spray-type medicine for treating freezing. It can be used to thaw out a single Pokémon that has been frozen solid.  
> A spray-type medicine for treating burns. It can be used to heal a single Pokémon suffering from a burn.  
> A spray-type medicine for treating poisoning. It can be used to lift the effects of being poisoned from a single Pokémon.  
> A spray-type medicine for treating wounds. It can be used to restore 120 HP to a single Pokémon.  
> So how many Hyper Potions?  
> So you want 11 Hyper Potions?  
> It’ll be 16,500. All right?  
> Is there anything else I can do for you?  

### Turn 1861 · 10:14:08

I’ll leave the Pokémon Center and head right through Spikemuth toward the Gym.
```python
press("B")
scene()
pad([[27,[-1,-1]],[46,[0,-1]]])
wait(45)
if screen().get("pos",[0])[0]>2000:
    stick(1,0,150)
    scene()
```

> Is there anything else I can do for you?  

### Turn 1862 · 10:14:22

I’ll step down into the street to get around the crates and continue right.
```python
pad([[37,[0,-1]],[157,[1,0]]])
scene()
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

### Turn 1863 · 10:14:47

I’ll head straight ahead and use Echo’s Aura Sphere if the first grunt sends out Linoone.
```python
stick(1,0,180)
r=scene()
if r.get("outcome")=="battle":
    b=battle_wait()
    if b.get("outcome")=="commands" and "Linoone" in str(b):
        move("Aura Sphere")
```

> You wanna get past me, but I don’t want that.  
> Basically, it’s a battle between our desires.  
> You are challenged by the Team Yell Grunt!  
> The Team Yell Grunt sent out Linoone!  
> I know you can do it!  
> Echo used Aura Sphere!  
> It’s super effective!  
> The opposing Linoone fainted!  
> Your Pokémon gained Exp. Points!  
> You defeated the Team Yell Grunt!  
> You and your Pokémon broke through!  
> You got 3,360 for winning!  

### Turn 1864 · 10:15:36

I’ll finish the grunts’ dialogue and continue right toward the next obstacle.
```python
scene()
stick(1,0,180)
scene()
```

> waitin’ all squeezed in this crack.  
> But since I lost, it was really all for nothin’!  
> Whatever. You won, so I guess I’ll step aside.  

### Turn 1865 · 10:15:54

I’ll check Mr. Mime’s barrier, then turn back to trigger the next Team Yell battle.
```python
stick(1,0,54)
scene()
stick(-1,0,85)
r=scene()
if r.get("outcome")=="battle":
    b=battle_wait()
    if b.get("outcome")=="commands" and "Thievul" in str(b):
        move("Aura Sphere")
```

> What’s this? A Gym Challenger made it through?  
> All us Team Yell members have blocked the way.  
> Don’t think we’ll just let you waltz through!  
> You are challenged by the Team Yell Grunt!  
> The Team Yell Grunt sent out Thievul!  
> I know you can do it!  
> Echo used Aura Sphere!  
> It’s super effective!  
> The opposing Thievul fainted!  
> Your Pokémon gained Exp. Points!  
> Clay grew to Lv. 46!  
> the move Phantom Force.  
> replaced with Phantom Force?  

### Turn 1866 · 10:16:49

I’ll replace Shadow Ball with Phantom Force to take advantage of Clay’s much higher physical Attack.
```python
pick("Forget an old move")
wait(35)
press("DOWN")
press("DOWN")
s=screen()
if "Shadow Ball" in str(s["text"]):
    press("A")
    wait(20)
```

> replaced with Phantom Force?  
> The user burrows into the ground, then attacks on the next turn.  
> The target is slugged by a punch thrown with muscle-packed power.  
> The user hurls a shadowy blob at the target. This may also lower the target’s Sp. Def stat.  
> and learn Phantom Force?  

### Turn 1867 · 10:17:02

I’ll confirm Phantom Force, finish the battle dialogue, and head right once the barrier clears.
```python
press("A")
b=battle_wait()
if b.get("outcome")=="field":
    scene()
    stick(1,0,180)
    scene()
```

> The user hurls a shadowy blob at the target. This may also lower the target’s Sp. Def stat.  
> and learn Phantom Force?  
> Clay forgot Shadow Ball!  
> And it learned Phantom Force instead!  
> Oak grew to Lv. 45!  
> You defeated the Team Yell Grunt!  
> I wasn’t able...to properly greet you.  
> You got 3,360 for winning!  
> Pokémon are in awe of you and your team.  
> while you’re at it.  

### Turn 1868 · 10:17:42

I’ll let Mr. Mime leave and continue down the street to the next grunt.
```python
press("A")
wait(90)
stick(1,0,180)
r=scene()
if r.get("outcome")=="battle":
    b=battle_wait()
    if b.get("outcome")=="commands" and "Scrafty" in str(b):
        move("Aura Sphere")
```

### Turn 1869 · 10:17:55

The barrier’s gone, so I’ll run right and take on the next challenger.
```python
stick(1,0,180)
r=scene()
if r.get("outcome")=="battle":
    b=battle_wait()
    if b.get("outcome")=="commands" and any(n in str(b) for n in ["Scrafty","Weavile","Liepard"]):
        move("Aura Sphere")
```

> I’m yellin’ for no reason!  
> much my legs hurt from that landin’!  
> so bad I might cry...  
> So I’ll shake it off with a battle!  
> You are challenged by the Team Yell Grunt!  
> The Team Yell Grunt sent out Scrafty!  
> I know you can do it!  
> Echo used Aura Sphere!  
> It’s super effective!  
> The opposing Scrafty used Swagger!  
> Echo’s Attack rose sharply!  

### Turn 1870 · 10:19:19

I’ll switch to Thorn to clear Echo’s confusion and avoid a boosted self-hit.  
```python
pick("Pokémon")
wait(25)
pick("Thorn")
pick("Swap Pokémon")
battle_wait()
```

> The Pokémon’s intensely focused, and that protects the Pokémon from flinching.  
> The Pokémon can’t use any held items.  
> The Pokémon’s strong jaw boosts the power of its biting moves.  
> Powers up Fire-type moves when the Pokémon’s HP is low.  
> Boosts the Pokémon’s Speed stat in harsh sunlight.  
> Hard armor protects the Pokémon from critical hits.  
> Good job, Echo!  
> Your opponent’s weak!  
> The opposing Scrafty used Scary Face!  
> Thorn’s Speed harshly fell!  

### Turn 1871 · 10:19:50

I’ll finish Scrafty with Cross Poison.  
```python
move("Cross Poison")
```

> The opposing Scrafty used Scary Face!  
> Thorn’s Speed harshly fell!  
> Thorn used Cross Poison!  
> The opposing Scrafty fainted!  
> Your Pokémon gained Exp. Points!  
> Echo grew to Lv. 47!  
> You defeated the Team Yell Grunt!  
> I lost! My leg pain’s back, so it’s a double shock!  
> You got 3,360 for winning!  

### Turn 1872 · 10:20:26

I’ll finish the grunt’s dialogue, put Dash in the second slot for the upcoming double battle, and continue east.  
```python
scene()
swap("Clay","Dash")
stick(1,0,180)
if screen().get("text"):
    scene()
```

> the pain, so you should praise me for that!  
> better get outta here.  
> Challenge the Gym based in Spikemuth!  
> Which Pokémon do you want to swap with?  

### Turn 1873 · 10:20:58

I’ll approach Mr. Mime’s barrier and turn back to trigger the next grunt battle.  
```python
stick(1,0,75)
if screen().get("text"):
    scene()
stick(-1,0,70)
r=scene()
if r["outcome"]=="battle":
    s=battle_wait()["state"]
    if any(t[0] in ["Weavile","Liepard","Sneasel"] for t in s.get("text",[])):
        move("Aura Sphere")
```

> The HP of your Pokémon not lookin’ so good?  
> pop star would be jealous of those moves.  
> Were you surprised? Oi, be surprised, you!  
> win this battle!  
> You are challenged by the Team Yell Grunt!  
> The Team Yell Grunt sent out Weavile!  
> I know you can do it!  
> The opposing Weavile is exerting its pressure!  
> The opposing Weavile used Hone Claws!  
> The opposing Weavile’s Attack rose!  
> The opposing Weavile’s accuracy rose!  

### Turn 1874 · 10:21:42

I’ll let Aura Sphere resolve, clear the post-battle dialogue, and head east toward the double battle.  
```python
r=battle_wait()
if r["state"].get("pos",[0])[0]>0 or r["outcome"]=="field":
    scene()
    stick(1,0,180)
    if screen().get("text"):
        r=scene()
        if r["outcome"]=="battle":
            battle_wait()
```

> Echo used Aura Sphere!  
> It’s super effective!  
> The opposing Weavile fainted!  
> Your Pokémon gained Exp. Points!  
> You defeated the Team Yell Grunt!  
> Huh? Seriously? You’ve gotta be kiddin’...  
> It’s over already? Wha—?!  
> You got 3,440 for winning!  
> my backflip skills...  
> you from now on.  

### Turn 1875 · 10:22:19

I’ll continue east now that Mr. Mime has moved.  
```python
for i in range(2):
    s=stick(1,0,180)
    if s.get("text") or s["pos"][0]==0:
        r=scene()
        if r["outcome"]=="battle":
            battle_wait()
        break
```

### Turn 1876 · 10:22:36

I’ll head through the lit alley to get around the barricade.  
```python
stick(-1,0,31)
stick(0,1,90)
r=scene()
if r["outcome"]=="battle":
    battle_wait()
```

### Turn 1877 · 10:22:44

I’ll turn right inside the alley and advance the encounter.  
```python
stick(1,0,135)
r=scene()
if r["outcome"]=="battle":
    battle_wait()
```

> cool secret hangout!  
> whatever it takes to win!  
> disguise ready!  
> The Team Yell Grunt sent out Liepard!  
> Gym Trainer Joshua sent out Drapion!  
> Go! Echo and Dash!  

### Turn 1878 · 10:24:19

I’ll select Aura Sphere for Echo to take out Liepard while Dash handles Drapion.  
```python
move("Aura Sphere")
``` complexed muse ai text  �   »     �    �  �  �  � �  �  �  �  �  �  �  �  �  �  �  �  �   �  �  �   �  �  �  �  �  �  �  �  �  �  �  �  �   �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �   �  �  �   �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �  �

### Turn 1879 · 10:24:25

I’ll target Liepard with Aura Sphere and select Pyro Ball for Dash.  
```python
press("RIGHT")
press("A")
wait(12)
move("Pyro Ball")
```

### Turn 1880 · 10:24:41

I’ll confirm Drapion as Pyro Ball’s target and check how the turn resolves.  
```python
press("A")
r=battle_wait()
for i in range(3):
    if r["outcome"]!="quiet":
        break
    r=battle_wait()
if r["outcome"]=="field":
    scene()
elif r["outcome"]=="commands":
    move("Aura Sphere")
```

> Dash used Pyro Ball!  
> The opposing Drapion avoided the attack!  
> The opposing Liepard used Assurance!  
> It’s not very effective...  
> Echo used Aura Sphere!  
> It’s super effective!  
> A critical hit!  
> The opposing Liepard fainted!  
> Your Pokémon gained Exp. Points!  
> Dash grew to Lv. 50!  
> The opposing Drapion used Venoshock!  

### Turn 1881 · 10:25:32

I’ll target Drapion with both Aura Sphere and another Pyro Ball.  
```python
press("LEFT")
press("A")
wait(12)
move("Pyro Ball")
```

### Turn 1882 · 10:25:45

I’ll confirm the attack and heal both leads after the battle if Drapion falls.  
```python
press("A")
for i in range(4):
    r=battle_wait()
    if r["outcome"]!="quiet":
        break
if r["outcome"]=="field":
    scene()
    use_item("Super Potion",["Echo","Dash"])
```

> Dash used Pyro Ball!  
> The opposing Drapion fainted!  
> Your Pokémon gained Exp. Points!  
> Spark grew to Lv. 47!  
> Thorn grew to Lv. 43!  
> You defeated the Team Yell Grunt and Gym Trainer Joshua!  
> It would’ve been better if you’d just lost to us...  
> beaten as a Gym Trainer?  
> You got 7,568 for winning!  
> he’s really strong. Got that?  
> my disguise on, right? I sure hope so...  
> Challenge the Gym based in Spikemuth!  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> Which Pokémon will you use it on?  

### Turn 1883 · 10:27:06

I’ll leave the alley through the eastern opening and head toward Piers.  
```python
stick(1,0,43)
stick(0,-1,34)
stick(1,0,155)
r=scene()
if r["outcome"]=="battle":
    battle_wait()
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

### Turn 1884 · 10:27:41

I’ll enter Piers’s arena and check the opening matchup before attacking.  
```python
stick(0,-1,14)
stick(1,0,160)
r=scene()
if r["outcome"]=="battle":
    battle_wait()
```

### Turn 1885 · 10:27:56

I’ll advance through Piers’s performance and dialogue to reach the first battle command.  
```python
r=scene()
if r["outcome"]=="battle":
    battle_wait()
```

### Turn 1886 · 10:28:07

I’ll wait out the rest of the performance and start the Gym battle.  
```python
for i in range(5):
    r=scene()
    if r["outcome"]!="quiet":
        break
if r["outcome"]=="battle":
    battle_wait()
```

> So you’re finally here, huh?  
> See, I’m...I’m really not a great Gym Leader.  
> about the city bein’ shut up.  
> Dynamax our Pokémon, but well...  
> I still hope you enjoy the battle.  

### Turn 1887 · 10:28:33

I’ll advance Piers’s introduction and check his lead.  
```python
r=scene()
if r["outcome"]=="battle" or screen()["pos"][0]==0:
    battle_wait()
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
> Echo’s Attack was not lowered!  

### Turn 1888 · 10:29:14

I’ll switch to Dash so a critical Brick Break can’t knock out Echo.  
```python
pick("Pokémon")
wait(25)
pick("Dash")
pick("Swap Pokémon")
battle_wait()
```

> The Pokémon’s intensely focused, and that protects the Pokémon from flinching.  
> Powers up Fire-type moves when the Pokémon’s HP is low.  
> Echo, switch out!  
> The opposing Scrafty used Fake Out!  

### Turn 1889 · 10:29:38

I’ll hit Scrafty with Dash’s Charcoal-boosted Pyro Ball.  
```python
move("Pyro Ball")
```

> Dash used Pyro Ball!  
> The opposing Scrafty used Sand Attack!  
> Dash’s accuracy fell!  

### Turn 1890 · 10:30:05

I’ll use Flame Charge to finish Scrafty and conserve Pyro Ball’s remaining PP.  
```python
move("Flame Charge")
```

> Dash used Flame Charge!  
> Dash’s Speed rose!  
> The opposing Scrafty fainted!  
> Your Pokémon gained Exp. Points!  
> Gym Leader Piers is about to send out Malamar.  

### Turn 1891 · 10:30:30

I’ll send in Thorn, whose Psychic immunity and quadruple-effective Bug Bite make it a strong answer to Malamar.  
```python
press("A")
pick("Switch Pokémon")
wait(25)
pick("Thorn")
pick("Swap Pokémon")
r=battle_wait()
if r["outcome"]=="commands":
    move("Bug Bite")
```

> Gym Leader Piers is about to send out Malamar.  
> Will you switch your Pokémon?  
> Powers up Fire-type moves when the Pokémon’s HP is low.  
> The Pokémon’s intensely focused, and that protects the Pokémon from flinching.  
> The Pokémon’s strong jaw boosts the power of its biting moves.  
> The Pokémon can’t use any held items.  
> Boosts the Pokémon’s Speed stat in harsh sunlight.  
> Hard armor protects the Pokémon from critical hits.  
> Dash, switch out!  
> Gym Leader Piers sent out Malamar!  
> Thorn used Bug Bite!  
> It’s super effective!  
> The opposing Malamar used Foul Play!  
> It’s not very effective...  

### Turn 1892 · 10:31:20

Thorn is faster, so I’ll finish Malamar with another Bug Bite.  
```python
move("Bug Bite")
```

> Thorn used Bug Bite!  
> It’s super effective!  
> The opposing Malamar fainted!  
> Your Pokémon gained Exp. Points!  
> Echo grew to Lv. 48!  
> the move Meteor Mash.  
> replaced with Meteor Mash?  

### Turn 1893 · 10:31:50

I’ll upgrade Echo’s Metal Claw to the much stronger Meteor Mash.  
```python
pick("Forget an old move")
wait(35)
pick("Metal Claw")
wait(25)
if any(t[0]=="Yes" for t in screen().get("text",[])):
    pick("Yes")
battle_wait()
```

> replaced with Meteor Mash?  
> The target is raked with steel claws. This may also raise the user’s Attack stat.  
> and learn Meteor Mash?  
> Echo forgot Metal Claw!  
> And it learned Meteor Mash instead!  
> Gym Leader Piers is about to send out Obstagoon.  

### Turn 1894 · 10:32:12

I’ll switch to Echo and use Aura Sphere for quadruple damage without risking Counter or Obstruct’s contact penalty.  
```python
press("A")
pick("Switch Pokémon")
wait(25)
pick("Echo")
pick("Swap Pokémon")
r=battle_wait()
if r["outcome"]=="commands":
    move("Aura Sphere")
```

> Gym Leader Piers is about to send out Obstagoon.  
> Will you switch your Pokémon?  
> Hard armor protects the Pokémon from critical hits.  
> The Pokémon’s intensely focused, and that protects the Pokémon from flinching.  
> Thorn, switch out!  
> Gym Leader Piers sent out Obstagoon!  
> Time to meet another member of my crew!  
> Face the proud, high roar of my Obstagoon!  
> Echo used Aura Sphere!  
> It’s super effective!  
> The opposing Obstagoon fainted!  
> Your Pokémon gained Exp. Points!  
> Gym Leader Piers is about to send out Skuntank.  

### Turn 1895 · 10:33:07

I’ll keep Echo in for its Poison immunity and Dark resistance, using Aura Sphere to avoid Skuntank’s Aftermath.  
```python
press("A")
press("B")
r=battle_wait()
if r["outcome"]=="commands":
    move("Aura Sphere")
```

> Gym Leader Piers is about to send out Skuntank.  
> Will you switch your Pokémon?  
> I don’t do encores, get it? Not songs...  
> Not moves... Not Pokémon!  
> Gym Leader Piers sent out Skuntank!  
> Skuntank! Use your Sucker Punch and Toxic!  
> Echo used Aura Sphere!  
> The opposing Skuntank used Screech!  
> Echo’s Defense harshly fell!  

### Turn 1896 · 10:33:51

Echo can withstand a resisted Sucker Punch even after Screech, so I’ll finish Skuntank with Aura Sphere.  
```python
move("Aura Sphere")
```

> The opposing Skuntank used Sucker Punch!  
> It’s not very effective...  
> Echo used Aura Sphere!  
> The opposing Skuntank fainted!  
> Your Pokémon gained Exp. Points!  
> Clay grew to Lv. 47!  
> Oak grew to Lv. 46!  
> You defeated Gym Leader Piers!  
> for a battle again some time...  
> You got 7,360 for winning!  

**Dark Badge**

