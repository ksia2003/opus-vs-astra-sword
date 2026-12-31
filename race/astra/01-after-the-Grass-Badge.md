# GPT-6.3 Astra: after the Grass Badge

### Turn 472 · 02:43:43

I’ll accept the Grass Badge from Milo after Dash’s two-hit sweep.  
```python
scene()
```

> battle for you!  
> with your very own Grass Badge!  

### Turn 473 · 02:44:03

I’ll finish the badge ceremony and collect the Gym rewards.  
```python
press("A")
scene()
```

> You can now catch Pokémon of up to Lv. 25!  
> order to complete the Gym Challenge.  
> defeat every Gym Leader!  
> congratulations on defeating Gym Leader Milo!  

### Turn 474 · 02:44:18

I’ll accept Magical Leaf and the Grass Uniform, then hear where to go next.  
```python
press("A")
scene()
```

> The user scatters curious leaves that chase the target. This attack never misses.  
> Here, you can have Milo’s uniform to go with it!  
> It’s a replica, of course.  

### Turn 475 · 02:44:26

I’ll finish the uniform handoff and advance the remaining stadium dialogue.  
```python
scene()
```

> Here, you can have Milo’s uniform to go with it!  
> It’s a replica, of course.  
> Some advice for you, Ace.  
> head to the Wild Area.  
> they make powerful allies if you succeed!  

### Strategy time · 02:45:17

We reached the Grass Badge first with no losses, but our 26-minute lead is worth less than one faint. I’ll prioritize getting Oak ready for Nessa while keeping Dash as our reliable lead against trainers.  
```python
plan_write("Grass Badge earned first, no losses. Objective: Hulbury Water Badge via Route 5. Continue stadium dialogue if needed, exit south, head south uphill to Turffield crossroads, east to Pokémon Center then Route 5. Turffield Center left counter free move reminder: teach Oak (Shiftry) Leaf Blade if offered, replacing Harden, and strong physical Dark STAB (Night Slash/Sucker Punch if available) over Astonish. Check reminder list for other useful moves; NEVER select Explosion. Keep Growth for setup if possible. Buy 8-12 Super Potions, some Antidotes, Paralyze Heals, Awakenings or Full Heals if available; no Revives. Heal free. Money ~41k, 12 X Attacks, 2 Potions, 16 Poké Balls, 1 Sitrus, 2 Dynamax Candies. Fast text, Switch style, Skip Movies ON, Battle Effects must stay ON. Autosave ON. No level caps.\nTeam healthy: Dash Raboot 22, Charcoal, ATK48 DEF35 SPD47, Flame Charge (slot 2), Double Kick, Ember, Quick Attack. Oak Shiftry 17 Chlorophyll 61/40/27/35/29/37 Harden Razor Leaf Astonish Growth, evolved via Turffield Leaf Stone. Spark Yamper 15, evolves 25; Echo Riolu 19 Inner Focus friendship daytime to Lucario (TR Aura Sphere in bag); Hazel Skwovet 16 Cheek Pouch; Riff Zigzagoon 17. Box Flint Roggenrola and Vesper Nickit. No deaths. Get Oak XP: aim Lv22-24 by Nessa via safe Route 5 battles, especially waters, Gym trainers, perhaps candy. Give Sitrus Berry to Oak for Nessa. Protect from Flying/Fighting/Fairy/Poison and especially Bug (4x). Spark backup. First Route 5 double battle reporters Klink and Helioptile: Dash Flame Charge Klink, Echo Fighting attack Helioptile if has one (check), or Oak as second. Route 5 first nondupe catch if helpful, nickname all. Free Toxel gift at nursery. Team Yell before bridge, obtain bike PLUS, Hop on bridge has Wooloo, Corvisquire, Thwackey (we chose Scorbunny); Dash sweep Flame Charge with X Attack as needed. Don't expose Oak to Corvisquire. No optional time sinks unless needed for safety. Hulbury meet chairman Rose, find Nessa near lighthouse, heal Center and Gym. Water Gym switch puzzle first red then yellow then red, work toward top left and blue, then central stairs. Watch for Bug coverage on Gym trainer Wimpod etc. Nessa Lv22 Goldeen, 23 Arrokuda, 24 Drednaw. Check moves via own knowledge; beware confusion, flinch, crits. Well leveled Oak with Leaf Blade and Dynamax should crush water team, Drednaw 4x weak to Grass. Consider X Attack or X Speed if necessary but immediate Max Overgrowth often ideal to sweep in three turns, boosted by Grassy Terrain. Dynamax via max_move('Leaf Blade'), then use slot returned e.g. max_move('Leaf Blade',1). If move result quiet, repeat battle_wait until decision. On switch announcement press A then B then battle_wait to stay. Guard Nuzlocke lives above speed. Race record includes real thinking plus in-command game time and hour per death; concise actions, chain commands. At badge record 04:55:59, rival still Turffield Stadium 05:24:41. Keep momentum.")
say("First badge, clean sweep. Good luck out there, Opus—we’ve got a long race ahead!")
```

### Turn 476 · 02:45:23

I’ll exit the stadium and head uphill to Turffield’s Pokémon Center.  
```python
stick(0,-1,95)
wait(55)
if screen()["pos"][0]>8000:
    go(9700,8260)
```

> You could say Milo raised all the Trainers here!  

### Turn 477 · 02:45:39

I’ll turn east and line up with the Pokémon Center doors.  
```python
stick(1,0,57)
```

### Turn 478 · 02:45:47

I’ll step left, enter the Center, and locate the move reminder.  
```python
pad([[15,[-1,0]],[32,[0,1]]])
wait(60)
```

### Turn 479 · 02:45:58

I’ll approach the man at the left counter and ask about remembering moves.  
```python
pad([[22,[-0.63,1]],[24,[-1,0.32]]])
press("A")
advance()
```

> Got some Pokémon questions?  
> Feel free to ask away.  

### Turn 480 · 02:46:07

I’ll select Oak and check which moves she can remember as a Shiftry.  
```python
pick("Remember a move")
advance()
wait(35)
pick("Oak")
wait(30)
advance()
```

> Got some Pokémon questions?  
> Feel free to ask away.  
> where they are now.  

### Turn 481 · 02:46:21

I’ll move left into the party column and down to Oak’s slot.  
```python
press("LEFT")
for i in range(4):
    press("DOWN")
press("A")
wait(30)
advance()
```

> What do you want to do with Oak?  

### Turn 482 · 02:46:37

I’ll confirm Oak and look for Leaf Blade on her move list.  
```python
press("A")
wait(50)
advance()
wait(25)
```

> What do you want to do with Oak?  
> Which move should it remember?  
> The user attacks its target by encircling it in sharp leaves. This attack may also lower the target’s accuracy.  

### Turn 483 · 02:46:48

I’ll wrap to the bottom of the move list and check for Leaf Blade and Dark-type attacks.  
```python
press("UP")
```

> The user attacks its target by encircling it in sharp leaves. This attack may also lower the target’s accuracy.  
> A nutrient-draining attack. The user’s HP is restored by half the damage taken by the target.  

### Turn 484 · 02:46:54

I’ll select Leaf Blade and start replacing Harden.  
```python
press("UP")
press("UP")
press("A")
wait(25)
advance()
```

> A nutrient-draining attack. The user’s HP is restored by half the damage taken by the target.  
> A physical attack in which the user charges and slams into the target with its whole body.  
> The user handles a sharp leaf like a sword and attacks by cutting its target. Critical hits land more easily.  
> the move Leaf Blade?  

### Turn 485 · 02:47:07

I’ll confirm Leaf Blade and choose Harden as the move to forget.  
```python
press("A")
wait(45)
advance()
if any(t[0]=="Forget an old move" for t in screen().get("text",[])):
    pick("Forget an old move")
    wait(40)
if (screen().get("cursor") or [""])[0]=="Harden":
    pick("Harden")
    wait(20)
    pick("Yes")
    scene()
```

> the move Leaf Blade?  
> The user handles a sharp leaf like a sword and attacks by cutting its target. Critical hits land more easily.  

### Turn 486 · 02:47:17

I’ll advance to Oak’s current moves and replace first-slot Harden with Leaf Blade.  
```python
press("A")
wait(40)
pick("Harden")
wait(20)
pick("Yes")
scene()
```

> The user handles a sharp leaf like a sword and attacks by cutting its target. Critical hits land more easily.  
> The user stiffens all the muscles in its body to raise its Defense stat.  
> and learn Leaf Blade?  
> Oak forgot Harden!  
> And it learned Leaf Blade instead!  
> remember some moves?  

### Turn 487 · 02:47:33

Leaf Blade is ready for Nessa, so I’ll finish here and cross to the Poké Mart for healing supplies.  
```python
pick("No")
scene()
stick(1,0,51)
press("A")
advance()
```

> remember some moves?  
> Well, come back anytime.  

### Turn 488 · 02:48:18

I’ll step up to the Poké Mart clerk and check the available healing supplies.  
```python
go(1370,987,talk=True)
advance()
```

> Welcome to the Poké Mart!  
> May I help you?  

### Turn 489 · 02:48:26

I’ll select Super Potions and set the quantity to eleven.  
```python
press("A")
wait(35)
pick("Super Potion")
press("RIGHT")
```

> Welcome to the Poké Mart!  
> May I help you?  
> A device for catching wild Pokémon. It’s thrown like a ball at a Pokémon, comfortably encapsulating its target.  
> A spray-type medicine for treating wounds. It can be used to restore 20 HP to a single Pokémon.  

### Turn 490 · 02:48:35

I’ll move down one row to Super Potion and confirm the bulk purchase.  
```python
press("DOWN")
press("A")
press("RIGHT")
press("A")
advance()
pick("Yes")
advance()
```

> A spray-type medicine for treating wounds. It can be used to restore 20 HP to a single Pokémon.  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> So how many Super Potions?  
> So you want 11 Super Potions?  
> It’ll be 7,700. All right?  
> Then here you are.  
> Thank you for your business!  

### Turn 491 · 02:48:45

I’ll buy three Antidotes, leave the shop, and put Oak beside Dash for the double battle.  
```python
press("B")
press("DOWN")
press("A")
press("UP")
press("UP")
press("A")
pick("Yes")
press("B")
press("B")
press("B")
scene()
swap("Hazel","Oak")
```

> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> Then here you are.  
> Thank you for your business!  
> A spray-type medicine for treating poisoning. It can be used to lift the effects of being poisoned from a single Pokémon.  
> So how many Antidotes?  
> So you want 3 Antidotes?  
> It’ll be 600. All right?  
> Make your way across Route 5 to reach Hulbury!  
> Which Pokémon do you want to swap with?  

### Turn 492 · 02:49:20

I’ll leave the Pokémon Center and follow the road east to Route 5.  
```python
approach(-1)
if screen().get("pos",[0])[0]<2000:
    stick(0,-1,24)
wait(45)
walk("east",6500)
```

### Turn 493 · 02:49:31

I’ll move off the doorstep and run east along the path.  
```python
pad([[16,[0.6,-1]],[175,[1,0]]])
walk("east",4900)
scene()
```

### Turn 494 · 02:49:46

I’ll continue east to the reporters and open with Dash’s Flame Charge.  
```python
walk("east",4600)
scene()
if any(t[0]=="Fight" for t in screen().get("text",[])):
    move("Flame Charge")
```

> a Pokémon battle, of course!  
> Good Pokémon and Trainers really shine on-camera!  
> You are challenged by Interviewers Gillian and Cam!  

### Turn 495 · 02:50:02

I’ll select Flame Charge for Dash and check the target positions.  
```python
battle_wait()
move("Flame Charge")
```

> You are challenged by Interviewers Gillian and Cam!  
> Reporter Gillian sent out Helioptile!  
> Cameraman Cam sent out Klink!  
> Go! Dash and Oak!  

### Turn 496 · 02:50:23

I’ll confirm Klink as Dash’s target and select Leaf Blade for Oak.  
```python
press("A")
move("Leaf Blade")
```

### Turn 497 · 02:50:31

I’ll aim Leaf Blade at Helioptile on the right and see how the turn plays out.  
```python
press("RIGHT")
press("A")
battle_wait()
```

> Dash used Flame Charge!  
> It’s super effective!  
> Dash’s Speed rose!  
> The opposing Klink fainted!  
> Your Pokémon gained Exp. Points!  
> Oak grew to Lv. 18!  
> Spark grew to Lv. 16!  
> Oak used Leaf Blade!  
> The opposing Helioptile fainted!  
> You defeated Interviewers Gillian and Cam!  
> what incredible potential!  
> I lost! Does that mean the interview is ruined?  
> You got 3,600 for winning!  

### Turn 498 · 02:51:31

With both opponents down and the team untouched, I’ll follow the main road east toward the bridge.  
```python
walk("east",5700)
```

### Turn 499 · 02:51:38

I’ll stay on the dirt road, clear of the grass, and continue toward Team Yell.  
```python
stick(1,0,180)
walk("east",4000)
scene()
```

> Oi! Just hand over that bike already!  
> We need it to cross this long bridge!  
> Gym Challengers! It’ll be a scream!  
> Rotom with you!  
> They’re trying to steal my bike!  
> I would be in your debt!  
> Oi, we’re not tryin’ to steal the bike!  
> Only borrow it!  
> Gym Challengers and make ’em all tired!  
> But I’m thinkin’ you deserve a special shout-out.  
> I’m gonna crush you in a battle!  

### Turn 500 · 02:52:03

I’ll use Double Kick against the grunt’s Dark-type lead.  
```python
battle_wait()
move("Double Kick")
```

> You are challenged by the Team Yell Grunt!  
> The Team Yell Grunt sent out Zigzagoon!  
> I know you can do it!  
> Dash used Double Kick!  
> It’s super effective!  
> The Pokémon was hit 1 time!  
> The opposing Zigzagoon fainted!  

### Turn 501 · 02:52:32

I’ll keep Dash in against Thievul and use Double Kick again.  
```python
s=battle_wait()["state"]
if "Thievul" in str(s.get("text")):
    if s.get("next_page"):
        press("A")
    press("B")
    battle_wait()
    move("Double Kick")
``` end="true"?>

> Your Pokémon gained Exp. Points!  
> The Team Yell Grunt is about to send out Thievul.  

### Turn 502 · 02:52:42

I’ll decline the switch and attack Thievul with Double Kick.  
```python
press("A")
press("B")
battle_wait()
move("Double Kick")
```

> The Team Yell Grunt is about to send out Thievul.  
> Will you switch your Pokémon?  
> The Team Yell Grunt sent out Thievul!  
> Dash used Double Kick!  
> It’s super effective!  
> The Pokémon was hit 2 times!  
> The opposing Thievul used Beat Up!  
> The Pokémon was hit 1 time!  

### Turn 503 · 02:53:15

I’ll finish Thievul with Quick Attack before it can move.  
```python
move("Quick Attack")
```

> Dash used Quick Attack!  
> The opposing Thievul fainted!  
> Your Pokémon gained Exp. Points!  
> Spark grew to Lv. 17!  
> You defeated the Team Yell Grunt!  
> You got 1,440 for winning!  

### Turn 504 · 02:53:52

I’ll face the second grunt and use Double Kick against Sableye’s teammate if possible, or Flame Charge against Sableye itself.  
```python
scene()
s=battle_wait()["state"]
if "Fight" in str(s.get("text")):
    move("Double Kick" if any(t[0] in ["Linoone","Zigzagoon","Thievul","Nickit"] for t in s["text"]) else "Flame Charge")
```

> You crushed my attempt to crush you.  
> Why you... I want that bike!  
> Don’t get in my way!  
> You are challenged by the Team Yell Grunt!  
> The Team Yell Grunt sent out Sableye!  
> I know you can do it!  
> Dash used Flame Charge!  
> Dash’s Speed rose!  
> The opposing Sableye used Scratch!  

### Turn 505 · 02:54:30

I’ll use Flame Charge again to finish Sableye.  
```python
move("Flame Charge")
```

> Dash used Flame Charge!  
> The opposing Sableye fainted!  
> Your Pokémon gained Exp. Points!  
> Dash grew to Lv. 23!  
> Oak grew to Lv. 19!  
> Echo grew to Lv. 20!  
> the move Rock Smash.  
> replaced with Rock Smash?  

### Turn 506 · 02:55:12

I’ll pass on Rock Smash and advance through the remaining level-ups.  
```python
pick("Keep old moves")
r=battle_wait()
if r.get("outcome")=="field":
    scene()
```

> replaced with Rock Smash?  
> Hazel grew to Lv. 17!  
> Riff grew to Lv. 18!  
> the move Pin Missile.  
> replaced with Pin Missile?  

### Turn 507 · 02:55:39

I’ll skip Pin Missile and collect the Rotom Bike from the man we helped.  
```python
pick("Keep old moves")
battle_wait()
scene()
``` lust 2048? remaining  token budget check.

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

### Turn 508 · 02:56:16

I’ll acknowledge his explanation, mount the bike, and boost east across the bridge toward Hop.  
```python
pick("I see")
scene()
press("PLUS")
pad([[15,[1,0]],[140,[1,0],"B"]])
scene()
```

> Come now—give it a shot!  
> Enjoy cycling together with Rotom to the fullest.  
> Chop, chop, come on now!  
> You and Rotom ride that bicycle together!  
> This bike can be combined with the Pokémon Rotom to use a turbo boost.  
> I’ll read the manual.  

### Turn 509 · 02:56:41

I’ll finish the bike tutorial and ride east to Hop.  
```python
scene()
press("PLUS")
pad([[21,[1,0]],[200,[1,0],"B"]])
scene()
```

> There you are, Ace!  
> I’m warning you, though...  
> have a battle—you and me!  

### Turn 510 · 02:56:57

I’ll challenge Hop and use an X Attack on Dash to set up a sweep.  
```python
stick(1,0,90)
scene()
battle_wait()
use_item("X Attack","Dash")
```

> who’ve earned ourselves a Grass Badge.  
> This is the perfect training!  
> You are challenged by Pokémon Trainer Hop!  
> Pokémon Trainer Hop sent out Wooloo!  
> I know you can do it!  
> A spray-type medicine for treating wounds. It can be used to restore 20 HP to a single Pokémon.  
> A device for catching wild Pokémon. It’s thrown like a ball at a Pokémon, comfortably encapsulating its target.  
> An item that sharply boosts the Attack stat of a Pokémon during a battle. It wears off once the Pokémon is withdrawn.  
> You used an X Attack.  
> Dash’s Attack rose sharply!  
> The opposing Wooloo used Double Kick!  
> The Pokémon was hit 2 times!  

### Turn 511 · 02:57:53

I’ll use boosted Flame Charge to knock out Wooloo and raise Dash’s Speed.  
```python
move("Flame Charge")
```

> Dash used Flame Charge!  
> Dash’s Speed rose!  
> The opposing Wooloo fainted!  
> Your Pokémon gained Exp. Points!  
> Pokémon Trainer Hop is about to send out Corvisquire.  

### Turn 512 · 02:58:20

I’ll keep Dash’s boosts and hit Corvisquire with Flame Charge.  
```python
press("A")
press("B")
battle_wait()
move("Flame Charge")
```

> Pokémon Trainer Hop is about to send out Corvisquire.  
> Will you switch your Pokémon?  
> Pokémon Trainer Hop sent out Corvisquire!  
> Your team is too nervous to eat Berries!  
> Dash used Flame Charge!  
> Dash’s Speed rose!  
> The opposing Corvisquire fainted!  
> Your Pokémon gained Exp. Points!  
> Spark grew to Lv. 18!  
> Pokémon Trainer Hop is about to send out Thwackey.  

### Turn 513 · 02:59:00

I’ll finish Hop’s team with a super-effective Flame Charge against Thwackey.  
```python
press("A")
press("B")
battle_wait()
move("Flame Charge")
```

> Pokémon Trainer Hop is about to send out Thwackey.  
> Will you switch your Pokémon?  
> Every one of my Pokémon is an ace!  
> This is no problem at all!  
> Pokémon Trainer Hop sent out Thwackey!  
> Dash used Flame Charge!  
> It’s super effective!  
> Should’ve known you’d mastered type matchups!  
> The opposing Thwackey fainted!  
> Your Pokémon gained Exp. Points!  
> Dash grew to Lv. 24!  
> the move Agility.  
> replaced with Agility?  

### Turn 514 · 02:59:48

Flame Charge already boosts Speed, so I’ll skip Agility and finish talking with Hop.  
```python
pick("Keep old moves")
battle_wait()
scene()
```

> Hazel grew to Lv. 18!  
> You defeated Pokémon Trainer Hop!  
> so how come you’re so much stronger?!  
> You got 1,680 for winning!  
> You’ve gotten strong, Ace.  
> Seems I’ve got to train even harder from now on.  

### Turn 515 · 03:00:29

I’ll get back on the bike and boost across the rest of the bridge.  
```python
press("PLUS")
pad([[18,[1,0]],[190,[1,0],"B"]])
```

### Turn 516 · 03:00:44

I’ll ride east along the road toward Hulbury, keeping away from the grass.  
```python
pad([[55,[1,0]],[120,[1,0.17],"B"]])
scene()
```

> Work to raise the good points of a Pokémon.  
> Don’t...don’t worry about its bad points.  
> You are challenged by Pokémon Breeder Denise!  

### Turn 517 · 03:00:57

I’ll open with Flame Charge against Denise’s lead unless it resists Fire.  
```python
s=battle_wait()["state"]
if any(t[0] in ["Cherubi","Woobat","Bounsweet","Steenee","Stufful","Cutiefly","Milcery","Minccino","Eldegoss"] for t in s.get("text",[])):
    move("Flame Charge")
```

> You are challenged by Pokémon Breeder Denise!  
> Pokémon Breeder Denise sent out Cherubi!  
> I know you can do it!  
> Dash used Flame Charge!  
> It’s super effective!  
> Dash’s Speed rose!  
> The opposing Cherubi fainted!  
> Your Pokémon gained Exp. Points!  
> Oak grew to Lv. 20!  
> Pokémon Breeder Denise is about to send out Woobat.  

### Turn 518 · 03:01:41

I’ll keep Dash in and use Flame Charge on the frail Woobat.  
```python
press("A")
press("B")
battle_wait()
move("Flame Charge")
```

> Pokémon Breeder Denise is about to send out Woobat.  
> Will you switch your Pokémon?  
> Pokémon Breeder Denise sent out Woobat!  
> Dash used Flame Charge!  
> Dash’s Speed rose!  
> The opposing Woobat used Air Cutter!  

### Turn 519 · 03:02:09

I’ll take out Woobat with Quick Attack.  
```python
move("Quick Attack")
```

> Pokémon Breeder Denise used a Potion!  
> The opposing Woobat had its HP restored.  
> Dash used Quick Attack!  

### Turn 520 · 03:02:33

Denise’s Potion barely kept Woobat up, so I’ll use Quick Attack again.  
```python
move("Quick Attack")
```

> Dash used Quick Attack!  
> The opposing Woobat fainted!  
> Your Pokémon gained Exp. Points!  
> Echo grew to Lv. 21!  
> Riff grew to Lv. 19!  
> You defeated Pokémon Breeder Denise!  
> bother me that much.  
> You got 1,824 for winning!  

### Turn 521 · 03:03:10

I’ll follow the bend northeast past the rocks, then turn east for Hulbury.  
```python
pad([[25,[0.45,1]],[46,[1,0.45]],[115,[1,0],"B"]])
scene()
```

### Turn 522 · 03:03:19

I’ll grab the item at my feet and steer around the breeder on the left.  
```python
press("A")
scene()
```

> An item that sharply boosts the Sp. Atk stat of a Pokémon during a battle. It wears off once the Pokémon is withdrawn.  

### Turn 523 · 03:03:27

I’ll back away from the rock and ride around the breeder toward the sign.  
```python
pad([[24,[-1,-0.23]],[32,[0,1]],[47,[1,0.53]],[92,[1,0],"B"]])
scene()
```

### Turn 524 · 03:03:36

I’ll ride behind the walking trainer and pass the sign into Hulbury.  
```python
pad([[27,[1,-0.04]],[16,[1,-0.62]],[170,[1,0],"B"]])
scene()
```

### Turn 525 · 03:03:47

I’ll move toward the middle of the road to clear the sign and continue east.  
```python
pad([[15,[0,-1]],[172,[1,0],"B"]])
scene()
```

> Keep this to yourself, but...  
> I’m having Pokémon help with my work.  
> You are challenged by Office Worker Gabrielle!  

### Turn 526 · 03:03:56

I’ll check Gabrielle’s lead and use Flame Charge if it’s the expected Croagunk.  
```python
s=battle_wait()["state"]
if "Croagunk" in str(s.get("text")):
    move("Flame Charge")
```

> You are challenged by Office Worker Gabrielle!  
> Office Worker Gabrielle sent out Croagunk!  
> I know you can do it!  
> Dash used Flame Charge!  
> The opposing Croagunk fainted!  
> Your Pokémon gained Exp. Points!  
> You defeated Office Worker Gabrielle!  
> Pokémon that can do my work.  
> You got 1,900 for winning!  

### Turn 527 · 03:04:31

I’ll steer below Gabrielle and boost east into town.  
```python
pad([[17,[0,-1]],[190,[1,0],"B"]])
scene()
```

> Make your way across Route 5 to reach Hulbury!  

### Turn 528 · 03:04:41

I’ll head east past the station to find Hulbury’s Pokémon Center and Chairman Rose.  
```python
walk("east",3700)
scene()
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
> all those years ago.  
> Will you be the one to win the Gym Challenge?  
> endorsed by the Champion.  
> Chairman. I won’t lose to anyone!  
> Anyway, I will be on my way now.  
> Ah, your name was...Ace, right?  
> We were just talking about you!  
> Ah! I just had a good idea, as I tend to do!  
> little better, after all!  
> Chairman, we should really be going...  
> seafood restaurant.  
> Win the Gym Badge and join him there at once.  
> Do not keep him waiting.  

### Turn 529 · 03:05:54

Since only Dash needs healing, I’ll use a Super Potion, put Oak in front for the Water Gym, and follow the road northeast.  
```python
use_item("Super Potion","Dash")
swap("Dash","Oak")
walk("northeast",2750)
```

> Continue your Gym Challenge by visiting Hulbury Stadium next!  
> An item to be held by a Pokémon. A Pokémon holding this peculiar stone is prevented from evolving.  
> Star-shaped rays are shot at opposing Pokémon. This attack never misses.  
> A compact device that automatically collects and records advice when a Trainer is out on an adventure.  
> A spray-type medicine for treating wounds. It can be used to restore 20 HP to a single Pokémon.  
> A medicine that can be used to revive a single Pokémon that has fainted. It also restores half of the Pokémon’s max HP.  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> Which Pokémon will you use it on?  
> Which Pokémon do you want to swap with?  

### Turn 530 · 03:06:47

I’ll follow the waterfront road north toward the stadium and look for the path to the lighthouse.  
```python
walk("north",3900)
```

### Turn 531 · 03:06:55

I took the uphill stairs, so I’ll double back to the lower road and follow it east.  
```python
walk_path([[7040,6900],[7270,7200],[9100,6470]])
```

### Turn 532 · 03:07:00

I’ll finish descending the stairs and turn right toward the stadium.  
```python
pad([[46,[0,-1]],[80,[1,0.45]]])
```

### Turn 533 · 03:07:10

I’ll pass the pedestrians on the inside of the bend and head east beyond the stadium.  
```python
pad([[20,[-0.25,1]],[160,[1,0.32]]])
```

### Turn 534 · 03:07:17

I’ll step down from the railing and take the eastbound road to the lighthouse.  
```python
pad([[24,[0,-1]],[170,[1,0]]])
```

### Turn 535 · 03:07:28

I’ll follow the road south around the cliff toward Nessa.  
```python
walk("south",3600)
```

### Turn 536 · 03:07:34

I’ll turn east along the dock and look for Nessa near the lighthouse.  
```python
go(16100,7750)
``` voluptuous16-12-2025?

### Turn 537 · 03:07:41

I’ll approach Nessa by the two Toxtricity statues and speak to her.  
```python
stick(0,1,16)
press("A")
scene()
```

> have protected the lighthouse.  

### Turn 538 · 03:07:49

Nessa is at the far-right railing, so I’ll go around the lighthouse steps to meet her there.  
```python
pad([[10,[0,-1]],[56,[1,0]]])
``` extended?

### Turn 539 · 03:07:56

I’ll turn toward Nessa at the edge of the pier and invite her back to the stadium.  
```python
stick(0,1,13)
press("A")
scene()
```

> You must be a Gym Challenger, right?  
> How did you know?  

### Turn 540 · 03:08:06

I’ll ask how she recognized me, then retrace the dock west to the stairs.  
```python
press("A")
scene()
if not screen().get("text"):
    go(12080,7940)
```

> How did you know?  
> You must be a Gym Challenger, right?  
> You’re one of the ones endorsed by Leon, right?  
> about you, so you should learn about me, too.  
> You got Nessa’s League Card!  
> You put the League Card in your album.  
> itching for a battle with you!  
> Just keep going, me. Just keep going and going.  

### Turn 541 · 03:08:29

I’ll climb the stairs, turn west, and head up the stadium entrance bridge.  
```python
walk_path([[11700,6580],[9850,6460],[9850,4000]])
```

### Turn 542 · 03:08:39

I’ll enter Hulbury Stadium and head to the Gym Challenge desk.  
```python
stick(0.55,1,32)
wait(65)
scene()
``` deliberation-time: 3.8 seconds, time to first token: 36.8 seconds, time remaining: 0.0

### Turn 543 · 03:08:54

Before starting the mission, I’ll open the Bag to give Oak a Sitrus Berry for extra protection.  
```python
press("X")
pick("BAG")
wait(35)
```

> Continue your Gym Challenge by visiting Hulbury Stadium next!  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  

### Turn 544 · 03:09:05

I’ll go to the Berries pocket and select the Sitrus Berry.  
```python
for i in range(3):
    s=press("RIGHT")
for i in range(5):
    if any(t[0]=="Sitrus Berry" and t[2]>810 for t in s.get("text",[])):
        press("A")
        pick("Give to a Pokémon")
        break
    if "Sitrus Berry" not in str(s.get("text")): break
    s=press("DOWN")
```

> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> A device for catching wild Pokémon. It’s thrown like a ball at a Pokémon, comfortably encapsulating its target.  
> An item that sharply boosts the Attack stat of a Pokémon during a battle. It wears off once the Pokémon is withdrawn.  
> A Berry to be consumed by Pokémon. If a Pokémon holds one, it can recover from paralysis on its own in battle.  
> A Berry to be consumed by Pokémon. If a Pokémon holds one, it can restore its own HP by 10 points during battle.  
> A Berry to be consumed by Pokémon. If a Pokémon holds one, it can restore its own HP by a small amount during battle.  
> Which Pokémon do you want to give this item to?  

### Turn 545 · 03:09:18

I’ll confirm Oak as the berry holder, close the menus, and talk to the attendant straight ahead.  
```python
press("A")
for i in range(4):
    if not press("B").get("text"): break
wait(25)
stick(0,1,115)
press("A")
scene()
```

> A Berry to be consumed by Pokémon. If a Pokémon holds one, it can restore its own HP by a small amount during battle.  
> Which Pokémon do you want to give this item to?  
> A Berry to be consumed by Pokémon. Using it on a Pokémon makes it more friendly but lowers its Attack base points.  
> Continue your Gym Challenge by visiting Hulbury Stadium next!  
> process to get you ready for the Gym mission?  

### Turn 546 · 03:09:33

I’ll start the Water Gym mission and listen to the instructions for the switches.  
```python
press("A")
scene()
```

> process to get you ready for the Gym mission?  

### Turn 547 · 03:09:59

I’ll let the mission introduction play and check the starting layout.  
```python
scene()
```

### Turn 548 · 03:10:14

I’ll wait for the camera tour to finish and advance the guide’s explanation.  
```python
wait(120)
scene()
```

> The Hulbury Pokémon Gym’s mission is this!  
> goal to clear the mission!  
> by water. What should you do then?  
> I imagine you’ll figure it out, future champ.  
> Now, let the Gym mission begin!  

### Turn 549 · 03:10:32

I’ll run north, then east across the grating to reach the first trainer and red switch.  
```python
pad([[67,[0,1]],[102,[1,0]]])
scene()
```

### Turn 550 · 03:10:46

I’ll back down the stairs and turn east at the platform instead.  
```python
pad([[25,[0,-1]],[103,[1,0]]])
```

> in the beauty of Water-type moves?  

### Turn 551 · 03:10:53

I’ll have Oak use Leaf Blade against the first Gym Trainer’s Tympole.  
```python
scene()
battle_wait()
move("Leaf Blade")
```

> in the beauty of Water-type moves?  
> You are challenged by Gym Trainer Julia!  
> Gym Trainer Julia sent out Tympole!  
> I know you can do it!  
> Oak used Leaf Blade!  
> It’s super effective!  
> The opposing Tympole fainted!  
> Your Pokémon gained Exp. Points!  
> Spark grew to Lv. 19!  
> You defeated Gym Trainer Julia!  
> You got 2,016 for winning!  

### Turn 552 · 03:11:42

I’ll approach the red switch to Julia’s right and press it.  
```python
go(5680,6890,talk=True)
wait(45)
```

### Turn 553 · 03:11:51

I’ll turn left toward the red button and activate it to clear the north passage.  
```python
stick(-1,0,5)
press("A")
wait(60)
```

### Turn 554 · 03:12:00

I’ll move directly in front of the switch and press it facing north.  
```python
pad([[12,[0,-1]],[9,[-1,0]],[14,[0,1]]])
press("A")
wait(65)
```

### Turn 555 · 03:12:09

I’ll line up with the switch at x5600 from the south and interact again.  
```python
go(5600,7080)
stick(0,1,10)
press("A")
wait(55)
```

### Turn 556 · 03:12:18

I’ll step right up to the red button and check whether the water shifts to the other grate.  
```python
stick(0,1,12)
press("A")
wait(100)
film()
```

### Turn 557 · 03:12:29

I’ll cross the cleared red grate and press the yellow switch at the far end.  
```python
pad([[10,[-1,0]],[49,[0,1]]])
press("A")
wait(70)
```

### Turn 558 · 03:12:40

With the yellow water diverted, I’ll return to the red switch and open the way east.  
```python
go(5400,7030)
go(5600,7015)
stick(0,1,14)
press("A")
wait(75)
```

### Turn 559 · 03:12:50

I’ll cross the red grate to the east and turn north over the now-dry yellow grate.  
```python
pad([[36,[1,-0.06]],[62,[0,1]]])
```

### Turn 560 · 03:12:57

I’ll shift right to line up with the yellow grate, cross it, and turn left for the stairs.  
```python
pad([[11,[1,0]],[50,[0,1]],[25,[-1,0]],[47,[0,1]]])
scene()
```

### Turn 561 · 03:13:10

I’ll center on the stairs and climb to the next red switch.  
```python
pad([[8,[1,0]],[42,[0,1]]])
press("A")
wait(75)
```

### Turn 562 · 03:13:21

Both grates on the upper path are dry, so I’ll go around the switch and head west along that path.  
```python
pad([[19,[1,-0.32]],[39,[0,1]],[74,[-1,0]]])
```

### Turn 563 · 03:13:29

I’ll approach the trainer by the yellow switch and check her lead before attacking.  
```python
stick(-1,0,28)
scene()
s=battle_wait()["state"]
if any(t[0] in ["Krabby","Corphish","Remoraid","Chewtle","Goldeen"] for t in s.get("text",[])):
    move("Leaf Blade")
```

> got to think about the order, too.  
> You are challenged by Gym Trainer Heather!  
> Gym Trainer Heather sent out Krabby!  
> I know you can do it!  
> Oak used Leaf Blade!  
> It’s super effective!  
> The opposing Krabby fainted!  
> Your Pokémon gained Exp. Points!  
> Gym Trainer Heather is about to send out Corphish.  

### Turn 564 · 03:14:10

I’ll keep Oak in and use Leaf Blade against Corphish.  
```python
press("A")
press("B")
battle_wait()
move("Leaf Blade")
```

> Gym Trainer Heather is about to send out Corphish.  
> Will you switch your Pokémon?  
> Gym Trainer Heather sent out Corphish!  
> Oak used Leaf Blade!  
> It’s super effective!  
> The opposing Corphish fainted!  
> Your Pokémon gained Exp. Points!  
> Oak grew to Lv. 21!  
> You defeated Gym Trainer Heather!  
> You got 1,920 for winning!  

### Turn 565 · 03:14:55

I’ll move past Heather toward the yellow switch and check which grates block the route back.  
```python
pad([[19,[-1,0]],[20,[0,1]]])
```

### Turn 566 · 03:15:01

I’ll press the yellow switch and look for the newly opened passage south of Heather.  
```python
stick(-1,0,9)
press("A")
wait(85)
stick(0,-1,43)
```

### Turn 567 · 03:15:14

The yellow jets are still running, so I’ll approach the switch from directly in front and press it again.  
```python
go(4860,4150)
stick(0,1,14)
press("A")
wait(85)
```

### Turn 568 · 03:15:25

I’ll take the lower route south, then cross the dry yellow grate east to the red switch.  
```python
walk_path([[4920,5160],[6140,5160]])
```

### Turn 569 · 03:15:37

I’ll activate the red switch, retrace the lower path, and turn north toward the upper stairs.  
```python
stick(0,1,12)
press("A")
wait(86)
walk_path([[4920,5130],[4930,4410],[5630,4410]])
```

### Turn 570 · 03:15:51

I’ll climb the stairs and run west over both cleared grates toward the last trainer.  
```python
pad([[44,[0,1]],[139,[-1,0]]])
scene()
```

### Turn 571 · 03:16:42

I’ll head south along the left walkway to find the last trainer and switches.
```python
stick(0,-1,105)
scene()
```

### Turn 572 · 03:16:55

I’ll climb back up and cross in front of the trainer to start the battle.
```python
pad([[32,[0,1]],[61,[-1,0]]])
scene()
```

> What? You made it this far? And you want to...  
> You are challenged by Gym Trainer Lynn!  

### Turn 573 · 03:17:07

I’ll have Oak open with Leaf Blade against Lynn’s first Pokémon.
```python
battle_wait()
move("Leaf Blade")
```

> You are challenged by Gym Trainer Lynn!  
> Gym Trainer Lynn sent out Remoraid!  
> I know you can do it!  
> Oak used Leaf Blade!  
> It’s super effective!  
> The opposing Remoraid fainted!  
> Your Pokémon gained Exp. Points!  
> Gym Trainer Lynn is about to send out Chewtle.  

### Turn 574 · 03:17:40

I’ll keep Oak in and use Leaf Blade on Chewtle.
```python
press("A")
press("B")
battle_wait()
move("Leaf Blade")
```

> Gym Trainer Lynn is about to send out Chewtle.  
> Will you switch your Pokémon?  
> Gym Trainer Lynn sent out Chewtle!  
> Oak used Leaf Blade!  
> It’s super effective!  
> The opposing Chewtle fainted!  
> Your Pokémon gained Exp. Points!  
> Hazel grew to Lv. 19!  
> You defeated Gym Trainer Lynn!  
> and my Pokémon...  
> You got 2,016 for winning!  

### Turn 575 · 03:18:20

I’ll head west past Lynn and turn north toward the red switch.
```python
pad([[21,[0,1]],[40,[-1,0]],[32,[0,1]]])
```

### Turn 576 · 03:18:28

I’ll line up with the red switch and press it to redirect the water.
```python
pad([[8,[1,0]],[10,[0,1]]])
press("A")
wait(85)
``` englishthe wings to=none code? needed? final already?  中国福利彩票

### Turn 577 · 03:18:37

I’ll return south and head east to check the path to the blue switch.
```python
pad([[40,[0,-1]],[90,[1,0]]])
```

### Turn 578 · 03:18:44

I’ll go back up the ramp and turn north onto the cleared red grate.
```python
pad([[39,[-1,0]],[36,[0,1]]])
```

### Turn 579 · 03:18:51

I’ll circle around the gap on the left and approach the blue switch from the cleared grate.
```python
pad([[23,[-1,0]],[24,[0,1]],[35,[1,0]],[10,[0,1]]])
```

### Turn 580 · 03:18:58

I’ll face right and press the blue switch to clear the upper stairs.
```python
stick(1,0,8)
press("A")
wait(85)
```

### Turn 581 · 03:19:07

I’ll reposition directly south of the blue switch and press it facing north.
```python
pad([[9,[0,-1]],[6,[1,0]],[14,[0,1]]])
press("A")
wait(95)
```

### Turn 582 · 03:19:19

I’ll retrace the path around the gap and descend the ramp toward the remaining yellow switch.
```python
pad([[38,[-1,0]],[28,[0,-1]],[65,[1,0]]])
``` end▁end_reply (πρόν? no)

### Turn 583 · 03:19:27

I’ll cross west along the platform’s south edge before turning down and east onto the ramp.
```python
pad([[43,[-1,0]],[21,[0,-1]],[69,[1,0]]])
```

### Turn 584 · 03:19:35

I’ll head east to the yellow switch’s walkway and turn north to reach it.
```python
go(4860,4030)
``` Default Guardian!!! follows?

### Turn 585 · 03:19:42

I’ll backtrack down the central stairs to find the crossing to the right platform.
```python
stick(0,-1,87)
```

### Turn 586 · 03:19:49

I’ll check the south end of the central walkway for a route back to the yellow switches.
```python
stick(0,-1,65)
``` inkyuarm<|meta_sep|lastchannel|analysis ust maybe no?

### Turn 587 · 03:19:55

I’ll return up the ramp and take the stairs below Lynn to the yellow switch on the left.
```python
pad([[95,[0,1]],[70,[-1,0]],[58,[0,-1]]])
```

### Turn 588 · 03:20:03

I’ll shift left to line up with the stairs and descend to the yellow switch.
```python
pad([[13,[-1,0]],[61,[0,-1]]])
```

### Turn 589 · 03:20:09

I’ll cross the open yellow grate and look for the switch on the far side.
```python
pad([[20,[1,0]],[40,[0,-1]]])
``` ready for 2nd!

### Turn 590 · 03:20:16

I’ll press the yellow switch to clear the central staircase and check the return path.
```python
pad([[17,[1,0]],[14,[0,1]]])
press("A")
wait(85)
```

### Turn 591 · 03:20:27

I’ll move directly in front of the yellow switch and try it again.
```python
pad([[11,[0,-1]],[8,[1,0]],[16,[0,1]]])
press("A")
wait(90)
```

### Turn 592 · 03:20:37

Both return grates are blocked, so I’ll reset yellow and head west to check for another switch.
```python
press("A")
wait(85)
pad([[7,[0,-1]],[84,[-1,0]]])
```

### Turn 593 · 03:20:49

I’ll cross the yellow grate, climb back up, and return to the blue switch so I can reopen the route to red.
```python
pad([[46,[1,0]],[45,[0,1]],[19,[-1,0]],[66,[0,1]]])
```

### Turn 594 · 03:20:57

I’ll approach the blue switch from below and turn off the water blocking the red switch.
```python
pad([[5,[0,-1]],[48,[1,0]],[16,[0,1]]])
press("A")
wait(83)
``` engine=final !

### Turn 595 · 03:21:08

I’ll loop back to the red switch and clear the lower red grate for the return from yellow.
```python
pad([[7,[0,-1]],[44,[-1,0]],[22,[0,-1]],[32,[-1,0]],[42,[0,1]]])
press("A")
wait(80)
``` end?

### Turn 596 · 03:21:19

I’ll go down Lynn’s stairs and cross the lower platform to activate yellow.
```python
pad([[36,[0,-1]],[33,[1,0]],[41,[0,-1]],[21,[1,0]],[42,[0,-1]],[24,[1,0]],[16,[0,1]]])
press("A")
wait(86)
```

### Turn 597 · 03:21:33

I’ll walk straight down the open grate and line up with the yellow switch.
```python
pad([[54,[0,-1]],[18,[1,0]],[17,[0,1]]])
press("A")
wait(90)
```

### Turn 598 · 03:21:44

I’ll cross the red grate, climb the stairs, and press red again to reopen the path to blue.
```python
pad([[7,[0,-1]],[62,[-1,0]],[44,[0,1]],[15,[1,0]],[35,[0,1]],[31,[-1,0]],[49,[0,1]]])
press("A")
wait(85)
```

### Turn 599 · 03:21:58

I’ll cross the red grate and activate blue to clear the final staircase.
```python
pad([[37,[0,-1]],[31,[1,0]],[21,[0,1]],[43,[1,0]],[14,[0,1]]])
press("A")
wait(90)
```

### Turn 600 · 03:22:09

With the central stairs clear, I’ll loop around the gap and head straight for the mission exit.
```python
pad([[7,[0,-1]],[44,[-1,0]],[23,[0,-1]],[75,[1,0]],[137,[0,1]]])
scene()
```

### Turn 601 · 03:22:23

I’ll step right to center Ace on the stairs and climb toward the exit.
```python
pad([[8,[1,0]],[164,[0,1]]])
scene()
```

### Turn 602 · 03:22:36

I’ll climb the last flight and enter the stadium to challenge Nessa.
```python
stick(0,1,95)
scene()
```

> Gym mission cleared!  

### Turn 603 · 03:22:54

I’ll walk through the tunnel and advance Nessa’s introduction to the battle.
```python
stick(0,1,180)
scene()
```

### Turn 604 · 03:23:13

I’ll finish Nessa’s dialogue and get Oak ready for the opening turn.
```python
scene()
battle_wait()
```

> I think you already realize, but I’m Nessa.  
> Sorry to have made you look for me.  
> I don’t doubt my humble mission’s difficulty...  
> Pokémon Trainer must be quite refined.  
> be plotting, my partner and I will be sure to sink it.  
> You are challenged by Gym Leader Nessa!  
> Gym Leader Nessa sent out Goldeen!  
> I know you can do it!  

### Turn 605 · 03:23:50

I’ll Dynamax Oak and use Max Overgrowth on Goldeen to set Grassy Terrain for the next two turns.
```python
max_move("Leaf Blade")
```

### Turn 606 · 03:24:09

I’ll follow Oak’s Dynamax and first attack through to the next battle decision.
```python
for i in range(5):
    r=battle_wait()
    if r.get("outcome")!="quiet": break
```

> Oak used Max Overgrowth!  
> It’s super effective!  
> Grass grew to cover the battlefield!  
> The opposing Goldeen fainted!  
> Your Pokémon gained Exp. Points!  
> Gym Leader Nessa is about to send out Arrokuda.  

### Turn 607 · 03:24:53

I’ll keep Oak in and use the terrain-boosted Max Overgrowth against Arrokuda.
```python
press("A")
press("B")
battle_wait()
max_move("Leaf Blade",1)
```

> Gym Leader Nessa is about to send out Arrokuda.  
> Will you switch your Pokémon?  
> Gym Leader Nessa sent out Arrokuda!  
> The opposing Arrokuda used Aqua Jet!  
> It’s not very effective...  
> Oak used Max Overgrowth!  
> It’s super effective!  
> The opposing Arrokuda fainted!  
> Your Pokémon gained Exp. Points!  
> Riff grew to Lv. 20!  
> Oak had its HP restored.  
> Gym Leader Nessa is about to send out Drednaw.  

### Turn 608 · 03:25:45

I’ll use Oak’s final Max Overgrowth to exploit Drednaw’s quadruple weakness to Grass.
```python
press("A")
press("B")
for i in range(4):
    if battle_wait().get("outcome")!="quiet": break
max_move("Leaf Blade",1)
```

> Gym Leader Nessa is about to send out Drednaw.  
> Will you switch your Pokémon?  
> Looks like I’m down to one last Pokémon.  
> I’ve been saving the best for last!  
> Gym Leader Nessa sent out Drednaw!  
> Flood the stadium and make it our ocean!  
> Drednaw, time to Dynamax!  

### Turn 609 · 03:26:23

I’ll watch Drednaw’s Dynamax and follow the turn through to the next decision.
```python
for i in range(10):
    if battle_wait().get("outcome")!="quiet": break
```

> The opposing Drednaw used Max Strike!  
> Oak’s Speed fell!  
> Oak used Max Overgrowth!  
> It’s super effective!  
> The opposing Drednaw fainted!  
> Your Pokémon gained Exp. Points!  
> Oak grew to Lv. 22!  
> Dash grew to Lv. 25!  
> Spark grew to Lv. 20!  
> the move Spark.  
> replaced with Spark?  

### Turn 610 · 03:27:33

Oak swept Nessa’s team, and I’ll check which move Yamper can forget to learn Spark.
```python
pick("Forget an old move")
wait(40)
```

> replaced with Spark?  
> A physical attack in which the user charges and slams into the target with its whole body.  

### Turn 611 · 03:27:42

I’ll replace Tackle with Spark, keeping Nuzzle for guaranteed paralysis and Bite for coverage.
```python
press("A")
battle_wait()
```

> A physical attack in which the user charges and slams into the target with its whole body.  
> and learn Spark?  

### Turn 612 · 03:27:50

I’ll confirm Spark and continue through the post-battle level-ups.
```python
press("A")
for i in range(5):
    if battle_wait().get("outcome")!="quiet": break
```

> A physical attack in which the user charges and slams into the target with its whole body.  
> and learn Spark?  
> Spark forgot Tackle!  
> And it learned Spark instead!  
> Echo grew to Lv. 22!  
> You defeated Gym Leader Nessa!  
> Gym, but I was totally washed away!  
> You got 3,840 for winning!  
> Riff is evolving!  
> It uses its long tongue to taunt opponents. Once the opposition is enraged, this Pokémon hurls itself at the opponent, tackling them forcefully.  

**Water Badge**

