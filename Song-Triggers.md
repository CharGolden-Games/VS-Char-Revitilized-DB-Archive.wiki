# Since [VS Char Revitalized vIndev-1](https://Put_a_link_to_the_correct_commit.here)

Song Triggers is a concept originally done in [Marios Madness](https://github.com/Dewott2501/Mario-Madness/blob/main/source/PlayState.hx#L9489) where, by tying hardcoded events to chart events you can use everything you already had access to in source, but can be set to only trigger on certain songs. i explained this badly im quite sure.

Accessed in lua (And HScript) scripts via

### `doTrigger(songTrigger, strumTime, value1, value2)`

Actually triggers the.. trigger. 

Defaults to whatever the name is in Chart Editor <E.g. "Philly Nice" is "Triggers Philly Nice" and "triple-trouble" (Although in source it becomes "Triggers Triple Trouble") is "Triggers triple-trouble"> 

(WORKING ON THE ABILITY TO CHANGE THE NAME OF THE TRIGGERS!)

[Example lua file](https://github.com/CharGoldenYT/VS-Char-Revitilized-Dev-Branch/tree/1.0-PreRelease-Move/docs/exampleScript/triggers.lua)

[Example Hscript file](https://github.com/CharGoldenYT/VS-Char-Revitilized-Dev-Branch/tree/1.0-PreRelease-Move/docs/exampleScript/triggersHscript.hx)

