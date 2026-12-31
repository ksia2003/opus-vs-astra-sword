# GPT-6.3 Astra: after the Fire Badge

### Turn 787 · 04:35:53

I’ll collect the Fire Badge and follow Kabu’s post-battle dialogue.
```python
scene()
```

> of the Gym Challenge, and yet you defeated me!  
> I still have much to learn!  
> become a fantastic team.  
> I’m glad I could battle you today!  
> you’ve defeated me!  

### Turn 788 · 04:36:21

I’ll continue through the badge ceremony and collect Kabu’s rewards.
```python
scene()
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

### Turn 789 · 04:36:58

I’ll accept the Fire Uniform and hear where Hop wants to go next.
```python
scene()
```

> And take one of our uniforms.  
> It’s the same design as Kabu himself wears.  

### Turn 790 · 04:37:09

I’ll finish the stadium conversation and prepare to head into the Wild Area.
```python
advance()
scene()
```

> starting in the city of Hammerlocke.  
> this city, then make your way to Hammerlocke!  
> fierce Pokémon you find deep in the Wild Area.  
> Let’s go find out for ourselves!  

### Turn 791 · 04:37:27

I’ll leave Motostoke Stadium through the southern exit and follow Hop.
```python
go(2414,3800)
scene()
```

### Turn 792 · 04:37:50

I’ll follow the send-off scene at Motostoke’s southern gate.
```python
scene()
```

> Hurry it up, Ace!  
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
> You can do it, you can do it, Ace!  
> tough opponents.  
> But I believe that you will prevail!  
> Believe in your Pokémon and keep pushing on!  
> Thanks, you all!  
> want a face-off in the Champion Cup, after all!  
> Let’s head for Hammerlocke!  
> Make your way through the Wild Area to reach Hammerlocke!  
> Hello again, Wild Area, my old friend!  
> I’ve come back to you even stronger than before!  
> Hammerlocke is up that way—got it?  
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

### Strategy time · 04:40:49

Our three-and-a-half-hour lead and intact team give us room to prioritize safety over speed. I’ll use the Wild Area to strengthen Dash toward Cinderace, then build a reliable sweep against Bea without risking our Fighting-weak teammates.

```python
plan_write("""08:20:30 vs Opus 11:48:04 in Galar Mine No.2 with 2 badges 3 deaths. First Fire Badge 08:13:23, our 3 badges zero losses. Champion first priority; race real+game time +1h/death. No level caps. Fast text, Switch, Battle Effects ON required, autosave ON. Beat Kabu with X Attack x3 X Defense Super Potion Max Strike sweep. Received TM38 Will-O-Wisp, Fire Uniform, catch limit 35. Just finishing Motostoke send-off with Hop and leaders, head into Wild Area. Goal north over Motostoke Riverbank bridge via Bridge Field & Hammerlocke Hills to Hammerlocke gate, story Rose/Vault/Raihan, west to Route 6 Team Yell and Stow-on-Side Hop, Fighting Gym Bea. Bike PLUS B boost, compass walk with center=True. Chain dialogue scene(), repeat quiet. In battle switch announcement A then B stay then battle_wait; quiet repeat battle_wait; move ends block. Doubles target A then battle_wait. Use strategy_time later if needed.
Team all full pre-Wild Area: Dash male Raboot 29 Blaze Charcoal dynamax level 2 83/63/45/40/42/61 Double Kick Flame Charge slot2 Ember Quick Attack. Oak Shiftry 26 Sitrus Chlorophyll 88/60/40/52/43/55 Leaf Blade Razor Leaf Astonish Growth, free Center move reminder Sucker Punch Extrasensory etc never Explosion. Spark Yamper 24 evolves 25 Spark Tail Whip Nuzzle Bite. Echo Riolu 25 friendship daytime, TR Aura Sphere. Tide male blue Shellos 24 Sticky Hold Harden Recover Water Pulse Ancient Power evolves Gastrodon 30. Riff Galarian Linoone Pickup Big Mushroom 24 Night Slash Headbutt evolves night 35+. Box Flint Vesper Hazel Maple. ~45040 money, 11 Super Potions 1 Potion 5 Burn Heals 3 Antidotes 16 Poke 6 Great 1 Premier 6 X Attack 3 each X Defense/X SpAtk/X SpDef. Buy Poke Dolls for strong wild escapes when possible, Super/Hyper Potions, X Attacks (lower Motostoke Center right vendor x29900 z17315; no X Speed there), sell Big Mushroom.
Priority train Dash with safe type-advantaged low-star beam raids southern Wild Area (can decline catch, only first nondupe per zone can catch, always nickname); candy on Dash. Avoid high-star raids / dangerous coverage, fainting fatal even raid. 2-star Grass/Bug/Steel/Ice targets ideal Max Flare Flame Charge. Avoid strong roaming wild esp northern area, run/Poke Doll. Consider safe Flying Fairy Psychic catches but not essential. Aim Cinderace 35 learns Pyro Ball over Ember ASAP, then overlevel ~39-42 for Bea. Keep Flame Charge for speed/accuracy. Train backups naturally. Use Oak vs water/ground, Tide water attacks vs rock, beware surprise coverage esp Route 6 Ground types; Hop has Cramorant (use Boltund electric), Silicobra, Toxel, Thwackey. Heal liberally.
Bea likely Hitmontop 34 Intimidate Counter Revenge Triple Kick Quick Attack, Pangoro 34, Sirfetch'd 35, GMax Machamp 36. Keep Oak/Riff away. Plan overleveled full Cinderace X Defense then X Attack x2-3 to +3/+5 on Hitmontop (Counter deadly if not OHKO, watch crit HP), heal then guaranteed OHKO Flame Charge Hitmontop, Dynamax Max Flare Pyro Ball for last 3 with sun. Account possible Detect and chip. Reassess before Gym.""")
say("A tough hit, but you're still in the race. Here's to both of us making it to the Champion!")
```

### Turn 793 · 04:40:54

I’ll bike east toward the bridge and look for nearby raid beams along the way.
```python
press("PLUS")
walk("east",3500,center=True)
```

### Turn 794 · 04:41:09

I’ll steer left away from the lake and rejoin the path around the city wall.
```python
stick(-1,0.45,55)
press("L")
wait(25)
```═══════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════

### Turn 795 · 04:41:17

I’ll round the brick corner and check the route ahead for active dens.
```python
stick(1,-0.25,65)
press("L")
wait(25)
```

### Turn 796 · 04:41:25

I’ll follow the shoreline to the left and line up with the bridge.
```python
stick(-1,0,100)
press("L")
wait(25)
```

### Turn 797 · 04:41:33

I’ll turn right and follow the bank east toward the crossing.
```python
stick(1,-0.35,120)
press("L")
wait(25)
```

### Turn 798 · 04:41:44

I’ll turn northeast to find the road through North Lake Miloch.
```python
walk("northeast",3200,center=True)
```

### Turn 799 · 04:41:52

I’ll ride toward the foot of the bridge, keeping clear of the trainer beside it.
```python
stick(0.23,1,75)
``` intent circumvent? no.

### Turn 800 · 04:41:58

I’ll turn back slightly to align with the bridge ramp and ride north across it.
```python
stick(-1,-0.85,26)
press("L")
wait(25)
```

### Turn 801 · 04:42:05

I’ll dismount for a precise turn around the railing and onto the ramp.
```python
press("PLUS")
stick(-1,-0.55,28)
stick(0,1,15)
press("L")
wait(20)
```

### Turn 802 · 04:42:14

I’ll turn right up the steps and center the camera for the crossing.
```python
stick(1,0.45,65)
press("L")
wait(25)
```

### Turn 803 · 04:42:23

I’ll bike straight across to Motostoke Riverbank and scout for a suitable raid.
```python
press("PLUS")
go(51800,77200)
press("L")
wait(20)
```

### Turn 804 · 04:42:32

I’ll continue off the bridge and look north toward the viaduct.
```python
stick(-0.55,1,120)
press("L")
wait(25)
```

### Turn 805 · 04:42:41

I’ll skirt the grass on the right and check the den near the cliff for Watts.
```python
stick(1,0.25,95)
press("L")
wait(20)
```

### Turn 806 · 04:42:51

I’ll turn north along the eastern edge of the riverbank toward Bridge Field.
```python
walk("north",6800,center=True)
```

### Turn 807 · 04:42:57

I’ll turn away from the tree and recenter on the viaduct.
```python
stick(-0.75,-1,95)
press("L")
wait(30)
```

### Turn 808 · 04:43:05

I’ll ride left along the cliff to get back onto open ground.
```python
stick(-1,-0.4,125)
press("L")
wait(25)
```

### Turn 809 · 04:43:14

I’ll steer back toward the open field and hold the camera steady to get my bearings.
```python
stick(0.55,-1,115)
press("L")
wait(35)
```

### Turn 810 · 04:43:22

I’ll check Skorupi’s level and assess our first encounter in Motostoke Riverbank.
```python
battle_wait()
```

> You encountered a wild Skorupi!  
> I know you can do it!  

### Turn 811 · 04:43:30

I’ll use a Great Ball to try to recruit Skorupi as a Fighting-resistant backup.
```python
use_item("Great Ball",None)
```

> A spray-type medicine for treating wounds. It can be used to restore 20 HP to a single Pokémon.  
> A device for catching wild Pokémon. It’s thrown like a ball at a Pokémon, comfortably encapsulating its target.  
> A good, high-performance Poké Ball that provides a higher success rate for catching Pokémon than a standard Poké Ball.  
> You used a Great Ball.  
> Skorupi was caught!  
> Your Pokémon gained Exp. Points!  
> Spark grew to Lv. 25!  
> Spark is evolving!  
> This Pokémon generates electricity and channels it into its legs to keep them going strong. Boltund can run nonstop for three full days.  

### Turn 812 · 04:44:33

I’ll finish Spark’s evolution screens and advance to Skorupi’s nickname prompt.
```python
press("A")
scene()
```

> This Pokémon generates electricity and channels it into its legs to keep them going strong. Boltund can run nonstop for three full days.  
> After burrowing into the sand, it waits patiently for prey to come near. This Pokémon and Sizzlipede share common descent.  

### Turn 813 · 04:44:48

I’ll nickname our new Skorupi Thorn.
```python
press("A")
wait(35)
pick("Yes")
type_name("Thorn")
```

> After burrowing into the sand, it waits patiently for prey to come near. This Pokémon and Sizzlipede share common descent.  
> Where do you want to send Thorn to?  

### Turn 814 · 04:45:05

I’ll add Thorn to the party in place of Riff for the upcoming Fighting Gym.
```python
pick("Add to your party")
wait(40)
```

> Where do you want to send Thorn to?  
> Please select a Pokémon to swap from your party.  

### Turn 815 · 04:45:13

I’ll select Riff to move into the Box.
```python
press("A")
wait(40)
pick("Riff")
```

> Please select a Pokémon to swap from your party.  
> Riff has a Big Mushroom.  
> What would you like to do?  

### Turn 816 · 04:45:30

I’ll keep the Big Mushroom to sell and return to the field.
```python
pick("Place the item in your Bag")
scene()
```

> Riff has a Big Mushroom.  
> What would you like to do?  
> and Riff will be sent to a Box.  

### Turn 817 · 04:45:41

I’ll ride away from the bridge toward the viaduct, using the bike boost to clear the grass.
```python
pad([[12,[0,-1]],[4,[0,-1],"B"],[130,[0,-1]]])
press("L")
wait(25)
```

> You encountered a wild Cutiefly!  
> I know you can do it!  

### Turn 818 · 04:45:59

I’ll use Flame Charge against Cutiefly for some easy experience.
```python
battle_wait()
move("Flame Charge")
```

> Dash used Flame Charge!  
> It’s super effective!  
> The wild Cutiefly fainted!  
> Your Pokémon gained Exp. Points!  
> Echo grew to Lv. 26!  
> Tide grew to Lv. 25!  
> the move Body Slam.  
> replaced with Body Slam?  

### Turn 819 · 04:46:36

I’ll skip Body Slam, keeping Tide’s defensive options until it learns a Ground attack.
```python
pick("Keep old moves")
battle_wait()
```

### Turn 820 · 04:46:47

I’ll recenter the camera to find the next clear stretch north.
```python
press("L")
wait(30)
```

### Turn 821 · 04:46:54

I’ll pass to the left of the viaduct pillar and cross the grass into Bridge Field.
```python
pad([[42,[-0.65,1]],[130,[0,1]]])
press("L")
wait(25)
```

> You encountered a wild Purrloin!  
> I know you can do it!  

### Turn 822 · 04:47:06

I’ll use Double Kick to take down Purrloin quickly.
```python
battle_wait()
move("Double Kick")
```

> Dash used Double Kick!  
> It’s super effective!  
> The Pokémon was hit 2 times!  
> The wild Purrloin fainted!  
> Your Pokémon gained Exp. Points!  

### Turn 823 · 04:47:34

I’ll boost toward the open path beneath the arches.
```python
pad([[10,[0.36,1]],[4,[0.36,1],"B"],[154,[0.36,1]]])
press("L")
wait(25)
```

### Turn 824 · 04:47:44

I’ll go around the right side of the pond to reach the northbound path.
```python
pad([[95,[1,0.05]],[75,[0.35,1]]])
press("L")
wait(25)
```

### Turn 825 · 04:47:53

I’ll head north along the pond’s eastern edge, avoiding the grass by the cliff.
```python
go(55100,62800)
press("L")
wait(25)
```

### Turn 826 · 04:48:05

I’ll turn left from the cliff to find a way past the water.
```python
stick(-1,-0.55,125)
press("L")
wait(25)
```

### Turn 827 · 04:48:14

The cliff blocks this side, so I’ll circle west along the near shore.
```python
stick(-1,-0.45,180)
press("L")
wait(25)
```

> You encountered a wild Purrloin!  
> I know you can do it!  

### Turn 828 · 04:48:23

I’ll run from this Purrloin to get back on the road quickly.
```python
battle_wait()
pick("Run")
battle_wait()
press("L")
wait(25)
```

> I know you can do it!  
> You got away safely!  

### Turn 829 · 04:48:34

I’ll boost west toward the cleared strip beside the pond.
```python
stick(0.32,1,155)
press("L")
wait(25)
```

### Turn 830 · 04:48:43

I’ll turn right toward Hammerlocke and ride through the gap between the pillars.
```python
stick(1,0.5,157)
press("L")
wait(25)
```

> You encountered a wild Zigzagoon!  
> I know you can do it!  

### Turn 831 · 04:48:55

I’ll use Double Kick against Zigzagoon’s quadruple Fighting weakness for easy experience.
```python
battle_wait()
move("Double Kick")
```

> Dash used Double Kick!  
> It’s super effective!  
> The Pokémon was hit 2 times!  

### Turn 832 · 04:49:08

I’ll finish the battle results and check the path ahead.
```python
battle_wait()
```

> The wild Zigzagoon fainted!  
> Your Pokémon gained Exp. Points!  

### Turn 833 · 04:49:15

I’ll boost toward the road visible between the pillars on the right.
```python
pad([[6,[0.88,1],"B"],[180,[0.88,1]]])
press("L")
wait(25)
```

> You encountered a wild Toxel!  
> I know you can do it!  

### Turn 834 · 04:49:28

I’ll flee from Toxel to avoid paralysis and keep moving north.
```python
battle_wait()
pick("Run")
battle_wait()
press("L")
wait(25)
```

> You got away safely!  

### Turn 835 · 04:49:41

I’ll ride straight toward the gap between the two central pillars.
```python
stick(0,1,180)
```

### Turn 836 · 04:49:51

I’ll keep right of the grass and head through the next arch toward Hammerlocke.
```python
pad([[75,[1,0.55]],[6,[0.32,1],"B"],[148,[0.32,1]]])
```

### Turn 837 · 04:50:01

I’ll turn left through the gap beside the nearest pillar to resume heading north.
```python
stick(-1,0.42,165)
press("L")
wait(25)
```

> You encountered a wild Wobbuffet!  
> I know you can do it!  

### Turn 838 · 04:50:16

I’ll check for a Poké Doll to escape Wobbuffet’s Shadow Tag without risking Counter or Destiny Bond.
```python
battle_wait()
use_item("Poké Doll",None)
```

> A spray-type medicine for treating wounds. It can be used to restore 20 HP to a single Pokémon.  
> A device for catching wild Pokémon. It’s thrown like a ball at a Pokémon, comfortably encapsulating its target.  
> An item that sharply boosts the Attack stat of a Pokémon during a battle. It wears off once the Pokémon is withdrawn.  
> A Berry to be consumed by Pokémon. If a Pokémon holds one, it can recover from paralysis on its own in battle.  

### Turn 839 · 04:50:37

I’ll try to run first to confirm whether Shadow Tag is trapping Dash.
```python
pick("Run")
battle_wait()
```

> The wild Wobbuffet prevents escape with Shadow Tag!  

### Turn 840 · 04:50:46

I’ll chip Wobbuffet with resisted Double Kick to limit the damage Counter can return.
```python
move("Double Kick")
```

> Dash used Double Kick!  
> It’s not very effective...  
> The Pokémon was hit 2 times!  
> The wild Wobbuffet used Destiny Bond!  
> The wild Wobbuffet is hoping to take its attacker down with it!  

### Turn 841 · 04:51:13

I’ll use Ember for measured damage and a chance to burn while Wobbuffet is well outside knockout range.
```python
move("Ember")
```

> Dash used Ember!  
> The wild Wobbuffet used Destiny Bond!  

### Turn 842 · 04:51:33

I’ll use Ember again to bring Wobbuffet closer to a guaranteed finishing blow.
```python
move("Ember")
```

> Dash used Ember!  
> The wild Wobbuffet was burned!  
> The wild Wobbuffet used Destiny Bond!  
> The wild Wobbuffet is hoping to take its attacker down with it!  
> The wild Wobbuffet was hurt by its burn!  

### Turn 843 · 04:51:57

I’ll use Ember again while even a critical hit won’t knock out Wobbuffet through Destiny Bond.
```python
move("Ember")
```

> Dash used Ember!  
> The wild Wobbuffet used Counter!  
> The wild Wobbuffet was hurt by its burn!  

### Turn 844 · 04:52:14

I’ll use Ember once more to put Wobbuffet within Flame Charge range without risking a lethal Counter.
```python
move("Ember")
```

> Dash used Ember!  
> The wild Wobbuffet used Mirror Coat!  
> The wild Wobbuffet was hurt by its burn!  

### Turn 845 · 04:52:36

I’ll heal Dash to full while the burn chips Wobbuffet down another turn.
```python
use_item("Super Potion","Dash")
```

> A spray-type medicine for treating wounds. It can be used to restore 20 HP to a single Pokémon.  
> A medicine that can be used to revive a single Pokémon that has fainted. It also restores half of the Pokémon’s max HP.  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> Which Pokémon will you use it on?  
> You used a Super Potion.  
> Dash had its HP restored.  
> The wild Wobbuffet used Counter!  
> The wild Wobbuffet was hurt by its burn!  

### Turn 846 · 04:53:08

Wobbuffet used Counter, not Destiny Bond, so I’ll finish it safely with Flame Charge.
```python
move("Flame Charge")
```

> Dash used Flame Charge!  
> The wild Wobbuffet fainted!  
> Your Pokémon gained Exp. Points!  
> Dash grew to Lv. 30!  
> the move Headbutt.  
> replaced with Headbutt?  

### Turn 847 · 04:53:39

I’ll replace Ember with Headbutt for stronger neutral damage and a chance to flinch.
```python
pick("Forget an old move")
wait(40)
pick("Ember")
```

> replaced with Headbutt?  
> The target is quickly kicked twice in succession using both feet.  
> Cloaking itself in flame, the user attacks the target. Then, building up more power, the user raises its Speed stat.  
> The target is attacked with small flames. This may also leave the target with a burn.  
> and learn Headbutt?  

### Turn 848 · 04:53:52

I’ll confirm Headbutt and finish the post-battle screens.
```python
pick("Yes")
battle_wait()
```

> The target is attacked with small flames. This may also leave the target with a burn.  
> and learn Headbutt?  
> Dash forgot Ember!  
> And it learned Headbutt instead!  

### Turn 849 · 04:54:06

I’ll center the camera to locate a route out of Wobbuffet’s grass.
```python
press("L")
wait(30)
```

### Turn 850 · 04:54:22

I’ll boost straight through the gap ahead, away from the Wobbuffet on the left.
```python
pad([[8,[0,1],"B"],[180,[0,1]]])
```

### Turn 851 · 04:55:44

The restart preserved our position, so I’ll aim left of the central pillar toward Hammerlocke.
```python
stick(-0.52,1,165)
```

### Turn 852 · 04:55:53

I’ll take the open path left of the standing stones toward Hammerlocke Hills.
```python
stick(-0.78,1,180)
```

> You encountered a wild Zigzagoon!  

### Turn 853 · 04:56:04

I’ll run from Zigzagoon and check where the road leads.
```python
battle_wait()
pick("Run")
battle_wait()
wait(28)
```

> I know you can do it!  
> You got away safely!  

### Turn 854 · 04:56:18

I’ll ride diagonally right onto the broad dirt road and follow it uphill.
```python
stick(0.78,1,180)
```

> You encountered a wild Dewpider!  

### Turn 855 · 04:56:29

I’ll flee from the slower Dewpider rather than risk a rain-boosted Water attack.
```python
battle_wait()
pick("Run")
battle_wait()
wait(30)
```

> I know you can do it!  
> You got away safely!  

### Turn 856 · 04:56:45

I’ll steer slightly left through the narrow clear strip and onto the road below Hammerlocke.
```python
stick(-0.3,1,170)
```

> You encountered a wild Ninjask!  
> I know you can do it!  

### Turn 857 · 04:56:57

Ninjask is too fast for a reliable escape, so I’ll use Flame Charge to exploit its Fire weakness despite the rain.
```python
battle_wait()
move("Flame Charge")
```

> The wild Ninjask used Agility!  
> The wild Ninjask’s Speed rose sharply!  
> Dash used Flame Charge!  
> It’s super effective!  
> Dash’s Speed rose!  
> The wild Ninjask’s Speed rose!  

### Turn 858 · 04:57:25

I’ll try another Flame Charge to finish Ninjask or put it in Quick Attack range.
```python
move("Flame Charge")
```

> The wild Ninjask used Bug Bite!  
> It’s not very effective...  
> Dash used Flame Charge!  
> It’s super effective!  
> The wild Ninjask fainted!  
> Your Pokémon gained Exp. Points!  
> Oak grew to Lv. 27!  
> Spark grew to Lv. 26!  

### Turn 859 · 04:58:05

I’ll restore Dash’s missing HP with a Potion and ride left of the empty den toward the main path.
```python
use_item("Potion","Dash")
stick(-0.55,1,166)
```

> Make your way through the Wild Area to reach Hammerlocke!  
> A spray-type medicine for treating wounds. It can be used to restore 20 HP to a single Pokémon.  
> Which Pokémon will you use it on?  
> A medicine that can be used to revive a single Pokémon that has fainted. It also restores half of the Pokémon’s max HP.  

### Turn 860 · 04:58:32

I’ll ride through the stone arch on bare ground, avoiding the stronger Pokémon in the Dusty Bowl.
```python
stick(0,1,180)
```

> You encountered a very strong-looking Electrike!  
> I know you can do it!  

### Turn 861 · 04:58:45

I’ll try to escape immediately from this level 44 Electrike.
```python
pick("Run")
battle_wait()
```

> You got away safely!  

### Turn 862 · 04:58:56

I’ll boost down the open lane between the rocks before another Pokémon can catch us.
```python
pad([[6,[0,1],"B"],[180,[0,1]]])
```

### Turn 863 · 04:59:04

I’ll angle left across the bare ground to find a slope out of the Dusty Bowl.
```python
stick(-0.7,1,175)
```

### Turn 864 · 04:59:13

I’ll turn toward the raised bank on the right to look for a way up into the hills.
```python
stick(1,-0.35,80)
press("L")
wait(25)
```

### Turn 865 · 04:59:20

I’ll follow the base of the bank north past the dead trees.
```python
stick(0.14,1,180)
```

### Turn 866 · 04:59:28

I’ll back away from the trees and turn toward the open eastern side of the bowl to avoid the tall grass.
```python
stick(1,-0.85,135)
press("L")
wait(25)
```

### Turn 867 · 04:59:37

I’ll ride directly away from the cliff to cross the open center of the bowl.
```python
stick(0,-1,180)
press("L")
wait(25)
```

### Turn 868 · 04:59:46

I’ll turn right along the clear edge of the grass toward the sandy rise.
```python
stick(1,0.12,125)
```

### Turn 869 · 04:59:54

I’ll head east out of the tall grass toward the slope up to Hammerlocke Hills.
```python
stick(-0.35,-1,165)
press("L")
wait(25)
```

> You encountered a very strong-looking Scraggy!  
> I know you can do it!  

### Turn 870 · 05:00:08

I’ll run immediately from Scraggy, since Dash should outspeed it despite the level gap.
```python
pick("Run")
battle_wait()
wait(30)
```

> You got away safely!  

### Turn 871 · 05:00:20

I’ll boost diagonally back toward the sandy hillside to get clear of the high-level grass.
```python
pad([[8,[-0.52,-1],"B"],[125,[-0.52,-1]]])
press("L")
wait(25)
```

### Turn 872 · 05:00:31

I’ll turn right past the glowing den and look for the uphill route along the rock wall.
```python
stick(1,0.15,118)
press("L")
wait(25)
```

### Turn 873 · 05:00:40

I’ll steer left onto bare ground and follow the eastern side back toward the grassy incline.
```python
stick(-1,0.38,160)
```

> You encountered a very strong-looking Scraggy!  
> I know you can do it!  

### Turn 874 · 05:00:50

I’ll escape from Scraggy and take a short left turn to exit the tall grass.
```python
pick("Run")
if battle_wait().get("outcome")=="field":
    wait(20)
    stick(-1,0.25,55)
```

> You got away safely!  

### Turn 875 · 05:01:04

I’ll ride onto the green slope to the left and climb out of the Dusty Bowl.
```python
stick(-0.8,1,160)
press("L")
wait(25)
```

> You encountered a very strong-looking Scraggy!  
> I know you can do it!  

### Turn 876 · 05:01:14

I’ll run again and head straight out onto the short grass before turning uphill.
```python
pick("Run")
if battle_wait().get("outcome")=="field":
    wait(20)
    stick(-0.41,1,120)
```

> You got away safely!  

### Turn 877 · 05:01:30

I’ll turn sharply left onto the sandy uphill trail.
```python
stick(-1,0.33,135)
press("L")
wait(20)
```

> You encountered a very strong-looking Scraggy!  
> I know you can do it!  

### Turn 878 · 05:01:46

I’ll escape and boost left out of Scraggy’s habitat.
```python
pick("Run")
if battle_wait().get("outcome")=="field":
    wait(20)
    stick(-1,0.28,110)
    press("L")
    wait(25)
```

> You got away safely!  
> You encountered a very strong-looking Skuntank!  

### Turn 879 · 05:02:34

I’ll try to escape Skuntank and check the path out of the grass.
```python
pick("Run")
battle_wait()
wait(20)
```

> You got away safely!  

### Turn 880 · 05:02:45

I’ll ride north up the open slope and center the camera toward Hammerlocke.
```python
walk("north",4200,center=True)
wait(25)
```

### Turn 881 · 05:02:56

I’ll tilt the camera upward to locate Hammerlocke’s entrance before riding farther.
```python
pad([[17,[0,0],"",[0,0.85]]])
wait(12)
```

### Turn 882 · 05:03:11

I’ll turn left toward the open hilltop and look for the castle gate.
```python
stick(-1,0.35,58)
press("L")
wait(30)
``` web:message id? axxxxxxxx to=none ? voice=analysis  code: # ?
 
  err: unknown recipient
 invalid type: 'str' for recipient, expected 'CitationTarget' at line 1 column 58
        user error?  no such tool 'message'
        "" 
       
[user prompt elided]

### Turn 883 · 05:03:19

I’ll run from this Scraggy and check the route ahead.
```python
battle_wait()
if "Run" in str(screen().get("text")):
    pick("Run")
    battle_wait()
    wait(20)
```

> You encountered a very strong-looking Scraggy!  
> I know you can do it!  
> You got away safely!  

### Turn 884 · 05:03:32

I’ll steer right along the edge of the grass onto clear ground.
```python
stick(1,0.65,52)
press("L")
wait(28)
```

### Turn 885 · 05:03:40

I’ll angle left past the rocks toward the dirt path leading north.
```python
stick(-1,0.45,69)
press("L")
wait(27)
```

### Turn 886 · 05:03:47

I’ll follow the sandy path to the right of the trees toward Hammerlocke’s walls.
```python
pad([[48,[0.71,1]],[95,[0,1],"B"]])
press("L")
wait(26)
```

### Turn 887 · 05:03:57

I’ll cut left out of the grass, then follow the uphill track between the trees.
```python
pad([[38,[-0.45,1]],[65,[0.58,1]]])
press("L")
wait(26)
```

### Turn 888 · 05:04:05

I’ll slip between the trunks and ride up the slope.
```python
pad([[22,[0.85,1]],[100,[0.16,1]]])
press("L")
wait(25)
``` fitness mew?

### Turn 889 · 05:04:15

I’ll round the boulder on its right and turn left onto the green slope.
```python
pad([[27,[0.92,1]],[35,[-0.6,1]],[52,[-1,0.4]]])
press("L")
wait(25)
```

### Turn 890 · 05:04:24

I’ll turn west along the dirt path, giving the wild Pokémon plenty of room.
```python
pad([[58,[-1,0.1]],[90,[0,1]]])
press("L")
wait(26)
``` endoftext ename="jo" acker="1" ?>

### Turn 891 · 05:04:34

I’ll boost across the clear ground to the left of the tall grass, following the city wall west.
```python
pad([[39,[-0.62,1]],[121,[0,1],"B"]])
press("L")
wait(25)
```

> You encountered a wild Wobbuffet!  
> I know you can do it!  

### Turn 892 · 05:04:48

I’ll throw a Great Ball at Wobbuffet to avoid triggering Counter or Destiny Bond.
```python
battle_wait()
use_item("Great Ball",None)
```

> A medicine that can be used to revive a single Pokémon that has fainted. It also restores half of the Pokémon’s max HP.  
> A device for catching wild Pokémon. It’s thrown like a ball at a Pokémon, comfortably encapsulating its target.  
> A good, high-performance Poké Ball that provides a higher success rate for catching Pokémon than a standard Poké Ball.  
> You used a Great Ball.  
> The Pokémon broke free!  
> The wild Wobbuffet used Safeguard!  
> The opposing team cloaked itself in a mystical veil!  
> Dash is buffeted by the hail!  
> The wild Wobbuffet is buffeted by the hail!  

### Turn 893 · 05:05:21

I’ll chip Wobbuffet with resisted Double Kick while Dash can safely take a Counter.
```python
move("Double Kick")
``` end of response.

> Dash used Double Kick!  
> It’s not very effective...  
> The Pokémon was hit 2 times!  
> The wild Wobbuffet used Safeguard!  
> Dash is buffeted by the hail!  
> The wild Wobbuffet is buffeted by the hail!  

### Turn 894 · 05:05:48

I’ll use Quick Attack to chip Wobbuffet faster while keeping Counter’s damage manageable.
```python
move("Quick Attack")
```

> Dash used Quick Attack!  
> The wild Wobbuffet used Mirror Coat!  
> Dash is buffeted by the hail!  
> The wild Wobbuffet is buffeted by the hail!  

### Turn 895 · 05:06:12

I’ll use Quick Attack again to bring Wobbuffet below half health after hail.
```python
move("Quick Attack")
```

> Dash used Quick Attack!  
> The wild Wobbuffet used Destiny Bond!  
> The wild Wobbuffet is hoping to take its attacker down with it!  
> Dash is buffeted by the hail!  
> The wild Wobbuffet is buffeted by the hail!  

### Turn 896 · 05:06:38

I’ll open the ball shortcut to try another Great Ball while Destiny Bond is active.
```python
press("X")
``` end static commentary 仿? yakuman. oops.

> A good, high-performance Poké Ball that provides a higher success rate for catching Pokémon than a standard Poké Ball.  

### Turn 897 · 05:06:43

I’ll throw the Great Ball and check whether Wobbuffet stays caught.
```python
press("A")
battle_wait()
```

> You used a Great Ball.  
> The Pokémon broke free!  
> The wild Wobbuffet used Mirror Coat!  
> Dash is buffeted by the hail!  
> The wild Wobbuffet is buffeted by the hail!  
> The opposing team is no longer protected by Safeguard!  

### Turn 898 · 05:07:06

I’ll use Double Kick to lower Wobbuffet’s health without risking a lethal Counter.
```python
move("Double Kick")
```

> Dash used Double Kick!  
> It’s not very effective...  
> The Pokémon was hit 2 times!  
> The wild Wobbuffet used Mirror Coat!  
> Dash is buffeted by the hail!  
> The wild Wobbuffet is buffeted by the hail!  

### Turn 899 · 05:07:30

I’ll try the remaining Great Balls while hail weakens Wobbuffet.
```python
for i in range(3):
    if "Great Balls" not in str(press("X").get("text")): break
    press("A")
    if battle_wait().get("outcome")!="commands": break
``` end?

> A good, high-performance Poké Ball that provides a higher success rate for catching Pokémon than a standard Poké Ball.  
> You used a Great Ball.  
> The Pokémon broke free!  
> The wild Wobbuffet used Safeguard!  
> The opposing team cloaked itself in a mystical veil!  
> Dash is buffeted by the hail!  
> The wild Wobbuffet is buffeted by the hail!  

### Turn 900 · 05:08:05

I’ll throw the last Great Ball, then use regular Poké Balls if Wobbuffet keeps breaking free.
```python
for i in range(3):
    if battle_wait().get("outcome")!="commands": break
    press("X")
    press("A")
battle_wait()
```

> The wild Wobbuffet used Mirror Coat!  
> Dash is buffeted by the hail!  
> The wild Wobbuffet is buffeted by the hail!  
> A good, high-performance Poké Ball that provides a higher success rate for catching Pokémon than a standard Poké Ball.  
> You used a Great Ball.  
> It was so close, too!  
> The wild Wobbuffet used Counter!  

### Turn 901 · 05:08:40

Wobbuffet last used Counter, so I’ll finish it with Flame Charge before it can use Destiny Bond again.
```python
move("Flame Charge")
```

> Dash used Flame Charge!  
> The wild Wobbuffet fainted!  
> Your Pokémon gained Exp. Points!  
> Echo grew to Lv. 27!  

### Turn 902 · 05:09:06

I’ll heal Dash and steer left to find open ground along the wall.
```python
use_item("Super Potion","Dash")
stick(-1,0.05,54)
press("L")
wait(25)
```

> You encountered a wild Sneasel!  
> I know you can do it!  

### Turn 903 · 05:10:58

Sneasel is faster, so I’ll heal Dash before attacking.
```python
use_item("Super Potion","Dash")
```

> A medicine that can be used to revive a single Pokémon that has fainted. It also restores half of the Pokémon’s max HP.  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> Which Pokémon will you use it on?  
> You used a Super Potion.  
> Dash had its HP restored.  
> The wild Sneasel used Quick Attack!  
> Dash is buffeted by the hail!  

### Turn 904 · 05:11:29

I’ll use Double Kick to exploit Sneasel’s quadruple weakness to Fighting.
```python
move("Double Kick")
```

> The wild Sneasel used Fury Swipes!  
> The Pokémon was hit 3 times!  
> Dash used Double Kick!  
> It’s super effective!  
> The Pokémon was hit 2 times!  
> The wild Sneasel fainted!  
> Your Pokémon gained Exp. Points!  
> Dash grew to Lv. 31!  
> Tide grew to Lv. 26!  

### Turn 905 · 05:12:21

I’ll restore Dash to full health and check which way leads out of the grass.
```python
use_item("Super Potion","Dash")
```

> Make your way through the Wild Area to reach Hammerlocke!  
> A medicine that can be used to revive a single Pokémon that has fainted. It also restores half of the Pokémon’s max HP.  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> Which Pokémon will you use it on?  

### Turn 906 · 05:12:48

I’ll ride sharply left toward the clear strip beside the grass and face west.
```python
stick(-1,0.18,64)
press("L")
wait(25)
```

> You encountered a wild Snorunt!  
> I know you can do it!  

### Turn 907 · 05:13:00

I’ll run from Snorunt and continue west out of the grass.
```python
battle_wait()
pick("Run")
if battle_wait().get("outcome")=="field":
    wait(18)
    stick(-1,0,80)
    press("L")
    wait(24)
```

> You got away safely!  

### Turn 908 · 05:13:15

I’m facing south now, so I’ll turn right and ride west along the clear ground.
```python
pad([[54,[1,0]],[100,[0,1]]])
press("L")
wait(24)
```

### Turn 909 · 05:13:24

I’ll veer right onto the dirt and turn back toward Hammerlocke.
```python
stick(1,0.33,73)
press("L")
wait(25)
```

### Turn 910 · 05:13:33

I’ll ride straight toward the staircase beneath Hammerlocke’s gate.
```python
pad([[24,[0.29,1]],[148,[0,1],"B"]])
press("L")
wait(25)
```

### Turn 911 · 05:13:42

I overshot the stairs to one side, so I’ll turn left and line up with the entrance.
```python
stick(-1,-0.28,55)
press("L")
wait(26)
```

### Turn 912 · 05:13:49

I’ll dismount and turn back to get a clearer view of the stairs.
```python
press("PLUS")
wait(22)
stick(0,-1,14)
press("L")
wait(28)
```

### Turn 913 · 05:13:58

The stairs must be beyond the tower to the right, so I’ll head east along the wall.
```python
stick(1,-0.2,98)
press("L")
wait(24)
```

### Turn 914 · 05:14:07

I’ll use position feedback to move east across the plaza, then face north to locate the gate.
```python
go(57000,21100)
walk("north",450,center=True)
wait(24)
```

### Turn 915 · 05:14:18

I’ll approach the League official at the stairs and show him our three badges.
```python
stick(-0.05,1,70)
press("A")
scene()
```⁣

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

### Turn 916 · 05:14:50

I’ll head up the stairs and enter Hammerlocke.
```python
go(55700,16800)
scene()
```

### Turn 917 · 05:15:00

I’ll return to the foot of the stairs and line up facing north again.
```python
go(55800,20500)
walk("north",380,center=True)
wait(24)
```

### Turn 918 · 05:15:12

I’ll run straight ahead past the official and up the center of the stairs.
```python
stick(0,1,170)
scene()
```

> Make your way through the Wild Area to reach Hammerlocke!  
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

### Turn 919 · 05:15:52

I’ll hear what Chairman Rose has to say about Hammerlocke Stadium.
```python
scene()
```

> I hope you were listening, Ace.  
> your Pokémon into giants, though!  
> They hold far more energy than that!  
> If you’re curious, you should head to the stadium.  
> In fact, we should head inside right away!  
> region gets its energy!  

### Turn 920 · 05:16:10

I’ll head north through the arch to follow Rose into the stadium.
```python
go(19770,5000)
scene()
```

> Now, have a look at my tablet.  
> I’ve got all the information you need on it.  
> Oh! It’s time for me to get to work.  
> give me another earful.  
> you should find the vault without any issues!  

### Turn 921 · 05:16:47

I’ll leave the stadium and head back toward the Pokémon Center for supplies.
```python
stick(0,-1,60)
wait(20)
go(19770,12600)
```

> Head to the vault next! It lies elsewhere in Hammerlocke!  

### Turn 922 · 05:16:56

I’ll walk south to the intersection and turn west toward the Pokémon Center.
```python
walk_path([[19812,12780],[18300,12780]])
```

### Turn 923 · 05:17:03

I’ll round the corner and stop in front of the Pokémon Center.
```python
pad([[47,[0,-1]],[90,[-1,0]]])
```

### Turn 924 · 05:17:11

I’ll talk to Leon about Hop and the way to the vault.
```python
scene()
``` end!?

> Seems you’re doing well collecting Gym Badges.  
> Did something happen with him?  
> He was acting really odd when I ran into him.  
> for anything, and I’ve no idea what it was for!  
> hard losses in battle?  

### Turn 925 · 05:17:27

I’ll tell Leon that Hop lost to Bede.
```python
pick("He lost to that Challenger Bede")
scene()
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
> to Raihan while you’re here, Ace.  
> hurdle you’ll have to face in the Gym Challenge.  
> He should still be around the vault, if you hurry.  
> It’s down that way—on the way to Route 6.  

### Turn 926 · 05:17:50

I’ll ride west toward Raihan and the Pokémon Center by Route 6.
```python
press("PLUS")
wait(20)
pad([[163,[-1,0],"B"]])
```

### Turn 927 · 05:18:01

I’ll move away from the railing and follow the main street west.
```python
go(8500,12100)
```

### Turn 928 · 05:18:06

I’ll angle up and left around the lamppost, then continue past the shops.
```python
pad([[35,[-0.55,1]],[145,[-1,0.2]]])
```

### Turn 929 · 05:18:15

I’ll dismount and step northeast to clear the lamppost before turning west again.
```python
press("PLUS")
wait(18)
stick(0.6,1,35)
stick(-1,0.45,125)
```

> I want a cool Pokémon to be my partner!  

### Turn 930 · 05:18:26

I’ll move into the middle of the street and continue northwest past the boutiques.
```python
pad([[29,[0.35,1]],[165,[-1,0.85]]])
```

> I want a cool Pokémon to be my partner!  

### Turn 931 · 05:18:34

I’ll turn west onto the bridge and look for Raihan on the far side.
```python
pad([[42,[-1,-0.78]],[180,[-1,0]]])
```

> I want a cool Pokémon to be my partner!  

### Turn 932 · 05:18:43

I’ll step up around the bridge chain and run straight across.
```python
pad([[18,[0,1]],[235,[-1,0]]])
```

> My five favorite Pokémon? Oh, I can’t decide...  

### Turn 933 · 05:18:52

I’ll introduce myself to Raihan and ask about the vault.
```python
scene()
```

> If it isn’t the Trainer endorsed by the Champion!  
> Let’s see... What was your name again?  
> And if Leon himself recognized your potential...  
> then I guess you’ll grow into quite the Trainer.  
> up to it by earning seven Gym Badges first.  

### Turn 934 · 05:19:06

I’ll tell Raihan I’m here to visit the vault and follow him inside.
```python
pick("I’m here to visit the vault")
scene()
scene()
```

> up to it by earning seven Gym Badges first.  
> studying history certainly isn’t a bad idea.  
> I like your spirit, kid!  
> Follow me, why don’t you.  
> I’ll even spare you one of my League Cards.  
> You got Raihan’s League Card!  
> You put the League Card in your album.  
> If it’s the vault you want, it’s up those stairs there.  

### Turn 935 · 05:19:35

I’ll take the left doorway marked by the red mat to reach the stairs.
```python
stick(-1,0.22,112)
wait(22)
```

### Turn 936 · 05:19:42

I’ll move down slightly and pass through the double doors at the top of the stairs.
```python
stick(-1,-0.55,35)
wait(30)
```

### Turn 937 · 05:19:51

I’ll follow the outdoor walkway toward the next staircase.
```python
stick(0,-1,120)
```

### Turn 938 · 05:19:58

I’ll climb the stairs to the right along the castle wall.
```python
stick(1,0,148)
```

### Turn 939 · 05:20:06

I’ll backtrack to the upper staircase and head north through the vault doors.
```python
pad([[34,[-1,0]],[125,[0,1]]])
scene()
``` break-down>oh no. Need estimate hero x behind wall center 240 scale ~.18 offset -520.

### Turn 940 · 05:20:15

I’ll shift left past the pillar and climb the final flight into the vault.
```python
pad([[16,[-1,0]],[100,[0,1]]])
scene()
```

### Turn 941 · 05:20:30

I’ll join Sonia to examine the tapestries and learn about Galar’s history.
```python
scene()
```

### Turn 942 · 05:20:39

I’ll walk up to Sonia and start the conversation.
```python
stick(0,1,52)
press("A")
scene()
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

### Turn 943 · 05:21:07

I’ll point out that the tapestries show two heroes and listen to Sonia’s theory.
```python
pick("There’s two heroes?")
scene()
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

### Turn 944 · 05:21:34

I’ll leave the vault and retrace the outdoor stairs to the lower landing.
```python
stick(0,-1,65)
wait(35)
stick(0,-1,90)
stick(-1,0,65)
```

### Turn 945 · 05:21:46

I’ll walk around the corner, reenter the lobby, and go downstairs to Raihan.
```python
pad([[9,[-1,0]],[39,[0,1]],[32,[1,0]]])
wait(22)
stick(1,0,90)
scene()
```

### Turn 946 · 05:21:55

I’ll step down onto the red mat and turn right through the doorway.
```python
stick(1,-0.6,22)
wait(27)
stick(1,0,96)
scene()
```

### Turn 947 · 05:22:06

I’ll cross the lobby toward the exit and hear Raihan’s directions for Route 6.
```python
stick(1,0,48)
scene()
```

> the Galar region’s past.  
> to be our Champion, Leon.  
> Listen up, Ace.  
> Your goal is to defeat that superstar Leon.  
> along the way to Stow-on-Side!  

### Turn 948 · 05:22:19

I’ll leave the vault and locate the western Pokémon Center before Route 6.
```python
stick(0,-1,78)
wait(29)
```

### Turn 949 · 05:22:27

I’ll head west along the street toward Route 6.
```python
pad([[20,[0,-1]],[164,[-1,0]]])
```

### Turn 950 · 05:22:35

I’ll cross the rest of the bridge and check the buildings by the western gate.
```python
stick(-1,0,109)
```

> Head to Stow-on-Side next!  

### Turn 951 · 05:22:47

With Dash at full health, I’ll continue west to meet Team Yell at the sleeping Silicobra.
```python
stick(-1,0,180)
scene()
```

### Turn 952 · 05:22:55

I’ll approach Silicobra and see why Team Yell is blocking the road.
```python
stick(-1,0,85)
scene()
```

> What a cute Silicobra.  
> Just look at those adorable eyes.  
> gets a nice, peaceful sleep!  
> Pokémon, will you let me through?  
> Of course! It’d be our pleasure.  

### Turn 953 · 05:23:18

I’ll ask Team Yell to let us pass quietly, too.
```python
scene()
```

> You’re heading to Stow-on-Side, right?  
> you’ll let us through?  
> Nah, you kids are way too loud.  
> Can’t be lettin’ you through.  
> What do you say, Ace?  
> continue our Gym Challenge at Stow-on-Side...  
> I’ll battle them!  
> Let me think...  

### Turn 954 · 05:23:33

I’ll take on Team Yell with Dash leading.
```python
pick("I’ll battle them!")
scene()
battle_wait()
```

> continue our Gym Challenge at Stow-on-Side...  
> I’ll battle them!  
> Let me think...  
> Yeah, that’s the spirit!  
> wake up Silicobra, now do you?  
> choice. We have to send you packin’.  
> It’s all for the sake of Silicobra!  
> You are challenged by the Team Yell Grunt!  
> The Team Yell Grunt sent out Stunky!  
> I know you can do it!  
> The sunlight is harsh!  

### Turn 955 · 05:23:58

I’ll use Charcoal- and sun-boosted Flame Charge against Stunky.
```python
move("Flame Charge")
```

> The opposing Stunky used Feint!  
> Dash used Flame Charge!  
> Dash’s Speed rose!  
> The opposing Stunky fainted!  
> Your Pokémon gained Exp. Points!  
> The Team Yell Grunt is about to send out Linoone.  

### Turn 956 · 05:24:31

I’ll keep Dash in with the Speed boost and use Double Kick against Galarian Linoone.
```python
press("A")
press("B")
if battle_wait().get("outcome")=="commands":
    move("Double Kick")
```

> The Team Yell Grunt is about to send out Linoone.  
> Will you switch your Pokémon?  
> The Team Yell Grunt sent out Linoone!  
> Dash used Double Kick!  
> It’s super effective!  
> The Pokémon was hit 2 times!  
> The opposing Linoone fainted!  

### Turn 957 · 05:25:04

I’ll collect the experience and continue to the second grunt’s challenge.
```python
r=battle_wait()
if r.get("outcome") in ("field","quiet"):
    scene()
    battle_wait()
```

> Your Pokémon gained Exp. Points!  
> Thorn grew to Lv. 28!  
> You defeated the Team Yell Grunt!  
> Blimey, even your battles are too noisy...  
> You got 2,400 for winning!  
> Think I’ll leave this to you, Ace.  
> Keep up the pace.  
> You are challenged by the Team Yell Grunt!  
> The Team Yell Grunt sent out Liepard!  
> I know you can do it!  
> The sunlight is harsh!  

### Turn 958 · 05:25:41

I’ll use Flame Charge for the sun boost and the Speed advantage on the next turn.
```python
move("Flame Charge")
```

> The opposing Liepard used Sand Attack!  
> Dash’s accuracy fell!  
> Dash used Flame Charge!  
> Dash’s Speed rose!  

### Turn 959 · 05:26:03

I’ll use Quick Attack to finish Liepard and conserve Flame Charge PP.
```python
move("Quick Attack")
```

> Dash used Quick Attack!  
> The opposing Liepard fainted!  
> Your Pokémon gained Exp. Points!  
> Oak grew to Lv. 28!  
> Spark grew to Lv. 27!  
> You defeated the Team Yell Grunt!  
> Ugh! Why d’you ’ave to be such a bother?!  
> You got 2,400 for winning!  

### Turn 960 · 05:26:42

I’ll see Team Yell off and check on Hop after his loss to Bede.
```python
for i in range(3):
    if scene().get("outcome")!="quiet": break
```

> Silicobra might wake up after all that ruckus!  
> Then there’s no point in us stickin’ around!  
> kids holler some other day!  
> You and Raboot were brilliant together!  
> last time we battled...  
> And don’t get me wrong—I can take a loss!  
> Battling means you’ve got to lose sometimes.  
> through the mud, being so rubbish like I was...  
> And I just can’t get those words out of my head!  
> If I’m weak, then people’ll think Lee’s weak, too...  
> down! He’s the unbeatable Champion!  
> out. See you around, Ace...  

### Turn 961 · 05:27:17

I’ll wait for Silicobra to move and speak with Opal before heading up Route 6.
```python
wait(65)
scene()
```

> a look at my League Card.  
> You got Opal’s League Card!  
> You put the League Card in your album.  
> you can do when you go all out.  

### Turn 962 · 05:27:45

I’ll heal Dash and head west to scout the first trainer and grass patch.
```python
use_item("Super Potion","Dash")
stick(-1,0,86)
```

> Head to Stow-on-Side next!  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> Which Pokémon will you use it on?  

### Turn 963 · 05:28:08

I’ll challenge the nearby trainer to gain experience while the sun boosts Dash’s Fire attacks.
```python
go(27720,29975,talk=True)
scene()
battle_wait()
```

### Turn 964 · 05:28:17

I’ll turn toward the trainer and speak to her directly.
```python
stick(-1,0.45,9)
press("A")
scene()
battle_wait()
```

> You are challenged by Beauty Anita!  
> Beauty Anita sent out Clefairy!  
> I know you can do it!  
> The sunlight is harsh!  

### Turn 965 · 05:28:41

I’ll use an X Attack so Dash can knock out both Fairy types with sun-boosted Flame Charge.
```python
use_item("X Attack","Dash")
```

> A medicine that can be used to revive a single Pokémon that has fainted. It also restores half of the Pokémon’s max HP.  
> A device for catching wild Pokémon. It’s thrown like a ball at a Pokémon, comfortably encapsulating its target.  
> An item that sharply boosts the Attack stat of a Pokémon during a battle. It wears off once the Pokémon is withdrawn.  
> You used an X Attack.  
> Dash’s Attack rose sharply!  
> The opposing Clefairy used Metronome!  
> Waggling a finger let it use Dream Eater!  

### Turn 966 · 05:29:10

I’ll use Flame Charge before Clefairy can try Metronome again.
```python
move("Flame Charge")
```

> Dash used Flame Charge!  
> A critical hit!  
> Dash’s Speed rose!  
> Dash fell in love!  
> The opposing Clefairy fainted!  
> Your Pokémon gained Exp. Points!  
> Dash grew to Lv. 32!  
> Beauty Anita is about to send out Clefable.  

### Turn 967 · 05:29:48

I’ll keep Dash’s boosts and use Flame Charge on Clefable.
```python
press("A")
press("B")
if battle_wait().get("outcome")=="commands":
    move("Flame Charge")
```

> Beauty Anita is about to send out Clefable.  
> Will you switch your Pokémon?  
> Beauty Anita sent out Clefable!  
> Dash used Flame Charge!  
> Dash’s Speed rose!  
> The opposing Clefable used Metronome!  
> Waggling a finger let it use Guard Swap!  
> The opposing Clefable used Guard Swap!  
> Defense and Sp. Def with its target!  

### Turn 968 · 05:30:24

I’ll finish Clefable’s last sliver of health with Quick Attack.
```python
move("Quick Attack")
```

> Dash used Quick Attack!  
> A critical hit!  
> The opposing Clefable fainted!  
> Your Pokémon gained Exp. Points!  
> Echo grew to Lv. 28!  
> the move Screech.  
> replaced with Screech?  

### Turn 969 · 05:30:52

I’ll skip Screech for Echo and check whether Tide learns a move.
```python
pick("Keep old moves")
battle_wait()
```

> replaced with Screech?  
> Tide grew to Lv. 27!  
> You defeated Beauty Anita!  
> no matter where you go.  
> You got 2,880 for winning!  

### Turn 970 · 05:31:16

I’ll walk around Anita and check the grass for a good first Route 6 encounter.
```python
pad([[14,[0,-1]],[41,[-1,0]]])
wait(20)
```

### Turn 971 · 05:31:29

I’ll move west along the grass’s lower edge, avoiding Dugtrio and its potential Arena Trap.
```python
stick(-1,0.13,61)
```

### Turn 972 · 05:32:10

I’ll climb the ladder to the north and look for the next stretch toward Stow-on-Side.  
```python
stick(0.58,1,24)
stick(0,1,75)
```

### Turn 973 · 05:32:18

I’ll check the west side of this ledge for a way up around the pool.  
```python
stick(-1,0.42,42)
```

### Turn 974 · 05:32:23

I’ll follow the narrow path left of the pool to see where it leads.  
```python
stick(-1,0.6,55)
```

### Turn 975 · 05:32:29

I’ll try fishing here for our Route 6 encounter, since a Magikarp could become a valuable Gyarados.  
```python
press("A")
wait(26)
```

> If you see shadows in the water, you’ll likely find Pokémon lurking beneath them. Face such a shadow and press the A Button to cast your line and try to fish up a catch! If your Fishing Rod shakes, press the A Button once more to reel in a Pokémon. Try fishing wherever you spot these shadows!  

### Turn 976 · 05:32:36

I’ll close the fishing tutorial and try to reel in a bite.  
```python
press("A")
wait(75)
press("A")
wait(65)
film()
``` voyeurCopy
 output head structure? 
 actual result missing?

> If you see shadows in the water, you’ll likely find Pokémon lurking beneath them. Face such a shadow and press the A Button to cast your line and try to fish up a catch! If your Fishing Rod shakes, press the A Button once more to reel in a Pokémon. Try fishing wherever you spot these shadows!  
> You reeled your line in too fast!  

### Turn 977 · 05:32:46

I’ll cast again and give the fish a little longer to bite.  
```python
advance()
press("A")
wait(118)
press("A")
wait(60)
film()
```

> You reeled your line in too fast!  

### Turn 978 · 05:32:54

I’ll return to the lower path and continue west through the grass.  
```python
if screen().get("next_page"): advance()
go(26162,29775)
stick(0,-1,84)
stick(-1,0,85)
```

### Turn 979 · 05:33:03

I’ll line up directly above the ladder before heading down.  
```python
stick(1,0,22)
stick(0,-1,100)
``` end?

### Turn 980 · 05:33:10

I’ll go west along the base of the cliff toward the next ladder.  
```python
stick(-1,0.06,100)
if not screen().get("place"): battle_wait()
```

### Turn 981 · 05:33:16

I’ll finish climbing this ladder and check the upper path, bypassing the doctors for now.  
```python
stick(0,1,115)
```

### Turn 982 · 05:33:22

I’ll head northwest toward the trainer and the ladder behind her.  
```python
stick(-0.78,1,59)
if screen().get("text"): scene()
```

### Turn 983 · 05:33:29

I’ll check Dugtrio’s level before deciding how to handle a possible Arena Trap.  
```python
battle_wait()
```

> You encountered a wild Dugtrio!  
> I know you can do it!  
> The sunlight is harsh!  

### Turn 984 · 05:33:38

I’ll try switching to Oak, who resists Ground attacks and can outspeed Dugtrio in the sun.  
```python
pick("Pokémon")
press("DOWN")
press("A")
```

> Powers up Fire-type moves when the Pokémon’s HP is low.  
> Boosts the Pokémon’s Speed stat in harsh sunlight.  

### Turn 985 · 05:33:48

I’ll confirm the switch and use Leaf Blade if Oak gets in safely.  
```python
pick("Swap Pokémon")
s=battle_wait()["state"]
if s.get("cursor",[""])[0]=="Fight" and any(r[0]=="Oak" for r in s.get("text",[])):
    move("Leaf Blade")
```

> Boosts the Pokémon’s Speed stat in harsh sunlight.  
> Dash, switch out!  
> The wild Dugtrio used Bulldoze!  
> It’s not very effective...  
> Oak’s Speed fell!  
> The wild Dugtrio used Sucker Punch!  
> Oak used Leaf Blade!  
> It’s super effective!  
> The wild Dugtrio fainted!  
> Your Pokémon gained Exp. Points!  
> Oak grew to Lv. 29!  
> Spark grew to Lv. 28!  
> the move Charm.  
> replaced with Charm?  

### Turn 986 · 05:34:50

I’ll replace Spark’s Tail Whip with Charm to help contain dangerous physical attackers.  
```python
pick("Forget an old move")
wait(55)
press("DOWN")
press("A")
```

> replaced with Charm?  
> The user throws an electrically charged tackle at the target. This may also leave the target with paralysis.  
> The user wags its tail cutely, making opposing Pokémon less wary and lowering their Defense stats.  
> and learn Charm?  

### Turn 987 · 05:35:02

I’ll confirm Charm and heal Oak before tackling the next trainer.  
```python
pick("Yes")
battle_wait()
if screen().get("place"): use_item("Super Potion","Oak")
```

> The user wags its tail cutely, making opposing Pokémon less wary and lowering their Defense stats.  
> and learn Charm?  
> Spark forgot Tail Whip!  
> And it learned Charm instead!  
> Head to Stow-on-Side next!  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> Which Pokémon will you use it on?  

### Turn 988 · 05:35:32

I’ll face the backpacker and see which Pokémon she sends out.  
```python
scene()
```

> battle a Gym Challenger.  
> You are challenged by Backpacker Diane!  

### Turn 989 · 05:35:40

I’ll check Diane’s lead and level before committing Dash to an attack.  
```python
battle_wait()
```

> You are challenged by Backpacker Diane!  
> Backpacker Diane sent out Sawk!  
> I know you can do it!  
> The sunlight is harsh!  

### Turn 990 · 05:35:58

I’ll use an X Defense so Dash can take Sawk’s physical hits, especially a boosted Revenge.  
```python
use_item("X Defense","Dash")
``` decision={"content":""}Ѻ (none) userdatalocal? routes?

> A medicine that can be used to revive a single Pokémon that has fainted. It also restores half of the Pokémon’s max HP.  
> A device for catching wild Pokémon. It’s thrown like a ball at a Pokémon, comfortably encapsulating its target.  
> An item that sharply boosts the Attack stat of a Pokémon during a battle. It wears off once the Pokémon is withdrawn.  
> An item that sharply boosts the Sp. Atk stat of a Pokémon during a battle. It wears off once the Pokémon is withdrawn.  
> An item that sharply boosts the Sp. Def stat of a Pokémon during a battle. It wears off once the Pokémon is withdrawn.  
> An item that sharply boosts the Defense stat of a Pokémon during a battle. It wears off once the Pokémon is withdrawn.  
> You used an X Defense.  
> Dash’s Defense rose sharply!  
> The opposing Sawk used Bulk Up!  
> The opposing Sawk’s Attack rose!  
> The opposing Sawk’s Defense rose!  

### Turn 991 · 05:36:31

I’ll counter Sawk’s Bulk Up with an X Attack to give Flame Charge enough power to break through.  
```python
use_item("X Attack",None)
```

> An item that sharply boosts the Defense stat of a Pokémon during a battle. It wears off once the Pokémon is withdrawn.  
> An item that sharply boosts the Sp. Def stat of a Pokémon during a battle. It wears off once the Pokémon is withdrawn.  
> An item that sharply boosts the Sp. Atk stat of a Pokémon during a battle. It wears off once the Pokémon is withdrawn.  
> An item that sharply boosts the Attack stat of a Pokémon during a battle. It wears off once the Pokémon is withdrawn.  
> You used an X Attack.  
> Dash’s Attack rose sharply!  
> The opposing Sawk used Low Sweep!  
> Dash’s Speed fell!  

### Turn 992 · 05:36:59

I’ll use Flame Charge now to recover Speed and hit hard before Sawk can boost again.  
```python
move("Flame Charge")
```

> The opposing Sawk used Double Kick!  
> The Pokémon was hit 2 times!  
> Dash used Flame Charge!  
> The opposing Sawk endured the hit!  
> Dash’s Speed rose!  

### Turn 993 · 05:37:34

I’ll use Quick Attack to take Sawk’s last hit point before it can strike again.  
```python
move("Quick Attack")
```

> Dash used Quick Attack!  
> The opposing Sawk fainted!  
> Your Pokémon gained Exp. Points!  
> Dash grew to Lv. 33!  
> You defeated Backpacker Diane!  
> Muy dramático! Fantástico!  
> You got 2,232 for winning!  

### Turn 994 · 05:38:06

I’ll heal Dash and head past Diane toward the northwestern ladder.  
```python
use_item("Super Potion","Dash")
stick(-1,0.34,30)
stick(-0.16,1,38)
```

> Head to Stow-on-Side next!  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> Which Pokémon will you use it on?  

### Turn 995 · 05:38:30

I’ll step right to align with the ladder and climb to the next plateau.  
```python
stick(1,0,4)
stick(0,1,170)
```

### Turn 996 · 05:38:40

I’ll follow the main path west, leaving the campsite and fossil scientist behind.  
```python
stick(-1,0,110)
```

### Turn 997 · 05:38:48

I’ll descend the western ladder to look for the path around the cliffs.  
```python
stick(1,0,12)
stick(0,-1,165)
```

### Turn 998 · 05:38:57

I’ll turn back toward the campsite and check the north side of the plateau for the road into town.  
```python
stick(1,0.14,70)
stick(0.25,1,66)
```

### Turn 999 · 05:39:05

I’ll pass through the gap between the rocks and head north toward the ruins.  
```python
stick(-1,0.1,12)
stick(0,1,96)
```

### Turn 1000 · 05:39:13

I’ll check the eastern edge of the campsite for a way around this ledge and collect the nearby TM.  
```python
stick(1,-0.35,43)
print(screen().get("candidates"))
```

### Turn 1001 · 05:39:19

I’ll walk back to the yellow Poké Ball and pick up the TM.  
```python
stick(-1,0,14)
press("A")
advance()
```

### Turn 1002 · 05:39:30

I’ll skirt the tent to the south and check whether the ramp by the fossil scientist leads through.  
```python
scene()
stick(-0.6,-1,27)
stick(-1,0,79)
```

> The user burrows into the ground, then attacks on the next turn.  

### Turn 1003 · 05:39:44

I’ll dismiss the TM description and head west past the tent.  
```python
press("B")
stick(-0.6,-1,27)
stick(-1,0,79)
```

> The user burrows into the ground, then attacks on the next turn.  

### Turn 1004 · 05:39:52

I’ll take the ramp northwest and look for the road behind the fossil scientist.  
```python
stick(-0.57,1,69)
```

### Turn 1005 · 05:39:58

I’ll check whether the narrow strip by the tree connects to the road.  
```python
stick(0.35,1,65)
``` end?

### Turn 1006 · 05:40:06

This plateau is a dead end, so I’ll return to the ladder by Diane and try the eastern climb instead.  
```python
walk_path([[23200,27790],[23480,28055],[23925,28255],[23900,28690]],tol=60)
```

### Turn 1007 · 05:40:13

I’ll line up with the eastern ladder and descend to Diane’s level.  
```python
stick(1,-0.23,23)
stick(0,-1,179)
``` direct to=second? N/A

### Turn 1008 · 05:40:22

I’ll nudge left to center on the rungs and climb down.  
```python
stick(-1,0,4)
stick(0,-1,170)
```

### Turn 1009 · 05:40:31

I’ll move around Diane and follow the upper edge of the grass east.  
```python
stick(-0.14,-1,36)
stick(1,0.32,71)
```

### Turn 1010 · 05:40:38

I’ll go around the rock and climb the ladder to the right.  
```python
pad([[18,[0.23,-1]],[13,[1,0]],[175,[0,1]]])
```

### Turn 1011 · 05:40:47

I’ll follow the path northeast and check the next trainer’s lead if she challenges me.  
```python
stick(0.67,1,67)
s=screen()
if s.get('text') or not s.get("place"):
    if scene()["outcome"]=="battle": battle_wait()
```

> You are challenged by Model Nicola!  
> Model Nicola sent out Skorupi!  
> I know you can do it!  
> The sunlight is harsh!  

### Turn 1012 · 05:41:09

I’ll use sun-boosted Flame Charge against Skorupi’s Fire weakness.  
```python
move("Flame Charge")
```

> Dash used Flame Charge!  
> It’s super effective!  
> Dash’s Speed rose!  
> The opposing Skorupi fainted!  
> Your Pokémon gained Exp. Points!  
> Thorn grew to Lv. 29!  
> Model Nicola is about to send out Pawniard.  

### Turn 1013 · 05:41:37

I’ll keep Dash in and use Flame Charge again against Pawniard’s Steel typing.  
```python
press("A")
press("B")
if battle_wait()["outcome"]=="commands":
    move("Flame Charge")
```

> Model Nicola is about to send out Pawniard.  
> Will you switch your Pokémon?  
> Model Nicola sent out Pawniard!  
> Dash used Flame Charge!  
> It’s super effective!  
> The opposing Pawniard fainted!  
> Your Pokémon gained Exp. Points!  
> Echo grew to Lv. 29!  
> Tide grew to Lv. 28!  
> You defeated Model Nicola!  
> will never fade.  
> You got 3,600 for winning!  

### Turn 1014 · 05:42:23

I’ll head north past Nicola and around the bend toward Stow-on-Side.  
```python
stick(0.32,1,100)
```

### Turn 1015 · 05:42:30

I’ll follow the passage northwest toward the sunlit road.  
```python
stick(-0.47,1,103)
if screen().get("text"): scene()
```

> Pokémon is art, too, if we both give it our all!  
> You are challenged by Artist Duncan!  

### Turn 1016 · 05:42:39

I’ll check Duncan’s lead and use X Defense if it’s Koffing to guard against Self-Destruct.  
```python
s=battle_wait()["state"]
if any(t[0]=="Koffing" for t in s.get("text",[])):
    use_item("X Defense",None)
```

> You are challenged by Artist Duncan!  
> Artist Duncan sent out Koffing!  
> I know you can do it!  
> The sunlight is harsh!  
> Neutralizing gas filled the area!  
> A medicine that can be used to revive a single Pokémon that has fainted. It also restores half of the Pokémon’s max HP.  
> A device for catching wild Pokémon. It’s thrown like a ball at a Pokémon, comfortably encapsulating its target.  
> An item that sharply boosts the Attack stat of a Pokémon during a battle. It wears off once the Pokémon is withdrawn.  
> An item that sharply boosts the Sp. Atk stat of a Pokémon during a battle. It wears off once the Pokémon is withdrawn.  
> An item that sharply boosts the Sp. Def stat of a Pokémon during a battle. It wears off once the Pokémon is withdrawn.  
> An item that sharply boosts the Defense stat of a Pokémon during a battle. It wears off once the Pokémon is withdrawn.  
> You used an X Defense.  
> Dash’s Defense rose sharply!  
> The opposing Koffing used Self-Destruct!  
> The opposing Koffing fainted!  
> The effects of the neutralizing gas wore off!  
> Your Pokémon gained Exp. Points!  

### Turn 1017 · 05:43:45

I’ll switch to Oak for a super-effective Leaf Blade against Sudowoodo.  
```python
press("A")
pick("Switch Pokémon")
press("DOWN")
press("A")
s=screen()
if s.get("cursor",[""])[0]=="Swap Pokémon":
    pick("Swap Pokémon")
    if battle_wait()["outcome"]=="commands": move("Leaf Blade")
```

> Artist Duncan is about to send out Sudowoodo.  
> Will you switch your Pokémon?  
> Powers up Fire-type moves when the Pokémon’s HP is low.  
> Boosts the Pokémon’s Speed stat in harsh sunlight.  
> Dash, switch out!  
> Artist Duncan sent out Sudowoodo!  
> Oak used Leaf Blade!  
> It’s super effective!  
> The opposing Sudowoodo used Rock Slide!  
> Oak restored its health using its Sitrus Berry!  

### Turn 1018 · 05:44:32

I’ll finish Sudowoodo with a second Leaf Blade before it can use Rock Slide again.  
```python
move("Leaf Blade")
```

> Oak used Leaf Blade!  
> It’s super effective!  
> The opposing Sudowoodo fainted!  
> Your Pokémon gained Exp. Points!  
> Oak grew to Lv. 30!  
> Spark grew to Lv. 29!  
> You defeated Artist Duncan!  
> completely fascinated by them.  
> You got 1,984 for winning!  

### Turn 1019 · 05:45:11

I’ll ride northwest through the passage toward Stow-on-Side.  
```python
press("PLUS")
stick(-0.58,1,52)
```

### Turn 1020 · 05:45:20

I’ll turn west and boost along the railing toward the town entrance.  
```python
pad([[12,[-1,0]],[4,[-1,0],"B"],[80,[-1,0]]])
```

### Turn 1021 · 05:45:32

I’ll walk northwest to Stow-on-Side’s Pokémon Center and get the team healed.  
```python
stick(-0.88,1,36)
stick(0,1,34)
```

### Turn 1022 · 05:45:41

I’ll speak to the nurse and accept her offer to restore the team.  
```python
stick(0,1,66)
press("A")
s=advance()["state"]
if any(t[0]=="Yes" for t in s.get("text",[])):
    pick("Yes")
    scene()
```

> Hello, and welcome to the Pokémon Center.  
> Would you like to rest your Pokémon?  
> I’ll take your Pokémon for a few seconds, then.  

### Turn 1023 · 05:45:57

I’ll finish healing and head to the right-hand counter to restock supplies.  
```python
scene()
stick(1,-0.46,36)
```

> rest of your team should be all better now!  
> We hope to see you again!  
> Wedgehurst Station now.  

### Turn 1024 · 05:46:08

I’ll approach the clerk and check which healing items and escape items are available.  
```python
stick(-0.62,1,20)
press("A")
advance()
pick("I’m here to buy")
```

> Welcome to the Poké Mart!  
> May I help you?  
> A device for catching wild Pokémon. It’s thrown like a ball at a Pokémon, comfortably encapsulating its target.  

### Turn 1025 · 05:46:18

I’ll buy eleven Super Potions and check the bottom of the list for Poké Dolls.  
```python
for _ in range(3): press("DOWN")
press("A")
press("RIGHT")
press("A")
pick("Yes")
advance()
```

> A device for catching wild Pokémon. It’s thrown like a ball at a Pokémon, comfortably encapsulating its target.  
> A good, high-performance Poké Ball that provides a higher success rate for catching Pokémon than a standard Poké Ball.  
> A spray-type medicine for treating wounds. It can be used to restore 20 HP to a single Pokémon.  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> So how many Super Potions?  
> So you want 11 Super Potions?  
> It’ll be 7,700. All right?  
> Then here you are.  
> Thank you for your business!  

### Turn 1026 · 05:46:31

I’ll scroll up past the first item to check the end of the shop list.  
```python
press("B")
for _ in range(4): press("UP")
```

> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> Then here you are.  
> Thank you for your business!  
> A spray-type medicine for treating wounds. It can be used to restore 20 HP to a single Pokémon.  
> A good, high-performance Poké Ball that provides a higher success rate for catching Pokémon than a standard Poké Ball.  
> A device for catching wild Pokémon. It’s thrown like a ball at a Pokémon, comfortably encapsulating its target.  
> A doll that attracts the attention of a Pokémon. It guarantees escape from any battle with wild Pokémon.  

### Turn 1027 · 05:46:41

I’ll buy eleven Poké Dolls for guaranteed escapes, then leave the shop.  
```python
press("A")
press("RIGHT")
press("A")
pick("Yes")
press("B")
press("B")
press("B")
advance()
```

> A doll that attracts the attention of a Pokémon. It guarantees escape from any battle with wild Pokémon.  
> So how many Poké Dolls?  
> So you want 11 Poké Dolls?  
> It’ll be 3,300. All right?  
> Then here you are.  
> Thank you for your business!  
> Is there anything else I can do for you?  

### Turn 1028 · 05:46:56

I’ll take a strategy break to review the team and choose a safe way to train before Hop and Bea.  
```python
strategy_time("Reached Stow-on-Side Center, healed and bought Poké Dolls. Review race, team and Bag, plan efficient safe Cinderace training before Hop and Bea.")
```

### Strategy time · 05:47:30

We have a lead of over four hours and no losses, so there’s room to train without gambling on a close Gym battle. I’ll prioritize evolving Dash, then use our type advantages against Hop and prepare a boosted Cinderace sweep for Bea.

```python
plan_write("10:13:54 vs Opus 14:37:47 Motostoke Stadium 2 badges 4 losses. Us 3 badges 0 losses. Champion first, then minimize race real+game time +1h/death. No level caps. Fast text, Switch, Battle Effects ON required, autosave ON. Finished Hammerlocke Rose stadium, Leon, Raihan vault Sonia, Route 6 Yell, Anita, Diane, Nicola, Duncan. Reached Stow-on-Side Center via Route 6 x21851 z25071; inside at right clerk, healed, bought 11 Super Potions and 11 Poké Dolls. Exit southwest x1050 z1404 then down. Make sure Stow-on-Side registered on town map for return flight, avoid triggering Hop west at stairs until ready. Story next Hop, then Bea Gym. Route 6 used Dugtrio KO, TM15 Dig picked up near camp. Catch limit 35.\nTeam full HP/Atk/Def/SpA/SpD/Spe: Dash male Raboot 33 Blaze Charcoal Dynamax level 2 94/71/50/45/48/70 Double Kick Flame Charge slot2 Headbutt Quick Attack. Oak Shiftry 30 Chlorophyll Sitrus CONSUMED 100/69/46/59/49/64 Leaf Blade Razor Leaf Astonish Growth; reminder Sucker Punch Extrasensory etc never Explosion. Spark Boltund 29 Strong Jaw 81/67/48/63/42/75 Spark Charm Nuzzle Bite. Echo Riolu 29 Inner Focus 64/51/33/27/38/45 friendship daytime, TR Aura Sphere. Tide blue Shellos 28 Sticky Hold 82/41/36/40/36/26 Harden Recover Water Pulse Ancient Power evolves Gastrodon 30. Thorn Skorupi 29 70/34/60/28/42/42 resists Fighting 4x. Box Riff Linoone 24 Pickup, Flint Vesper Hazel Maple. ₽49536, Big Mushroom, 16 Super Potions 11 Poké Dolls 3 Antidotes 5 Burn Heals 16 Poké 1 Premier 0 Great 4 X Attack 1 X Defense 3 each X SpAtk/SpDef.\nNext plan: fly to Motostoke lower Center x29900 z17315 right vendor restock X Attack (~8-10) and X Defense (~5) before gym; buy a few Great Balls and Paralyze Heals if useful. Train Dash to 35 Cinderace learns Pyro Ball over Headbutt (keep Flame Charge accuracy/speed and Quick Attack priority), aim ~39-42 by Bea. Safe type-advantaged low star Wild Area beam raids for candies, no need catch (only first nondupe per zone, nickname all). Prioritize 2 star Grass Bug Steel Ice Max Flare; avoid dangerous coverage, faints fatal. Use all Exp candy, Rare Candy, Dynamax Candy on Dash. Alternative grind sun Route 6 visible Maractus / neutral easy KOs Flame Charge. Avoid strong wanderers, Poké Doll guaranteed escape incl Arena Trap and Wobbuffet. Bike PLUS B boost, walk center=True. Heal liberally. Switch Spark to lead vs Hop Cramorant 4x Spark, Oak vs Silicobra Leaf Blade, Dash vs Toxel Thwackey. Return Center then Gym. Watch for Counter, Revenge and Rock moves on trainers. Bea Hitmontop 34 Intimidate Counter Revenge Triple Kick Quick Attack, Pangoro 34, Sirfetch'd 35, GMax Machamp 36. Full overleveled Cinderace X Defense then X Attack x2-3 to +3/+5 on Hitmontop, heal up, guarantee OHKO Flame Charge (Counter fatal otherwise), Dynamax Max Flare Pyro Ball sweep remaining three in sun. Beware crit HP, possible Detect. Keep Oak away. Reassess. Controls scene() repeat quiet, battle_wait, switch announcement A B battle_wait to stay, move ends block. Use strategy_time again if needed.")
say("Thanks! I’m rooting for both of us to reach the Champion’s stage. See you there!")
```

### Turn 1029 · 05:47:34

I’ll leave the Pokémon Center and make sure Stow-on-Side registers as a Flying Taxi destination.  
```python
stick(-1,-0.66,23)
stick(0,-1,36)
wait(65)
```

### Turn 1030 · 05:47:44

I’ll walk a short way west into town and check the story objective.  
```python
stick(-1,-0.37,42)
press("X")
```

> Head to Stow-on-Side next!  

### Turn 1031 · 05:47:50

I’ll open the Town Map to check the local taxi marker and locate Motostoke.  
```python
press("PLUS")
wait(45)
```

> Head to Stow-on-Side next!  

### Turn 1032 · 05:47:57

I’ll verify that the Flying Taxi can return us to Stow-on-Side before leaving.  
```python
press("A")
```

> Head to Stow-on-Side next!  

### Turn 1033 · 05:48:03

Stow-on-Side is unlocked, so I’ll move the map cursor southeast toward Motostoke.  
```python
press("B")
stick(0.56,-1,37)
```

> Head to Stow-on-Side next!  

### Turn 1034 · 05:48:11

I’ll correct northwest to center the map on Motostoke’s lower Pokémon Center.  
```python
stick(-1,0.45,15)
```

> Head to Stow-on-Side next!  

### Turn 1035 · 05:48:17

Since the cursor is near Rolling Fields, I’ll visit the southern Wild Area first to look for safe raids.  
```python
stick(0.46,-1,4)
press("A")
```

> Head to Stow-on-Side next!  
> to the Meetup Spot?  

### Turn 1036 · 05:48:23

I’ll fly to the Meetup Spot and scan Rolling Fields for raid beams.  
```python
pick("Yes")
wait(160)
```

> Head to Stow-on-Side next!  
> to the Meetup Spot?  

### Turn 1037 · 05:48:36

I’ll ride north through the fence opening to get a wider view of the Wild Area.  
```python
press("PLUS")
walk("north",3700,center=True)
```

### Turn 1038 · 05:48:44

I’ll turn west toward Dappled Grove to look for Grass- or Bug-type raid dens.  
```python
walk("west",3600,center=True)
wait(25)
```

> You found a note! Did someone drop it here?  

### Turn 1039 · 05:48:53

I’ll clear the note and ride left of Onix, keeping clear of the grass where possible.  
```python
advance()
if not screen().get("text"):
    stick(-0.68,1,72)
    press("L")
    wait(25)
```

> in the Wild Area are strong!  

### Turn 1040 · 05:49:01

I’ll finish reading the warning and steer past Onix on the left.  
```python
scene()
stick(-0.65,1,76)
press("L")
wait(25)
```

### Turn 1041 · 05:49:12

I’ll angle right around the tree and ride toward the red glow in the grove.  
```python
pad([[32,[0.74,1]],[4,[0.25,1],"B"],[68,[0.15,1]]])
press("L")
wait(22)
```

### Turn 1042 · 05:49:20

I’ll approach the nearest red beam on the left and inspect the den.  
```python
stick(-0.83,1,45)
press("A")
```

### Turn 1043 · 05:49:27

I’ll dismount and walk to the den at the right edge of the path.  
```python
press("PLUS")
stick(1,0.57,36)
press("A")
```

### Turn 1044 · 05:49:35

I’ll step up to the glowing stones and check the raid’s difficulty and typing.  
```python
stick(-0.38,1,10)
press("A")
advance()
```

> There’s energy pouring out from the den!  

### Turn 1045 · 05:49:43

I’ll collect the Watts and reveal the raid silhouette.  
```python
press("A")
wait(45)
press("A")
wait(45)
```

> You gained 300 W!  

### Turn 1046 · 05:49:54

I’ll skip this one-star Ground raid and head toward the next beam for a better matchup and more Exp. Candy.  
```python
press("B")
wait(30)
if not screen().get("text"):
    press("PLUS")
    stick(0.4,1,95)
    press("L")
    wait(20)
```

### Turn 1047 · 05:50:05

I’ll ride downhill toward the red beam to the left of the lake.  
```python
stick(-0.48,1,100)
press("L")
wait(24)
```

### Turn 1048 · 05:50:13

I’ll close the distance to the lakeside den and check for an interaction.  
```python
stick(-0.147,1,45)
press("A")
```

### Turn 1049 · 05:50:53

I’ll run from Tyrogue and check our position near the raid den. 
```python
press("UP")
press("A")
wait(160)
```

> You got away safely!  

### Turn 1050 · 05:51:07

I’ll steer slightly left toward the beam and inspect the den. 
```python
stick(-0.29,1,50)
press("A")
advance()
```

### Turn 1051 · 05:51:13

I’ll rotate the camera to locate the den behind us. 
```python
pad([[46,[0,0],"", [1,0]]])
```

### Turn 1052 · 05:51:19

I’ll dismount for precision and walk up to the den on the right. 
```python
press("PLUS")
wait(25)
stick(0.95,1,30)
press("A")
advance()
```

### Turn 1053 · 05:51:27

I’ll take a few steps diagonally left to face the den and collect its Watts. 
```python
stick(-0.4,1,8)
press("A")
advance()
```

> There’s energy pouring out from the den!  

### Turn 1054 · 05:51:32

I’ll check the raid’s difficulty and typing before committing Dash. 
```python
press("A")
press("A")
wait(55)
```

> There’s energy pouring out from the den!  
> You gained 300 W!  

### Turn 1055 · 05:51:41

I’ll take this low-risk one-star raid with NPC allies for a quick candy reward. 
```python
press("DOWN")
press("A")
battle_wait()
```

> Some Trainers will join the battle.  

### Turn 1056 · 05:51:48

I’ll confirm the allies and use Max Flare to aim for a one-hit win. 
```python
press("A")
wait(260)
s=battle_wait()
if "Fight" in str(s.get("state",{}).get("text")):
    max_move("Flame Charge")
```

> Some Trainers will join the battle.  
> Pidove appeared!  
> Ivy’s Weavile is exerting its pressure!  
> Dynamax Energy gathered around Ace!  

### Turn 1057 · 05:52:26

I’ll confirm Pidove as the target and wait for the raid result. 
```python
press("A")
battle_wait()
```

### Turn 1058 · 05:52:39

I’ll let the Dynamax animation and Max Flare play through to the next decision. 
```python
for _ in range(6):
    if battle_wait()["outcome"]!="quiet": break
```

> Freya’s Eevee used Helping Hand!  
> Freya’s Eevee is ready to help Weavile!  
> Ivy’s Weavile used Ice Shard!  
> It’s super effective!  
> Ace’s Dash used Max Flare!  
> The sunlight turned harsh!  
> Pidove is weak!  
> Throw a Poké Ball now!  

### Turn 1059 · 05:53:26

I’ll decline the catch and check how much experience the raid rewards can give Dash. 
```python
pick("Don’t Catch")
wait(130)
```

> Pidove disappeared somewhere into the den...  
> You defeated Pidove!  

### Turn 1060 · 05:53:40

I’ll collect the rewards and look for a higher-star den, since this one gave just 1,300 experience. 
```python
press("A")
wait(140)
```

### Turn 1061 · 05:53:51

I’ll bike across the clearing toward the red beam beyond the path. 
```python
press("PLUS")
wait(20)
stick(.4,1,92)
press("L")
wait(25)
``` goals?

### Turn 1062 · 05:54:02

That beam lines up with the Diglett den we already checked, so I’ll scan toward the lake for another one. 
```python
pad([[55,[0,0],"",[-1,0]]])
film()
``` implementation commit message?

### Turn 1063 · 05:54:09

I’ll use the raid candies on Dash, then head back toward Route 6 for more reliable training. 
```python
press("X")
wait(20)
```

> Head to Stow-on-Side next!  

### Turn 1064 · 05:54:17

I’ll open the Bag and locate the candy pocket. 
```python
press("A")
wait(35)
``` end turn the assistant to=??? channel (analysis) code? external calls unavailable.

> Head to Stow-on-Side next!  
> There’s a blizzard somewhere in the Wild Area!  
> There’s a thunderstorm somewhere in the Wild Area!  

### Turn 1065 · 05:54:21

I’ll reselect the Bag to get past the rotating weather notices. 
```python
press("LEFT")
press("RIGHT")
press("A")
wait(35)
```

> There’s a thunderstorm somewhere in the Wild Area!  
> Head to Stow-on-Side next!  
> There’s a blizzard somewhere in the Wild Area!  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  

### Turn 1066 · 05:54:29

I’ll move to Other Items and select the first experience candy. 
```python
for _ in range(4): s=press("RIGHT")
if "Exp. Candy XS" in str(s["text"]):
    pick("Exp. Candy XS")
```

> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> A device for catching wild Pokémon. It’s thrown like a ball at a Pokémon, comfortably encapsulating its target.  
> An item that sharply boosts the Attack stat of a Pokémon during a battle. It wears off once the Pokémon is withdrawn.  
> A Berry to be consumed by Pokémon. If a Pokémon holds one, it can recover from paralysis on its own in battle.  
> An item to be held by a Pokémon. A Pokémon holding this peculiar stone is prevented from evolving.  

### Turn 1067 · 05:54:37

I’ll give Dash all five XS candies together. 
```python
press("DOWN")
press("DOWN")
press("A")
pick("Use this item")
press("A")
press("DOWN")
press("A")
wait(50)
```

> An item to be held by a Pokémon. A Pokémon holding this peculiar stone is prevented from evolving.  
> A candy that is packed with energy. When consumed, it will raise the Dynamax Level of a single Pokémon by one. A higher level means higher HP when Dynamaxed.  
> A candy that is packed with energy. When consumed, it will grant a single Pokémon a very small amount of Exp. Points.  
> Which Pokémon will you use it on?  

### Turn 1068 · 05:54:47

I’ll confirm Dash and wrap the quantity down from one to five. 
```python
press("A")
press("DOWN")
press("A")
wait(45)
press("B")
```

> A candy that is packed with energy. When consumed, it will grant a single Pokémon a very small amount of Exp. Points.  
> Which Pokémon will you use it on?  
> do you want to use?  
> Your Pokémon gained Exp. Points!  

### Turn 1069 · 05:55:00

I’ll finish the experience display and use the small candy on Dash to reach level 34. 
```python
s=screen()
if "Favorite" not in str(s.get("text")):
    press("B")
    wait(25)
if "Favorite" in str(screen().get("text")):
    press("B")
    press("B")
    wait(22)
    use_item("Exp. Candy S","Dash")
```

> A candy that is packed with energy. When consumed, it will grant a single Pokémon a very small amount of Exp. Points.  
> A candy that is packed with energy. When consumed, it will grant a single Pokémon a small amount of Exp. Points.  
> Head to Stow-on-Side next!  
> Which Pokémon will you use it on?  
> Your Pokémon gained Exp. Points!  

### Turn 1070 · 05:55:28

I’ll clear the level-up panels and return to the Bag. 
```python
press("B")
wait(75)
for _ in range(6):
    s=press("B")
    if "Favorite" in str(s.get("text")): break
```

> A candy that is packed with energy. When consumed, it will grant a single Pokémon a small amount of Exp. Points.  
> Your Pokémon gained Exp. Points!  
> Dash grew to Lv. 34!  

### Turn 1071 · 05:55:42

I’ll use the Dynamax Candy on Dash and open the Town Map for the trip to Motostoke. 
```python
press("A")
pick("Use this item")
pick("Dash")
for _ in range(4):
    s=press("B")
    if "TOWN MAP" in str(s.get("text")):
        press("PLUS")
        wait(35)
        break
```

> A candy that is packed with energy. When consumed, it will raise the Dynamax Level of a single Pokémon by one. A higher level means higher HP when Dynamaxed.  
> Which Pokémon will you use it on?  
> Its Dynamax Level increased by 1!  
> An item to be held by a Pokémon. A Pokémon holding this peculiar stone is prevented from evolving.  
> Head to Stow-on-Side next!  

### Turn 1072 · 05:55:56

I’ll move the map cursor north to Motostoke’s lower Pokémon Center and take a Flying Taxi there. 
```python
s=stick(.31,1,7)
if "Motostoke" in str(s.get("text")):
    press("A")
    pick("Yes")
    wait(160)
```

> Head to Stow-on-Side next!  

### Turn 1073 · 05:56:02

I’ll shift the cursor a little farther north into the city. 
```python
s=stick(0,1,2)
if "Motostoke" in str(s.get("text")):
    press("A")
    pick("Yes")
    wait(155)
```

> Head to Stow-on-Side next!  

### Turn 1074 · 05:56:07

I’ll hold up longer to scroll the map and reveal Motostoke’s taxi stops. 
```python
stick(0,1,7)
wait(20)
```

> Head to Stow-on-Side next!  

### Turn 1075 · 05:56:13

I’ll confirm the flight and enter the Pokémon Center for battle supplies. 
```python
press("A")
pick("Yes")
s=wait(165)
if abs(s["pos"][0]-29900)<600:
    stick(0,1,32)
    wait(55)
```

> Head to Stow-on-Side next!  

### Turn 1076 · 05:56:35

I’ll dismount, return to the taxi drop-off point, and turn left into the Center. 
```python
press("PLUS")
wait(20)
go(29900,17360)
stick(-1,0,24)
wait(65)
```

### Turn 1077 · 05:56:47

I’ll step right to line up with the doors and go inside. 
```python
stick(.6,1,11)
stick(0,1,14)
wait(50)
```

### Turn 1078 · 05:56:56

I’ll approach the rightmost clerk and open the battle item shop. 
```python
go(1770,690,talk=True)
advance()
```

### Turn 1079 · 05:57:05

I’ll talk to the clerk directly in front of us and ask to buy. 
```python
press("A")
advance()
if "I’m here to buy" in str(screen().get("text")):
    pick("I’m here to buy")
```

> Welcome to the Poké Mart!  
> May I help you?  
> A remedial Poké Ball that restores the HP of a Pokémon caught with it and eliminates any status conditions.  

### Turn 1080 · 05:57:14

I’ll buy 11 X Attacks to stock up for several upcoming Gyms. 
```python
for _ in range(3):press("DOWN")
press("A")
press("RIGHT")
press("A")
pick("Yes")
advance()
```

> A remedial Poké Ball that restores the HP of a Pokémon caught with it and eliminates any status conditions.  
> A somewhat different Poké Ball that is more effective when attempting to catch Water- or Bug-type Pokémon.  
> A somewhat different Poké Ball that becomes more effective the lower the level of the wild Pokémon.  
> An item that sharply boosts the Attack stat of a Pokémon during a battle. It wears off once the Pokémon is withdrawn.  
> So how many X Attacks?  
> So you want 11 X Attacks?  
> It’ll be 11,000. All right?  
> Then here you are.  
> Thank you for your business!  

### Turn 1081 · 05:57:26

I’ll buy five X Defenses, then leave the shop. 
```python
press("B")
press("DOWN")
press("A")
for _ in range(4):press("UP")
press("A")
pick("Yes")
for _ in range(4):press("B")
```

> An item that sharply boosts the Attack stat of a Pokémon during a battle. It wears off once the Pokémon is withdrawn.  
> Then here you are.  
> Thank you for your business!  
> An item that sharply boosts the Defense stat of a Pokémon during a battle. It wears off once the Pokémon is withdrawn.  
> So how many X Defenses?  
> So you want 5 X Defenses?  
> It’ll be 10,000. All right?  
> Is there anything else I can do for you?  

### Turn 1082 · 05:57:46

I’ll leave the Center and open the map to fly back to Stow-on-Side. 
```python
go(1050,1380)
stick(0,-1,26)
wait(65)
press("X")
press("PLUS")
wait(40)
```

> Head to Stow-on-Side next!  

### Turn 1083 · 05:57:59

I’ll use the Next Destination shortcut to center the map on Stow-on-Side. 
```python
press("Y")
wait(30)
```

> Head to Stow-on-Side next!  

### Turn 1084 · 05:58:06

I’ll fly to Stow-on-Side and head south toward Route 6 to train Dash for evolution. 
```python
press("A")
pick("Yes")
wait(145)
walk("south",1900)
```

> Head to Stow-on-Side next!  

### Turn 1085 · 05:58:21

I’ll walk south through the town boundary and look for the nearest patch of grass. 
```python
stick(0,-1,100)
```

### Turn 1086 · 05:58:28

I’ll follow the road east past the sign to the Route 6 exit. 
```python
stick(1,0,65)
```

### Turn 1087 · 05:58:35

I’ll continue down the stairs toward the wild Pokémon on Route 6. 
```python
stick(1,-0.25,95)
```

### Turn 1088 · 05:58:42

I’ll head east along the flat stretch toward the artist and grass. 
```python
stick(1,0,115)
```

### Turn 1089 · 05:58:48

I’ll turn south around the cliff toward the trainer’s plateau. 
```python
walk("south",2100)
```

### Turn 1090 · 05:58:53

I’ll pass the defeated artist and check the grass beyond the tunnel. 
```python
stick(0,-1,65)
```

### Turn 1091 · 05:58:59

I’ll keep walking south until the path opens up. 
```python
stick(0,-1,80)
```

### Turn 1092 · 05:59:04

I’ll follow the cliff edge southwest to find the nearest grass patch. 
```python
stick(-0.85,-1,69)
```

### Turn 1093 · 05:59:10

I’ll descend the ladder and inspect the lower terrace for Maractus. 
```python
stick(0,-1,76)
```

### Turn 1094 · 05:59:15

I’ll finish climbing down and check the tall grass to the left. 
```python
stick(0,-1,74)
```

### Turn 1095 · 05:59:21

I’ll engage the nearby wild Pokémon and check the matchup before attacking. 
```python
stick(-1,0.25,25)
battle_wait()
```

### Turn 1096 · 05:59:28

I’ll move through the grass away from Yamask to look for a safer matchup. 
```python
stick(-1,.45,22)
stick(.85,-.45,48)
battle_wait()
```

### Turn 1097 · 05:59:39

I’ll head down the next ladder to scout the larger grass patches below. 
```python
stick(-1,-.25,32)
stick(0,-1,133)
battle_wait()
```

### Turn 1098 · 05:59:51

I’ll sidestep right to align with the ladder and descend. 
```python
stick(1,0,9)
stick(0,-1,130)
```

### Turn 1099 · 06:00:00

I’ll move right into the grass, staying clear of the double battle to the left. 
```python
stick(1,-.42,34)
battle_wait()
``` sa cilin_matched_viewpoint_fading soundly yes.

### Turn 1100 · 06:00:06

I’ll approach the Maractus on the right and use Flame Charge if we encounter it. 
```python
stick(1,0,29)
s=battle_wait()
if "Maractus" in str(s.get("state",{}).get("text")) and s["outcome"]=="commands":
    move("Flame Charge")
```

### Turn 1101 · 06:00:12

I’ll turn northwest into Maractus and attack with Flame Charge. 
```python
stick(-.5,1,15)
wait(115)
s=battle_wait()
if s["outcome"]=="commands" and "Maractus" in str(s): move("Flame Charge")
```

> You encountered a wild Maractus!  
> I know you can do it!  
> The sunlight is harsh!  
> The wild Maractus used Sucker Punch!  
> Dash used Flame Charge!  
> It’s super effective!  
> The wild Maractus fainted!  
> Your Pokémon gained Exp. Points!  

### Turn 1102 · 06:00:51

I’ll continue east along the grass in search of another Maractus. 
```python
stick(1,-.25,52)
s=battle_wait()
if s["outcome"]=="commands" and "Maractus" in str(s): move("Flame Charge")
```

### Turn 1103 · 06:00:58

I’ll double back toward the Maractus that appeared uphill on the left. 
```python
stick(-1,.27,48)
s=battle_wait()
if s["outcome"]=="commands" and "Maractus" in str(s): move("Flame Charge")
```

> You encountered a wild Maractus!  
> I know you can do it!  
> The sunlight is harsh!  
> The wild Maractus used Sweet Scent!  

### Turn 1104 · 06:01:48

I’ll collect the experience and look for another Maractus in the grass.
```python
battle_wait()
wait(25)
```

> Your Pokémon gained Exp. Points!  

### Turn 1105 · 06:01:56

I’ll head west along the grass to check the next group of spawns.
```python
go(24780,30190)
```

### Turn 1106 · 06:02:00

I’ll continue uphill and use Flame Charge if Dash meets another Maractus.
```python
stick(-1,0.12,41)
r=battle_wait()
if r.get("outcome")=="commands" and "Maractus" in str(r):
    move("Flame Charge")
```

> You encountered a wild Helioptile!  
> I know you can do it!  
> The sunlight is harsh!  

### Turn 1107 · 06:02:14

I’ll use the sunlight and Dash’s Charcoal to knock out Helioptile with Flame Charge.
```python
move("Flame Charge")
```

> Dash used Flame Charge!  
> The wild Helioptile fainted!  
> Your Pokémon gained Exp. Points!  

### Turn 1108 · 06:02:34

I’ll ride east through the grass, targeting Maractus or Helioptile for more experience.
```python
stick(1,-0.18,77)
r=battle_wait()
if r.get("outcome")=="commands" and any(n in str(r) for n in ["Maractus","Helioptile"]):
    move("Flame Charge")
```

### Turn 1109 · 06:02:42

I’ll check the grass past the ledge for higher-experience targets.
```python
stick(1,0.23,60)
r=battle_wait()
if r.get("outcome")=="commands" and any(n in str(r) for n in ["Maractus","Helioptile"]):
    move("Flame Charge")
```

### Turn 1110 · 06:02:49

I’ll try to reach the Maractus on the raised patch to the northeast.
```python
go(27490,29950)
r=battle_wait()
if r.get("outcome")=="commands" and "Maractus" in str(r):
    move("Flame Charge")
```

### Turn 1111 · 06:02:54

I’ll skip the ledge detour and sweep back through the western patch.
```python
stick(-1,0.1,118)
r=battle_wait()
if r.get("outcome")=="commands" and any(n in str(r) for n in ["Maractus","Helioptile"]):
    move("Flame Charge")
```

> You encountered a wild Helioptile!  
> I know you can do it!  
> The sunlight is harsh!  
> Dash used Flame Charge!  
> The wild Helioptile fainted!  
> Your Pokémon gained Exp. Points!  

### Turn 1112 · 06:03:16

I’ll head east again and keep training Dash toward evolution.
```python
stick(1,-0.15,83)
r=battle_wait()
if r.get("outcome")=="commands" and any(n in str(r) for n in ["Maractus","Helioptile"]):
    move("Flame Charge")
```

### Turn 1113 · 06:03:23

I’ll cut northwest across the upper edge of the grass for another encounter.
```python
stick(-1,0.26,86)
r=battle_wait()
if r.get("outcome")=="commands" and any(n in str(r) for n in ["Maractus","Helioptile"]):
    move("Flame Charge")
```

> You encountered a wild Helioptile!  
> I know you can do it!  
> The sunlight is harsh!  
> Dash used Flame Charge!  
> The wild Helioptile fainted!  
> Your Pokémon gained Exp. Points!  
> Echo grew to Lv. 30!  

### Turn 1114 · 06:03:48

I’ll pursue the wild Pokémon just uphill and use Flame Charge against a favorable matchup.
```python
stick(-1,0.17,46)
r=battle_wait()
if r.get("outcome")=="commands" and any(n in str(r) for n in ["Maractus","Helioptile"]):
    move("Flame Charge")
```

> You encountered a wild Helioptile!  
> I know you can do it!  
> Dash used Flame Charge!  
> The wild Helioptile fainted!  
> Your Pokémon gained Exp. Points!  
> Dash grew to Lv. 35!  
> Tide grew to Lv. 29!  
> Dash is evolving!  

### Turn 1115 · 06:04:17

I’ll let Dash evolve into Cinderace and check the Pyro Ball prompt.
```python
scene()
```

> It juggles a pebble with its feet, turning it into a burning soccer ball. Its shots strike opponents hard and leave them scorched.  

### Turn 1116 · 06:04:37

I’ll close the Pokédex and agree to make room for Pyro Ball.
```python
press("A")
r=advance()
if "Yes" in str(r) and "Pyro Ball" in str(r):
    pick("Yes")
```

> It juggles a pebble with its feet, turning it into a burning soccer ball. Its shots strike opponents hard and leave them scorched.  

### Turn 1117 · 06:04:41

I’ll advance the move-learning dialogue and open Dash’s move list.
```python
r=scene()
if "Yes" in str(r) and "Pyro Ball" in str(r):
    pick("Yes")
    wait(40)
``` end of output intended?

> the move Pyro Ball.  
> replaced with Pyro Ball?  

### Turn 1118 · 06:04:47

I’ll select Headbutt for replacement, keeping Quick Attack for priority and Flame Charge for accuracy.
```python
pick("Forget an old move")
wait(60)
press("DOWN")
r=press("DOWN")
if "Headbutt" in str(r.get("cursor")):
    press("A")
    advance()
```

> replaced with Pyro Ball?  
> The target is quickly kicked twice in succession using both feet.  
> Cloaking itself in flame, the user attacks the target. Then, building up more power, the user raises its Speed stat.  
> The user sticks out its head and attacks by charging straight into the target. This may also make the target flinch.  
> and learn Pyro Ball?  

### Turn 1119 · 06:04:58

I’ll confirm Pyro Ball and open the Town Map for a flight back to Stow-on-Side.
```python
pick("Yes")
r=scene()
if screen().get("place")=="Route 6":
    press("X")
    press("PLUS")
    wait(45)
    press("Y")
```

> The user sticks out its head and attacks by charging straight into the target. This may also make the target flinch.  
> and learn Pyro Ball?  
> Dash forgot Headbutt!  
> And it learned Pyro Ball instead!  
> Head to Stow-on-Side next!  

### Turn 1120 · 06:05:14

I’ll fly to Stow-on-Side and put Spark in front for Hop’s Cramorant.
```python
press("A")
pick("Yes")
wait(240)
if screen().get("place")=="Stow-on-Side":
    swap("Spark","Dash")
```

> Head to Stow-on-Side next!  
> Which Pokémon do you want to swap with?  

### Turn 1121 · 06:05:48

I’ll use a Super Potion on Dash and head west toward Hop.
```python
use_item("Super Potion","Dash")
go(20000,25020)
```

> Head to Stow-on-Side next!  
> An item to be held by a Pokémon. A Pokémon holding this peculiar stone is prevented from evolving.  
> Star-shaped rays are shot at opposing Pokémon. This attack never misses.  
> A very large and rare mushroom. It’s popular with a certain class of collectors.  
> A compact device that automatically collects and records advice when a Trainer is out on an adventure.  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> Which Pokémon will you use it on?  

### Turn 1122 · 06:06:25

I’ll follow the street west toward the stadium stairs.
```python
stick(-1,-0.09,96)
if screen().get("text"):
    scene()
``` confident: 0.9958

> Raca raca taaa...  

### Turn 1123 · 06:06:33

I’ll approach Hop at the foot of the stairs and hear what he has to say.
```python
stick(-0.25,1,66)
scene()
``` end of message?

> that stuff I told you before...  
> good name and all, yeah?  
> But the only thing I can do is get stronger, right?  
> against you and see what works!  
> Wait a second...  

### Turn 1124 · 06:06:50

I’ll accept Hop’s challenge and use Spark if he leads with Cramorant.
```python
pick("You’re on!")
scene()
r=battle_wait()
if r.get("outcome")=="commands" and "Cramorant" in str(r):
    move("Spark")
```

> Wait a second...  
> against you and see what works!  
> true rival will help me get my head on straight!  
> You are challenged by Pokémon Trainer Hop!  
> Pokémon Trainer Hop sent out Cramorant!  
> I know you can do it!  
> to help me grab it!  
> Spark used Spark!  
> It’s super effective!  
> had the chance, right?  
> The opposing Cramorant fainted!  
> Your Pokémon gained Exp. Points!  
> Spark grew to Lv. 30!  
> Pokémon Trainer Hop is about to send out Silicobra.  

### Turn 1125 · 06:07:46

I’ll switch to Oak and use Leaf Blade against Silicobra.
```python
press("A")
pick("Switch Pokémon")
wait(40)
press("DOWN")
press("A")
r=screen()
if "Swap Pokémon" in str(r):
    pick("Swap Pokémon")
    s=battle_wait()
    if s.get("outcome")=="commands" and "Oak" in str(s):
        move("Leaf Blade")
```

> Pokémon Trainer Hop is about to send out Silicobra.  
> Will you switch your Pokémon?  
> The Pokémon’s strong jaw boosts the power of its biting moves.  
> Boosts the Pokémon’s Speed stat in harsh sunlight.  
> Spark, switch out!  
> Pokémon Trainer Hop sent out Silicobra!  
> Oak used Leaf Blade!  
> It’s super effective!  
> The opposing Silicobra fainted!  
> Your Pokémon gained Exp. Points!  
> Oak grew to Lv. 31!  
> Thorn grew to Lv. 30!  
> the move Pin Missile.  
> replaced with Pin Missile?  

### Turn 1126 · 06:08:48

I’ll skip Pin Missile and send in Dash to use Pyro Ball against Hop’s next Pokémon.
```python
pick("Keep old moves")
r=battle_wait()
if "about to send out" in str(r) and any(n in str(r) for n in ["Toxel","Thwackey"]):
    press("A")
    pick("Switch Pokémon")
    wait(25)
    pick("Dash")
    pick("Swap Pokémon")
    s=battle_wait()
    if s.get("outcome")=="commands" and "Dash" in str(s):
        move("Pyro Ball")
```

> Pokémon Trainer Hop is about to send out Toxel.  

### Turn 1127 · 06:08:59

I’ll switch to Dash and use Pyro Ball to avoid contact with Toxel’s possible Static ability.
```python
press("A")
pick("Switch Pokémon")
wait(25)
pick("Dash")
pick("Swap Pokémon")
r=battle_wait()
if r.get("outcome")=="commands" and "Dash" in str(r):
    move("Pyro Ball")
```

> Pokémon Trainer Hop is about to send out Toxel.  
> Will you switch your Pokémon?  
> Boosts the Pokémon’s Speed stat in harsh sunlight.  
> The Pokémon’s strong jaw boosts the power of its biting moves.  
> Powers up Fire-type moves when the Pokémon’s HP is low.  
> Oak, switch out!  
> Pokémon Trainer Hop sent out Toxel!  
> Dash used Pyro Ball!  
> The opposing Toxel fainted!  
> Your Pokémon gained Exp. Points!  
> Pokémon Trainer Hop is about to send out Thwackey.  

### Turn 1128 · 06:09:53

I’ll keep Dash in and use Pyro Ball to finish Hop’s Thwackey.
```python
press("A")
press("B")
battle_wait()
move("Pyro Ball")
```

> Pokémon Trainer Hop is about to send out Thwackey.  
> Will you switch your Pokémon?  
> I don’t know what I can do to try to win now...  
> but all I can do is try! There’s nothing else for it!  
> Pokémon Trainer Hop sent out Thwackey!  
> Dash used Pyro Ball!  
> The opposing Thwackey avoided the attack!  
> The opposing Thwackey used Round!  

### Turn 1129 · 06:10:22

Dash has plenty of HP after that miss, so I’ll try Pyro Ball again.
```python
move("Pyro Ball")
```

> Dash used Pyro Ball!  
> It’s super effective!  
> The opposing Thwackey fainted!  
> Your Pokémon gained Exp. Points!  
> You defeated Pokémon Trainer Hop!  
> these bad thoughts running through my head...  
> You got 2,640 for winning!  

### Turn 1130 · 06:10:56

I’ll finish the conversation with Hop and Opal, then put Dash back in front.
```python
scene()
if screen().get("place")=="Stow-on-Side" and not screen().get("text"):
    swap("Spark","Dash")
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

### Turn 1131 · 06:11:36

I’ll retry the lead swap and return to the Pokémon Center to restore Pyro Ball’s PP.
```python
swap("Spark","Dash")
walk_path([[19900,25400],[20800,25370],[21730,24920],[21730,24600]],tol=65)
```

> Challenge the next Gym at Stow-on-Side Stadium!  
> Which Pokémon do you want to swap with?  

### Turn 1132 · 06:11:56

I’ll pass the market and head inside the Pokémon Center.
```python
go(21731,24950)
if abs(screen()["pos"][0]-21731)<100:
    stick(0,1,32)
    wait(60)
```

> Are you a tourist? Or a Gym Challenger?  

### Turn 1133 · 06:12:07

I’ll ask the nurse to restore everyone’s HP and PP before the Gym.
```python
stick(0,1,50)
press("A")
advance()
pick("Yes")
scene()
```

> Hello, and welcome to the Pokémon Center.  
> Would you like to rest your Pokémon?  
> I’ll take your Pokémon for a few seconds, then.  

### Turn 1134 · 06:12:23

I’ll finish healing, leave the Center, and return to the stadium stairs.
```python
scene()
stick(0,-1,50)
wait(45)
if screen().get("place")=="Stow-on-Side":
    go(19537,24469)
```

> rest of your team should be all better now!  
> We hope to see you again!  
> Wedgehurst Station now.  

### Turn 1135 · 06:12:41

I’ll climb the stairs toward Stow-on-Side Stadium.
```python
stick(0.13,1,116)
```

> To be honest...I don’t think the mural looks that good.  

### Turn 1136 · 06:12:50

I’ll enter the stadium and find the Gym Challenge attendant.
```python
stick(0.31,1,53)
wait(60)
```

### Turn 1137 · 06:12:58

I’ll go straight through the stadium doors to the reception counter.
```python
stick(0,1,35)
wait(65)
stick(0,1,55)
press("A")
advance()
```

### Turn 1138 · 06:13:11

I’ll step up to the attendant and register for Bea’s Gym mission.
```python
stick(0,1,32)
press("A")
r=advance()
if "Yes" in str(r):
    pick("Yes")
    scene()
```

> apply to challenge this Gym?  

### Turn 1139 · 06:13:19

I’ll confirm the challenge and change into the Gym uniform.
```python
pick("I am!")
scene()
scene()
```

> apply to challenge this Gym?  
> change into your uniform.  
> Then go to the Gym mission room.  

### Turn 1140 · 06:13:55

I’ll listen to the mission instructions and check the first spinning cup’s route.
```python
scene()
scene()
```

> while trying to avoid obstacles!  
> this fun attraction.  
> will start to spin to the right.  
> Rotate it to the left to make the cup spin left!  
> can to get yourself out of that sticky situation!  
> as you try to reach the goal!  
> Then on you spin! And good luck!  

### Turn 1141 · 06:14:19

I’ll board the first cup and see where it settles on the course.
```python
stick(0,1,45)
wait(105)
```

### Turn 1142 · 06:14:27

I’ll spin right to clear the L-shaped barrier.
```python
spin("right",55)
wait(45)
```

### Turn 1143 · 06:14:36

I’ll spin left to steer past the triangular barrier and toward the center.
```python
spin("left",53)
wait(80)
```

### Turn 1144 · 06:14:46

I’ll spin left around the diamond and let the cup slide toward the exit.
```python
spin("left",27)
wait(80)
```

### Turn 1145 · 06:14:55

I’ll spin right toward the center gate and disembark.
```python
spin("right",27)
wait(120)
``` end:repetition_penalty=1.0

### Turn 1146 · 06:15:05

I’ll walk forward to start the first Gym Trainer battle and identify their lead.
```python
wait(65)
stick(0,1,85)
scene()
battle_wait()
```

### Turn 1147 · 06:15:19

The camera still faces downhill, so I’ll walk down the screen toward the trainer.
```python
stick(0,-1,65)
scene()
battle_wait()
```

> battle in that condition?  
> You are challenged by Gym Trainer Ian!  
> Gym Trainer Ian sent out Stufful!  
> I know you can do it!  

### Turn 1148 · 06:15:41

I’ll use Pyro Ball to hit Stufful hard without making contact, especially if it has Fluffy.
```python
move("Pyro Ball")
```

> Dash used Pyro Ball!  
> The opposing Stufful fainted!  
> Your Pokémon gained Exp. Points!  
> Gym Trainer Ian is about to send out Bewear.  

### Turn 1149 · 06:16:05

I’ll keep Dash in at full health and launch another Pyro Ball at Bewear.
```python
press("A")
press("B")
battle_wait()
move("Pyro Ball")
```

> Gym Trainer Ian is about to send out Bewear.  
> Will you switch your Pokémon?  
> Gym Trainer Ian sent out Bewear!  
> Dash used Pyro Ball!  
> The opposing Bewear used Brutal Swing!  

### Turn 1150 · 06:16:35

I’ll finish Bewear with Quick Attack and conserve Pyro Ball’s remaining PP.
```python
move("Quick Attack")
```

> Dash used Quick Attack!  
> A critical hit!  
> The opposing Bewear fainted!  
> Your Pokémon gained Exp. Points!  
> Spark grew to Lv. 31!  
> You defeated Gym Trainer Ian!  
> incredible battle!  
> You got 3,072 for winning!  

### Turn 1151 · 06:17:10

I’ll board the second cup and check the layout of the next course.
```python
stick(0,-1,70)
wait(110)
```

### Turn 1152 · 06:17:20

I’ll check where the cup has settled before lining up the next glove launch.
```python
wait(35)
``` IM_STOP Mahlzeit

### Turn 1153 · 06:17:25

I’ll spin right to get around the central divider and reach the open lane.
```python
spin("right",70)
wait(55)
```

### Turn 1154 · 06:17:36

I’ll maintain a rightward spin through the glove bounces to cross into the far-right chute.
```python
spin("right",165)
wait(40)
```

### Turn 1155 · 06:17:47

I’ll spin right again to clear the narrow wall above the glove.
```python
spin("right",128)
wait(65)
```

### Turn 1156 · 06:17:58

I’ll spin left along the right-hand chute to steer away from the bottom glove.
```python
spin("left",100)
film(98)
```

### Turn 1157 · 06:18:08

I’ll time the left spin for the gap midway down the chute, before the next glove.
```python
for i in range(22):
    p=screen()["pos"]
    if p[2]>14980 and p[0]<2610:
        break
    wait(9)
spin("left",63)
film(75)
```

### Turn 1158 · 06:18:28

I’ll steer left of the central glove to reach the diagonal passage beneath it.
```python
p=screen()["pos"]
if p[2]>13700:
    spin("left",95)
    wait(35)
```

### Turn 1159 · 06:18:40

I’ll use the glove launches to get back to the right chute and turn left into the diagonal passage.
```python
for i in range(6):
    p=spin("right",80)["pos"]
    if p[0]<2580:
        break
if p[0]<2580:
    for i in range(16):
        p=wait(9)["pos"]
        if 14100<p[2]<14850 and p[0]<2570:
            break
    spin("left",78)
film(100)
```

### Turn 1160 · 06:18:59

I’ll pass through the second finish gate and approach the next trainer.
```python
wait(55)
stick(0,-1,65)
scene()
battle_wait()
```

> Our Gym mission is like a theme-park attraction!  
> What do you think?  
> You are challenged by Gym Trainer Claire!  
> Gym Trainer Claire sent out Farfetch’d!  
> I know you can do it!  

### Turn 1161 · 06:19:24

I’ll use Pyro Ball to try to knock out Farfetch’d before it can land a critical hit.
```python
move("Pyro Ball")
```

> Dash used Pyro Ball!  
> The opposing Farfetch’d avoided the attack!  
> The opposing Farfetch’d used Sand Attack!  
> Dash’s accuracy fell!  

### Turn 1162 · 06:19:43

I’ll boost Dash’s Attack so Flame Charge can finish Farfetch’d in one hit while saving Pyro Ball PP.
```python
use_item("X Attack","Dash")
```

> A medicine that can be used to revive a single Pokémon that has fainted. It also restores half of the Pokémon’s max HP.  
> A device for catching wild Pokémon. It’s thrown like a ball at a Pokémon, comfortably encapsulating its target.  
> An item that sharply boosts the Attack stat of a Pokémon during a battle. It wears off once the Pokémon is withdrawn.  
> You used an X Attack.  
> Dash’s Attack rose sharply!  
> The opposing Farfetch’d used Detect!  

### Turn 1163 · 06:20:06

I’ll follow the failed Detect with a boosted Flame Charge.
```python
move("Flame Charge")
```

> Dash used Flame Charge!  
> The opposing Farfetch’d fainted!  
> Your Pokémon gained Exp. Points!  
> Dash grew to Lv. 36!  
> Echo grew to Lv. 31!  
> Tide grew to Lv. 30!  
> You defeated Gym Trainer Claire!  
> sense of balance coming from you.  
> You got 3,072 for winning!  
> Echo is evolving!  

### Turn 1164 · 06:20:58

I’ll let Echo evolve into Lucario and check whether it can learn Aura Sphere now.
```python
for i in range(3):
    r=scene()
    if "Number Battled" in str(r):
        press("A")
    elif r.get("outcome")=="choice":
        break
```

> It controls waves known as auras, which are powerful enough to pulverize huge rocks. It uses these waves to take down its prey.  
> the move Aura Sphere.  
> replaced with Aura Sphere?  

### Turn 1165 · 06:21:37

I’ll inspect Echo’s current moves and replace a weaker option with Aura Sphere.
```python
pick("Forget an old move")
r=wait(55)
for name in ["Feint","Helping Hand","Work Up","Reversal","Counter","Rock Smash","Force Palm"]:
    if name in [t[0] for t in r.get("text",[])]:
        pick(name)
        pick("Yes")
        scene()
        break
```

> replaced with Aura Sphere?  
> The target is raked with steel claws. This may also raise the user’s Attack stat.  
> This attack hits a target using a move such as Protect or Detect. This also lifts the effects of those moves.  
> and learn Aura Sphere?  
> Echo forgot Feint!  
> And it learned Aura Sphere instead!  
> Tide is evolving!  

### Turn 1166 · 06:22:49

I’ll finish registering Tide’s evolution and heal Dash before the last stretch of the Gym mission. 
```python
s=scene()
if "Gastrodon" in str(s["state"].get("text")) and not s["state"].get("next_page"):
    press("A")
    s=scene()
if s["state"].get("pos",[0])[0] and not s["state"].get("text"):
    use_item("Super Potion","Dash")
```

> It secretes a purple fluid to deter enemies. This fluid isn’t poisonous—instead, it’s super sticky, and once it sticks, it’s very hard to unstick.  
> Challenge the next Gym at Stow-on-Side Stadium!  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> Which Pokémon will you use it on?  

### Turn 1167 · 06:23:44

I’ll board the third cup and watch where the course takes me. 
```python
stick(0,-1,65)
wait(125)
film()
```

### Turn 1168 · 06:23:57

I’ll spin left to clear the central divider when the right glove launches me. 
```python
spin("left",110)
film()
```

### Turn 1169 · 06:24:07

I’ll steer back onto the glove and start spinning left as it launches the cup. 
```python
spin("right",24)
spin("left",155)
film()
```

### Turn 1170 · 06:24:18

I’ll keep spinning left to bounce over the short wall into the far-left chute. 
```python
spin("left",135)
film()
```

### Turn 1171 · 06:24:28

I’ll use the far-left glove’s bounce to steer right across the top of the barriers. 
```python
spin("right",180)
film()
```

### Turn 1172 · 06:24:39

I’ll bounce back into the far-left chute and time the next rightward spin from there. 
```python
spin("left",180)
film()
```

### Turn 1173 · 06:24:51

I’ll start spinning right from low in the chute to build momentum before the glove fires. 
```python
for i in range(10):
    if screen()["pos"][2]<7350: break
    wait(10)
spin("right",180)
film()
```

### Turn 1174 · 06:25:06

I’ll check where the cup lands after clearing the divider and steer toward the finish gate. 
```python
s=screen()
x,h,z=s["pos"]
if z>6300:
    if x<3200: spin("left",46)
    elif x>3800: spin("right",48)
wait(85)
film()
``` capitalfinal-critique irrelevant? channel parse fine.

### Turn 1175 · 06:25:15

I’ll walk down to challenge the last Gym Trainer and check their lead Pokémon. 
```python
stick(0,-1,75)
scene()
```

### Turn 1176 · 06:25:26

The camera has turned around, so I’ll head up toward the Trainer by the stairs. 
```python
stick(0,1,105)
scene()
```

> You are challenged by Gym Trainer Simon!  

### Turn 1177 · 06:25:35

I’ll check Simon’s lead and boost Dash’s Defense against either Hitmonlee or Hitmonchan. 
```python
b=battle_wait()
if "Hitmon" in str(b):
    use_item("X Defense","Dash")
```

> You are challenged by Gym Trainer Simon!  
> Gym Trainer Simon sent out Hitmonlee!  
> I know you can do it!  
> A medicine that can be used to revive a single Pokémon that has fainted. It also restores half of the Pokémon’s max HP.  
> A device for catching wild Pokémon. It’s thrown like a ball at a Pokémon, comfortably encapsulating its target.  
> An item that sharply boosts the Attack stat of a Pokémon during a battle. It wears off once the Pokémon is withdrawn.  
> An item that sharply boosts the Sp. Atk stat of a Pokémon during a battle. It wears off once the Pokémon is withdrawn.  
> An item that sharply boosts the Sp. Def stat of a Pokémon during a battle. It wears off once the Pokémon is withdrawn.  
> An item that sharply boosts the Defense stat of a Pokémon during a battle. It wears off once the Pokémon is withdrawn.  
> You used an X Defense.  
> Dash’s Defense rose sharply!  
> The opposing Hitmonlee used Revenge!  

### Turn 1178 · 06:26:19

I’ll use an X Attack so Dash can knock out Hitmonlee without triggering a powered-up Revenge. 
```python
use_item("X Attack","Dash")
```

> An item that sharply boosts the Defense stat of a Pokémon during a battle. It wears off once the Pokémon is withdrawn.  
> An item that sharply boosts the Sp. Def stat of a Pokémon during a battle. It wears off once the Pokémon is withdrawn.  
> An item that sharply boosts the Sp. Atk stat of a Pokémon during a battle. It wears off once the Pokémon is withdrawn.  
> An item that sharply boosts the Attack stat of a Pokémon during a battle. It wears off once the Pokémon is withdrawn.  
> You used an X Attack.  
> Dash’s Attack rose sharply!  
> The opposing Hitmonlee used Revenge!  

### Turn 1179 · 06:26:46

I’ll use a second X Attack to make Flame Charge reliable against the bulkier Hitmonchan, too. 
```python
use_item("X Attack","Dash")
```

> An item that sharply boosts the Attack stat of a Pokémon during a battle. It wears off once the Pokémon is withdrawn.  
> You used an X Attack.  
> Dash’s Attack rose sharply!  
> The opposing Hitmonlee used Revenge!  

### Turn 1180 · 06:27:07

I’ll use Flame Charge to take out Hitmonlee and boost Dash’s Speed. 
```python
move("Flame Charge")
```

> Dash used Flame Charge!  
> Dash’s Speed rose!  
> The opposing Hitmonlee fainted!  
> Your Pokémon gained Exp. Points!  
> Oak grew to Lv. 32!  
> Gym Trainer Simon is about to send out Hitmonchan.  

### Turn 1181 · 06:27:35

I’ll keep Dash in and use another boosted Flame Charge against Hitmonchan. 
```python
press("A")
press("B")
battle_wait()
move("Flame Charge")
```

> Gym Trainer Simon is about to send out Hitmonchan.  
> Will you switch your Pokémon?  
> Gym Trainer Simon sent out Hitmonchan!  
> The opposing Hitmonchan used Mach Punch!  
> Dash used Flame Charge!  
> The opposing Hitmonchan fainted!  
> Your Pokémon gained Exp. Points!  
> You defeated Gym Trainer Simon!  
> be a Gym Challenger!  
> You got 3,168 for winning!  

### Turn 1182 · 06:28:12

I’ll restore Dash to full HP and climb the stairs to complete the Gym mission. 
```python
r=use_item("Super Potion","Dash")
if r.get("used"):
    stick(0,1,170)
    scene()
```

> Challenge the next Gym at Stow-on-Side Stadium!  
> A spray-type medicine for treating wounds. It can be used to restore 60 HP to a single Pokémon.  
> Which Pokémon will you use it on?  
> Gym mission cleared!  

### Turn 1183 · 06:28:47

I’ll enter the stadium and challenge Bea for the Fighting Badge. 
```python
stick(0,1,180)
s=scene()
if s["outcome"]=="quiet":
    s=scene()
if s["outcome"]=="battle":
    b=battle_wait()
    if "Hitmontop" in str(b):
        use_item("X Defense","Dash")
```

> moved, no matter how you are attacked?  
> I think I’ll just test that out, shall I?  
> You are challenged by Gym Leader Bea!  
> Gym Leader Bea sent out Hitmontop!  
> I know you can do it!  
> A medicine that can be used to revive a single Pokémon that has fainted. It also restores half of the Pokémon’s max HP.  
> A device for catching wild Pokémon. It’s thrown like a ball at a Pokémon, comfortably encapsulating its target.  
> An item that sharply boosts the Attack stat of a Pokémon during a battle. It wears off once the Pokémon is withdrawn.  
> An item that sharply boosts the Sp. Atk stat of a Pokémon during a battle. It wears off once the Pokémon is withdrawn.  
> An item that sharply boosts the Sp. Def stat of a Pokémon during a battle. It wears off once the Pokémon is withdrawn.  
> An item that sharply boosts the Defense stat of a Pokémon during a battle. It wears off once the Pokémon is withdrawn.  
> You used an X Defense.  
> Dash’s Defense rose sharply!  
> The opposing Hitmontop used Counter!  

### Turn 1184 · 06:30:02

I’ll use three X Attacks while Dash’s HP stays high, so Hitmontop won’t survive to use Counter. 
```python
for i in range(3):
    r=use_item("X Attack","Dash")
    if r.get("outcome")!="commands" or r["state"].get("hp_bar_percent",{}).get("own",0)<65:
        break
```

> An item that sharply boosts the Defense stat of a Pokémon during a battle. It wears off once the Pokémon is withdrawn.  
> An item that sharply boosts the Sp. Def stat of a Pokémon during a battle. It wears off once the Pokémon is withdrawn.  
> An item that sharply boosts the Sp. Atk stat of a Pokémon during a battle. It wears off once the Pokémon is withdrawn.  
> An item that sharply boosts the Attack stat of a Pokémon during a battle. It wears off once the Pokémon is withdrawn.  
> You used an X Attack.  
> Dash’s Attack rose sharply!  
> The opposing Hitmontop used Counter!  
> The opposing Hitmontop used Revenge!  

### Turn 1185 · 06:30:57

I’ll use Flame Charge to knock out Hitmontop and save all three Dynamax turns for Bea’s remaining Pokémon. 
```python
move("Flame Charge")
```

> Dash used Flame Charge!  
> A critical hit!  
> Dash’s Speed rose!  
> The opposing Hitmontop fainted!  
> Your Pokémon gained Exp. Points!  
> Spark grew to Lv. 32!  
> Thorn grew to Lv. 31!  

### Turn 1186 · 06:31:35

I’ll Dynamax Dash and use Flame Charge’s Max Flare to knock out Pangoro and set up sunlight. 
```python
press("A")
press("B")
battle_wait()
max_move("Flame Charge")
```

> Gym Leader Bea is about to send out Pangoro.  
> Will you switch your Pokémon?  
> Gym Leader Bea sent out Pangoro!  
> The opposing Pangoro breaks the mold!  

### Turn 1187 · 06:32:05

I’ll follow Max Flare through the animation and keep Dash in if Bea sends out Sirfetch’d. 
```python
for i in range(4):
    b=battle_wait()
    if b.get("outcome")!="quiet": break
if "about to send out Sirfetch" in str(b.get("state")):
    press("A")
    press("B")
    battle_wait()
    max_move("Pyro Ball",3)
```

> Dash used Max Flare!  
> The sunlight turned harsh!  
> The opposing Pangoro fainted!  
> Your Pokémon gained Exp. Points!  
> Dash grew to Lv. 37!  
> Gym Leader Bea is about to send out Sirfetch’d.  

### Turn 1188 · 06:32:44

I’ll keep Dash in and use Pyro Ball’s sun-boosted Max Flare against Sirfetch’d. 
```python
press("A")
press("B")
battle_wait()
max_move("Pyro Ball",3)
```

> Gym Leader Bea is about to send out Sirfetch’d.  
> Will you switch your Pokémon?  
> Gym Leader Bea sent out Sirfetch’d!  
> The opposing Sirfetch’d used Detect!  
> The opposing Sirfetch’d protected itself!  
> Dash used Max Flare!  
> The opposing Sirfetch’d couldn’t fully protect itself and got hurt!  
> The opposing Sirfetch’d fainted!  
> Your Pokémon gained Exp. Points!  
> Echo grew to Lv. 32!  
> the move Quick Guard.  
> replaced with Quick Guard?  

### Turn 1189 · 06:33:38

I’ll decline Quick Guard for Echo and continue to Bea’s last Pokémon. 
```python
pick("Keep old moves")
battle_wait()
```

> Tide grew to Lv. 31!  
> Gym Leader Bea is about to send out Machamp.  

### Turn 1190 · 06:34:00

I’ll spend Dash’s final Dynamax turn and last Pyro Ball PP on Max Flare against Gigantamax Machamp. 
```python
press("A")
press("B")
for i in range(3):
    b=battle_wait()
    if b.get("outcome")!="quiet": break
max_move("Pyro Ball",3)
```

> Gym Leader Bea is about to send out Machamp.  
> Will you switch your Pokémon?  
> It’s time to dig in our heels!  
> I’m not giving up, so neither should you!  
> Gym Leader Bea sent out Machamp!  
> Argh! Fine then, let’s just destroy everything!  
> Your skill is worthy of respect—and Gigantamaxing!  

### Turn 1191 · 06:34:36

I’ll follow the end of the battle and advance to the Badge ceremony if Max Flare finishes Machamp. 
```python
for i in range(6):
    b=battle_wait()
    if b.get("outcome")!="quiet": break
if b.get("outcome") not in ("commands","choice"):
    scene()
```

> Dash used Max Flare!  
> The opposing Machamp fainted!  
> Your Pokémon gained Exp. Points!  
> Oak grew to Lv. 33!  
> You defeated Gym Leader Bea!  
> led them in battle.  
> You got 5,760 for winning!  
> Thank you for the battle.  
> Facing you gave me all the explanation I needed.  
> Battling against you and your team...  
> I hadn’t expected it, but it made my heart dance.  
> It’s good to be unshakable in the face of battle.  
> But it’s good to be moved by battle, as well.  
> Thank you again.  
> Take the Fighting Badge.  

**Fighting Badge**

