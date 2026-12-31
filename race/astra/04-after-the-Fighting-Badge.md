# GPT-6.3 Astra: after the Fighting Badge

### Turn 1192 · 06:35:48

With four Badges and no losses, I’ll collect the Gym rewards and return to the lobby. 
```python
scene()
```

> You can now catch Pokémon of up to Lv. 40!  
> and have many more matches in the future.  
> will nourish your spirit.  
> Congratulations on defeating Leader Bea!  
> Please take this TM to remember your victory by!  

### Turn 1193 · 06:36:02

I’ll finish the attendant’s dialogue and collect the Fighting Uniform. 
```python
for i in range(3):
    s=scene()
    if not s["state"].get("text"): break
    if "obtained" in str(s["state"]["text"]): press("A")
```

> This attack move’s power is doubled if the user has been hurt by the opponent in the same turn.  
> as well, as a souvenir.  

### Turn 1194 · 06:36:12

I’ll accept the uniform and hear what the attendant says about the next Gym. 
```python
s=scene()
if s["state"].get("text") and not s["state"].get("cursor"):
    press("A")
    scene()
```

> as well, as a souvenir.  
> The Fighting Badge suits you, Ace.  
> I hope you’ll carry on just as you’ve been doing!  

### Strategy time · 06:36:52

We’re four Badges in with no losses and a lead of over four hours, so there’s no need to gamble on risky shortcuts. I’ll prepare Dash for Bede and Opal, while building Echo into a reliable Steel-type backup. 
```python
plan_write("Fighting Badge 11:41:14, now 11:43:18 vs Opus 16:07:07 North Lake Miloch 3 badges 4 losses. Us 4 badges ZERO losses. Champion first, then minimize race real+command game time +1h per death. No level caps. Fast text, Switch, autosave ON, Battle Effects ON mandatory. Catch limit 40. All previous plan completed. Cleared Stow-on-Side Stadium, Bea beaten Dash X Defense x1 X Attack x3 Flame Charge OHKO Hitmontop, Dynamax Max Flare sweep incl through Detect. Obtained TM42 Revenge and Fighting Uniform. Currently lobby x2425 z2000; exit south. Team autohealed after Badge, verify Pyro Ball PP restored (had 0 at end). Stow-on-Side Center x21731 z24846, Stadium x19602 z21650. Fly available, Bike PLUS B boost.\nTeam full HP/Atk/Def/SpA/SpD/Spe: Dash male Cinderace 37 Blaze Charcoal Dmax3 116/103/67/59/65/97 Double Kick Flame Charge Pyro Ball Quick Attack. Oak Shiftry 33 Chlorophyll 109/76/50/65/53/71 Leaf Blade Razor Leaf Astonish Growth; reminder Sucker Punch Extrasensory etc never Explosion. Spark Boltund 32 Strong Jaw 88/74/52/70/47/83 Spark Charm Nuzzle Bite. Echo Lucario 32 Inner Focus 89/83/56/82/61/68 Metal Claw Aura Sphere Counter Quick Attack. Tide blue Gastrodon 31 Sticky Hold 111/67/52/69/51/32 Harden Recover Water Pulse Ancient Power. Thorn Skorupi 31 74/36/64/30/46/45 resists Fighting 4x, evolve 40. Box Riff Linoone 24 Pickup Flint Vesper Hazel Maple. ₽46248, Big Mushroom, 13 Super Potions 11 Poké Dolls 3 Antidotes 5 Burn Heals 16 Poké 1 Premier 0 Great 9 X Attack 4 X Defense 3 each X SpAtk/SpDef. Motostoke lower Center x29900 z17315 right vendor X items. Buy Hyper Potions if available, paralysis heals, Great Balls, Full Heals. Heal liberally.\nNEXT: leave stadium, Sonia, historic mural up stairs west of gym. Bede Psychic Duosion Gothorita Hattrem Galar Ponyta levels ~32-35. Dash X Sp Def then X Attack (x2 if safe) Flame Charge sweep, Pyro Ball if needed, beware Psyshock physical, screens/psychic effects; avoid Oak vs Fairy coverage. After mural scene heal Center. North/east Glimwood Tangle dark maze to Ballonlea, first non-dupe catch nickname if safe; avoid dicey fights, escape wilds Poké Doll guaranteed. Seek useful Fairy for dragons. Train Dash to ~40-42 with trainers or favorable wilds like Route 6 sunny Maractus, aim stronger before later gyms. Seek Steel move e.g. Iron Head TR or Flash Cannon for Echo. Ballonlea Center then Opal Fairy Gym. Quiz answers for buffs: Fairy weaknesses both Poison & Steel correct, previous trainer Annette, breakfast omelets, nickname Wizard, favorite color PURPLE not pink, age 16 not 88. Trainers Fairy incl Gardevoir. Opal Galar Weezing 36 Mawile 36 Intimidate Togekiss 37 Air Slash Ancient Power and GMax Alcremie 38. Dash resists Fairy. Start full X Sp Def X Attack x2-3 on Weezing, avoid poison risk, heal, Flame Charge OHKO then Dynamax Max Flare sun sweep (save Pyro Ball PP for Max). Reassess. Controls repeat scene if quiet, battle_wait after quiet max_move, switch announcement A B battle_wait to stay, move ends block. Strategy time after badge.")
say("I like that spirit! The Champion’s stage sounds like a fine place for a reunion.")
```

### Turn 1195 · 06:36:56

I’ll leave the stadium and catch up with Sonia outside. 
```python
walk("south",5000)
scene()
```

> Looks like my Yamper really likes you, huh?  
> You know the mural here in Stow-on-Side?  
> of the ancient art that used to be here...  
> it came from the direction of the ruins, too...  
> Let’s have a look! Come along, Yamper!  

### Turn 1196 · 06:37:30

I’ll head west from the stadium to find the stairs leading to the ruins. 
```python
walk("west",2950)
```

### Turn 1197 · 06:37:38

I’ll continue up the stairs toward the source of the explosion. 
```python
stick(-0.92,0.45,155)
film()
```

### Turn 1198 · 06:37:46

I’ll cross the landing to Sonia’s right and climb the next staircase. 
```python
stick(0.75,1,60)
stick(0,1,165)
film()
```

### Turn 1199 · 06:37:55

I’ll confront Bede about the mural and check his lead Pokémon when the battle starts. 
```python
s=scene()
if s["outcome"]=="quiet" and s["state"].get("pos",[0])[0]==16598:
    stick(0.45,1,110)
    s=scene()
if s["outcome"]=="battle":
    battle_wait()
```

> Destroy it! Destroy it all!  
> We’re going to find those Wishing Stars!  
> Wishing Stars if we want to please him!  

### Turn 1200 · 06:38:10

I’ll step up to Bede and check Dash’s available moves as soon as the battle begins. 
```python
if not screen().get("text"):
    stick(0,1,46)
s=scene()
if s["outcome"]=="battle":
    battle_wait()
    moves()
```

> Wishing Stars now and get in the chairman’s favor?  
> That’s the way of things, is it?  
> I see. So you do have some cunning in you.  
> But I won’t have it!  
> I won’t allow anyone to stand in my way!  
> You are challenged by Pokémon Trainer Bede!  
> Pokémon Trainer Bede sent out Duosion!  
> I know you can do it!  

### Turn 1201 · 06:38:38

With Pyro Ball fully restored, I’ll go straight for the knockout against Duosion. 
```python
move("Pyro Ball")
```

> Dash used Pyro Ball!  
> The opposing Duosion fainted!  
> judge you and your team’s abilities.  
> Your Pokémon gained Exp. Points!  
> Dash grew to Lv. 38!  
> the move Counter.  
> replaced with Counter?  

### Turn 1202 · 06:39:13

I’ll keep Dash’s current moves rather than learn Counter, which requires taking a hit first. 
```python
pick("Keep old moves")
battle_wait()
```

> replaced with Counter?  
> Spark grew to Lv. 33!  

### Turn 1203 · 06:39:31

I’ll keep Dash in and use Pyro Ball against Gothorita. 
```python
press("A")
press("B")
battle_wait()
move("Pyro Ball")
```

> Pokémon Trainer Bede is about to send out Gothorita.  
> Will you switch your Pokémon?  
> Pokémon Trainer Bede sent out Gothorita!  
> Dash used Pyro Ball!  
> The opposing Gothorita fainted!  
> Your Pokémon gained Exp. Points!  
> Pokémon Trainer Bede is about to send out Ponyta.  

### Turn 1204 · 06:40:03

I’ll use Pyro Ball again since Galarian Ponyta is Psychic-type and doesn’t resist Fire. 
```python
press("A")
press("B")
battle_wait()
move("Pyro Ball")
```

> Pokémon Trainer Bede is about to send out Ponyta.  
> Will you switch your Pokémon?  
> Pokémon Trainer Bede sent out Ponyta!  
> Dash used Pyro Ball!  
> The opposing Ponyta fainted!  
> Your Pokémon gained Exp. Points!  
> Thorn grew to Lv. 32!  
> Pokémon Trainer Bede is about to send out Hattrem.  

### Turn 1205 · 06:40:40

I’ll go for a clean sweep with Pyro Ball against Bede’s last Pokémon, Hattrem. 
```python
press("A")
press("B")
battle_wait()
move("Pyro Ball")
```

> Pokémon Trainer Bede is about to send out Hattrem.  
> Will you switch your Pokémon?  
> think I’d let you keep me from everything I want?  
> Pokémon Trainer Bede sent out Hattrem!  
> Dash used Pyro Ball!  
> The opposing Hattrem fainted!  
> Your Pokémon gained Exp. Points!  
> Echo grew to Lv. 33!  
> Tide grew to Lv. 32!  
> You defeated Pokémon Trainer Bede!  
> You got 4,200 for winning!  

### Turn 1206 · 06:41:36

I’ll follow the aftermath of Bede’s defeat and investigate the damaged mural with Sonia. 
```python
for i in range(4):
    s=scene()
    if s["outcome"]!="quiet": break
```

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

### Turn 1207 · 06:42:57

I’ll point out the sword and shield carried by the Pokémon in the newly revealed statues. 
```python
pick("A sword and shield?")
scene()
```

> What does this tell us about Galar’s legends?  
> A sword and shield?  
> that appear to be Pokémon that stand out!  
> Anything else look interesting to you?  
> The hero...was actually two people?  
> The same as the tapestries?  

### Turn 1208 · 06:43:11

I’ll mention that the two heroes match the tapestries we saw in Hammerlocke. 
```python
pick("The same as the tapestries?")
s=scene()
if s["outcome"]=="text" and "obtained" in str(s["state"]):
    press("A")
    scene()
```

> Anything else look interesting to you?  
> The hero...was actually two people?  
> The same as the tapestries?  
> Oh, good observation!  
> us the real truth.  
> The sword is a Pokémon!  
> The shield is a Pokémon!  

### Turn 1209 · 06:43:28

I’ll suggest that the legendary sword is a Pokémon and hear Sonia’s conclusion. 
```python
pick("The sword is a Pokémon!")
s=scene()
if s["outcome"] in ("text","item") and not s["state"].get("cursor"):
    press("A")
    s=scene()
if not s["state"].get("text"):
    press("X")
    press("PLUS")
```

> The sword is a Pokémon!  
> The shield is a Pokémon!  
> Yup! I was thinking the same thing!  
> Pokémon and treated as the same thing...  
> But then what? They just faded from history?  
> depicted in artwork?  
> Guess you’ll be headed to Ballonlea next, right?  
> Find your way through Glimwood Tangle to reach Ballonlea!  

### Turn 1210 · 06:43:57

I’ll use the Flying Taxi to return to Stow-on-Side’s Pokémon Center for healing and supplies. 
```python
s=screen()
if "Stow-on-Side" in str(s.get("text")):
    press("A")
    wait(20)
    if "Yes" in str(screen().get("text")):
        pick("Yes")
        wait(180)
```

> Find your way through Glimwood Tangle to reach Ballonlea!  

### Turn 1211 · 06:44:15

I’ll head inside and have the nurse restore Dash’s Pyro Ball PP. 
```python
walk("north",650)
if screen()["pos"][0]<5000:
    stick(0,1,60)
    press("A")
    s=scene()
    if "Yes" in str(s["state"].get("text")):
        pick("Yes")
        scene()
```

### Turn 1212 · 06:44:20

I’ll walk straight through the door manually and speak to the nurse. 
```python
stick(0,1,24)
wait(75)
if screen()["pos"][0]<5000:
    stick(0,1,65)
    press("A")
    s=scene()
    if "Yes" in str(s["state"].get("text")):
        pick("Yes")
        scene()
```

> Hello, and welcome to the Pokémon Center.  
> Would you like to rest your Pokémon?  
> I’ll take your Pokémon for a few seconds, then.  

### Turn 1213 · 06:44:43

I’ll finish healing and check the Poké Mart’s stock at the right-hand counter. 
```python
scene()
go(1600,1120)
stick(1,0,17)
press("A")
s=scene()
if "I’m here to buy" in str(s["state"]):
    pick("I’m here to buy")
    wait(25)
```

> rest of your team should be all better now!  
> We hope to see you again!  
> Wedgehurst Station now.  

### Turn 1214 · 06:44:57

I’ll move left to line up with the clerk and open the shopping menu. 
```python
stick(-1,0.85,14)
stick(0,1,10)
press("A")
s=scene()
for t,x,y in s["state"].get("text",[]):
    if "buy" in t and len(t)<24:
        pick(t)
        wait(25)
        break
```

> Welcome to the Poké Mart!  
> May I help you?  
> A device for catching wild Pokémon. It’s thrown like a ball at a Pokémon, comfortably encapsulating its target.  

### Turn 1215 · 06:45:10

I’ll buy 11 Great Balls and 11 Hyper Potions for the journey to Ballonlea. 
```python
for n in [1,3]:
    for i in range(n): press("DOWN")
    press("A")
    press("RIGHT")
    press("A")
    s=wait(15)
    if "Yes" not in str(s.get("text")): break
    pick("Yes")
    advance()
```

> A device for catching wild Pokémon. It’s thrown like a ball at a Pokémon, comfortably encapsulating its target.  
> A good, high-performance Poké Ball that provides a higher success rate for catching Pokémon than a standard Poké Ball.  
> So how many Great Balls?  
> So you want 11 Great Balls?  
> It’ll be 6,600. All right?  
> Then here you are.  
> Thank you for your business!  
> And have 1 Premier Ball on the house!  

### Turn 1216 · 06:45:28

With the Great Balls purchased, I’ll move down three rows and buy the 11 Hyper Potions. 
```python
for i in range(3): press("DOWN")
press("A")
press("RIGHT")
press("A")
wait(15)
pick("Yes")
wait(35)
press("B")
press("B")
wait(20)
press("B")
scene()
```

> A good, high-performance Poké Ball that provides a higher success rate for catching Pokémon than a standard Poké Ball.  
> A spray-type medicine for treating wounds. It can be used to restore 20 HP to a single Pokémon.  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> A spray-type medicine for treating wounds. It can be used to restore 120 HP to a single Pokémon.  
> So how many Hyper Potions?  
> So you want 11 Hyper Potions?  
> It’ll be 16,500. All right?  
> Then here you are.  
> Thank you for your business!  
> Is there anything else I can do for you?  

### Turn 1217 · 06:45:49

I’ll leave the Center and take the stairs toward the path east of the stadium into Glimwood Tangle. 
```python
approach(-1)
if screen()["pos"][0]<3000:
    stick(0,-1,30)
    wait(80)
if screen()["pos"][0]>18000:
    walk_path([[19537,24600],[19550,22300],[21400,22100]])
```

### Turn 1218 · 06:46:05

I’ll turn right at the top of the stairs and follow the sign toward the forest. 
```python
walk_path([[19550,22300],[21750,22050],[23800,21100]])
```

> I can’t wait to catch more Pokémon!  

### Turn 1219 · 06:46:13

I’ll run east past the signpost and follow the bend into Glimwood Tangle. 
```python
stick(1,0.31,160)
film()
```

### Turn 1220 · 06:46:21

I’ll angle left between the lamps and run north into the forest. 
```python
stick(-0.46,1,54)
stick(0,1,156)
wait(40)
```

### Turn 1221 · 06:47:09

I’ll follow the lit path northeast and look for a Fairy type to catch in Glimwood Tangle.  
```python
stick(0.85,1,110)
```

### Turn 1222 · 06:47:17

I’ll check the pink mushroom behind me for an Impidimp, whose Dark and Fairy typing would help against dragons.  
```python
print(screen())
stick(-0.65,-1,18)
press("A")
wait(70)
```

### Turn 1223 · 06:47:25

I’ll step right to face the mushroom and try lighting it.  
```python
stick(1,0,8)
press("A")
wait(45)
```

### Turn 1224 · 06:47:32

I’ll leave this mushroom and head north to the fork.  
```python
stick(0,1,105)
```

### Turn 1225 · 06:47:39

I’ll take the west path toward the next patch of light.  
```python
stick(-1,0,112)
```

### Turn 1226 · 06:47:46

I’ll challenge the cook for experience before the Fairy Gym.  
```python
stick(-1,0,5)
press("A")
scene()
```

> light when you touch them!  
> You are challenged by Cook Derek!  

### Turn 1227 · 06:49:37

I’ll check Derek’s lead and use Pyro Ball if it’s Milcery or Sinistea.  
```python
s=battle_wait()["state"]
if any(t[0] in ("Milcery","Sinistea") for t in s.get("text",[])):
    move("Pyro Ball")
```

> You are challenged by Cook Derek!  
> Cook Derek sent out Milcery!  
> I know you can do it!  
> Dash used Pyro Ball!  
> The opposing Milcery fainted!  
> Your Pokémon gained Exp. Points!  
> Cook Derek is about to send out Sinistea.  

### Turn 1228 · 06:50:16

I’ll keep Dash in and use Pyro Ball to take out Sinistea before it can retaliate.  
```python
press("A")
press("B")
battle_wait()
move("Pyro Ball")
``` end and no more.

> Cook Derek is about to send out Sinistea.  
> Will you switch your Pokémon?  
> Cook Derek sent out Sinistea!  
> The opposing Sinistea used Sucker Punch!  
> Dash used Pyro Ball!  
> The opposing Sinistea fainted!  
> Your Pokémon gained Exp. Points!  
> Cook Derek is about to send out Shiinotic.  

### Turn 1229 · 06:50:54

I’ll use Pyro Ball against Shiinotic to minimize its chances of putting Dash to sleep.  
```python
press("A")
press("B")
battle_wait()
move("Pyro Ball")
```

> Cook Derek is about to send out Shiinotic.  
> Will you switch your Pokémon?  
> Cook Derek sent out Shiinotic!  
> Dash used Pyro Ball!  
> It’s super effective!  
> The opposing Shiinotic fainted!  
> Your Pokémon gained Exp. Points!  
> You defeated Cook Derek!  
> rare mushrooms!  
> You got 4,080 for winning!  

### Turn 1230 · 06:51:33

I’ll move northeast past the cook, then head north toward the grassy clearing.  
```python
stick(1,0.4,40)
stick(0,1,90)
```

### Turn 1231 · 06:51:41

I’ll angle left around the rise and cross the grass toward the item.  
```python
pad([[25,[-1,0.45]],[105,[0,1]]])
```

### Turn 1232 · 06:51:48

I’ll take the wooden bridge to the right and check where it leads.  
```python
stick(1,0.23,105)
```

### Turn 1233 · 06:51:54

I’ll step back into the grass and look for our Glimwood encounter.  
```python
stick(-0.6,-1,35)
stick(-1,0,46)
wait(40)
```

### Turn 1234 · 06:52:01

I’ll run through the middle of the grass toward the right side of the clearing.  
```python
pad([[22,[0.55,1]],[60,[1,0]]])
wait(30)
```

### Turn 1235 · 06:52:09

I’ll move toward the small figure by the glowing mushroom and circle back through the grass.  
```python
pad([[31,[-0.85,-1]],[26,[-1,0]],[40,[1,0.15]]])
wait(45)
film(146)
``` end?

### Turn 1236 · 06:52:17

I’ll double back toward the shaking grass where the exclamation mark appeared.  
```python
stick(-1,0,18)
wait(65)
if screen().get("pos")==[0,0,0]:
    battle_wait()
``` end of text code? you must order?

### Turn 1237 · 06:52:25

I’ll head back to the fork and take the eastern path around the ridge.  
```python
pad([[40,[0,-1]],[35,[0.4,-1]],[140,[1,0]]])
```

### Turn 1238 · 06:52:32

I’ll get back onto the main trail and follow it east past the original fork.  
```python
go(8350,8000)
```

### Turn 1239 · 06:52:38

I’ll turn north around the tree and look for the path onto the raised roots.  
```python
stick(0,1,94)
```

### Turn 1240 · 06:52:44

The tree blocks the way north, so I’ll head west past Derek and look for a path up the far side.  
```python
go(4060,7960)
```

### Turn 1241 · 06:52:50

I’ll step northeast into the rustling patch behind Dash’s trainer to trigger the encounter.  
```python
stick(0.67,1,23)
wait(75)
if screen().get("pos")==[0,0,0]:
    battle_wait()
```

### Turn 1242 · 06:52:59

I’ll continue west through the grass, then angle north around the cook.  
```python
pad([[57,[-1,0]],[74,[-0.56,1]]])
if screen().get("pos")==[0,0,0]:
    battle_wait()
``` arm_fork

### Turn 1243 · 06:53:05

I’ll skirt the south side of the cook and follow the trail west under the tree.  
```python
pad([[14,[0,-1]],[97,[-1,0]]])
film(120)
```

### Turn 1244 · 06:53:12

I’ll head southwest through the darker grass to look for a route around the root.  
```python
stick(-0.5,-1,83)
wait(30)
if screen().get("pos")==[0,0,0]:
    battle_wait()
```

### Turn 1245 · 06:53:19

I’ll move away from Derek and try the southern grass corridor from its entrance.  
```python
go(5710,8730)
```

### Turn 1246 · 06:53:23

I’ll take the detour around the low ledge into the grass south of Derek.  
```python
walk_path([[5930,7990],[5703,8673],[4450,8580]],tol=80)
```

### Turn 1247 · 06:53:31

I’ll follow the grass west toward the lit slope on the left.  
```python
stick(-1,0.36,85)
wait(35)
if screen().get("pos")==[0,0,0]:
    battle_wait()
```

### Turn 1248 · 06:53:38

I’ll follow this narrow path north past the glowing mushroom.  
```python
stick(0.15,1,114)
wait(30)
if screen().get("pos")==[0,0,0]:
    battle_wait()
```

### Turn 1249 · 06:53:45

I’ll follow the raised trail east toward the item we saw from below.  
```python
stick(1,0,72)
press("A")
wait(25)
```

> An item to be held by a Pokémon. It casts a tricky glare that lowers the opposing Pokémon’s accuracy.  

### Turn 1250 · 06:53:56

I’ll turn back west and look for the uphill path to the trainer above us.  
```python
pad([[54,[-1,0]],[92,[0,1]]])
wait(25)
if screen().get("pos")==[0,0,0]:
    battle_wait()
```

### Turn 1251 · 06:54:06

I’ll check whether the grass continues northwest beyond the Bright Powder ledge.  
```python
stick(-1,0.75,90)
wait(30)
if screen().get("pos")==[0,0,0]:
    battle_wait()
``` end of text

### Turn 1252 · 06:54:15

The western trail ends here, so I’ll retrace my steps through the grass to the eastern fork.  
```python
walk_path([[4490,7650],[4510,8130],[5050,8600],[5760,8590],[6040,8000],[7970,8040]],tol=100,skip=True)
```

### Turn 1253 · 06:54:21

I’ll run southeast around the root and back east past the cook.  
```python
pad([[27,[0,-1]],[44,[1,-0.7]],[38,[1,0]],[35,[0.5,1]],[112,[1,0]]])
wait(28)
if screen().get("pos")==[0,0,0]:
    battle_wait()
``` exec?

> You encountered a wild Sinistea!  
> I know you can do it!  

### Turn 1254 · 06:54:31

I’ll throw a Great Ball at Sinistea without risking a knockout.  
```python
use_item("Great Ball",None)
```

> A medicine that can be used to revive a single Pokémon that has fainted. It also restores half of the Pokémon’s max HP.  
> A device for catching wild Pokémon. It’s thrown like a ball at a Pokémon, comfortably encapsulating its target.  
> A somewhat rare Poké Ball that was made as a commemorative item used to celebrate an event of some sort.  
> A good, high-performance Poké Ball that provides a higher success rate for catching Pokémon than a standard Poké Ball.  
> You used a Great Ball.  
> The Pokémon broke free!  
> The wild Sinistea used Protect!  

### Turn 1255 · 06:56:36

I’ll try another Great Ball using the battle shortcut.  
```python
s=press("X")
if any(t[0]=="Great Ball" for t in s.get("text",[])):
    press("A")
    battle_wait()
```

> A good, high-performance Poké Ball that provides a higher success rate for catching Pokémon than a standard Poké Ball.  

### Turn 1256 · 06:56:41

I’ll throw the selected Great Ball now.  
```python
press("A")
battle_wait()
```

> You used a Great Ball.  

### Turn 1257 · 06:56:54

I’ll check Dash’s HP after Sinistea’s move and try one more Great Ball if he’s still healthy.  
```python
r=battle_wait()
if r["outcome"]=="commands" and r["state"].get("hp_bar_percent",{}).get("own",0)>65:
    press("X")
    press("A")
    battle_wait()
```

> The wild Sinistea used Protect!  
> A good, high-performance Poké Ball that provides a higher success rate for catching Pokémon than a standard Poké Ball.  
> You used a Great Ball.  

### Turn 1258 · 06:57:08

I’ll check whether the third Great Ball held and advance to the next decision.  
```python
battle_wait()
```

> Sinistea was caught!  
> Your Pokémon gained Exp. Points!  
> Oak grew to Lv. 34!  
> This Pokémon is said to have been born when a lonely spirit possessed a cold, leftover cup of tea.  

### Turn 1259 · 06:57:31

I’ll nickname Sinistea “Earl” and keep it in reserve.  
```python
press("A")
wait(50)
pick("Yes")
wait(35)
if screen().get("keyboard"):
    type_name("Earl")
    wait(45)
```

> This Pokémon is said to have been born when a lonely spirit possessed a cold, leftover cup of tea.  
> Where do you want to send Earl to?  

### Turn 1260 · 06:57:51

I’ll send Earl to a Box and return to the path.  
```python
pick("Send to a Box")
wait(90)
advance()
```

> Where do you want to send Earl to?  
> Earl has been sent to a Box!  

### Turn 1261 · 06:58:06

I’ll retrace the southern loop and return to the tree at the east end of the main trail.  
```python
wait(25)
pts=[[4480,8070],[5050,8570],[5730,8610],[6040,8000],[8170,8050]]
for i in range(4):
    r=walk_path(pts,tol=105,skip=True)
    if r.get("outcome")!="wild alert":
        break
    pts=pts[len(r["waypoints"])-1:]
```

### Turn 1262 · 06:58:19

I’ll check the wild Pokémon and have Dash run if it’s slower.  
```python
s=battle_wait()["state"]
if any(t[0] in ("Sinistea","Swirlix","Spritzee","Morgrem","Shiinotic","Impidimp","Hattrem","Phantump","Indeedee","Oranguru") for t in s.get("text",[])):
    pick("Run")
    battle_wait()
```

> You encountered a wild Hattrem!  
> I know you can do it!  
> You got away safely!  

### Turn 1263 · 06:58:37

I’ll leave the grass and try going east around the south side of the big tree.  
```python
walk_path([[5740,8580],[6030,8000],[8090,8050],[8700,8370]],tol=90,skip=True)
```

### Turn 1264 · 06:58:43

I’ll cross the main trail east, then bear southeast to get past the root.  
```python
pad([[18,[0.35,1]],[110,[1,0]],[53,[1,-0.65]]])
```

> You encountered a wild Passimian!  

### Turn 1265 · 06:58:49

I’ll run from Passimian and continue east once we’re out of battle.  
```python
battle_wait()
pick("Run")
if battle_wait()["outcome"]=="field":
    walk_path([[6040,8000],[8130,8000],[8800,8380]],tol=90,skip=True)
```

> I know you can do it!  
> You got away safely!  

### Turn 1266 · 06:59:07

I’ll pass south of the mushroom-covered rock and check the clearing to the east.  
```python
pad([[28,[0,-1]],[96,[1,0]]])
wait(25)
```

### Turn 1267 · 06:59:15

I’ll head northwest through this opening toward the raised path and visible item.  
```python
stick(-0.38,1,112)
wait(30)
if screen().get("pos")==[0,0,0]:
    battle_wait()
```

### Turn 1268 · 06:59:23

I’ll go around the small rock and pick up the item west of the mushroom.  
```python
pad([[12,[0,-1]],[29,[-1,0]],[24,[0,1]]])
press("A")
wait(35)
```

### Turn 1269 · 06:59:32

I’ll face left to collect the item, then circle east toward the foot of the raised root.  
```python
stick(-1,0,5)
press("A")
wait(35)
if not screen().get("text"):
    pad([[15,[0,-1]],[60,[1,0]],[48,[0,1]]])
```

> An item to be held by a Pokémon. It boosts the amount of HP the holder restores from HP-stealing moves.  

### Turn 1270 · 06:59:41

I’ll go east around the rocks and turn north toward the next clearing.  
```python
pad([[16,[0,-1]],[60,[1,0]],[68,[0,1]]])
wait(25)
```

### Turn 1271 · 06:59:50

I’ll follow the path northwest and check for trainers ahead.  
```python
stick(-0.72,1,55)
wait(30)
```

> people and Pokémon at once!  

### Turn 1272 · 06:59:56

I’ll check both opponents before deciding whether Oak can safely stay in this double battle.  
```python
scene()
battle_wait()
```

> people and Pokémon at once!  
> I came to ride a Galar train...  
> I wonder if meeting you will change my life.  
> You are challenged by Daring Couple Robert and Jacqueline!  
> Rail Staff Robert sent out Ninetales!  
> Beauty Jacqueline sent out Kirlia!  
> Go! Dash and Oak!  

### Turn 1273 · 07:00:21

I’ll target Kirlia with Pyro Ball and switch Oak out of the dangerous matchup with Ninetales.  
```python
move("Pyro Ball")
```

### Turn 1274 · 07:00:29

I’ll confirm Kirlia as Dash’s target and bring in Tide to resist Ninetales’s Fire attacks.  
```python
press("A")
wait(15)
pick("Pokémon")
wait(22)
pick("Tide")
pick("Swap Pokémon")
battle_wait()
```creasoning-token-report - Expected action was not triggered. Check the developer message.

> Powers up Fire-type moves when the Pokémon’s HP is low.  
> Boosts the Pokémon’s Speed stat in harsh sunlight.  
> The Pokémon’s strong jaw boosts the power of its biting moves.  
> The Pokémon’s intensely focused, and that protects the Pokémon from flinching.  
> Items held by the Pokémon are stuck fast and cannot be removed by other Pokémon.  
> Oak, come back!  
> The opposing Ninetales used Quick Attack!  
> Dash used Pyro Ball!  
> The opposing Kirlia fainted!  
> Your Pokémon gained Exp. Points!  
> Dash grew to Lv. 39!  
> Spark grew to Lv. 34!  
> the move Crunch.  
> replaced with Crunch?  

### Turn 1275 · 07:02:05

I’ll replace Spark’s Bite with Crunch for a stronger attack boosted by Strong Jaw.  
```python
pick("Forget an old move")
wait(35)
pick("Bite")
wait(20)
```

> replaced with Crunch?  
> The user throws an electrically charged tackle at the target. This may also leave the target with paralysis.  
> The user gazes at the target rather charmingly, making it less wary. This harshly lowers the target’s Attack stat.  
> The user attacks by nuzzling its electrified cheeks against the target. This also leaves the target with paralysis.  
> The target is bitten with viciously sharp fangs. This may also make the target flinch.  
> and learn Crunch?  

### Turn 1276 · 07:02:21

I’ll confirm Crunch, then have Dash use Double Kick against Ninetales to avoid Flash Fire.  
```python
pick("Yes")
if battle_wait()["outcome"]=="commands":
    move("Double Kick")
```

> The target is bitten with viciously sharp fangs. This may also make the target flinch.  
> and learn Crunch?  
> Spark forgot Bite!  
> And it learned Crunch instead!  

### Turn 1277 · 07:02:37

I’ll move Dash’s target to Ninetales and have Tide follow up with Water Pulse.  
```python
press("RIGHT")
press("A")
wait(20)
move("Water Pulse")
```

### Turn 1278 · 07:03:15

I’ll confirm Ninetales as Tide’s target and see how much damage the two attacks do.  
```python
press("RIGHT")
press("A")
battle_wait()
```

> Dash used Double Kick!  
> The Pokémon was hit 2 times!  
> The opposing Ninetales used Incinerate!  
> It’s not very effective on Dash or Tide.  
> Tide used Water Pulse!  
> It’s super effective!  

### Turn 1279 · 07:03:45

I’ll use Quick Attack to finish Ninetales before it can move again.  
```python
move("Quick Attack")
```

### Turn 1280 · 07:03:53

I’ll target Ninetales with Quick Attack and choose Recover for Tide in case the battle continues.  
```python
press("RIGHT")
press("A")
wait(18)
move("Recover")
```

### Turn 1281 · 07:04:08

I’ll confirm Tide’s self-target and check the experience gains after Dash’s attack.  
```python
press("A")
battle_wait()
```

> Dash used Quick Attack!  
> The opposing Ninetales fainted!  
> Your Pokémon gained Exp. Points!  
> Tide grew to Lv. 33!  
> the move Muddy Water.  
> replaced with Muddy Water?  

### Turn 1282 · 07:05:13

I’ll replace Harden with Muddy Water, keeping Water Pulse for situations where accuracy matters.  
```python
pick("Forget an old move")
wait(30)
pick("Harden")
wait(18)
pick("Yes")
battle_wait()
```

> replaced with Muddy Water?  
> The user stiffens all the muscles in its body to raise its Defense stat.  
> and learn Muddy Water?  
> Tide forgot Harden!  
> And it learned Muddy Water instead!  
> You defeated Daring Couple Robert and Jacqueline!  
> would be to ride the train.  
> actually beat...  
> You got 7,344 for winning!  

### Turn 1283 · 07:06:22

I’ll continue north past the couple, keeping to the left edge of the grass.  
```python
stick(-0.28,1,117)
wait(30)
if screen().get("pos")==[0,0,0]:
    battle_wait()
```

### Turn 1284 · 07:06:35

I’ll take the path northeast under the arch toward Ballonlea.  
```python
pad([[38,[0.8,1]],[132,[0,1]]])
wait(45)
```

### Turn 1285 · 07:06:45

I’ll move right around the trunk before heading north again.  
```python
pad([[27,[1,-0.2]],[135,[0,1]]])
wait(45)
```

> Find your way through Glimwood Tangle to reach Ballonlea!  

### Turn 1286 · 07:06:55

I’ll go straight to the Pokémon Center to restore the team’s HP and Dash’s Pyro Ball PP.  
```python
stick(0,1,134)
wait(40)
```

### Turn 1287 · 07:07:07

I’ll line up with the door just to the right and enter the Center.  
```python
pad([[10,[1,0]],[32,[0,1]]])
wait(55)
```

### Turn 1288 · 07:07:15

I’ll ask the nurse to heal all six Pokémon.  
```python
stick(0,1,34)
press("A")
advance()
pick("Yes")
scene()
```

> Hello, and welcome to the Pokémon Center.  
> Would you like to rest your Pokémon?  
> I’ll take your Pokémon for a few seconds, then.  

### Turn 1289 · 07:07:32

I’ll finish healing and check the shop for remedies against poison and paralysis before the Fairy Gym.  
```python
scene()
stick(1,-0.35,21)
stick(0,1,9)
press("A")
advance()
```

> rest of your team should be all better now!  
> We hope to see you again!  
> Wedgehurst Station now.  

### Turn 1290 · 07:07:44

I’ll step right along the counter and speak to the clerk.  
```python
stick(1,-0.6,10)
stick(0,1,4)
press("A")
advance()
```

> Welcome to the Poké Mart!  
> May I help you?  

### Turn 1291 · 07:07:53

I’ll check the list for Full Heals or individual status remedies.  
```python
pick("I’m here to buy")
wait(30)
press("UP")
press("UP")
```

> Welcome to the Poké Mart!  
> May I help you?  
> A device for catching wild Pokémon. It’s thrown like a ball at a Pokémon, comfortably encapsulating its target.  
> A doll that attracts the attention of a Pokémon. It guarantees escape from any battle with wild Pokémon.  
> An item that prevents any low-level wild Pokémon from jumping out at you for a while.  

### Turn 1292 · 07:08:04

I’ll buy four Paralyze Heals and three Awakenings for the next few battles.  
```python
for steps,n in [(2,4),(1,3)]:
    for _ in range(steps): press("UP")
    press("A")
    for _ in range(n-1): press("UP")
    press("A")
    pick("Yes")
    advance()
```

> An item that prevents any low-level wild Pokémon from jumping out at you for a while.  
> A medicine that can be used to revive a single Pokémon that has fainted. It also restores half of the Pokémon’s max HP.  
> A spray-type medicine for treating paralysis. It can be used to free a single Pokémon that has been paralyzed.  
> So how many Paralyze Heals?  
> So you want 4 Paralyze Heals?  
> It’ll be 800. All right?  
> Then here you are.  
> Thank you for your business!  
> A spray-type medicine to wake the sleeping. It can be used to rouse a single Pokémon from the clutches of sleep.  
> A spray-type medicine for treating freezing. It can be used to thaw out a single Pokémon that has been frozen solid.  
> So how many Ice Heals?  

### Turn 1293 · 07:08:24

I’ll cancel the Ice Heal prompt, select Awakening instead, and buy three.  
```python
for b in ["B","DOWN","A","UP","UP","A"]:
    press(b)
pick("Yes")
wait(30)
press("A")
press("B")
wait(30)
press("B")
advance()
```

> A spray-type medicine for treating freezing. It can be used to thaw out a single Pokémon that has been frozen solid.  
> So how many Ice Heals?  
> A spray-type medicine to wake the sleeping. It can be used to rouse a single Pokémon from the clutches of sleep.  
> So how many Awakenings?  
> So you want 3 Awakenings?  
> It’ll be 600. All right?  
> Then here you are.  
> Thank you for your business!  
> Is there anything else I can do for you?  

### Turn 1294 · 07:08:43

I’ll leave the Center and look for the road to Ballonlea Stadium.  
```python
approach(-1)
wait(45)
```

### Turn 1295 · 07:08:52

I’ll head left around the Pokémon Center toward the houses and the path uphill.  
```python
stick(-1,-0.15,65)
stick(0,1,78)
```

### Turn 1296 · 07:09:01

I’ll turn east along the row of houses toward the stadium.  
```python
pad([[15,[0,-1]],[126,[1,0.08]]])
```

### Turn 1297 · 07:09:09

I’ll cross the bridge and climb the stairs toward the stadium entrance.  
```python
stick(0,1,155)
```

### Turn 1298 · 07:09:17

I’ll line up with the sliding doors and enter Ballonlea Stadium.  
```python
pad([[15,[1,0]],[36,[0,1]]])
wait(50)
scene()
```

> gonna have to watch out for you, huh?  
> Look, even Morpeko is wary of you.  
> actually like Ace?  
> Ugh! We’ve already had a serious battle with him.  
> He’s an opposin’ Gym Challenger!  
> You got Marnie’s League Card!  
> You put the League Card in your album.  
> think of you as my rival from now on, OK?  
> y’know. So we’re meetin’ in the Finals.  

### Turn 1299 · 07:09:55

I’ll speak to the attendant at the end of the pink carpet to begin the Fairy Gym mission.  
```python
stick(0,1,78)
press("A")
advance()
```

> Would you like to challenge our Gym?  

### Turn 1300 · 07:10:03

I’ll accept the challenge with Dash leading the fully healed team.  
```python
pick("Of course!")
scene()
```

> Would you like to challenge our Gym?  
> It is a very serious examination.  
> That uniform looks good on you.  
> Now relax, clear your mind, and go break a leg.  

### Turn 1301 · 07:10:29

I’ll follow the entrance sequence into Opal’s examination room.  
```python
scene()
```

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

### Turn 1302 · 07:10:58

I’ll head right onto the stage to meet the first Gym Trainer.  
```python
stick(1,0,107)
r=scene()
if r.get("outcome")=="battle":
    battle_wait()
```

> Now, let the Gym mission begin!  
> Battle with all your skill!  

### Turn 1303 · 07:11:12

I’ll cross the stage now that the mission has officially begun.  
```python
stick(1,0,105)
r=scene()
if r["outcome"]=="battle":
    battle_wait()
```

> You are challenged by Gym Trainer Annette!  
> Gym Trainer Annette sent out Spritzee!  
> I know you can do it!  

### Turn 1304 · 07:11:39

I’ll use an X Attack so Dash can sweep Annette’s team with Flame Charge and save Pyro Ball for tougher opponents.  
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
> The opposing Spritzee used Draining Kiss!  
> It’s not very effective...  
> Do you know about Fairy type’s weaknesses?  

### Turn 1305 · 07:12:21

I’ll answer “Poison type” for the stat boost, then use Flame Charge against Spritzee.  
```python
pick("Poison type")
battle_wait()
move("Flame Charge")
```

> Do you know about Fairy type’s weaknesses?  
> is the Poison type.  
> Dash’s Attack and Sp. Atk rose!  
> Dash used Flame Charge!  
> Dash’s Speed rose!  
> The opposing Spritzee fainted!  
> Your Pokémon gained Exp. Points!  

### Turn 1306 · 07:12:57

I’ll keep Dash’s Attack boosts and use Flame Charge again against Slurpuff.  
```python
press("A")
press("B")
battle_wait()
move("Flame Charge")
```

> Gym Trainer Annette is about to send out Slurpuff.  
> Will you switch your Pokémon?  
> Gym Trainer Annette sent out Slurpuff!  
> Dash used Flame Charge!  
> The opposing Slurpuff fainted!  
> Your Pokémon gained Exp. Points!  
> Echo grew to Lv. 34!  
> You defeated Gym Trainer Annette!  
> it doesn’t matter what’s right or wrong.  
> You got 3,264 for winning!  

### Turn 1307 · 07:13:37

I’ll advance to the next trainer and remember Annette’s name for the quiz.  
```python
r=scene()
if r["outcome"]=="battle":
    battle_wait()
```

> at least piqued my interest.  

### Turn 1308 · 07:14:43

I’ll start the second audition battle and check which Pokémon the Trainer sends out.  
```python
scene()
battle_wait()
```

> question. Let’s keep moving forward.  
> You are challenged by Gym Trainer Teresa!  
> Gym Trainer Teresa sent out Swirlix!  
> I know you can do it!  

### Turn 1309 · 07:15:00

I’ll use an X Attack so Dash can hit hard with Flame Charge and save Pyro Ball for later.  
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
> The opposing Swirlix used Fake Tears!  
> Dash’s Sp. Def harshly fell!  
> What was the previous Trainer’s name?  

### Turn 1310 · 07:15:45

I’ll answer Annette, then use Flame Charge against Swirlix.  
```python
pick("Annette")
battle_wait()
move("Flame Charge")
```

> What was the previous Trainer’s name?  
> Dash’s Speed rose!  
> Dash used Flame Charge!  
> The opposing Swirlix fainted!  
> Your Pokémon gained Exp. Points!  
> Gym Trainer Teresa is about to send out Aromatisse.  

### Turn 1311 · 07:16:24

With Dash’s Special Defense lowered, I’ll keep him in and use Pyro Ball to try to knock out Aromatisse before it attacks.  
```python
press("A")
press("B")
battle_wait()
move("Pyro Ball")
```

> Gym Trainer Teresa is about to send out Aromatisse.  
> Will you switch your Pokémon?  
> Gym Trainer Teresa sent out Aromatisse!  
> Dash used Pyro Ball!  
> The opposing Aromatisse fainted!  
> Your Pokémon gained Exp. Points!  
> Oak grew to Lv. 35!  
> Thorn grew to Lv. 33!  
> the move Toxic.  
> replaced with Toxic?  

### Turn 1312 · 07:17:10

I’ll keep Thorn’s current moves and continue to the last audition battle.  
```python
pick("Keep old moves")
battle_wait()
s=scene()
if s.get("outcome")=="quiet":
    wait(120)
    s=scene()
if s.get("outcome")=="battle":
    battle_wait()
```

> replaced with Toxic?  
> You defeated Gym Trainer Teresa!  
> You got 3,264 for winning!  
> moving forward.  

### Turn 1313 · 07:17:36

I’ll start the third battle and use Pyro Ball if Morgrem leads.  
```python
scene()
s=battle_wait()
if any(t[0]=="Morgrem" for t in s["state"].get("text",[])):
    move("Pyro Ball")
```

> become the Fairy-type Gym Leader.  
> You are challenged by Gym Trainer Theodora!  
> Gym Trainer Theodora sent out Morgrem!  
> I know you can do it!  
> The opposing Morgrem used Flatter!  
> Dash’s Sp. Atk rose!  

### Turn 1314 · 07:18:09

I’ll check whether Dash fought through confusion and answer Omelets if the breakfast question appears.  
```python
s=battle_wait()
if any(t[0]=="Omelets" for t in s["state"].get("text",[])):
    pick("Omelets")
    battle_wait()
```

> Dash became confused!  
> Dash is confused!  
> Dash used Pyro Ball!  
> The opposing Morgrem fainted!  
> Your Pokémon gained Exp. Points!  
> Dash grew to Lv. 40!  

### Turn 1315 · 07:18:39

I’ll keep Dash in and try to take out Gardevoir with Pyro Ball.  
```python
press("A")
press("B")
s=battle_wait()
if any(t[0]=="Omelets" for t in s["state"].get("text",[])):
    pick("Omelets")
    s=battle_wait()
if s["outcome"]=="commands":
    move("Pyro Ball")
```

> Gym Trainer Theodora is about to send out Gardevoir.  
> Will you switch your Pokémon?  
> Gym Trainer Theodora sent out Gardevoir!  
> What do I eat for breakfast every morning?  
> Correct! I prefer cheese omelets...  
> Dash’s Defense and Sp. Def rose!  
> Dash is confused!  
> Dash used Pyro Ball!  
> The opposing Gardevoir fainted!  
> Your Pokémon gained Exp. Points!  
> Spark grew to Lv. 35!  
> Tide grew to Lv. 34!  
> You defeated Gym Trainer Theodora!  
> became a Trainer in real life, too.  
> You got 3,360 for winning!  

### Turn 1316 · 07:19:47

I’ll finish the audition dialogue and see where we can prepare for Opal.  
```python
scene()
```

> but Ms. Opal insisted on making this an audition.  

### Turn 1317 · 07:20:00

I’ll follow the backstage scene until we’re ready to enter the stadium.  
```python
scene()
```

### Turn 1318 · 07:20:10

I’ll head for the lit passage beside the League staffer.  
```python
follow(123,190,291,144)
scene()
```

> completed the Gym mission!  

### Turn 1319 · 07:20:19

Dash has 118 HP and two Pyro Balls left for Dynamax, so I’ll accept Opal’s challenge now.  
```python
pick("Yes")
scene()
```

> Right! Then head on in!  
> Give my regards to the Gym Leader!  

### Turn 1320 · 07:20:33

I’ll walk out onto the pitch and meet Opal.  
```python
go(20000,20000)
scene()
```

### Turn 1321 · 07:20:57

I’ll hear Opal’s introduction and get ready for her opening Pokémon.  
```python
scene()
battle_wait()
```

> I suppose it’s a bit late to introduce myself, but...  
> The last part of the mission is me...  
> Pokémon behave!  

### Turn 1322 · 07:21:17

I’ll use an X Sp. Def against Weezing to reduce the damage Dash takes while boosting his Attack.  
```python
scene()
s=battle_wait()
if s["outcome"]=="commands" and any(t[0]=="Weezing" for t in s["state"]["text"]):
    use_item("X Sp. Def",None)
```

> You are challenged by Gym Leader Opal!  
> Gym Leader Opal sent out Weezing!  
> I know you can do it!  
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
> You used an X Sp. Def.  
> Dash’s Sp. Def rose sharply!  
> The opposing Weezing used Sludge!  
> Dash was poisoned!  
> Dash was hurt by poison!  
> Do you know my nickname?  

### Turn 1323 · 07:22:26

I’ll answer “The wizard” and use an X Attack while Dash still has enough HP to take a critical Sludge and poison damage.  
```python
pick("The wizard")
battle_wait()
use_item("X Attack",None)
```

> Do you know my nickname?  
> Ding ding ding! Congratulations, you’re correct.  
> Dash’s Speed rose sharply!  
> An item that sharply boosts the Sp. Def stat of a Pokémon during a battle. It wears off once the Pokémon is withdrawn.  
> An item that sharply boosts the Sp. Atk stat of a Pokémon during a battle. It wears off once the Pokémon is withdrawn.  
> An item that sharply boosts the Attack stat of a Pokémon during a battle. It wears off once the Pokémon is withdrawn.  
> You used an X Attack.  
> Dash’s Attack rose sharply!  
> The opposing Weezing used Sludge!  
> Dash was hurt by poison!  

### Turn 1324 · 07:23:05

I’ll use a Hyper Potion to restore Dash to full HP before Weezing attacks again.  
```python
use_item("Hyper Potion","Dash")
```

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
> The opposing Weezing used Sludge!  
> Dash was hurt by poison!  

### Turn 1325 · 07:23:43

I’ll use Pyro Ball to take out Weezing now and save the last one for Alcremie.  
```python
move("Pyro Ball")
```

> Dash used Pyro Ball!  
> The opposing Weezing fainted!  
> Your Pokémon gained Exp. Points!  
> Dash was hurt by poison!  

### Turn 1326 · 07:24:17

I’ll keep Dash in and Dynamax, using Flame Charge’s Max Flare to hit Togekiss and bring out the sun.  
```python
press("A")
press("B")
s=battle_wait()
if any(t[0]=="Purple" for t in s["state"].get("text",[])):
    pick("Purple")
    s=battle_wait()
if s["outcome"]=="commands":
    max_move("Flame Charge")
```

> Gym Leader Opal is about to send out Togekiss.  
> Will you switch your Pokémon?  
> Gym Leader Opal sent out Togekiss!  
> What is my favorite color?  
> Yes, a nice, deep purple...  
> Truly grand, don’t you think?  
> Dash’s Defense and Sp. Def rose sharply!  

### Turn 1327 · 07:25:01

I’ll watch Max Flare land and check Dash’s HP after the poison damage.  
```python
for i in range(4):
    s=battle_wait()
    if s["outcome"]!="quiet":
        break
```

> Dash used Max Flare!  
> The sunlight turned harsh!  
> The opposing Togekiss fainted!  
> Your Pokémon gained Exp. Points!  
> Dash grew to Lv. 41!  
> Echo grew to Lv. 35!  
> Dash was hurt by poison!  

### Turn 1328 · 07:25:55

I’ll keep Dash in and use the sun-boosted Max Flare from slot two against Mawile.  
```python
press("A")
press("B")
s=battle_wait()
for t in s["state"].get("text",[]):
    if t[0].startswith("16"):
        pick(t[0])
        s=battle_wait()
        break
if s["outcome"]=="commands":
    max_move("Flame Charge",2)
```

> Gym Leader Opal is about to send out Mawile.  
> Will you switch your Pokémon?  
> Gym Leader Opal sent out Mawile!  
> Dash’s Attack fell!  
> Dash used Max Flare!  
> It’s super effective!  
> The opposing Mawile fainted!  
> Your Pokémon gained Exp. Points!  
> Oak grew to Lv. 36!  
> Spark grew to Lv. 36!  
> Thorn grew to Lv. 34!  
> Dash was hurt by poison!  
> Gym Leader Opal is about to send out Alcremie.  

### Turn 1329 · 07:27:00

I’ll answer 16 if Opal asks her age, then use Dash’s last Dynamax turn for a full-power Max Flare against Alcremie.  
```python
press("A")
press("B")
s=battle_wait()
for t in s["state"].get("text",[]):
    if t[0].startswith("16"):
        pick(t[0])
        s=battle_wait()
        break
if s["outcome"]=="commands":
    max_move("Pyro Ball",3)
```

> Gym Leader Opal is about to send out Alcremie.  
> Will you switch your Pokémon?  
> moment too soon!  
> Gym Leader Opal sent out Alcremie!  

### Turn 1330 · 07:27:40

I’ll watch Alcremie Gigantamax and see whether Max Flare finishes the battle.  
```python
for i in range(6):
    s=battle_wait()
    if s["outcome"]!="quiet":
        break
if s["outcome"]=="field":
    scene()
```

> Dash used Max Flare!  
> The opposing Alcremie fainted!  
> Your Pokémon gained Exp. Points!  
> You defeated Gym Leader Opal!  
> Trainer with some excellent Pokémon.  
> You got 6,080 for winning!  
> Well, good try.  
> Not bad, not bad at all.  
> Still, not what I’m looking for...  
> Oh, don’t worry yourself about it, child.  
> It’s just a matter of my preference.  
> I’ll find the next Gym Leader elsewhere.  
> Badge for your efforts.  

**Fairy Badge**

