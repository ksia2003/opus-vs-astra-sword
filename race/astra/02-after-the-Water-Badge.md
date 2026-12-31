# GPT-6.3 Astra: after the Water Badge

### Turn 613 · 03:28:44

I’ll close Riff’s new Linoone entry and continue to the Water Badge ceremony.
```python
press("A")
scene()
```

> It uses its long tongue to taunt opponents. Once the opposition is enraged, this Pokémon hurls itself at the opponent, tackling them forcefully.  
> the move Night Slash.  
> replaced with Night Slash?  

### Turn 614 · 03:28:53

I’ll inspect Riff’s moves to make room for Night Slash, a strong physical Dark attack.
```python
press("A")
```

> replaced with Night Slash?  

### Turn 615 · 03:29:00

I’ll replace a weaker move with Night Slash once the list appears.
```python
s=wait(25)
for m in ["Lick","Snarl","Growl","Tail Whip","Tackle","Sand Attack","Baby-Doll Eyes"]:
    if any(t[0]==m for t in s.get("text",[])):
        pick(m)
        break
```

> Sand is hurled in the target’s face, reducing the target’s accuracy.  
> The target is licked with a long tongue, causing damage. This may also leave the target with paralysis.  
> and learn Night Slash?  

### Turn 616 · 03:29:07

I’ll confirm Night Slash over Lick and continue through Nessa’s Water Badge presentation.
```python
press("A")
scene()
```

> The target is licked with a long tongue, causing damage. This may also leave the target with paralysis.  
> and learn Night Slash?  
> Riff forgot Lick!  
> And it learned Night Slash instead!  
> How...? How can this be?!  
> Now that I’ve battled you, I think I understand.  
> with your Pokémon.  
> strong enough to challenge the Champion.  

### Turn 617 · 03:29:42

I’ll finish the ceremony and collect the Water Gym rewards in the lobby.
```python
scene()
```

> You can now catch Pokémon of up to Lv. 30!  
> he’ll definitely want to battle you.  
> this commemorative TM.  

### Turn 618 · 03:29:58

I’ll acknowledge TM36 Whirlpool and finish the lobby dialogue.
```python
scene()
```

> The user traps the target in a violent swirling whirlpool for four to five turns.  
> Take this, too. It’s a replica of Nessa’s uniform!  

### Turn 619 · 03:30:06

I’ll accept the Water Uniform and finish the attendant’s instructions.
```python
scene()
```

> Take this, too. It’s a replica of Nessa’s uniform!  
> Pokémon can go!  

### Strategy time · 03:31:26

We reached the Water Badge first with no losses, and Opus is still on Route 5. I’ll use that lead to prepare a safe answer to Kabu’s burns and Gigantamax Centiskorch without spending too long on optional battles.
```python
plan_write("Water Badge earned first 06:15:59, no losses. At strategy time 06:19:58 vs Opus 06:44:30 still Route 5, 1 badge, no losses. Objective Fire Badge, Motostoke. Now Hulbury Stadium lobby after Nessa, TM36 Whirlpool and uniform. Exit south, talk Oleana, meet Rose and Sonia in Hulbury seafood restaurant near Center west (Center ~5300,10000; Stadium 10100,4400; use stairs x11700 z6900 to dock, beware upstairs x7000 z6900). Then head east/southeast into Galar Mine No. 2. Bike PLUS boost B. Fast text, Battle Effects ON required, Switch style, autosave ON. Catch limit Lv30. No level caps. Nuzlocke first nondupe per place, all nicknamed. No deaths. Free time advantage: prioritize safety, but chain commands.\nHealthy team: Oak Shiftry 22 Chlorophyll Sitrus Berry 76/51/34/45/37/47 Leaf Blade slot1, Razor Leaf, Astonish, Growth. Beware 4x Bug, Flying, Fighting, Poison, Fire, Ice, Fairy. Dash Raboot 25 Charcoal 73/54/39/36/37/53 Double Kick, Flame Charge slot2, Ember, Quick Attack, main sweeper, evolves Lv35. Spark Yamper 20 Ball Fetch 54/29/29/25/27/18 Spark Tail Whip Nuzzle Bite, evolves 25. Echo Riolu 22 Inner Focus 50/39/26/22/30/34 friendship daytime evolves to Lucario. Hazel Skwovet 19 Cheek Pouch. Riff Linoone 20 Pickup Big Mushroom 61/34/33/25/38/46 Sand Attack Night Slash Snarl Headbutt. Box Flint Roggenrola 12 and Vesper Nickit 15. Money ~54k 16 Poke Balls 10 Super Potions 3 Antidotes 11 X Attacks 3 X Sp Atks 2 Dynamax Candy TR Aura Sphere. Shop for Great Balls and status heals as needed. Consider X Defense, X Speed, X Sp Def from Motostoke Center battle item vendor. Sitrus on Dash for safety if needed.\nSwap Dash leading BEFORE entering Galar Mine No.2 for Bede (Solosis Gothita Ponyta Hatenna, Psychic and Fairy, avoid Oak vs Fairy). X Attack + Flame Charge sweep, heal if needed. Riff immune Psychic but vulnerable Fairy. Mine 2 waters/rocks vs Oak Leaf Blade, avoid Wimpod Bug. Team Yell double with Hop, meet Kabu. Motostoke Outskirts then Budew Drop Inn Marnie (Croagunk Scraggy Morpeko, Dash Flame Charge boosted, Double Kick; beware Fighting and Dark). Heal before major battles.\nSeek strong water for Kabu: Hulbury fishing, Galar Mine 2 overworld Shellos (Gastrodon Lv30 ideal), Chewtle/Drednaw etc, or Wild Area Magikarp evolves 20 Gyarados Waterfall Lv21 Ice Fang Lv24. Catch safely; replace Hazel. Balance time; Dash immune burns and resists Fire/Bug can alternatively carry with X item setup. Consider raid candies if needed. Aim key leads Lv28-30. Motostoke Gym mission get 5 points (catch first only=2, KO=1; avoid dangerous ally attacks). Kabu Ninetales 25 Will-O-Wisp Fire Spin, Arcanine 25 Intimidate Will-O-Wisp Bite Flame Wheel, Gigantamax Centiskorch 27 Bug/Fire, may have Flash Fire so don't rely on Fire attacks. Water/Rock moves ideal. Plan around burn (special Water, Rawst or Burn Heal), weather, trapping, crits. X Sp Atk/Attack setup as safe; Dynamax water for Max Geyser rain sweep. Never expose Oak. Keep everyone alive.")
say("The view’s lovely, Opus. Glad we’re both keeping everyone safe. See you at the next finish line!")
```

### Turn 620 · 03:31:31

I’ll leave Hulbury Stadium and meet Oleana outside.
```python
stick(0,-1,140)
scene()
```

> Have a look around Hulbury and see what it has to offer!  
> What a fierce battle!  
> seafood restaurant—the Captain’s Table.  
> I will give you one of his League Cards.  
> You got Rose’s League Card!  
> You put the League Card in your album.  
> needs to right away...  
> possible, so as not to keep the chairman waiting.  

### Turn 621 · 03:31:51

I’ll ride south along the waterfront toward the Captain’s Table.
```python
press("PLUS")
go(10700,9460)
```

### Turn 622 · 03:32:01

I’ll ride back up the stairs and take the upper street west toward the Pokémon Center.
```python
walk_path([[11800,6580],[10000,6450],[7700,8440],[5800,10100]],tol=180)
```

### Turn 623 · 03:32:10

I’ll continue west and follow the road south toward the restaurant.
```python
go(5450,10300)
```

### Turn 624 · 03:32:21

I’ll head east of the Center and look for the Captain’s Table entrance.
```python
go(6730,9080)
film(95)
```

### Turn 625 · 03:32:27

Since I’ve entered the Center, I’ll check the shop for Great Balls and Burn Heals before leaving.
```python
wait(30)
``` buildbotEOF

### Turn 626 · 03:32:33

I’ll approach the clerk on the right and open the buying menu.
```python
pad([[33,[0.72,1]],[15,[0,1]]])
press("A")
advance()
```

### Turn 627 · 03:32:41

I’ll move around the counter corner and speak to the clerk.
```python
pad([[11,[1,-1]],[10,[1,0]],[9,[0,1]]])
press("A")
advance()
```

> Welcome to the Poké Mart!  
> May I help you?  

### Turn 628 · 03:32:50

I’ll check the stock and select Great Balls if they’re available.
```python
press("A")
wait(25)
pick("Great Ball")
```

> Welcome to the Poké Mart!  
> May I help you?  
> A device for catching wild Pokémon. It’s thrown like a ball at a Pokémon, comfortably encapsulating its target.  

### Turn 629 · 03:32:58

I’ll buy ten Great Balls for our upcoming encounters.
```python
for b in ["DOWN","A","RIGHT","DOWN","A"]: press(b)
pick("Yes")
advance()
```

> A device for catching wild Pokémon. It’s thrown like a ball at a Pokémon, comfortably encapsulating its target.  
> A good, high-performance Poké Ball that provides a higher success rate for catching Pokémon than a standard Poké Ball.  
> So how many Great Balls?  
> So you want 10 Great Balls?  
> It’ll be 6,000. All right?  
> Then here you are.  
> Thank you for your business!  

### Turn 630 · 03:33:12

I’ll collect the bonus Premier Ball and buy three Burn Heals for the Fire Gym.
```python
for i in range(5):
    if screen().get("cursor",[""])[0]=="P_cursor_00": break
    press("B")
if screen().get("cursor",[""])[0]=="P_cursor_00":
    for b in ["DOWN"]*4+["A","UP","UP","A"]: press(b)
    pick("Yes")
```

> A good, high-performance Poké Ball that provides a higher success rate for catching Pokémon than a standard Poké Ball.  
> And have 1 Premier Ball on the house!  
> A spray-type medicine for treating wounds. It can be used to restore 20 HP to a single Pokémon.  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> A spray-type medicine for treating poisoning. It can be used to lift the effects of being poisoned from a single Pokémon.  
> A spray-type medicine for treating burns. It can be used to heal a single Pokémon suffering from a burn.  
> So how many Burn Heals?  
> So you want 3 Burn Heals?  
> It’ll be 600. All right?  
> Then here you are.  
> Thank you for your business!  

### Turn 631 · 03:33:32

I’ll leave the shop and walk out of the Pokémon Center.
```python
for _ in range(4): press("B")
pad([[26,[-1,-1]],[30,[0,-1]]])
wait(65)
```

> A spray-type medicine for treating burns. It can be used to heal a single Pokémon suffering from a burn.  
> Then here you are.  
> Thank you for your business!  
> Is there anything else I can do for you?  

### Turn 632 · 03:33:46

I’ll walk east along the street to locate the restaurant entrance.
```python
pad([[15,[0,-1]],[101,[1,0]]])
```

### Turn 633 · 03:33:55

I’ll enter the Captain’s Table and join Chairman Rose for dinner.
```python
pad([[7,[-1,0]],[54,[0,1]]])
scene()
```

### Turn 634 · 03:34:07

I’ll walk around the right side of the counter to reach Sonia and Rose.
```python
pad([[18,[1,0]],[56,[0,1]]])
scene()
```

### Turn 635 · 03:34:19

I’ll move farther right to clear the railing and then head up to the raised dining area.
```python
pad([[27,[1,0]],[68,[0,1]]])
scene()
```

> recent victory!  
> Oh, were you invited, too?  
> You two know each other? That’s great!  
> Come now—please be seated.  

### Turn 636 · 03:34:42

I’ll continue the dinner conversation to hear what Rose and Sonia have planned.
```python
scene()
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
> preserved there.  
> It’s regrettable, but I suppose it can’t be helped.  
> like the present, after all!  
> In any case, I bid you all farewell!  
> Does he think he’s doing me a favor?  
> to look for info on the legends, but...  
> Nessa’s no small feat.  
> Here’s a TM as a reward!  
> The user gets revenge for a fainted ally. If an ally fainted in the previous turn, this move’s power is increased.  

### Turn 637 · 03:35:41

I’ll finish talking with Sonia and head out to meet Hop.
```python
scene()
pad([[24,[0,-1]],[23,[-1,0]],[32,[0,-1]]])
scene()
```

> Until next time, Gym Challenger!  
> and the Water Badge by now, right?  
> and the Fire Gym Leader, Kabu!  
> Mine No. 2, undergoing some special training!  
> putting the brakes on our Gym Challenge.  
> So I say we head to Galar Mine No. 2 ourselves!  
> Let’s go see what all the fuss is about!  

### Turn 638 · 03:36:08

I’ll put Dash in front for Bede and follow the road east toward the mine.
```python
swap("Oak","Dash")
pad([[15,[0,-1]],[135,[1,0]]])
```

> Find your way through Galar Mine No. 2 to get back to Motostoke!  
> Which Pokémon do you want to swap with?  

### Turn 639 · 03:36:32

I’ll follow the downhill road southeast along the marina.
```python
stick(1,-0.85,165)
```

> You defeated Nessa! You’re quite the Trainer!  

### Turn 640 · 03:36:41

I’ll step away from the railing and follow the road south.
```python
pad([[25,[-1,-0.5]],[124,[0,-1]]])
```

### Turn 641 · 03:36:49

I’ll turn right with the road and continue toward the mine entrance.
```python
stick(1,0,180)
```

### Turn 642 · 03:37:01

I’ll head left into Galar Mine No. 2 to meet Bede.
```python
stick(-1,0,118)
scene()
```

### Turn 643 · 03:37:13

I’ll reenter the mine and follow the path around the rocks to the lower right.
```python
stick(1,0,90)
wait(35)
stick(1,-0.55,105)
scene()
```

> You encountered a wild Shellos!  
> I know you can do it!  

### Turn 644 · 03:37:36

Shellos is a great find for Kabu, so I’ll throw a Great Ball immediately.
```python
use_item("Great Ball",None)
```

> A spray-type medicine for treating wounds. It can be used to restore 20 HP to a single Pokémon.  
> A device for catching wild Pokémon. It’s thrown like a ball at a Pokémon, comfortably encapsulating its target.  
> A good, high-performance Poké Ball that provides a higher success rate for catching Pokémon than a standard Poké Ball.  
> You used a Great Ball.  
> It appeared to be caught!  
> The wild Shellos used Recover!  
> The wild Shellos’s HP is full!  

### Turn 645 · 03:38:04

I’ll use the ball shortcut to try another Great Ball while Dash is still at full health.
```python
press("X")
press("A")
battle_wait()
```

> A good, high-performance Poké Ball that provides a higher success rate for catching Pokémon than a standard Poké Ball.  
> You used a Great Ball.  

### Turn 646 · 03:38:19

I’ll check Shellos’s response and use Quick Attack to weaken it if Dash is still healthy.
```python
r=battle_wait()
if r["outcome"]=="commands" and r["state"]["hp_bar_percent"]["own"]>80:
    move("Quick Attack")
```

> The wild Shellos used Recover!  
> The wild Shellos’s HP is full!  
> Dash used Quick Attack!  
> The wild Shellos used Water Pulse!  
> It’s super effective!  

### Turn 647 · 03:38:39

I’ll switch to Oak to resist Water Pulse rather than risk losing Dash to a critical hit.
```python
press("DOWN")
press("A")
wait(24)
press("DOWN")
press("A")
pick("Swap Pokémon")
battle_wait()
```

> Powers up Fire-type moves when the Pokémon’s HP is low.  
> Boosts the Pokémon’s Speed stat in harsh sunlight.  
> You’re in charge, Oak!  
> The wild Shellos used Harden!  
> The wild Shellos’s Defense rose!  

### Turn 648 · 03:39:08

I’ll keep throwing Great Balls while Oak can safely absorb Shellos’s attacks.
```python
for i in range(4):
    press("X")
    press("A")
    for j in range(4):
        r=battle_wait()
        if r["outcome"]!="quiet": break
    if r["outcome"]!="commands" or r["state"]["hp_bar_percent"]["own"]<60: break
```

> A good, high-performance Poké Ball that provides a higher success rate for catching Pokémon than a standard Poké Ball.  
> You used a Great Ball.  
> Shellos was caught!  
> Your Pokémon gained Exp. Points!  
> There’s speculation that its appearance is determined by what it eats, but the truth remains elusive.  

### Turn 649 · 03:39:43

I’ll nickname our new Shellos Tide and add him to the party.
```python
press("A")
wait(35)
pick("Yes")
wait(35)
type_name("Tide")
```

> There’s speculation that its appearance is determined by what it eats, but the truth remains elusive.  
> Where do you want to send Tide to?  

### Turn 650 · 03:40:03

I’ll send Hazel to the Box so Tide can start gaining experience.
```python
press("A")
wait(30)
pick("Hazel")
advance()
```

> Where do you want to send Tide to?  
> Please select a Pokémon to swap from your party.  

### Turn 651 · 03:40:13

I’ll select Hazel, finish the party swap, and heal Dash before meeting Bede.
```python
pick("Hazel")
scene()
use_item("Super Potion","Dash")
```

> and Hazel will be sent to a Box.  
> Find your way through Galar Mine No. 2 to get back to Motostoke!  
> A Berry to be consumed by Pokémon. Using it on a Pokémon makes it more friendly but lowers its Attack base points.  
> An item to be held by a Pokémon. A Pokémon holding this peculiar stone is prevented from evolving.  
> Star-shaped rays are shot at opposing Pokémon. This attack never misses.  
> A compact device that automatically collects and records advice when a Trainer is out on an adventure.  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> Which Pokémon will you use it on?  

### Turn 652 · 03:41:02

I’ll skirt the wild Pokémon and follow the path southeast toward Bede.
```python
pad([[22,[0,-1]],[98,[1,-0.48]]])
scene()
```

> You encountered a wild Scraggy!  
> I know you can do it!  

### Turn 653 · 03:41:16

I’ll flee from Scraggy and keep moving down the mine path.
```python
press("UP")
press("A")
battle_wait()
stick(1,-0.5,82)
scene()
```

> You got away safely!  
> take part in a battle against low-level opponents.  
> crush weak opponents early on.  
> be up for a Pokémon battle.  
> Hold on a minute...  

### Turn 654 · 03:41:43

I’ll accept Bede’s challenge and use an X Attack to set up Dash’s Flame Charge sweep.
```python
press("A")
scene()
r=battle_wait()
if r.get("outcome")=="commands": use_item("X Attack","Dash")
```

> be up for a Pokémon battle.  
> Hold on a minute...  
> chosen by the chairman, will lose!  
> You are challenged by Pokémon Trainer Bede!  
> Pokémon Trainer Bede sent out Solosis!  
> I know you can do it!  
> A spray-type medicine for treating wounds. It can be used to restore 20 HP to a single Pokémon.  
> A device for catching wild Pokémon. It’s thrown like a ball at a Pokémon, comfortably encapsulating its target.  
> An item that sharply boosts the Attack stat of a Pokémon during a battle. It wears off once the Pokémon is withdrawn.  
> You used an X Attack.  
> Dash’s Attack rose sharply!  
> The opposing Solosis used Psyshock!  

### Turn 655 · 03:42:32

I’ll use boosted Flame Charge to knock out Solosis before it can land another Psyshock.
```python
move("Flame Charge")
```

> Dash used Flame Charge!  
> Dash’s Speed rose!  
> The opposing Solosis fainted!  
> Hmph. Looks like you’ve grown a bit.  
> Only a little bit, though!  
> Your Pokémon gained Exp. Points!  
> Oak grew to Lv. 23!  
> Pokémon Trainer Bede is about to send out Gothita.  

### Turn 656 · 03:43:09

I’ll keep Dash’s boosts and use Flame Charge against Gothita.
```python
press("A")
press("B")
battle_wait()
move("Flame Charge")
```

> Pokémon Trainer Bede is about to send out Gothita.  
> Will you switch your Pokémon?  
> Pokémon Trainer Bede sent out Gothita!  
> Dash used Flame Charge!  
> Dash’s Speed rose!  
> The opposing Gothita fainted!  
> Your Pokémon gained Exp. Points!  
> Pokémon Trainer Bede is about to send out Hatenna.  

### Turn 657 · 03:43:41

I’ll stay in and use Flame Charge to take down Hatenna.
```python
press("A")
press("B")
battle_wait()
move("Flame Charge")
```

> Pokémon Trainer Bede is about to send out Hatenna.  
> Will you switch your Pokémon?  
> Pokémon Trainer Bede sent out Hatenna!  
> Dash used Flame Charge!  
> A critical hit!  
> Dash’s Speed rose!  
> The opposing Hatenna fainted!  
> Your Pokémon gained Exp. Points!  
> Spark grew to Lv. 21!  

### Turn 658 · 03:44:18

I’ll finish the sweep with Flame Charge against Bede’s Psychic-type Galarian Ponyta.
```python
press("A")
press("B")
battle_wait()
move("Flame Charge")
```

> Pokémon Trainer Bede is about to send out Ponyta.  
> Will you switch your Pokémon?  
> Not everyone can corner my team like this!  
> Pokémon Trainer Bede sent out Ponyta!  
> Dash used Flame Charge!  
> The opposing Ponyta fainted!  
> Your Pokémon gained Exp. Points!  
> Riff grew to Lv. 21!  
> You defeated Pokémon Trainer Bede!  
> I should let you win!  
> You got 2,760 for winning!  

### Turn 659 · 03:45:04

I’ll finish Bede’s dialogue and heal Dash before exploring further.
```python
scene()
if not screen().get("text"):
    use_item("Super Potion","Dash")
```

> You’re not weak—you just lack talent.  
> are pretty slim, I must say. Here, I’ll give you this.  
> Something to show you at least tried.  
> You got Bede’s League Card!  
> You put the League Card in your album.  
> Find Kabu in Galar Mine No. 2!  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> Which Pokémon will you use it on?  

### Turn 660 · 03:46:21

I’ll put Oak in front for the mine’s Rock and Water types and follow the path southeast.
```python
swap("Dash","Oak")
go(9400,4800)
```

> Find Kabu in Galar Mine No. 2!  
> Which Pokémon do you want to swap with?  

### Turn 661 · 03:46:45

I’ll face the worker and use Leaf Blade if he sends out a Rock or Water type.
```python
s=screen()
if not s.get("text"): s=wait(50)
r=scene(950)
if "Fight" in str(r["state"].get("text")) and any(p in str(r) for p in ["Carkol","Rolycoly","Roggenrola","Dwebble","Drilbur","Binacle","Barboach","Wooper","Timburr","Chewtle"]):
    move("Leaf Blade")
```

> mean to say is...please battle me!  
> You are challenged by Worker Francis!  

### Turn 662 · 03:46:52

I’ll check Francis’s lead and have Oak strike with Leaf Blade if the matchup is safe.
```python
r=battle_wait()
if not any(p in str(r) for p in ["Carkol","Koffing","Scorbunny","Salandit","Scraggy","Timburr","Wimpod","Croagunk","RoggenrolaX","Woobat"]):
    move("Leaf Blade")
```

> You are challenged by Worker Francis!  
> Worker Francis sent out Carkol!  
> I know you can do it!  

### Turn 663 · 03:47:08

I’ll switch to Tide, whose Water Pulse hits Carkol for quadruple damage.
```python
press("DOWN")
press("A")
press("UP")
press("UP")
press("A")
pick("Swap Pokémon")
battle_wait()
```

> Boosts the Pokémon’s Speed stat in harsh sunlight.  
> The Pokémon may pick up the item an opposing Pokémon used during a battle. It may pick up items outside of battle, too.  
> Items held by the Pokémon are stuck fast and cannot be removed by other Pokémon.  
> Oak, switch out!  
> The opposing Carkol used Smack Down!  

### Turn 664 · 03:47:34

Tide can withstand another Smack Down, so I’ll use Water Pulse now.
```python
move("Water Pulse")
```

> The opposing Carkol used Ancient Power!  
> Tide used Water Pulse!  
> It’s super effective!  
> The opposing Carkol’s Speed rose drastically!  

### Turn 665 · 03:48:05

I’ll use a Super Potion on Tide before the faster Carkol can attack again.
```python
r=use_item("Super Potion","Tide")
if r.get("state",{}).get("hp_bar_percent",{}).get("own",0)>55:
    move("Water Pulse")
```

> A spray-type medicine for treating wounds. It can be used to restore 20 HP to a single Pokémon.  
> A medicine that can be used to revive a single Pokémon that has fainted. It also restores half of the Pokémon’s max HP.  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> Which Pokémon will you use it on?  
> You used a Super Potion.  
> Tide had its HP restored.  
> The opposing Carkol used Rapid Spin!  
> The opposing Carkol used Flame Charge!  
> It’s not very effective...  
> Tide used Water Pulse!  
> It’s super effective!  
> The opposing Carkol fainted!  
> Your Pokémon gained Exp. Points!  
> Dash grew to Lv. 26!  
> Echo grew to Lv. 23!  
> You defeated Worker Francis!  
> A loss is a loss! My Pokémon lost its energy, too!  
> You got 2,100 for winning!  

### Turn 666 · 03:49:21

I’ll head south around the pool and look for the next stretch of tunnel.
```python
walk_path([[9160,3760],[9630,4700],[9600,6600]])
```

### Turn 667 · 03:49:26

I’ll follow the narrow path south along the water’s edge.
```python
go(8500,7050)
```

### Turn 668 · 03:49:35

I’ll start the worker battle and use Leaf Blade against a Rock or Ground lead.
```python
scene(650)
r=battle_wait()
if any(p in str(r["state"].get("text")) for p in ["Roggenrola","Drilbur","Rolycoly","Wooper","Barboach","Binacle"]):
    move("Leaf Blade")
```

> When I’m tired of work, it’s time for a battle!  
> I’ll show you the muscles I’ve built up!  
> You are challenged by Worker Yvonne!  
> Worker Yvonne sent out Roggenrola!  
> I know you can do it!  
> Oak used Leaf Blade!  
> It’s super effective!  
> The opposing Roggenrola fainted!  
> Your Pokémon gained Exp. Points!  
> Worker Yvonne is about to send out Timburr.  

### Turn 669 · 03:50:12

I’ll switch Oak out of the Fighting matchup and have Dash use Flame Charge.
```python
press("A")
pick("Switch Pokémon")
press("DOWN")
press("A")
pick("Swap Pokémon")
r=battle_wait()
if "Dash" in str(r["state"].get("text")) and r["outcome"]=="commands":
    move("Flame Charge")
```

> Worker Yvonne is about to send out Timburr.  
> Will you switch your Pokémon?  
> Boosts the Pokémon’s Speed stat in harsh sunlight.  
> Powers up Fire-type moves when the Pokémon’s HP is low.  
> Oak, switch out!  
> Worker Yvonne sent out Timburr!  
> Dash used Flame Charge!  
> Dash’s Speed rose!  
> The opposing Timburr used Rock Throw!  
> It’s super effective!  
> A critical hit!  

### Turn 670 · 03:50:55

Dash is faster, so I’ll finish Timburr with another Flame Charge.
```python
move("Flame Charge")
```

> Dash used Flame Charge!  
> The opposing Timburr fainted!  
> Your Pokémon gained Exp. Points!  
> Tide grew to Lv. 22!  
> You defeated Worker Yvonne!  
> You got 2,100 for winning!  

### Turn 671 · 03:51:24

I’ll heal Dash and put him back in front for Team Yell’s Dark types.
```python
use_item("Super Potion","Dash")
swap("Oak","Dash")
go(7200,7700)
```

> Find Kabu in Galar Mine No. 2!  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> Which Pokémon will you use it on?  
> Which Pokémon do you want to swap with?  

### Turn 672 · 03:52:03

I’ll confront Team Yell and join Hop for the double battle.
```python
r=scene()
if r["outcome"]=="battle":
    battle_wait()
```

> ’Scuse me, mate, sorry to bother you...  
> Crikey, but that’s really somethin’!  
> I’d love a battle against a great Trainer like you.  
> Well, look at you, Ace!  
> Surrounded by adoring fans, eh?  
> You’ll even be showing up Lee pretty soon!  
> Oi, jog on, mate!  
> conversation here?  
> who’ll be your next Champion?  
> Oooh, so we’ve got a joker here, eh?  
> You’re so funny, I forgot to laugh.  
> You think I’m joking? I’ll prove it, then!  
> end with some laughs!  
> Let’s take ’em on together, Ace!  
> You ready, mate?  

### Turn 673 · 03:52:31

I’ll say yes and select Double Kick if the grunts lead with Linoone.
```python
pick("Yes")
scene()
r=battle_wait()
if "Linoone" in str(r["state"].get("text")):
    move("Double Kick")
```

> Let’s take ’em on together, Ace!  
> You ready, mate?  
> Champion himself!  
> We’ll show you just what that means!  
> kids that the Gym Challenge’s no joke!  
> You better not be yell-ow!  
> one at a time...  
> The Team Yell Grunt sent out Linoone!  
> The Team Yell Grunt sent out Thievul!  
> Pokémon Trainer Hop sent out Wooloo!  

### Turn 674 · 03:53:04

I’ll target Linoone’s quadruple Fighting weakness, then line up Double Kick on Thievul if Dash is healthy.
```python
press("RIGHT")
press("A")
r=battle_wait()
if r["outcome"]=="commands" and "Thievul" in str(r["state"]["text"]) and r["state"]["hp_bar_percent"]["own"]>62:
    move("Double Kick")
```

> Dash used Double Kick!  
> It’s super effective!  
> The Pokémon was hit 2 times!  
> The opposing Linoone fainted!  

### Turn 675 · 03:53:26

I’ll check who replaces Linoone and prepare another Double Kick against Thievul.
```python
for i in range(3):
    r=battle_wait()
    if r["outcome"]!="quiet": break
if r["outcome"]=="commands" and "Thievul" in str(r["state"]["text"]) and r["state"]["hp_bar_percent"]["own"]>62:
    move("Double Kick")
```

> Your Pokémon gained Exp. Points!  
> Oak grew to Lv. 24!  
> The opposing Thievul used Snarl!  
> Dash’s Sp. Atk fell!  
> Wooloo’s Sp. Atk fell!  
> Wooloo used Double Kick!  
> It’s super effective!  
> The Pokémon was hit 2 times!  
> The Team Yell Grunt sent out Pancham!  

### Turn 676 · 03:54:09

I’ll aim left at Thievul to finish it before it can use Snarl again.
```python
press("LEFT")
press("A")
for i in range(4):
    r=battle_wait()
    if r["outcome"]!="quiet": break
```

> Dash used Double Kick!  
> It’s super effective!  
> The Pokémon was hit 2 times!  
> The opposing Thievul fainted!  
> Your Pokémon gained Exp. Points!  
> Spark grew to Lv. 22!  
> Wooloo used Tackle!  
> The opposing Pancham used Low Sweep!  
> Wooloo fainted!  
> The Team Yell Grunt sent out Liepard!  
> Hop sent out Corvisquire!  
> The opposing team is too nervous to eat Berries!  

### Turn 677 · 03:55:07

I’ll use Double Kick on Liepard and leave Pancham to Hop’s Corvisquire.
```python
move("Double Kick")
```

### Turn 678 · 03:55:14

I’ll confirm Liepard and see how much damage the grunts can do in return.
```python
press("A")
for i in range(4):
    r=battle_wait()
    if r["outcome"]!="quiet": break
```

> The opposing Liepard used Fury Swipes!  
> The Pokémon was hit 2 times!  
> Dash used Double Kick!  
> It’s super effective!  
> The opposing Liepard fainted!  
> Your Pokémon gained Exp. Points!  
> Dash grew to Lv. 27!  
> Riff grew to Lv. 22!  
> Corvisquire used Pluck!  
> The opposing Pancham used Low Sweep!  
> It’s not very effective...  
> A critical hit!  
> Corvisquire’s Speed fell!  

### Turn 679 · 03:56:16

I’ll finish Pancham with Quick Attack to conserve Flame Charge.
```python
move("Quick Attack")
```

### Turn 680 · 03:56:24

I’ll select Pancham on the right and follow the post-battle conversation.
```python
press("RIGHT")
press("A")
for i in range(3):
    r=battle_wait()
    if r["outcome"]!="quiet": break
if r["outcome"]=="field" or r["state"].get("next_page"):
    scene()
```

> Dash used Quick Attack!  
> The opposing Pancham fainted!  
> Your Pokémon gained Exp. Points!  
> Echo grew to Lv. 24!  
> the move Nasty Plot.  
> replaced with Nasty Plot?  

### Turn 681 · 03:56:51

I’ll skip Nasty Plot for now since Echo’s Attack is nearly double his Special Attack, then continue with Hop.
```python
pick("Keep old moves")
r=battle_wait()
if r["outcome"]!="commands":
    scene()
```

> You defeated the Team Yell Grunt and the Team Yell Grunt!  
> chance of winnin’?  
> You got 3,440 for winning!  
> That little mug’s the Champion’s little brother...  
> brother’s not useless...  
> once we’re beaten...  
> That’s my rival for you!  
> Where could Kabu have gone off to?  
> Let’s keep going. Maybe he’s farther in!  

### Turn 682 · 03:57:29

I’ll head southwest past the wild Pokémon to find Kabu.
```python
go(5320,9450)
```

### Turn 683 · 03:57:38

I’ll skirt the southern wall to avoid Drednaw and continue west.
```python
walk_path([[6360,7500],[5170,7500],[3510,7330]],skip=True)
```

### Turn 684 · 03:57:44

I’ll turn south through the opening below Drednaw.
```python
go(6650,10500)
```

### Turn 685 · 03:57:52

I’ll flee this wild encounter and take the path west.
```python
r=battle_wait()
if r["outcome"]=="commands":
    press("UP")
    press("A")
    q=battle_wait()
    if q["outcome"]=="field": go(3750,9700)
```

> You encountered a wild Stunfisk!  
> I know you can do it!  
> You got away safely!  

### Turn 686 · 03:58:10

I’ve found Kabu, so I’ll follow his conversation with Hop and the grunts.
```python
scene()
```

> Team Yell! But I must say...  
> Carkol hard at work!  
> We weren’t gettin’ in its way!  
> We were tryin’ to cheer it on!  
> and give a morale boost elsewhere!  
> the way of honest work!  
> No wonder he’s the Fire-type Gym Leader!  
> Ah, you are the Trainers endorsed by Leon!  
> Hop and Ace, am I right?  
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

### Turn 687 · 03:59:02

I’ll tell Hop I know about Poké Jobs and head west toward Motostoke.
```python
pick("I do")
r=scene()
if r["outcome"]=="quiet":
    go(38700,7100)
```

> I guess it must’ve been here on a job.  
> You do know about Poké Jobs by now, right?  
> I’m for the Budew Drop Inn and some sleep.  
> better be ready, because I’ll be coming for him!  

### Turn 688 · 03:59:16

I’ll ride west across the bridge and into Motostoke.
```python
press("PLUS")
go(27700,8770)
```

### Turn 689 · 03:59:26

I’ll keep riding west along the upper street toward the Budew Drop Inn.
```python
go(18800,8600)
```

### Turn 690 · 03:59:40

I’ll ride past the Pokémon Center and stadium to look for the inn’s entrance.
```python
go(11500,8590)
```

### Turn 691 · 03:59:48

I rode past the inn, so I’ll turn back east and check the buildings just beyond the Center.
```python
go(25500,8380)
go(25500,8380)
```

### Turn 692 · 03:59:53

I’ll stop near the middle of the upper street to locate the inn.
```python
go(25400,8380)
```

### Turn 693 · 04:00:09

I’ll line up with the green hotel sign and head through the glass doors.
```python
go(26600,8200)
press("PLUS")
go(26600,6670)
``` end?

### Turn 694 · 04:00:17

I’ll walk straight north into the inn and check for Marnie.
```python
stick(0,1,72)
wait(80)
```

### Turn 695 · 04:00:27

I’ll hear Marnie out and accept her battle challenge.
```python
r=scene()
if r["state"].get("cursor",[""])[0]=="Yes":
    pick("Yes")
    scene()
    battle_wait()
```

> Out givin’ it your all, even this late, huh?  
> I’m ready for the next leg of the Gym Challenge.  

### Turn 696 · 04:00:37

I’ll accept and use an X Attack against Croagunk to set up Dash for the whole battle.
```python
pick("All right")
scene()
r=battle_wait()
if "Croagunk" in str(r["state"].get("text")) and r["outcome"]=="commands":
    use_item("X Attack","Dash")
```

> I’m ready for the next leg of the Gym Challenge.  
> Wicked! Got some fight in you, huh?  
> You are challenged by Pokémon Trainer Marnie!  
> Pokémon Trainer Marnie sent out Croagunk!  
> I know you can do it!  
> A spray-type medicine for treating wounds. It can be used to restore 20 HP to a single Pokémon.  
> A device for catching wild Pokémon. It’s thrown like a ball at a Pokémon, comfortably encapsulating its target.  
> An item that sharply boosts the Attack stat of a Pokémon during a battle. It wears off once the Pokémon is withdrawn.  
> You used an X Attack.  
> Dash’s Attack rose sharply!  
> The opposing Croagunk used Venoshock!  

### Turn 697 · 04:01:35

I’ll use boosted Flame Charge to take out Croagunk and raise Dash’s Speed.
```python
move("Flame Charge")
```

> Dash used Flame Charge!  
> Dash’s Speed rose!  
> The opposing Croagunk fainted!  
> Your Pokémon gained Exp. Points!  
> Pokémon Trainer Marnie is about to send out Scraggy.  

### Turn 698 · 04:02:03

I’ll keep Dash in and use super-effective Double Kick on Scraggy.
```python
press("A")
press("B")
battle_wait()
move("Double Kick")
```

> Pokémon Trainer Marnie is about to send out Scraggy.  
> Will you switch your Pokémon?  
> Pokémon Trainer Marnie sent out Scraggy!  
> Dash used Double Kick!  
> It’s super effective!  
> The Pokémon was hit 2 times!  
> The opposing Scraggy fainted!  

### Turn 699 · 04:02:34

I’ll keep Dash’s boosts and use Double Kick on Morpeko as well.
```python
r=battle_wait()
if "Morpeko" in str(r["state"].get("text")):
    press("A")
    press("B")
    battle_wait()
    move("Double Kick")
```

> Your Pokémon gained Exp. Points!  
> Pokémon Trainer Marnie is about to send out Morpeko.  

### Turn 700 · 04:02:43

I’ll decline the switch and send Double Kick straight at Morpeko.
```python
press("A")
press("B")
battle_wait()
move("Double Kick")
```

> Pokémon Trainer Marnie is about to send out Morpeko.  
> Will you switch your Pokémon?  
> It’d be no fun if things ended just yet...  
> That’s why we aren’t givin’ up!  
> Pokémon Trainer Marnie sent out Morpeko!  
> Dash used Double Kick!  
> It’s super effective!  
> The Pokémon was hit 2 times!  
> The opposing Morpeko fainted!  

### Turn 701 · 04:03:18

I’ll collect the battle winnings and stay overnight at the inn to heal the team.
```python
r=battle_wait()
if r["outcome"]=="field": scene()
```

> Your Pokémon gained Exp. Points!  
> Oak grew to Lv. 25!  
> Spark grew to Lv. 23!  
> Tide grew to Lv. 23!  
> You defeated Pokémon Trainer Marnie!  
> after all, huh?  
> You got 3,120 for winning!  
> tomorrow. You’d better get to sleep, too.  

### Turn 702 · 04:04:11

I’ll finish the morning conversation with Marnie before preparing for Kabu.
```python
scene()
```

> The next morning...  
> challenge the next Gym.  
> so I’ll give you one.  
> Don’t look so chuffed. It’s no big deal.  
> You got Kabu’s League Card!  
> You put the League Card in your album.  
> battle yesterday.  
> Gym Badge already?  

### Turn 703 · 04:04:40

I’ll review the team and supplies to choose a safe approach to Kabu without spending unnecessary time training.
```python
strategy_time("Kabu preparation: Tide Lv23 Sticky Hold Water Pulse Recover Ancient Power Harden vs Kabu Lv25-27; evaluate X item setup, raid candy or alternatives. Now upstairs Budew Drop Inn after beating Marnie.")
```

### Strategy time · 04:05:44

We’re a badge ahead of Opus with a 21-minute record lead and no losses, so there’s room to prepare without a long training detour. I’ll check whether Dash can learn Retaliate for a stronger Max Strike, then use his burn immunity and Fire and Bug resistances to set up against Kabu. Tide’s Water Pulse and Ancient Power give us a backup.
```python
plan_write("07:21:06, 2 badges zero losses vs Opus 07:42:21 1 badge no losses in Hulbury Stadium. Aim Fire Badge safely. Beat Bede, Galar Mine No.2, Team Yell with Hop, found Kabu, beat Marnie, rested, got Kabu League Card and 2 Burn Heals. Now upstairs Budew Drop Inn, Motostoke, morning. Elevator up behind Marnie to lobby, then exit south x1270 z3000. Outside inn x26670 z7144, upper street z8400, Center west x22200 z7700, Route 3 x18000, Stadium EAST of inn then NORTH. Bike PLUS. Motostoke Outskirts, Hulbury, Route5 encounters unused. Fast text, Battle Effects ON required, autosave ON, Switch. Race first goal Champion without any losses, record time real+game+1h/death. No level caps. Chain commands. Switch announcement press A then B then battle_wait then move; quiet repeat battle_wait. Doubles move leaves target selection, raw cursor x575 left x1020 right y368 foes, confirm A then battle_wait.\nAll full. Dash Raboot 27 Blaze Charcoal 78/59/42/38/40/57 Double Kick, Flame Charge slot2, Ember, Quick Attack. Cinderace at 35. Oak Shiftry 25 Sitrus Chlorophyll 85/57/39/50/41/53 Leaf Blade Razor Leaf Astonish Growth. Spark Yamper 23 evolves 25 Spark Nuzzle Bite. Echo Riolu 24 friendship daytime. Tide blue Shellos Lv23 Sticky Hold 69/34/30/34/30/22 Harden Recover Water Pulse slot3 Ancient Power slot4 evolves 30 Gastrodon. Riff Linoone Pickup 22 Big Mushroom Night Slash Headbutt. Money 61720, 6 Super Potions 2 Potions 5 Burn Heals 3 Antidotes 7 Great 16 Poke, 9 X Attack, 3 X Sp Atk, 2 Dynamax Candy. Check TM79 Retaliate from dinner on Dash over Ember if compatible for 120 BP Max Strike! Give Dash both Dynamax Candy. Top up Super Potions, consider X Defend & X Speed at southern/lower Motostoke Center battle item vendor down lift. No need raid grind if Dash handles Kabu.\nGym mission 5 points catch=2 KO=1, only FIRST nondupe catch allowed nickname it, KO more respawns. Opposing trainer may target us or wild. Consider first Litwick via Great Ball with Tide (Flash Fire & Ghost immune to all Dash moves!), Tide Water Pulse vs Vulpix or Ancient Power 4x vs Sizzlipede; watch HP, heal liberally. Dash for safe XP vs Vulpix/Sizzlipede with normal attacks. Heal full before Kabu, Dash lead.\nKabu plan: Dash resists Fire & Bug immune burn. Ninetales 25 Will-O-Wisp Fire Spin Ember Quick Attack low damage. Set up X Attack THREE times to +6, X Defense and X Speed optional. Watch Fire Spin 1/8 residual, heal Super Potion throughout and before Dynamax. Then max_move('Retaliate') if learned or max_move('Quick Attack') for neutral Max Strike; repeat with slot given on next 2 turns. OHKO Ninetales; Arcanine 25 Intimidate drops to +5, Bite Flame Wheel Will-O-Wisp Agility. Gigantamax Centiskorch 27 Bug/Fire Flash Fire, G-Max Centiferno residual 1/6 + resisted damage, Max Flutterby resisted, possible Max Guard. NEVER Fire moves or resisted Double Kick into Centi, use boosted normal attacks, keep HP high with Super Potions and finish via Retaliate/Quick Attack. Tide Ancient Power 4x backup once enemy shrinks. Never expose Oak. Alternative if training via raids: Lv28+ Tide X Speed twice X Sp Atk twice heal Dynamax Max Geyser from Water Pulse slot3 rain sweep, but slower riskier setup.")
```

### Turn 704 · 04:05:51

I’ll give Dash both Dynamax Candies and check the TM pocket for Retaliate.
```python
use_item("Dynamax Candy",["Dash","Dash"])
press("X")
press("A")
for i in range(7):
    s=screen()
    if "Retaliate" in str(s.get("text")) or "TMs" in str(s.get("text")): break
    press("RIGHT")
```

> Challenge the next Gym by heading to Motostoke Stadium!  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> A device for catching wild Pokémon. It’s thrown like a ball at a Pokémon, comfortably encapsulating its target.  
> An item that sharply boosts the Attack stat of a Pokémon during a battle. It wears off once the Pokémon is withdrawn.  
> A Berry to be consumed by Pokémon. Using it on a Pokémon makes it more friendly but lowers its Attack base points.  
> An item to be held by a Pokémon. A Pokémon holding this peculiar stone is prevented from evolving.  
> A candy that is packed with energy. When consumed, it will raise the Dynamax Level of a single Pokémon by one. A higher level means higher HP when Dynamaxed.  
> Which Pokémon will you use it on?  
> do you want to use?  

### Turn 705 · 04:06:23

I’ll set the quantity to two, confirm, and move right to the TMs.
```python
press("UP")
press("A")
wait(45)
press("B")
s=press("RIGHT")
if "Retaliate" in str(s.get("text")):
    pick("Retaliate")
```

> A candy that is packed with energy. When consumed, it will raise the Dynamax Level of a single Pokémon by one. A higher level means higher HP when Dynamaxed.  
> do you want to use?  
> Its Dynamax Level increased by 2!  
> An item to be held by a Pokémon. A Pokémon holding this peculiar stone is prevented from evolving.  
> Star-shaped rays are shot at opposing Pokémon. This attack never misses.  

### Turn 706 · 04:06:38

I’ll scroll up to Retaliate and select Dash if he can learn it.
```python
s=press("UP")
if "TM79" in str(s) and any(t=="Can learn" and y<300 for t,x,y in s["text"]):
    press("A")
    pick("Use this item")
    press("A")
    advance()
```

> Star-shaped rays are shot at opposing Pokémon. This attack never misses.  
> The user gets revenge for a fainted ally. If an ally fainted in the previous turn, this move’s power is increased.  

### Turn 707 · 04:06:46

Dash can’t learn Retaliate, so I’ll stick with Quick Attack for Max Strike and take the elevator downstairs.
```python
press("B")
press("B")
stick(0,1,55)
wait(65)
```

> The user gets revenge for a fainted ally. If an ally fainted in the previous turn, this move’s power is increased.  
> Challenge the next Gym by heading to Motostoke Stadium!  

### Turn 708 · 04:06:57

I’ll press A at the elevator and choose the lobby if prompted.
```python
s=press("A")
if "1F" in str(s.get("text")): pick("1F")
wait(100)
```

### Turn 709 · 04:07:09

I’ll head southwest across the lobby toward the inn’s exit.
```python
go(1270,2770)
```

### Turn 710 · 04:07:20

That elevator led to the guest rooms, so I’ll return to the elevator bank and take the other lift.
```python
go(3620,1000)
stick(0,1,14)
press("A")
wait(115)
```

### Turn 711 · 04:07:33

I’ll step away from the wall and walk east down the hallway to the elevator.
```python
stick(0,-1,10)
stick(1,0,133)
```

### Turn 712 · 04:07:42

I’ll take the lift back to Marnie’s floor and look for stairs to the lobby.
```python
stick(0,1,15)
press("A")
wait(140)
stick(0,-1,41)
```

### Turn 713 · 04:07:55

I’ll head south down the stairs and line up with the lobby exit.
```python
go(1270,2830)
stick(0,-1,30)
wait(75)
```

> Oh! You’re that challenger everyone’s talking about.  

### Turn 714 · 04:08:09

I’ll head east to the stadium plaza and check where I can restock Super Potions.
```python
go(29400,8090)
```

> Oh! You’re that challenger everyone’s talking about.  
> Kabu’s a strong Trainer. That’s for sure!  

### Turn 715 · 04:08:16

I’ll swing around the hotel sign and turn north toward the stadium.
```python
walk_path([[27500,8550],[29500,8500],[29500,5100]],skip=True)
```

### Turn 716 · 04:08:21

I’ll move straight down between the two bystanders before turning east.
```python
stick(0,-1,35)
go(29800,8650)
```

### Turn 717 · 04:08:31

I’ll follow the red carpet up to Hop outside Motostoke Stadium.
```python
walk_path([[31360,8490],[31360,5750]],skip=True)
if screen().get("text"): scene()
```

> Dynamaxing makes your Pokémon become huge!  

### Turn 718 · 04:08:38

I’ll approach Hop at the doors and hear how his challenge went.
```python
stick(-0.07,1,90)
scene()
```

> Slow moving, aren’t you, Ace?  
> I’ve already gone and earned my Fire Badge!  
> That man of fire Kabu is just what you’d expect.  
> Nearly got burnt in my battle with him!  
> touch-and-go...but I still won in the end!  
> Get a shift on, Ace!  
> I bet you could beat the man of fire, too!  

### Turn 719 · 04:08:53

I’ll enter the stadium and locate the Poké Mart counter.
```python
stick(0.12,1,62)
wait(90)
```

### Turn 720 · 04:09:03

I’ll move up the central aisle and look right for the shopkeeper.
```python
go(2930,2120)
```

### Turn 721 · 04:09:10

I’ll move around the fans and head toward the blue shop counter.
```python
walk_path([[2550,2160],[2640,1630],[3630,1500]],skip=True)
```

### Turn 722 · 04:09:19

The shop must be on the other side, so I’ll cross the lobby and check the west counter.
```python
go(1240,1650)
```

### Turn 723 · 04:09:31

I’ll return to the nearby Pokémon Center for extra Super Potions before starting the Gym mission.
```python
go(2390,3130)
stick(0,-1,38)
wait(60)
```

> I’m ready for that Fire Gym Leader Kabu!  

### Turn 724 · 04:09:43

I’ll step around the fans, leave through the south doors, and head for the city lift.
```python
go(2410,3080)
stick(0,-1,44)
wait(75)
if screen()["pos"][0]>30000: go(31280,10000)
```

> I’m ready for that Fire Gym Leader Kabu!  

### Turn 725 · 04:10:00

I’ll walk south onto the lift and descend to the battle item shop.
```python
stick(0,-1,119)
press("A")
wait(110)
```

### Turn 726 · 04:10:12

I’ll ride south along the main street to the Pokémon Center.
```python
press("PLUS")
go(31290,16600)
```

### Turn 727 · 04:10:20

I’ll continue down the main street past the shops.
```python
for i in range(3):
    r=go(31290,16800)
    if r["outcome"]!="approaching motion": break
```

> That meal was a delight!  

### Turn 728 · 04:10:34

I’ll ride farther south to the intersection by the Pokémon Center.
```python
go(31300,20000)
```

> That meal was a delight!  

### Turn 729 · 04:10:45

I’ll turn back northwest toward the red roof on the left.
```python
go(29600,18500)
```

> That meal was a delight!  

### Turn 730 · 04:10:57

I’ll dismount, line up with the doors, and enter the Center.
```python
press("PLUS")
go(29990,17460)
stick(0,1,52)
wait(65)
```

### Turn 731 · 04:11:46

I’ll line up with the Pokémon Center doors and head inside to restock for Kabu.  
```python
print(screen().get("candidates"))
go(29750,17450)
stick(0,1,42)
wait(55)
```

### Turn 732 · 04:11:59

I’ll move a little right and walk through the center of the doorway.  
```python
go(29900,17505)
stick(0,1,44)
wait(65)
print(screen().get("candidates"))
```

### Turn 733 · 04:12:10

I’ll approach the left clerk at the blue counter and open the shop.  
```python
go(1510,665,True)
advance()
```

### Turn 734 · 04:12:20

I’ll face the clerk diagonally and ask to buy supplies.  
```python
stick(1,1,6)
press("A")
advance()
if any("buy" in str(t).lower() for t in screen().get("text",[])):
    pick("I'm here to buy")
```

> Welcome to the Poké Mart!  
> May I help you?  

### Turn 735 · 04:12:29

I’ll select Super Potions and set the purchase quantity to ten.  
```python
press("A")
s=wait(25)
if "Super Potion" in str(s):
    r=pick("Super Potion")
    if r["outcome"] not in ("inspect","refused") and "Super Potion" in str(r):
        press("RIGHT")
        press("DOWN")
```

> Welcome to the Poké Mart!  
> May I help you?  
> A device for catching wild Pokémon. It’s thrown like a ball at a Pokémon, comfortably encapsulating its target.  

### Turn 736 · 04:12:38

I’ll move down three rows and confirm the ten Super Potions for ₽7,000.  
```python
for b in ["DOWN"]*3+["A","RIGHT","DOWN","A"]:
    press(b)
s=wait(20)
if "7,000" in str(s):
    pick("Yes")
    advance()
```

> A good, high-performance Poké Ball that provides a higher success rate for catching Pokémon than a standard Poké Ball.  
> A spray-type medicine for treating wounds. It can be used to restore 20 HP to a single Pokémon.  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> So how many Super Potions?  
> So you want 10 Super Potions?  
> It’ll be 7,000. All right?  
> Then here you are.  
> Thank you for your business!  

### Turn 737 · 04:12:53

I’ll check the second clerk’s stock for battle items that could help Dash set up safely.  
```python
for _ in range(5):
    if not screen().get("text"): break
    press("B")
wait(15)
stick(1,-0.35,21)
stick(0,1,9)
press("A")
advance()
if "I’m here to buy" in str(screen()):
    pick("I’m here to buy")
    wait(15)
```

> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> Then here you are.  
> Thank you for your business!  
> Is there anything else I can do for you?  
> Welcome to the Poké Mart!  
> May I help you?  
> A remedial Poké Ball that restores the HP of a Pokémon caught with it and eliminates any status conditions.  

### Turn 738 · 04:13:14

I’ll buy three X Sp. Def and four X Defense, then leave for the stadium.  
```python
for steps,n in [(1,3),(2,4)]:
    for b in ["UP"]*steps+["A"]+["UP"]*(n-1)+["A"]:
        press(b)
    s=wait(10)
    if str(n*2)+",000" not in str(s): break
    pick("Yes")
    press("B")
else:
    for _ in range(3): press("B")
    go(1040,1320)
    stick(0,-1,30)
    wait(55)
```

> A remedial Poké Ball that restores the HP of a Pokémon caught with it and eliminates any status conditions.  
> An item that sharply boosts the Sp. Def stat of a Pokémon during a battle. It wears off once the Pokémon is withdrawn.  
> So how many X Sp. Defs?  
> So you want 3 X Sp. Defs?  
> It’ll be 6,000. All right?  
> Then here you are.  
> Thank you for your business!  
> An item that sharply boosts the Sp. Atk stat of a Pokémon during a battle. It wears off once the Pokémon is withdrawn.  
> An item that sharply boosts the Defense stat of a Pokémon during a battle. It wears off once the Pokémon is withdrawn.  
> So how many X Defenses?  
> So you want 4 X Defenses?  
> It’ll be 8,000. All right?  
> Is there anything else I can do for you?  

### Turn 739 · 04:13:49

I’ll bike east to the main street and ride north to the stadium lift.  
```python
press("PLUS")
go(31300,17750)
pad([[6,[0,1]], [100,[0,1],"B"]])
if screen()["pos"][2]>9900: go(31300,9780)
stick(0,1,43)
wait(125)
```

### Turn 740 · 04:14:18

I’ll steer left around Onix and the pedestrians, then line up with the lift.  
```python
go(30850,13950)
go(31300,9700)
if screen()["pos"][2]<10300:
    stick(0,1,46)
    wait(120)
```

### Turn 741 · 04:14:28

I’ll dismount and back away from Onix before cutting around the group on foot.  
```python
press("PLUS")
stick(-0.35,-1,20)
stick(-1,0,40)
go(31300,9700)
if screen()["pos"][2]<10300:
    stick(0,1,48)
    wait(115)
```

### Turn 742 · 04:14:40

I’ll go around Onix’s right side instead, using the gap beside the pillar.  
```python
pad([[21,[0.6,-1]],[22,[1,0]],[55,[0,1]]])
s=screen()
if s["pos"][2]<13500:
    go(31300,9700)
    stick(0,1,50)
    wait(115)
```

### Turn 743 · 04:14:48

I’ll cross the street south of the group and take the clear western lane north.  
```python
walk_path([[32250,14400],[30920,14400],[30920,12800],[31300,9700]])
if screen()["pos"][2]<10300:
    stick(0,1,50)
    wait(115)
```

### Turn 744 · 04:15:12

I’ll enter Motostoke Stadium and speak to the Gym receptionist.  
```python
stick(0,1,151)
s=wait(50)
if s["pos"][0]<5000:
    go(2400,1050,True)
    advance()
```

### Turn 745 · 04:15:24

I’ll walk straight up to reception and register for the Fire Gym mission.  
```python
stick(0,1,146)
press("A")
advance()
s=screen()
if "Yes" in str(s.get("cursor")):
    pick("Yes")
    scene()
```

> That’s a welcome sight!  
> Leader Kabu has made his Gym mission so hard...  
> But I’ll be happy to get you registered at once!  

### Turn 746 · 04:15:36

I’ll confirm I’m ready and listen to the mission rules.  
```python
press("A")
scene()
```

> But I’ll be happy to get you registered at once!  
> Leader Kabu has made his Gym mission so hard...  
> you to change into your uniform first...  
> different than others you’ve faced. In you go!  

### Turn 747 · 04:16:00

I’ll follow the Gym guide’s introduction and check where the wild Pokémon are stationed.  
```python
scene()
```

> The Gym mission for the Fire Gym is this!  
> Catching Pokémon to earn the most points!  
> Earn five points to clear the Gym mission!  
> or two points for catching a Pokémon.  
> But you won’t be alone in this competition.  
> Other Trainers will be joining you in your battles!  
> and try to take the best action to rack up points!  
> Gym mission start!  

### Turn 748 · 04:16:32

I’ll head into the right-hand grass with Dash leading and try to catch Litwick for our one Gym encounter.  
```python
go(2820,2240)
if not screen().get("text"): 
    stick(0,-1,24)
battle_wait()
```

### Turn 749 · 04:16:41

I’ll move northwest back into the grass and look for Litwick near the trainer.  
```python
go(2480,2120)
wait(35)
battle_wait()
```

### Turn 750 · 04:16:51

I’ll take the visible Vulpix on the left as our Gym encounter and throw a Great Ball before the other trainer can knock it out.  
```python
pad([[17,[0,1]],[30,[-1,-0.38]]])
s=wait(60)
r=battle_wait()
if "Fight" in str(r.get("state",{}).get("text")):
    use_item("Great Ball",None)
```

> You encountered a wild Vulpix!  
> Gym Trainer Darren sent out Rolycoly!  
> A spray-type medicine for treating wounds. It can be used to restore 20 HP to a single Pokémon.  
> A device for catching wild Pokémon. It’s thrown like a ball at a Pokémon, comfortably encapsulating its target.  
> A good, high-performance Poké Ball that provides a higher success rate for catching Pokémon than a standard Poké Ball.  
> You used a Great Ball.  
> Vulpix was caught!  
> Your Pokémon gained Exp. Points!  
> Dash grew to Lv. 28!  
> While young, it has six gorgeous tails. When it grows, several new tails are sprouted.  

### Turn 751 · 04:17:50

I’ll nickname Vulpix “Maple” and send her to the Box as a reserve.  
```python
press("A")
s=wait(35)
if "Yes" in str(s.get("cursor")):
    pick("Yes")
    wait(35)
    type_name("Maple")
    s=wait(45)
    for t,x,y in s.get("text",[]):
        if "Send" in t and "Box" in t:
            pick(t)
            scene()
            break
```

> While young, it has six gorgeous tails. When it grows, several new tails are sprouted.  
> Where do you want to send Maple to?  

### Turn 752 · 04:18:09

I’ll send Maple to a Box and check the mission board for our first two points.  
```python
pick("Send to a Box")
scene()
```

> Where do you want to send Maple to?  
> Maple has been sent to a Box!  
> Challenger Ace claims 2 points!  

### Turn 753 · 04:18:28

I’ll put Tide in front for the remaining knockouts and head across to the right-hand grass.  
```python
swap("Dash","Tide")
go(1900,2090)
go(2500,2140)
wait(35)
battle_wait()
```

> Challenge the next Gym by heading to Motostoke Stadium!  
> Which Pokémon do you want to swap with?  
> You encountered a wild Sizzlipede!  
> Gym Trainer Elle sent out Salandit!  

### Turn 754 · 04:19:07

I’ll use Ancient Power to exploit Sizzlipede’s quadruple Rock weakness.  
```python
move("Ancient Power")
```

### Turn 755 · 04:19:15

I’ll confirm Sizzlipede as the target and check how much damage Tide takes.  
```python
press("A")
battle_wait()
```

> Salandit used Fake Out!  
> The wild Sizzlipede used Bite!  
> Tide flinched and couldn’t move!  

### Turn 756 · 04:19:31

Now that Salandit’s Fake Out can’t flinch Tide again, I’ll retry Ancient Power.  
```python
move("Ancient Power")
```

### Turn 757 · 04:19:39

I’ll target Sizzlipede and see whether Ancient Power earns the third point.  
```python
press("A")
r=battle_wait()
if r.get("outcome")=="commands" and r["state"].get("hp_bar_percent",{}).get("own",0)>75:
    move("Ancient Power")
```

> Salandit used Sand Attack!  
> Tide’s accuracy fell!  
> The wild Sizzlipede used Bug Bite!  
> Tide used Ancient Power!  
> It’s super effective!  

### Turn 758 · 04:20:03

I’ll switch to Dash, who resists Bug Bite and can finish Sizzlipede with Quick Attack.  
```python
press("DOWN")
press("A")
wait(20)
for _ in range(2): press("UP")
s=press("A")
if "Swap Pokémon" in str(s.get("cursor")):
    pick("Swap Pokémon")
    r=battle_wait()
    if r.get("outcome")=="commands": move("Quick Attack")
```

> Items held by the Pokémon are stuck fast and cannot be removed by other Pokémon.  
> The Pokémon may pick up the item an opposing Pokémon used during a battle. It may pick up items outside of battle, too.  
> Powers up Fire-type moves when the Pokémon’s HP is low.  
> Tide, come back!  
> Salandit used Will-O-Wisp!  
> The wild Sizzlipede used Bug Bite!  
> It’s not very effective...  

### Turn 759 · 04:20:40

I’ll finish Sizzlipede with Quick Attack and heal Tide once we’re back in the field.  
```python
press("A")
r=battle_wait()
if r.get("outcome")!="commands":
    scene()
    if screen().get("pos",[0])[0]>1000 and not screen().get("text"):
        use_item("Super Potion","Tide")
```

> Dash used Quick Attack!  
> The wild Sizzlipede fainted!  
> Your Pokémon gained Exp. Points!  
> Riff grew to Lv. 23!  
> replaced with Rest?  

### Turn 760 · 04:21:08

I’ll keep Riff’s current moves and restore Tide’s HP for Litwick.  
```python
pick("Keep old moves")
battle_wait()
scene()
if screen()["pos"][0]>1000 and not screen().get("text"):
    use_item("Super Potion","Tide")
```

> Challenger Ace claims 1 point!  
> Challenge the next Gym by heading to Motostoke Stadium!  
> The user gets revenge for a fainted ally. If an ally fainted in the previous turn, this move’s power is increased.  
> A compact device that automatically collects and records advice when a Trainer is out on an adventure.  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> Which Pokémon will you use it on?  

### Turn 761 · 04:21:56

I’ll approach the rear grass from the right and use Water Pulse against Litwick.  
```python
walk_path([[2220,1910],[2290,1500],[1920,1300]],80,True)
wait(40)
r=battle_wait()
if r.get("outcome")=="commands" and "Litwick" in str(r):
    move("Water Pulse")
```

### Turn 762 · 04:22:06

I’ll step right toward the blue flame in the grass and attack Litwick with Water Pulse.  
```python
stick(1,0.24,15)
wait(55)
r=battle_wait()
if r.get("outcome")=="commands":
    move("Water Pulse")
```

> You encountered a wild Litwick!  
> Gym Trainer Chaka sent out Sizzlipede!  

### Turn 763 · 04:22:28

I’ll confirm Litwick as the target and watch for any interference from Chaka’s Sizzlipede.  
```python
press("A")
r=battle_wait()
if r.get("outcome")=="commands" and r["state"].get("hp_bar_percent",{}).get("own",0)>=95:
    move("Water Pulse")
```

> Sizzlipede used Fire Spin!  
> The power of the wild Litwick’s Fire-type moves rose!  
> Tide used Water Pulse!  
> It’s super effective!  
> The wild Litwick used Hex!  

### Turn 764 · 04:22:56

Tide moved before Litwick last turn, so I’ll use Water Pulse again to finish it before another Hex.  
```python
move("Water Pulse")
```

### Turn 765 · 04:23:05

I’ll confirm Water Pulse on Litwick for the fourth point.  
```python
press("A")
r=battle_wait()
if r.get("outcome")=="field":
    scene()
```

> Sizzlipede used Wrap!  
> Tide was wrapped by Sizzlipede!  
> Tide used Water Pulse!  
> It’s super effective!  
> The wild Litwick fainted!  
> Your Pokémon gained Exp. Points!  
> himself four points! Just one more to victory!  

### Turn 766 · 04:23:41

I’ll heal Tide and head back to the left grass to look for another Vulpix for the last point.  
```python
use_item("Super Potion","Tide")
walk_path([[1530,1430],[1470,1830],[1320,2240]],85,True)
wait(40)
r=battle_wait()
if r.get("outcome")=="commands" and "Vulpix" in str(r):
    move("Water Pulse")
```

> Challenge the next Gym by heading to Motostoke Stadium!  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> Which Pokémon will you use it on?  

### Turn 767 · 04:24:10

I’ll go around the cones and check the far end of the left grass for a respawn.  
```python
pad([[22,[0.3,-1]],[24,[-1,-0.43]]])
wait(45)
r=battle_wait()
if r.get("outcome")=="commands":
    move("Water Pulse")
```

> You encountered a wild Vulpix!  
> Gym Trainer Darren sent out Rolycoly!  

### Turn 768 · 04:24:30

I’ll target Vulpix and repeat Water Pulse if Tide stays healthy.  
```python
press("A")
r=battle_wait()
if r.get("outcome")=="commands" and r["state"].get("hp_bar_percent",{}).get("own",0)>65:
    move("Water Pulse")
```

> The wild Vulpix used Confuse Ray!  

### Turn 769 · 04:24:45

I’ll see who was confused and use Water Pulse again if Tide has enough HP.  
```python
r=battle_wait()
if r.get("outcome")=="quiet": r=battle_wait()
if r.get("outcome")=="commands" and r["state"].get("hp_bar_percent",{}).get("own",0)>65:
    move("Water Pulse")
```

> Tide became confused!  
> Tide is confused!  
> Tide used Water Pulse!  
> It’s super effective!  
> A critical hit!  
> The wild Vulpix fainted!  
> Your Pokémon gained Exp. Points!  

### Turn 770 · 04:25:10

With five points secured, I’ll put Dash back in front and top off his HP for Kabu.  
```python
scene()
if screen().get("pos",[0])[0]>0 and not screen().get("text"):
    r=swap("Tide","Dash")
    if r.get("outcome")=="done" and any(p["name"]=="Dash" and p["hp"]<p["max_hp"] for p in r["party"]):
        use_item("Potion","Dash")
```

> Congratulations on another mission cleared!  
> Clearing Leader Kabu’s Gym mission like that...  
> You’re positively on fire!  
> Fire Gym! On you go, Challenger!  
> Challenge the next Gym by heading to Motostoke Stadium!  

### Turn 771 · 04:25:34

I’ll switch Dash into the lead manually, then use a Potion if he still needs one.  
```python
press("LEFT")
press("A")
s=wait(20)
if "Tide" in str(s.get("cursor")):
    press("Y")
    press("UP")
    s=press("UP")
    if "Dash" in str(s.get("cursor")):
        press("A")
        wait(30)
        press("B")
        wait(15)
        press("B")
        wait(20)
        use_item("Potion","Dash")
```

> Challenge the next Gym by heading to Motostoke Stadium!  
> There’s a thunderstorm somewhere in the Wild Area!  
> Which Pokémon do you want to swap with?  

### Turn 772 · 04:25:45

I’ll confirm the swap, heal Dash’s missing nine HP, and walk north to meet Kabu.  
```python
press("A")
wait(32)
press("B")
wait(15)
press("B")
wait(18)
r=use_item("Potion","Dash")
if r.get("outcome")=="done":
    stick(0,1,135)
    scene()
```

> Which Pokémon do you want to swap with?  
> Challenge the next Gym by heading to Motostoke Stadium!  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> A medicine that can be used to revive a single Pokémon that has fainted. It also restores half of the Pokémon’s max HP.  
> A spray-type medicine for treating wounds. It can be used to restore 20 HP to a single Pokémon.  
> Which Pokémon will you use it on?  

### Turn 773 · 04:26:24

I’ll follow Kabu onto the pitch and start boosting Dash’s Attack against Ninetales.  
```python
for _ in range(4):
    r=scene()
    s=r["state"]
    if "Fight" in str(s.get("cursor")) or s.get("cursor"): break
if "Fight" in str(s.get("cursor")) and "Ninetales" in str(s):
    use_item("X Attack","Dash")
```

> Water types, too.  
> That’s quite an accomplishment!  
> able to unleash their true potential.  

### Turn 774 · 04:27:08

I’ll use the first X Attack while Dash resists Ninetales’s Fire moves and can’t be burned.  
```python
r=battle_wait()
if r.get("outcome")=="quiet": r=battle_wait()
if r.get("outcome")=="commands":
    use_item("X Attack","Dash")
```

> You are challenged by Gym Leader Kabu!  
> Gym Leader Kabu sent out Ninetales!  
> I know you can do it!  
> A spray-type medicine for treating wounds. It can be used to restore 20 HP to a single Pokémon.  
> A device for catching wild Pokémon. It’s thrown like a ball at a Pokémon, comfortably encapsulating its target.  
> An item that sharply boosts the Attack stat of a Pokémon during a battle. It wears off once the Pokémon is withdrawn.  
> You used an X Attack.  
> Dash’s Attack rose sharply!  
> The opposing Ninetales used Quick Attack!  

### Turn 775 · 04:27:53

I’ll use X Defense to soften Quick Attack now and Centiskorch’s physical attacks later.  
```python
use_item("X Defense",None)
``` overformatting?

> An item that sharply boosts the Attack stat of a Pokémon during a battle. It wears off once the Pokémon is withdrawn.  
> An item that sharply boosts the Sp. Atk stat of a Pokémon during a battle. It wears off once the Pokémon is withdrawn.  
> An item that sharply boosts the Sp. Def stat of a Pokémon during a battle. It wears off once the Pokémon is withdrawn.  
> An item that sharply boosts the Defense stat of a Pokémon during a battle. It wears off once the Pokémon is withdrawn.  
> You used an X Defense.  
> Dash’s Defense rose sharply!  
> The opposing Ninetales used Quick Attack!  
> A critical hit!  

### Turn 776 · 04:28:19

I’ll use a second X Attack to bring Dash to +4, then check his HP before the final boost.  
```python
use_item("X Attack",None)
```

> An item that sharply boosts the Defense stat of a Pokémon during a battle. It wears off once the Pokémon is withdrawn.  
> An item that sharply boosts the Sp. Def stat of a Pokémon during a battle. It wears off once the Pokémon is withdrawn.  
> An item that sharply boosts the Sp. Atk stat of a Pokémon during a battle. It wears off once the Pokémon is withdrawn.  
> An item that sharply boosts the Attack stat of a Pokémon during a battle. It wears off once the Pokémon is withdrawn.  
> You used an X Attack.  
> Dash’s Attack rose sharply!  
> The opposing Ninetales used Ember!  
> It’s not very effective...  

### Turn 777 · 04:28:44

I’ll use the third X Attack to maximize Dash’s Attack before healing and Dynamaxing.  
```python
use_item("X Attack",None)
```

> An item that sharply boosts the Attack stat of a Pokémon during a battle. It wears off once the Pokémon is withdrawn.  
> You used an X Attack.  
> Dash’s Attack rose sharply!  
> The opposing Ninetales used Ember!  
> It’s not very effective...  

### Turn 778 · 04:29:06

I’ll restore Dash to full HP with a Super Potion before starting the Dynamax sweep.  
```python
use_item("Super Potion","Dash")
```

> An item that sharply boosts the Attack stat of a Pokémon during a battle. It wears off once the Pokémon is withdrawn.  
> A Berry to be consumed by Pokémon. If a Pokémon holds one, it can recover from paralysis on its own in battle.  
> A spray-type medicine for treating wounds. It can be used to restore 20 HP to a single Pokémon.  
> A medicine that can be used to revive a single Pokémon that has fainted. It also restores half of the Pokémon’s max HP.  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> Which Pokémon will you use it on?  
> You used a Super Potion.  
> Dash had its HP restored.  
> The opposing Ninetales used Ember!  
> It’s not very effective...  

### Turn 779 · 04:29:39

I’ll Dynamax Dash and use Max Strike to take out Ninetales.  
```python
max_move("Quick Attack")
```

### Turn 780 · 04:30:08

I’ll watch Max Strike resolve and keep Dash in against Arcanine.  
```python
for i in range(6):
    r=battle_wait()
    if r.get("outcome")!="quiet": break
s=r["state"]
if "Arcanine" in str(s) and "switch" in str(s).lower():
    if s.get("next_page"): press("A")
    press("B")
    r=battle_wait()
if r.get("outcome")=="commands" and "Arcanine" in str(r["state"]):
    max_move("Quick Attack",4)
```

> Dash used Max Strike!  
> The opposing Ninetales fainted!  
> Your Pokémon gained Exp. Points!  
> Spark grew to Lv. 24!  
> Echo grew to Lv. 25!  
> Tide grew to Lv. 24!  
> Gym Leader Kabu is about to send out Arcanine.  

### Turn 781 · 04:30:57

I’ll decline the switch and use Max Strike again despite Arcanine’s Intimidate.  
```python
press("A")
press("B")
r=battle_wait()
if r.get("outcome")=="quiet": r=battle_wait()
if r.get("outcome")=="commands": max_move("Quick Attack",4)
```

> Will you switch your Pokémon?  
> Gym Leader Kabu sent out Arcanine!  
> Dash’s Attack fell!  
> The opposing Arcanine used Bite!  
> Dash used Max Strike!  
> The opposing Arcanine fainted!  
> Your Pokémon gained Exp. Points!  
> Dash grew to Lv. 29!  
> Oak grew to Lv. 26!  
> Gym Leader Kabu is about to send out Centiskorch.  

### Turn 782 · 04:31:55

I’ll keep Dash in and use his final Max Strike against Gigantamax Centiskorch.  
```python
press("A")
press("B")
for i in range(4):
    r=battle_wait()
    if r.get("outcome")!="quiet": break
if r.get("outcome")=="commands":
    max_move("Quick Attack",4)
```

> Gym Leader Kabu is about to send out Centiskorch.  
> Will you switch your Pokémon?  
> Light that fire and get your mind moving, Kabu!  
> There still must be a path to victory!  
> Gym Leader Kabu sent out Centiskorch!  
> your size and your form!  

### Turn 783 · 04:32:34

I’ll check Centiskorch’s remaining HP after Max Strike and finish it with Quick Attack if it’s in range.  
```python
for i in range(8):
    r=battle_wait()
    if r.get("outcome")!="quiet": break
h=r["state"].get("hp_bar_percent",{})
if r.get("outcome")=="commands" and h.get("opponent",100)<24:
    move("Quick Attack")
```

> Dash used Max Strike!  
> The opposing Centiskorch’s Speed fell!  
> aim to go higher. You understand, don’t you?  
> The opposing Centiskorch used G-Max Centiferno!  
> It’s not very effective...  
> Dash is hurt by Fire Spin!  

### Turn 784 · 04:33:27

Quick Attack might fall just short, so I’ll use a Super Potion to protect Dash against a critical hit and Fire Spin damage.  
```python
use_item("Super Potion","Dash")
```

> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> Which Pokémon will you use it on?  
> You used a Super Potion.  
> Dash had its HP restored.  
> The opposing Centiskorch used G-Max Centiferno!  
> It’s not very effective...  
> Dash is hurt by Fire Spin!  

### Turn 785 · 04:34:01

I’ll use another Super Potion to outlast Centiskorch’s final Gigantamax turn, then finish it at normal size.  
```python
use_item("Super Potion","Dash")
```

> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> Which Pokémon will you use it on?  
> You used a Super Potion.  
> Dash had its HP restored.  
> The opposing Centiskorch used G-Max Centiferno!  
> It’s not very effective...  
> Dash is hurt by Fire Spin!  

### Turn 786 · 04:34:36

I’ll use Dash’s boosted Quick Attack to finish Centiskorch and secure the Fire Badge.  
```python
move("Quick Attack")
```

> Dash used Quick Attack!  
> The opposing Centiskorch fainted!  
> Your Pokémon gained Exp. Points!  
> Riff grew to Lv. 24!  
> You defeated Gym Leader Kabu!  
> surprise that you won!  
> You got 4,320 for winning!  

**Fire Badge**

