# Changelog

## next version

### Tricks & Glitches

* New options
  * `Kooper Puzzle Skip w/ Watt` (Crystal Palace)

## 0.32.0 (beta)

### Feature Changes (0.32.0)

* New `Progressive Partners` option
  * Turns all partner and partner upgrade items into progressive partner items. The first of each kind of progressive partner item you find unlocks that partner itself, then the other two items give their upgrades.
  * Requires `Partner Upgrade Shuffle` to not be turned off.
* New `Max Blooper` option
  * Allows setting the strongest possible Blooper variant to encounter.
  * This option has three different values:
    * `Blooper`: All Bloopers Mario encounters are regular Bloopers.
    * `Electro Blooper`: Mario encounters Blooper, then Electro Blooper, then Electro Blooper again.
    * `Super Blooper`: Same as vanilla; Mario encounters Blooper, then Electro Blooper, then Super Blooper.
* New `Jr. Troopa` option
  * Allows choosing which Jr. Troopa encounters can happen.
  * This option has four different values:
    * `All`: Same as vanilla; Mario encounters Jr. Troopa ...
      * ... in `Goomba Region - Jr. Troopa's Playground` (avoidable)
      * ... in `Koopa Region - Pleasant Path Entry` (after clearing chapter 1; avoidable)
      * ... in `Forever Forest - Laughing Rock` (after opening Boo's Mansion big chest; avoidable)
      * ... in `Toad Town - Port District` (after defeating Lava Piranha; avoidable)
      * ... in `Shiver Region - Road to Shiver Snowfield` (unavoidable)
      * ... in `Bowser's Castle - Guard Door 3` (unavoidable)
    * `Remove Missable`: Removes all missable encounters, leaving only the encounters ...
      * ... in `Shiver Region - Road to Shiver Snowfield` (unavoidable)
      * ... in `Bowser's Castle - Guard Door 3` (unavoidable)
    * `Chapter 8 Jr. Only`: Removes all encounters, except for the one ...
      * ... in `Bowser's Castle - Guard Door 3` (unavoidable)
    * `Remove All`: Jr. Troopa encounters are skipped entirely; he never has to be fought.
* New values for `Bowser's Castle Mode` option
  * The existing values of `Vanilla`, `Shortened`, and `Bossrush` get expanded with two new values:
    * `Bowsers Only`: Skips Bowser's Castle entirely, sending Mario straight to Peach's Castle from Shooting Star Summit. Compared to `BossRush` this avoids the battles against the Duplighosts and Jr. Troopa.
    * `Final Bowser Only`: Skips Bowser's Castle entirely, sending Mario straight to Peach's Castle from Shooting Star Summit. The Bowser encounter in the hallway of Peach's Castle is skipped as well. If Mario still needs to find the Star Beam, then Bowser is so nice and puts up a sign post in that hallway, which tells Mario where to find the Star Beam.
* New `Always run away` option
  * If turned on, running from battle will automatically fill the run meter to 100%.
* Change `Random Starting Items`
  * Is now no longer a toggle, instead offers the choice between four settings:
    * `Off`
    * `Consumables`
    * `Consumables + Badges`
    * `Consumables + Badges + Key Items`
  * Now takes `Add Unused Badge Duplicates`, `Add Beta Items`, and `Progressive Badges` into account, and thus items that are introduced by those settings can randomly be chosen as starting items.

### Logic changes (0.32.0)

* Tubba's Castle
  * Fix reaching the boarded up shortcut without the means to break the board already assuming the shortcut was now open.
* Bowser's Castle
  * Fix `Lava Channel 3 - On Island 1` location assuming it was reachable without Boots while the lava is still active. This is a fix solely in preparation for entrance rando, as getting here in the first place in a vanilla world layout is not logically possible without Boots.
  * Fix `Lava Channel 3 - Lava Door Center` exit not being logically reachable from `Lava Channel 3 - Door Right` with only `Lakilester` and a way onto the ledge.

### Tricks & Glitches (0.32.0)

* New options
  * `Jumpless Blocks with Parakarry` (global)
  * `Hidden Blocks with Bombette` (global)
  * `Bombette-less Refund Chest` (chapter 1)
  * `Mt. Rugged Quake Hammer + Letter Partnerless` (chapter 2)
  * `Ruins Locks Skip LZS` (chapter 2)
  * `Tubba's Table Jumpless (Study Room)` (chapter 3)
  * `Blue Station Train Jumpless` (chapter 4)
  * `Anti Guy Skip` (chapter 4)
  * `Moving Platforms Laki Jump` (chapter 4)
  * `Ice Staircase Skip` (chapter 7)
    * Huge thanks to `OfficialVladimirLenin` for providing the JP version collision changes required for adding this trick to the US version!

### Bug Fixes (0.32.0)

* Koopa Region
  * Fix console-exclusive crash when handing in `KooperShell`: If entering and quickly leaving Kooper's House, and then handing in `KooperShell`, it could happen that the current partner could get stuck inside the house. This would then cause a crash during the partner swap to Kooper.
  * Fix Koopa Koot no longer giving the RedJar shop code hint after handing in the RedJar item.
* Shiver Region
  * Fix possible crash when triggering the Kooper-Duplighost scene while the current partner was not Kooper. So far this could only occur when glitching past the blue switch using the chapter 7 Sushie glitch, but this fix will be important for entrance rando as well.
* Bowser's Castle
  * During `Shorten Bowser's Castle`, by using a Laki teleport glitch or a Clippy glitch Mario was able to access the jail and lava channel area of the castle, despite them counting as removed from the game world. This could lead to game crashes. This has now been fixed by linking the lava channel area loading zones in such a way that Mario gets spat out on the `Front Door Exterior` map again, properly removing access to the lava channel area.
  * Fix console-exclusive crash when using Bombette's overworld ability in the second water puzzle room.
* Card LZS softlocks
  * In vanilla, performing the Card LZS glitch can skip the post-chapterboss cutscenes. However, in the randomizer this leads to a state where the chapters do not count as beaten, but the star spirit cards vanish permanently, making the seed unbeatable if this game state is saved. Now performing the Card LZS glitch instead leads to the card just respawning for Mario to touch again.

### Additional Technical Changelog (0.32.0)

* Changed item IDs due to the new Star Spirit items
  * New `ProgressiveGoombario` items on IDs 0x262 to 0x264
  * New `ProgressiveKooper` items on IDs 0x265 to 0x267
  * New `ProgressiveBombette` items on IDs 0x268 to 0x26A
  * New `ProgressiveParakarry` items on IDs 0x26B to 26D
  * New `ProgressiveWatt` items on IDs 0x271 to 0x273
  * New `ProgressiveSushie` items on IDs 0x274 to 0x276
  * New `ProgressiveLakilester` items on IDs 0x277 to 0x279
  * New `ProgressiveBow` items on IDs 0x27A to 0x27C
  * Filler `ProgressiveGoompa` (unusable) items on IDs 0x26E to 0x270 for technical reasons
  * This change shifts all other items beyond item ID 0x261 up by 27 item IDs. The final item in the list is now `Bow` on item ID 0x2BA
* Yaml settings changes:
  * Added `JumplessBlocksWithParakarry` (bool)
  * Added `HiddenBlocksWithBombette` (bool)
  * Added `SkipEpilogue` (bool)
  * Added `MaxBlooper` (int)
  * Added `ProgressivePartners` (bool)
  * Added `JrTroopa` (int)
  * Changed `StartWithRandomItems` from (bool) to (int)
  * Added more allowed values to `BowsersCastleMode` (int)
  * Added `BombettelessRefundChest` (bool)
  * Added `MtRuggedQuakeHammerAndLetterPartnerless` (bool)
  * Added `RuinsLocksSkipLZS` (bool)
  * Added `TubbasTableJumplessStudy` (bool)
  * Added `BlueStationTrainJumpless` (bool)
  * Added `AntiGuySkip` (bool)
  * Added `MovingPlatformsLakiJump` (bool)
  * Added `IceStaircaseSkip` (bool)

## 0.31.2 (beta)

### Feature Changes (0.31.2)

* Star Spirits as item traps
  * If star spirit shuffle and item traps are active, then fake star spirit items may now appear as item traps.

### Bug Fixes (0.31.2)

* Tricks & Glitches
  * Settings not doing anything when turned on
    * Fix `Tubba's Castle Super Boots Skip (Clippy)` glitch setting
    * Fix `Break Stone Blocks With Ultra Boots` glitch setting not affecting the blocks in Dry Dry Ruins
    * Fix `Ruins Locks Skip` glitch setting
    * Fix `Jumpless Mansion Entry` glitch setting not doing anything unless `Forever Forest Backwards` was also active
  * Settings expecting fewer items/progress than are/is actually needed
    * Fix `Sushie-less Toad Town Star Piece` assuming Mario can enter the house next to the star piece before finishing chapter 4. In this randomizer the house is off-limits until chapter 4 is cleared.
    * Fix `Break Stone Blocks with Ultra Boots` and `Prologue Gel Early`, which assumed Mario could see the hidden block on the `Bottom of the Cliff` map.
    * Fix `Kooper-less Red Station Shooting Star`, which assumed Mario could get onto the jack-in-the-box without boots.
    * Fix `Mirror Clip`, which assumed Mario could pass through the Crystal Palace mirror without any items.
    * `Yellow Berry Gate Skip (Bombette Push)`
      * Fix that the trick assumed Mario would be put on the upper path even without having the hammer, but Mario instead gets put just behind the gate and has to be able to cross the thorny vines.
      * Fix that the trick assumed Mario could reach the gate from the eastern entrance without any items (only relevant during entrance rando).
      * Added logic for reaching the upper path partner upgrade block if Mario also has the hammer and boots/Kooper
    * Fix `Blue Berry Gate Skip (Bombette Push)`, which assumed Mario could do the trick from the other side (only relevant during entrance rando).
    * Fix `Red Berry Gate Skip (Bombette Push)`, which assumed Mario could do the trick from the other side (only relevant during entrance rando).
    * Fix all "blue house skip" tricks, which assumed you could leave the blue house without opening the pad lock (only relevant during entrance rando).
    * Fix the "Jump" and "Parakarry" variants of the `Gourmet Guy Skip` trick assuming the tricks can be done backwards (only relevant during entrance rando).
    * Fix `Shiver Mountain Switch Skip`, which assumed Mario could do the trick from the other side (only relevant during entrance rando).
    * Fix `Blocks to Shiver City with Kooper Shell Item Throw` trick assuming that getting out of bounds was possible without being able to reach the door at the top-right of the map.
  * Misc fixes
    * Fix `Parakaryless Blue Block City Gap` and `Parakarryless Blue Station Star Piece` tricks not working properly when combined with `Hammerless Blue Station`.
    * Fix `Wattless Dark Room` and `Kooper Puzzle Skip` tricks triggering generator code for entrance shuffle, even though they have nothing to do with changing loading zones.
    * Fix `Yellow Berry Gate Skip (Lakilester)` not considering the partner upgrade block in that room to be reachable with only Lakilester and Kooper

## 0.31.1 (beta)

### Bug Fixes (0.31.1)

* Fix a rare softlock, where after the hedge maze battle against the Lakitus the cutscene afterwards softlocked. This was caused by having a Crazee Dayzee end the battle by running away, after all the other enemies had already been scared off using Bow's Spook ability.
* Fix an issue of combining the new `Spirit Shuffle Mode` option with `Dungeon Entrance Shuffle`. If  Misstar in Mt. Lavalava held a consumable as boss reward, but the player's inventory was already full, then she could throw that consumable item off-screen or even out of bounds.
* Fix a minor oversight with `Cutscene Mode: Minimal`, where the Boo Ring minigame on the first floor of Boo's Mansion would play out slightly slower than intended.

## 0.31.0 (beta)

### Feature Changes (0.31.0)

* Star Spirits as items
  * The 7 Star Spirits have been turned into items and can now be shuffled away from their usual spots guarded by the chapter bosses.
  * Picking up any Star Spirit item marks that spirit on the corresponding pause menu tab, increases Mario's Star Energy by one, and unlocks the next Star Power move.
  * The boss rewards, regardless of whether the Star Spirits are in their vanilla location or not, are now included in the pause menu map's item check counters.
* `Spirit Shuffle Mode` option
  * The new option for shuffling the Star Spirit items.
  * This option has three different values:
    * `Vanilla`: Star Spirits are chapter boss rewards, as before
    * `Same Chapter`: Star Spirits are items that get shuffled into different locations within their respective "home" chapter. E.g. the Star Spirit of chapter 1, Eldstar, could appear anywhere in the Koopa Region or Koopa Bros. Fortress (including panels or Koopa Koot favors, if those are turned on).
    * `Anywhere`: Star Spirits are items that get shuffled anywhere
* New `Star Way Chapters Needed` and `Star Beam Chapters Needed` options
  * These options join Star Spirits and Power Stars as possible requirements for opening Star Way and for obtaining the Star Beam item location, respectively.
  * The sign posts on Shooting Star Summit and in Star Sanctuary have been updated to include the required number of chapters to beat, if any.
* `Required Spirits` option renamed to `Required Chapters`
  * Star Way requiring specific spirits has been changed to Star Way requiring specific chapters instead. If you keep the new `Spirit Shuffle Mode` set to vanilla, then this change has absolutely no impact on your seed logic when compared to before.
  * The holograms on Shooting Star Summit, which used to show which specific spirits were required, now instead show other NPC holograms corresponding to the chapters that need to be cleared:
    * Chapter 1: Koopa hologram
    * Chapter 2: Mouser hologram
    * Chapter 3: Boo hologram
    * Chapter 4: Shy Guy hologram
    * Chapter 5: Yoshi kid hologram
    * Chapter 6: Bub-ulb hologram
    * Chapter 7: Penguin hologram
  * It is no longer possible to require specific spirits for Star Way or Star Beam.
* `Plandomizer` feature
  * Now allows placing Star Spirit items.
  * Now allows placing items into Boss Reward item locations (see Miscellaneous > Spoiler Log further below).
* Extended letter item names
  * The letters now have their names extended while in the pause menu, showing which NPC they belong to without having to check their item descriptions. For example, the letter to the red yoshi kid was formerly shown as `Letter` in the pause menu, but will now be shown as `Letter (Red Yoshi Kid)` instead.
* Item Hints feature
  * Merluvlee will no longer waste Mario's money by hinting these badges: `Attack FX C`, `Slow Go`.
* Koopa Koot favors
  * If the `Red Jar` has already been handed in to Koopa Koot, but the Red Jar item check was not yet acquired using the shop code, Koopa Koot will now repeat the shop code when talked to again.
* All Cutscene Modes
  * Now allows earlier skipping of the cutscene of traveling the beanstalk upwards.
* `Cutscene Mode: Minimal`
  * Slightly speed up the cutscene of planting the beanstalk, in turn making it skippable earlier.
  * Now skips the Huff n Puff dialogue of him taunting Mario after hitting him with a charged lightning attack
  * Now removes the interactive dialogue box of talking to Wise Wisterwood (the big tree) in Flower Fields. In most cases this dialogue was already removed, this change should now also cover a rarer edge case where the dialogue could still appear.

### Logic changes (0.31.0)

* Fixed logic not expecting boots for traversing the `RED Moving Platforms` room in Shy Guy's Toybox. Realistically this edge case has not come up yet, but could with further glitched logic additions.
* Logic for the `Toad Town Sushie Glitch` trick setting
  * Fixed it not setting the prologue as reachable.
  * Fixed it not setting Forever Forest as traversable if the seed started with the forest closed off.
* Fixed logic for the item location `Jade Jungle: Deep Jungle 1 - In Tree (Hit)` not expecting a way for getting onto the ledge the tree sits on.
* Logic for saved spirits / cleared chapters
  * All seed progression that formerly checked how many spirits Mario had saved now instead checks how many chapters Mario has cleared. This includes, but is not limited to, Rowf's badge shop progress, the unlocking of Koopa Koot favors, and the logic for accessing the different dojo battles. This also affects Progressive Scaling.

### Tricks & Glitches (0.31.0)

* New options
  * `Ruins Bomb Wall Skip` (chapter 2)
  * `Jumpless Deep Jungle Ledge` (chapter 5)
* Changed options
  * `Toad Town Sushie Glitch`
    * During `Cutscene Mode: Minimal` the bub-ulb in Forever Forest will now give their regular, un-shortened dialogue if this map of the forest was entered while riding Sushie. This should alleviate a mismatch in usefulness of this glitch between `Cutscene Mode: Minimal` and the other `Cutscene Mode` settings.
  * `Odd Key Early`
    * Now logically includes getting the Koopa Bros. Fortress locations of `Left Tower - Top Of Tower` and `Dungeon Fire Room - On The Ground` with only the hammer.
    * Renamed to `Hammer Clip Item Grab`
  * `Island Pipe Blooper Skip`
    * Split up into `Island Pipe Blooper Skip` and `Jumpless Island Pipe`
    * This is so skipping the blooper doesn't also implicitly, logically expect landing on the blue pipe while jumpless.

### Bug Fixes (0.31.0)

* Vanilla bugs
  * Fix the vanilla bug of item chests softlocking or crashing the game when another item was picked up at the same time. This was fixed by disallowing item pickups while the interact prompt (red exclamation point above Mario) is visible.
* Item spawning
  * When a player managed to get ahold of an item in an unexpected way, and that item was also placed into the store room in Toad Town, then entering that map would cause a crash. This usually applies to a broken seed placing a unique item more than once, cheating the item into the inventory via RAM manipulation, or acquiring items early in a multiworld session using server commands.
  This issue is now fixed.
* Boss Shuffle
  * Fix the final Tubba Blubba battle not properly scaling with whatever chapter 3 was scaled to. Instead Tubba scaled the same as whatever chapter the battle against Tubba's Heart was shuffled into.
* Item pool generation
  * Fix two `Lucky Day` badges being available in each seed if letter rewards were not shuffled.
  * Fix duplicates of usually unique badges being put into the item pool if shop shuffle is turned off.
* Item Hints
  * Fix Merluvlee hinting the Forest Pass even if the Fice T. item location is unavailable due to Forever Forest being set to always open.
* Random Mystery
  * Fix issue with the `Mystery?` item set to `Random on every use`, where sometimes the item sprite shown on the roulette would not match the item that was actually used.
* Plandomizer
  * Fix the plandomizer sometimes turning on dungeon entrance shuffle even if no dungeon connections were plando'd.
* NPC interaction
  * Fix minor bug where, rarely, talking to Luigi would result in him just not starting any dialogue.
* Loading Zones
  * Fix issue with how the randomizer handles loading zones, which could cause a rarely used glitch in Mt. Lavalava to not work.
* Item check flags
  * Fix the map item tracking referencing the wrong flag for the Boo's Mansion Big Chest item.

### Miscellaneous (0.31.0)

* Spoiler Log
  * Added `Boss Reward` item locations for each of the 7 main chapter bosses.
    * This now finally makes it clear which boss is expected to be defeated when. Formerly this could only be guessed from item locations starting to appear which require a certain number of spirits.
  * Renamed `required_spirits` section to `required_chapters`.
  * `required_chapters` no longer lists Star Spirit names, and now only gives the chapter numbers.
* RAM locations docs
  * Updated the changed item IDs for the partners
  * Added missing Star Beam item ID to `Key Items` list
  * Added Star Spirit item IDs to `Key Items` list
  * Added the 7 new `Boss Reward` item check collected flags

### Additional Technical Changelog (0.31.0)

* Changed item IDs due to the new Star Spirit items
  * New `Eldstar` item on ID 0x277
  * New `Mamar` item on ID 0x278
  * New `Skolar` item on ID 0x279
  * New `Muskular` item on ID 0x27A
  * New `Misstar` item on ID 0x27B
  * New `Klevar` item on ID 0x27C
  * New `Kalmar` item on ID 0x27D
  * This change shifts all other items beyond item ID 0x276 up by 7 item IDs. The final item in the list is now `Bow` on item ID 0x29F
* New `STARSPIRIT` item type within seed generator code
  * The Star Spirit items have a new, aptly named item type associated with them
* Yaml settings changes:
  * Added `SpiritShuffleMode` (int)
  * Renamed `RequiredSpirits` to `RequiredChapters`
  * Added `StarWayChaptersNeededCnt` (int)
  * Added `StarBeamChaptersNeeded` (int)
  * Added `JumplessIslandPipe` (bool)
  * Added `RuinsBombWallSkip` (bool)
  * Added `JumplessDeepJungleLedge` (bool)
* Homeward Shroom guard function
  * Added a guard function to the Homeward Shroom activation. This can delay starting the warp until the game is in a game state that is unlikely to cause any issues.
  During regular gameplay the player should never notice any difference to before. This change is intended to allow third-party tools (like multiworld clients or crowd control) to trigger the Homeward Shroom without having to worry about checking for an unclean game state that may cause softlocks or crashes (like warping out of a cutscene or a shop storage dialogue).
* Item check flags
  * Slightly moved around many item check flags, so they now trigger more closely to when their item is actually picked up. Should only affect multiworld sessions. The former mismatch was mostly noticable during some longer cutscenes during which Mario gets an item, where the multiworld session would register the item collected far earlier or later than expected.

## 0.30.0b (beta)

### Bug Fixes (0.30.0b)

* Stability
  * Fix seed generation error during the settings combination of `Required Spirits: Limit Chapter Logic` and `Dungeon Entrance Shuffle`

## 0.30.0a (beta)

### Bug Fixes (0.30.0a)

* Stability
  * Fix seed generation error during the settings combinations of `Seed Goal: Open Star Way`, `Dungeon Entrance Shuffle: Spirit dungeon + Bowser's Castle`, and `Partner Upgrade Shuffle` or `Multi Coin Block Shuffle`: These combinations would often fail due to placing a dungeon into the unreachable chapter 8, but still attempting to put Multi Coin Blocks and Super Blocks / Partner Upgrade items in there

## 0.30.0 (beta)

### Feature Changes (0.30.0)

* `Multi Coin Block Shuffle` feature
  * Was formerly called `Shuffle Blocks`.
  * Can now choose between the values `off`, `shuffle` (was formerly `on`), and `anywhere`.
  * The value `shuffle` is no longer biased to be evenly distributed. This now gives the areas with more block locations (like Dry Dry Desert) a higher chance at having more super blocks.
  * If the value `anywhere` is chosen, then Multi Coin Blocks can be shuffled into non-block locations. If this happens, they will instead turn into the new `Coin Bag` item, which gives 10 coins on pick-up.
    * Shoutouts to **typographics** for designing the item sprite for the new `Coin Bag` item!
* `ISpy Panel Hints` option
  * Allows adding hints about the contents of the hidden panels. These hints will appear as slightly transparent item sprites above each panel, hinting at what is inside. To see these hints, either equip the ISpy badge, or turn on the `Always ISpy` option. The hint will disappear once the panel item counts as collected.
  * This option has three different values:
    * `Off`: Don't show panel hints
    * `Vague`: Display a generic item sprite, based on the type of the item inside of the panel. For the item types of 'gear', 'partner', 'badge', 'key', and 'consumable', new greyed-out, generic item sprites with question marks in the middle are added to the game.
    * `Concrete`: Display the item sprite of the exact item inside of the panel
* `Plandomizer` feature
  * Now allows placing items into MultiCoinBlock and SuperBlock locations.
  * Now allows choosing the dungeon connections for dungeon entrance shuffle.
* `Starting Items` feature
  * Now allows having both chosen starting items and random starting items at the same time.
  * The number of starting items still cannot exceed 16.
  * Specificly chosen starting items will overrule random starting items. So if the player chooses 10 specific starting items, and sets the number of randomly chosen starting items to 10, only 6 starting items will be chosen randomly regardless.
* `Chet Rippo Available` feature
  * Allows disabling Chet Rippo, the shady NPC in Toad Town that allows reallocating Mario's stats for a small fee.
* `Bowser Door Quiz` feature
  * Allows changing how the Bowser Door Quiz in Bowser's Castle behaves.
  * Possible values:
    * `Do Quiz`: Behaves as before
    * `Anti Guys Unit`: No quiz, but a forced battle against the Anti Guys Unit
    * `Skip`: Quiz counts as already completed
* `Kent C Koopa` feature
  * Allows changing how Kent C Koopa on Pleasant Path behaves.
  * Possible values:
    * `Blocks Pleasant Path`: Behaves as before
    * `Must Defeat`: No paying him, but a battle is required. Logically expects 2 chapters beaten, a way to flip him over, and a way for Mario to attack consistently (Hammer or Boots)
    * `Already Paid`: Stands on the side of Pleasant Path as if already paid
    * `Already Defeated`: Removed from Pleasant Path as if already defeated

### Logic changes (0.30.0)

* Bowser's Castle
  * In addition to the old requirements, now also expects `Watt` or the `Wattless Dark Basement` trick setting for logically entering the Bowser's Castle basement via the first Bowser door's trap door. This aims to avoid having to do the dark basement backwards if the player uses the Homeward Shroom to escape the basement early.

### Quality of Life (0.30.0)

* Made Harry, the shop keeper in southern Toad Town, offer to buy, check, and claim Mario's items without first unlocking his storeroom using the `Storeroom Key`.
* Mark pre-planted `Magical Seeds` on the pause menu's item tracker. This only happens once Mario reaches Toad Town's plaza district, to avoid auto-trackers being able to read this info early.

### Tricks & Glitches (0.30.0)

* New options
  * `Clippy Ledge Star Piece` (Prologue)
  * `Jumpless Fire Flower` (Prologue)
  * `Pleasant Path Clippy Traversal` (Chapter 1)
  * `Mt Rugged Quake Hammer Room Jumpless (Clippy variant)` (Chapter 2)
  * `Mt Rugged Station Jumpless Climb Laki Block Clip` (Chapter 2)
  * `Parakarryless Mt Rugged Star Piece Clippy` (Chapter 2)
  * `Jumpless Attack FXC` (Chapter 2)
  * `Gusty Gulch Clippy Traversal` (Chapter 3)
  * `Lakiless Elevator Room` (Chapter 6)
* Changed
  * Fix entrance logic of `Mt. Rugged Quake Hammer + Letter with Laki`
  * Add Super Block to `Mt. Rugged Station Jumpless Climb (Laki Teleport)`
  * Consider jumpless start for `Parakarry-less Mt. Rugged Star Piece`

### Bug Fixes (0.30.0)

* Plandomizer
  * Fix generation issues when placing gear items.
  * Fix generation issues when placing every possible starpiece item.
  * Fix generator not checking plando for beatability if only gear items are placed.
  * Fix incorrect error message when placing items into foliage coin locations without having foliage coins shuffled.
  * Fix power stars placed via plando not counting as progression.
  * Made the plando generation error message less useless by now only reporting progression items that are not reachable (instead of just reporting every single plando'd item, which really didn't help).
  * Fix bosses placed via plando not being written to the ROM if all 7 chapter bosses were manually chosen.
* Random Formations
  * If more than 2 Sky Guys appear in the same battle formation, visual bugs start occuring. To avoid these, now only up to 2 Sky Guys may appear per battle.
* Tricks & Glitches
  * Fix `Knows Hidden Block Locations` setting never applying at all, and instead always expecting being able to see these blocks.
* Partners Always Usable
  * While `Partners Always Usable` is active, the ghost versions of Kooper and Bombette can now properly hit Whacka and Watt's lantern.
* Stability
  * (Hopefully) fix crash that could happen during `Cutscene Mode: Minimal` when talking to Raphael Raven to get the Ultra Stone. This only affected console players and likely those who played on the ares emulator.
  * Fix crash during Huff n Puff battle if a full-room attack caused too many visual effects to play at once.

### Miscellaneous (0.30.0)

* Modified credits scene
  * Added `typographics` to the in-game credits, for making the `Coin Bag` item sprite.
* Modified base item pool
  * The item pool will now always include all 80 vanilla badges, regardless of your chosen settings. This makes sure that the `Deep Focus` from Bowser's Castle, and the `Deep Focus`, `Last Stand`, and `Power Rush` from Peach's Castle are always available.
  * Formerly, some or all of those badges could be absent from the item pool, depending on the chosen values for the `Bowser's Castle Mode` and `Seed Goal` settings.
* Changed the internal handling of `Require Specific Spirits` and `Limit Chapter Logic`. These settings are now merged into a single setting called `RequiredSpirits`.
* Added a new item sprite for the `Three Star Pieces` item.
* Adjusted enemy spawns
  * Formerly, one Paragoomba enemy and one Spiked Goomba enemy would spawn on the Pleasant Path map just east of Toad Town, even if Kent C. Koopa or Jr. Troopa were present. These enemies will no longer spawn while Kent or Jr. Troopa are around, to more closely mimic vanilla spawning behavior.
* RAM locations docs
  * Fix wrong item check collected flag for Boo's Mansion - Super Boots Room - In Big Chest. This should stop auto-trackers marking the item as collected even if the item is never picked up.
* New bomb trigger for Toad Town playroom
  * We originally moved the Bombette bomb trigger for opening the Toad Town playroom over to the tree, because the bomb trigger was on the wrong side of the map. We now moved that bomb trigger back to its original, wrong position, and added a second bomb trigger next to the tree. This way both of these locations work for opening the playroom, so you can show off knowing this obscure bug to your friends again :)

### Additional Technical Changelog (0.30.0)

* Yaml settings changes:
  * Renamed `RequireSpecificSpirits` to `RequiredSpirits`, and is now int (was bool)
  * Removed `LimitChapterLogic`
  * Added `ISpyPanelHints` (int)
    * 0: off, 1: vague, 2: concrete
  * Added `ChetRippoAvailable` (bool)
  * Added `BowserDoorQuiz` (int)
    * 0: Do quiz, 1: Forced Anti Guys Unit battle, 2: Skip quiz
  * Added `KentCKoopa` (int)
    * 0: Blocks Pleasant Path, 1: Must defeat, 2: Already paid, 3: Already defeated
  * Added `ClippyLedgeStarPiece` (bool)
  * Added `JumplessFireFlower` (bool)
  * Added `PleasantPathClippyTraversal` (bool)
  * Added `MtRuggedQuakeHammerRoomJumplessClippy` (bool)
  * Added `MtRuggedStationJumplessClimbLakiBlockClip` (bool)
  * Added `ParakarrylessMtRuggedStarPieceClippy` (bool)
  * Added `JumplessAttackFXC` (bool)
  * Added `GustyGulchClippyTraversal` (bool)
  * Added `LakilessElevatorRoom` (bool)
* Changed Item IDs due to new `Coin Bag` and ISpy panel hint items
  * New `Coin Bag` item on ID 0x277
  * New panel hint dummy items on IDs 0x278 - 0x27C (unplaceable)
  * New `Generic Upgrade` item (used for spawning super blocks) on ID 0x27D
  * This change shifts all other items beyond item ID 0x276 up by 7 item IDs. The final item in the list is now `Bow` on item ID 0x298

## 0.29.1 (beta)

### Bug Fixes (0.29.1)

* Fixed an issue of `Blue Berry` items not respawning from the replenishible crates in Boo's Mansion.

## 0.29.0a (beta)

### Bug Fixes (0.29.0a)

* Fixed an issue that would rarely cause the `Cake` item to be considered the logical progression for getting past Gourmet Guy, instead of requiring the `CakeMix` item and access to Tayce T.'s cooking

## 0.29.0 (beta)

### Feature Changes (0.29.0)

* `Plandomizer` feature
  * The plandomizer (a portmanteau of "planned" and "randomizer") allows pre-setting different values for the seed, which overrule the changes to be made by the seed generator. This allows for forcing specific changes desired by the player.
  * Currently allows setting the following:
    * Item placement in most item locations
    * Prices in regular shops
    * Chapter difficulty
    * Which bosses appear where
    * BP, FP, and SP costs of badges, moves of Mario and his partners, and the star powers
    * Which spirits to rescue for the `Require Specific Spirits` setting
  * If any changes are made to a seed using the plandomizer, the save select screen will show a `Plando` label to inform the player of this.
  * For more details, please refer to the plandomizer module documentation: <https://github.com/icebound777/PMR-Plando-Validator>
* `Random Starting Stats` option:
  * Allows starting the seed with random amounts of HP, FP, and BP by choosing the level to generate these starting stats for
* `Power Star Hunt` related settings:
  * All three power star hunt settings, `Star Hunt Total`, `Star Way Power Stars Needed`, and `Star Beam Power Stars Needed` can now be set to random. `Star Beam Power Stars Needed` is slightly biased towards rolling higher than the value of `Star Way Power Stars Needed`.
  * The price for power stars sold in shops is now dynamic. The more power stars are in the item pool, the lower the price of power stars becomes.
    * 40 or fewer power stars: random price out of `10,15,20,25,30` coins (same as before)
    * 41 - 80 power stars: random price out of `5,10,15,20` coins
    * 81 or more power stars: random price out of `5,10` coins
* `Dungeon Entrance Shuffle`
  * If combining `Dungeon Entrance Shuffle` and `Limit Chapter Logic`, now only dungeons that are logically required will enter the shuffle, and only shuffle among themselves. This solves the odd case of having to enter logically non-required areas to reach required dungeons.
* `Randomize Puzzles` option:
  * Can now include `Blue Berry`, `Red Berry`, `Yellow Berry`, and `Bubble Berry` items in the Dry Dry Outpost shop code puzzles.
* `Cutscene Mode: Minimal`
  * Removed some dialogue from the Toad "inn keeper" in Peach's Castle.

### Logic changes (0.29.0)

* Fixed logic not expecting boots or Kooper for hitting the yellow item block in Tubba's Castle - Stairs to Third Floor
* Fixed logic for the three `Ultra Hammer Skip` glitch settings, and the two `Flarakarry` glitch settings. Formerly these didn't apply properly, so these settings would always count as being turned off

### Quality of Life (0.29.0)

* Entering the toy box in Toad Town will now automatically set the door to the toy box to be open. This is only relevant if you glitched around the toy box door into the toy box.

### Tricks & Glitches (0.29.0)

* New options
  * "Jumpless Dane T. Letters"
  * "Toad Town Sushie Glitch Gearless"
  * "Toad Town Sushie Glitch Full Gear"
  * "Jumpless Summit Climb"
  * "Jumpless Koopa Village Blue Pipe"
  * "Parakarryless Mt. Rugged Seed (Clippy variant)"
  * "Ruins Puzzle Solution Early"
  * "Jumpless Mega Rush"
  * "Raph Skip (Lakilester)"
  * "Bombette Puzzle Skip"
  * "Wattless Dark Basement"
  * "Basement Skip (Parakarry)"
  * "Basement Skip (Lakilester)"
  * "Basement Skip (Hammer)"
  * "Bowsers Castle Hub1 Stair Clip"
  * "Fast Flood Room (Kooperless)"
  * "Cannonless"
* Changed
  * Renamed `Toad Town Sushie Glitch` to `Toad Town Sushie Glitch One Gear`

### Bug Fixes (0.29.0)

* Fixed the vanilla bug of being able to jump into a certain lava loading zone in the basement of Bowser's Castle, possibly causing softlocks or crashes.
* Fixed certain issues with the cutscene of the ravens building the zipline during `Cutscene Mode: Minimal`, which could cause weird behavior or crashes during the cutscene if playing on original hardware.
* Fixed an issue that would sometimes put the menu cursor onto the wrong partner instead of the active partner in the partner menu in battle. This was an edge case that could happen if Bow had not been unlocked yet, and the player was opening the partner menu while having Watt, Sushie, or Lakilester as their active partner.
* Fixed possible buggy behavior and softlock potential when touching an item trap while riding Lakilester. Now item trap knockback is disabled while riding Lakilester.
* Fixed missing star piece "plink" sound effect when a star piece item bounces on the floor. This has been an issue for over three years and apparently nobody noticed :)

### Miscellaneous (0.29.0)

* Entrance randomizer preparations
  * Added a bomb trigger to the uppermost floor of the second Water Puzzle room in Bowser's Castle. This allows blowing up the wall from this side, which is normally not possible
* Spoiler log
  * Moved the item placement areas into their own `items` subcategory.
  * For boss battles, renamed the chapters from just numbers to `chapter #`.
  * Fixed an issue that caused badge BP values to show as vanilla, despite being changed for the seed.
  * Remove the space from partner upgrades for consistency (e.g. `Bombette Upgrade` to `BombetteUpgrade`).
  * Adjust capitalization of star pieces for consistency (`Starpiece` to `StarPiece`).
  * Rename the Super Smash Charge badge from `SSmashChg` to `SSmashCharge` for consistency with the other charge badges.
  * Differentiate the two letters to Goompapa and the two letters to Koover by appending `1` and `2` to the respective item names.
  * If the plandomizer feature is used, the spoiler log will now display that data in a new `plandomizer` subcategory.
  * Renamed the item locations of the beach palm tree that drops two items to make differentiating between the one-time item and the replenishable item easier
    * `Jade Jungle Beach - In Palm Tree 6` to `Jade Jungle Beach - In Palm Tree 6 (one-off)`
    * `Jade Jungle Beach - In Palm Tree 6 2` to `Jade Jungle Beach - In Palm Tree 6 (replenish)`
* RAM locations docs
  * Fix typo in Player Data struct regarding True Max HP and FP
* README file:
  * Added note about needing to clone submodules as well from now on, due to the plandomizer being such a submodule
* Internally reworked how star pieces in non-randomized locations behave (hidden panels and letter rewards). The item pickup for those vanilla star pieces will now look slightly different, but they will still count as regular star pieces.
* Internally reworked how the berry key items work. This was necessary for making the plandomizer implementation of the berries less painful. Ideally, players should not notice any difference to before.

### Additional Technical Changelog (0.29.0)

* Yaml settings changes:
  * Added `RandomStartingStatsLevel`
    * `-1` = Off, `0` - `27` = Level to generate random starting stats for
    * If not turned off, generator will ignore `StartingMaxHP`, `StartingMaxFP`, and `StartingMaxBP`
  * `StarWayPowerStarsNeeded` now accepts `-1` as value (to roll randomly)
  * `StarBeamPowerStarsNeeded` now accepts `-1` as value (to roll randomly)
  * `StarHuntTotal` now accepts `-1` as value (to roll randomly)
  * Added `JumplessDaneTLetters` (bool)
  * Added `ToadTownSushieGlitchGearless` (bool)
  * Renamed `ToadTownSushieGlitch` to `ToadTownSushieGlitchOneGear`
  * Added `ToadTownSushieGlitchFullGear` (bool)
  * Added `JumplessSummitClimb` (bool)
  * Added `JumplessKoopaVillageBluePipe` (bool)
  * Added `ParakarrylessMtRuggedSeedClippy` (bool)
  * Added `RuinsPuzzleSolutionEarly` (bool)
  * Added `JumplessMegaRush` (bool)
  * Added `RaphSkipLakilester` (bool)
  * Added `BombettePuzzleSkip` (bool)
  * Added `WattlessDarkBasement` (bool)
  * Added `BasementSkipParakarry` (bool)
  * Added `BasementSkipLakilester` (bool)
  * Added `BasementSkipHammer` (bool)
  * Added `BowsersCastleHub1StairClip` (bool)
  * Added `FastFloodRoomKooperless` (bool)
  * Added `Cannonless` (bool)
* Changed Item IDs due to internal rework of berry items
  * Items removed:
    * `CakeProxy`, ID 0x25C (always unused)
    * `BlueBerryProxy1`, ID 0x25D (was now unused)
    * `BlueBerryProxy2`, ID 0x25E (was now unused)
    * `RedBerryProxy1`, ID 0x25F (was now unused)
    * `RedBerryProxy2`, ID 0x260 (was now unused)
    * `YellowBerryProxy1`, ID 0x261 (was now unused)
    * `YellowBerryProxy2`, ID 0x262 (was now unused)
    * `BubbleBerryProxy1`, ID 0x263 (was now unused)
    * `BubbleBerryProxy2`, ID 0x264 (was now unused)
  * This change shifts all items beyond item ID 0x264 down by 9 item IDs. The final item in the list is now `Bow` on item ID 0x291

## 0.28.1 (beta)

### Bug Fixes (0.28.1)

* Fix a bug that caused the chapter 3 boss battle's post-battle cutscene to sometimes not play out properly during `Boss Shuffle: On`, causing a softlock
* Fix a bug that caused the seed generator to fail at item placement while `Shuffle Partners` was set to `Shuffle among vanilla locations`, if other settings were very restrictive (like jumpless and hammerless start plus Goombario as only partner)
* Fix a bug that caused the seed generator to fail at item placement while `Seed Goal: Open Starway`, `Dungeon Entrance Shuffle: All + Bowser's Castle`, and `Partner Upgrades: Shuffle among super block locations` were all active
* Stop an uninteractible Bow-NPC from spawning when re-visiting Lady Bow's Room atop Boo's Mansion during `Cutscene Mode: Minimal`
* Fix a crash during the Crystal Palace fake Bombettes puzzle if re-entering the puzzle with a non-Bombette partner out. Fixed by resetting the bombable wall in this niche scenario

## 0.28.0 (beta)

### Feature Changes (0.28.0)

* `Boss Shuffle` option:
  * Allows shuffling which boss is encountered at the end of each dungeon area. The map and cutscenes are unaffected by this, but a different boss will load upon fading into the battle.
  * During `Vanilla Difficulty` and `Shuffle Chapter Difficulty` the shuffled boss inherits the difficulty of the chapter it is encountered in (instead of the difficulty assigned to its original chapter)
    * Example: General Guy gets shuffled as the boss within Koopa Bros. Fortress, then General Guy will have the same difficulty as the rest of chapter 1.
  * During `Boss Shuffle` Mario can run away from the seven dungeon boss battles on the very first turn. This will place Mario one room before the boss battle. After the first turn the option to run away will again be disabled.
  * Note: Whichever boss gets shuffled into chapter 3, thus replacing the Tubba's Heart battle, will not give any star points. This is to mimic the original Tubba's Heart battle not giving star points, either. If Tubba's Heart is shuffled into another chapter, then it will now grant star points. That battle is still won by lowering the Heart's HP to 5 or lower.
  * Note: For technical reasons bosses cannot appear in more than one chapter at the moment. So each of the seven main chapter bosses will always be encountered exactly once per seed.
* Changed `Progression On Rowf`:
  * Instead of marking either all or none of Rowf's item sets for holding progression, now allows choosing the maximum number of item sets which may hold progression.
  * Can be turned off, or set a value from 1-5
* Changed `Include Dojo`:
  * Instead of either having the four degree-cards and the diploma being vanilla, or having them all removed and placing other random items as dojo rewards, now allows choosing the maximum number of dojo battles that can hold random items
  * Can be turned off, or set a value from 1-5 (for Chan, Lee, and Master 1-3)
  * The battles that won't hold random items will still keep the original degree-cards / diploma items
  * Any value from 1-5 will count all 5 dojo item locations on the pause menu's map, even if some of them don't hold shuffled items
* Changed `Shuffle Partners` / `Partners In Default Locations`:
  This setting now has three different values:
  * Partners completely vanilla
  * (new) Partners shuffled among vanilla partner locations
  * Partners shuffled anywhere
* Changed `Star Way Spirits Required`:
  * If `Star Way Spirits Required` is set to random, then a number between 1 and 7 spirits will be chosen for opening Star Way (was: a number between 0 and 7)
* Changed `Star Beam Spirits Required`:
  * If `Star Beam Spirits Required` is set to random, then a number between 1 and 7 spirits will be chosen for receiving the Star Beam (was: a number between 0 and 7)
* Changed `Shuffle Dungeon Entrances`:
  This setting now has three different values:
  * No dungeon shuffle
  * Shuffle spirit dungeons
  * (new) Shuffle spirit dungeons, and include Bowser's Castle
    (Note: For inclusion of Bowser's Castle, the `Star Way Spirits Needed` setting has to be set to require fewer than 7 star spirits.)
* Changed `Hammerless Start` and `Jumpless Start` item placement logic:
  * Now has a vastly increased chance of placing the first gear item later into the seed progression.
  * It happened quite often during these seeds that the first hammer/boots upgrade (respectively) could be found super early, somewhat defeating the point of these settings. This change tries to combat this. While it will still happen that you find these gear upgrades right away, the chances of that happening should be lower now.
  * Does not affect seeds that are made with neither `Hammerless Start` nor `Jumpless Start` settings.

### Logic changes (0.28.0)

* Reaching the top of Shooting Star Summit now expects having the Boots (formerly expected Boots or Parakarry)
* Fixed logic always expecting Parakarry or Boots for reaching the vanilla location of the Odd Key item
* Fixed logic not requiring being able to climb ledges in Gusty Gulch, while there are very obvious ledges preventing Mario from continuing (only affected glitched logic seeds)

### Quality of Life (0.28.0)

* Adjusted the Pulse Stone key item
  * Beeping now turns off permanently after using tricks to enter the Dry Dry Ruins entrance loading zone without raising the ruins

### Miscellaneous (0.28.0)

* Spoiler log
  * Moved `Ruined Castle Grounds - Muss T. Letter Reward` from the `Peachs Castle Grounds` area to the `Toad Town` area
  * Moved `Hijacked Castle Entrance - Hidden Block` from the `Peachs Castle Grounds` area to the `Peachs Castle` area
  * The `Peachs Castle Grounds` area is a bit weirdly laid out, so these changes were made to make finding these two locations within the spoiler log easier

### Additional Technical Changelog (0.28.0)

* Yaml settings changes:
  * Changed `ProgressionOnRowf`
    * Value data type is now `int` (was `boolean`)
    * `0` = Off, `1`-`5`: 1-5 item sets may hold progression
  * Changed `IncludeDojo`
    * Value data type is now `int` (was `boolean`)
    * `0` = Off, `1`-`5`: 1-5 dojo battles may hold progression
  * `PartnersInDefaultLocations`:
    * Renamed to `PartnerShuffle`
    * Changed: Value data type is now `int` (was `boolean`)
    * `0` = vanilla, `1` = shuffled among vanilla locations, `2` = anywhere
  * Changed `ShuffleDungeonEntrances`
    * Changed: Value data type is now `int` (was `boolean`)
    * `0` = Off, `1` = spirit dungeons, `2` = spirit dungeons + Bowser's Castle
  * Added `BossShuffleMode`
    * `0` = Off, `1` = Shuffle Chapter Bosses
* Misc. generator changes:
  * Fixed broken Python requirements file
  * Added Dockerfile and devcontainer configuration
    * (not sure if the Docker container is set up 100% cleanly, but the devcontainer works)

## 0.27.1a (beta)

### Bug Fixes (0.27.1a)

* Fix a bug that caused the `Star Beam` item to be treated as non-progression, causing issues while generating seeds that had `Limited Chapter Logic` and `Shuffle Star Beam` turned on.

## 0.27.1 (beta)

### Bug Fixes (0.27.1)

* Fix a bug with `Require Specific Spirits` and `Goal: Open Star Way`, where the holograms of the spirits required to rescue don't show up on Shooting Star Summit.

## 0.27.0 (beta)

### Feature Changes (0.27.0)

* Removed `Star Hunt` option and reworked Power Stars:
  * `Star Way Spirits Needed` and `Star Way Power Stars Needed` options now determine how many spirits and power stars are needed to open Star Way. Any combination is valid, like 7 spirits & 0 power stars, 0 spirits & 50 power stars, 4 spirits & 30 power stars etc.
* `Seed Goal` option
  * Select between "Defeat Bowser" and "Open Star Way"
  * "Open Star Way" is basically the old `Star Hunt Ends Game` setting, but can now be used while also requiring star spirits to open the teleporter.
* `Shuffle Star Beam` option
  * Turns the Star Beam into an item and shuffles it into another location
  * Picking up the Star Beam item unlocks the Star Beam ability in battle, but does not increase the star power gauge or unlock any other star power ability
  * The Star Beam cutscene in Star Haven instead offers a different item
  * Hallway Bowser gets dialogue hinting at the location of the Star Beam, if Mario reaches him without having found the Star Beam. This dialogue plays even during `Cutscene Mode: Minimal`
* `Star Beam Spirits Needed` and `Star Beam Power Stars Needed` options
  * Allows setting requirements for getting the item in the Star Beam item location in Star Haven
  * Can be combined with the new `Shuffle Star Beam` option
(Note: The `Require Specific Spirits` and `Limit Chapter Logic` options only affect opening Star Way, not acquiring the Star Beam)
* New sign posts on Shooting Star Summit and in Star Sanctuary will now spell out the requirements. If the unlock is free, that is it needs 0 Star Spirits and 0 Power Stars, the respective sign post will instead not spawn at all
* Reworked the pause menu Power Stars counter
  * This counter is hidden if there are no Power Stars placed in the seed
  * The icon in front of the "\<current> / \<max>" display now shows which unlock is coming up next:
  Either a Shooting Star icon for "Star Way", the Star Beam icon for "Star Beam", and if both of those are already unlocked, a Power Star icon
  * The max value in the "\<current> / \<max>" display now also refers to the unlock that's coming up next
  * Example: Mario needs 10 Power Stars to open Star Way, 20 to get the Star Beam, and 35 total are placed in the seed. Then the Power Star counter will show:
    * "[Shooting Star icon] \<current> / 10", if Mario has less than 10 Power Stars,
    * "[Star Beam icon] \<current> / 20", if Mario has 10 or more, but fewer than 20 Power Stars,
    * "[Power Star icon] \<current> / 35", if Mario has 20 or more Power Stars

### Logic changes (0.27.0)

* While `Keyitems Outside Dungeon` (aka Keysanity) is turned off, the FP Plus chest in the Koopa Bros. Fortress area is no longer a valid location for Koopa Fortress Keys
* Now expects Watt for traversing the dark caves in Bowser's Castle
* Now expects having enough star spirits and power stars to both open Star Way and get the Star Beam, to get past chapter 8 Jr. Troopa and Hallway Bowser (only relevant in prep for entrance rando)

### Tricks & Glitches (0.27.0)

* New options
  * "Volcano Sushie Glitch w/ Goombario save block storage"
  * "Chapter 7 bridge w/ SuperBoots"
  * "Prologue Repel Gel early" (Parakarry-only and Lakilester-only versions)
  * "Sewers Metal Block Room Super Block w/ clippy"
  * "Kooper Puzzle Skip"
  * "Ruins Stones Skip"
  * "Wattless chapter 4 dark room"
  * "Clippy Green Station Multicoin Block"
* Removed options
  * Flarakarry (Bombette) (due to it possibly causing a softlock)

### Bug Fixes (0.27.0)

* Fix a bug that could rarely cause unintended item prices for shop items in Dry Dry Outpost if `Randomize Puzzles` and `Include Shops` were turned on
* Lower logical star piece requirements for some of Merlow's trades (the original calculations were off)
* Fix broken seed generation if both `Mystery Only` and `Random Puzzles` are turned on
* Homeward Shroom now properly reloads the music if the munching SFX is skipped by unpausing manually
* Fix entrance rando issues with having Watt/Sushie/Lakilester active through certain loading zones
* Fix counting star spirits twice during same-seed multiplayer
* Fix Russ T. giving the toy box colored boxes code w/o having handed in the Dictionary first
* (console only) Fix vanilla freeze when trying to Tidal Wave during phase 2 of the Lava Piranha battle if there are Petit Piranhas alive
* Fix Kent C. Koopa breaking the coin cap when handing back the 50 coins when defeated after paying him
* Fix frozen camera during Kooper's Shell turn-in cutscene

### Miscellaneous (0.27.0)

* Renamed some locations in the spoiler log for clarity

### Additional Technical Changelog (0.27.0)

* Added ModFlag `1100` which gets set to True once the current seed goal is reached
* Split up chapter 8 progress byte into flags
* Adding the Star Beam item on item id `0x27F` shifts up all item ids above that by one
* With the Star Beam item a new item type `STARPOWER` is added and referenced within the seed generator
* New DBKey `StarBeamArea`: Has to be set by the generator to the area id of the area the Star Beam gets shuffled to. This is referenced by Hallway Bowser's hint dialogue. If an invalid area id is provided, Bowser will state that the Star Beam can be found in Rogueport.
* Generator will throw a new `ItemPoolTooSmallError` if the settings make it remove more items from the trash item pool (to make place for Power Stars, Pouches etc.) than there are items in the trash item pool to begin with
* To have the generator pick a random number of Magical Seeds to open the Flower Gate, now set `MagicalSeedsRequired` to `-1` (was: set `MagicalSeedsRequired` to `5`)
* Yaml settings changes:
  * Goal Settings
    * Removed `StarHunt`
    * Renamed `StarHuntRequired` to `StarWayPowerStarsNeeded`
    * Removed `StarHuntEndsGame`
    * Added `SeedGoal`
    * Added `StarBeamSpiritsNeeded`
    * Added `StarBeamPowerStarsNeeded`
    * Added `ShuffleStarBeam`
  * Tricks & Glitches
    * Removed `ParakarrylessFlarakarryBombette`
    * Added `ClippySewersUpgradeBlock`
    * Added `Chapter7BridgeWithSuperBoots`
    * Added `RuinsStoneSkip`
    * Added `ClippyGreenStationCoinBlock`
    * Added `WattlessDarkRoom`
    * Added `VolcanoSushieGlitchGoombario`
    * Added `KooperPuzzleSkip`
* Changed logical Star Piece requirements for Merlow rewards:
  * Reward 2 (20sp): `23` is now `22`
  * Reward 4 (40sp): `47` is now `45`
  * Reward 6 (60sp): `68` is now `67`
* Spoiler log location renaming:
  * `Plaza District - Merlon House Stomping` is now `Plaza District - Merlon House Stomp x3`
  * `Plaza District - Rowf's Calculator Reward` is now `Plaza District - Rowf Calculator Reward`
  * `Koopa Village 2 - Koopa Koot Reward 1` is now `Koopa Village 2 - Favor 1 Reward (KoopaLegends)`
  * `Koopa Village 2 - Koopa Koot Reward 2` is now `Koopa Village 2 - Favor 2 Reward 1 (SleepySheep)`
  * `Koopa Village 2 - Koopa Koot Silver Credit` is now `Koopa Village 2 - Favor 2 Reward 2 (SleepySheep)`
  * `Koopa Village 2 - Koopa Koot Reward 3` is now `Koopa Village 2 - Favor 3 Reward (Tape)`
  * `Koopa Village 2 - Koopa Koot Reward 4` is now `Koopa Village 2 - Favor 4 Reward (KoopaTea)`
  * `Koopa Village 2 - Koopa Koot Reward 5` is now `Koopa Village 2 - Favor 5 Reward (LuigiAutograph)`
  * `Koopa Village 2 - Koopa Koot Reward 6` is now `Koopa Village 2 - Favor 6 Reward (Wallet)`
  * `Koopa Village 2 - Koopa Koot Reward 7` is now `Koopa Village 2 - Favor 7 Reward (TastyTonic)`
  * `Koopa Village 2 - Koopa Koot Reward 8` is now `Koopa Village 2 - Favor 8 Reward (MerluvleeAutograph)`
  * `Koopa Village 2 - Koopa Koot Reward 9` is now `Koopa Village 2 - Favor 9 Reward (News)`
  * `Koopa Village 2 - Koopa Koot Reward 10` is now `Koopa Village 2 - Favor 10 Reward 1 (LifeShroom)`
  * `Koopa Village 2 - Koopa Koot Gold Credit` is now `Koopa Village 2 - Favor 10 Reward 2 (LifeShroom)`
  * `Koopa Village 2 - Koopa Koot Reward 11` is now `Koopa Village 2 - Favor 11 Reward (NuttyCake)`
  * `Koopa Village 2 - Koopa Koot Reward 12` is now `Koopa Village 2 - Favor 12 Reward (Bob-ombs)`
  * `Koopa Village 2 - Koopa Koot Reward 13` is now `Koopa Village 2 - Favor 13 Reward (OldPhoto)`
  * `Koopa Village 2 - Koopa Koot Reward 14` is now `Koopa Village 2 - Favor 14 Reward (Koopasta)`
  * `Koopa Village 2 - Koopa Koot Reward 15` is now `Koopa Village 2 - Favor 15 Reward (Glasses)`
  * `Koopa Village 2 - Koopa Koot Reward 16` is now `Koopa Village 2 - Favor 16 Reward (Lime)`
  * `Koopa Village 2 - Koopa Koot Reward 17` is now `Koopa Village 2 - Favor 17 Reward (KookyCookie)`
  * `Koopa Village 2 - Koopa Koot Reward 18` is now `Koopa Village 2 - Favor 18 Reward (Package)`
  * `Koopa Village 2 - Koopa Koot Reward 19` is now `Koopa Village 2 - Favor 19 Reward (Coconut)`
  * `Koopa Village 2 - Koopa Koot Reward 20` is now `Koopa Village 2 - Favor 20 Reward (RedJar)`
  * `Outpost 1 - Store Legend` is now `Outpost 1 - Store Legend (RedJar Code)`
  * `N1W3 Special Block - Hit Block` is now `N1W3 Special Block - Hit Block x1`
  * `N1W3 Special Block - Hit Block Plenty` is now `N1W3 Special Block - Hit Block x5`
  * `N1W3 Special Block - Hit Block Very Much` is now `N1W3 Special Block - Hit Block x10`
  * `Record Room - Beat Boo Game` is now `Record Room - Boo Ring Game`
  * `(East) Old Well - Well Reward` is now `(East) Old Well - Well BlueBerry Reward`
  * `Shiver City Center - Toad House Breakfast` is now `Shiver City Center - Sleep At Toad House`
