# Since [VS Char Revitalized vIndev-1](https://Put_a_link_to_the_correct_commit.here)

Song Triggers is a concept originally done in [Marios Madness](https://github.com/Dewott2501/Mario-Madness/blob/main/source/PlayState.hx#L9489) where, by tying hardcoded events to chart events you can use everything you already had access to in source, but can be set to only trigger on certain songs. i explained this badly im quite sure.

there are 2 functions that are used to determine what to do on triggering, well, a trigger

Accessed in lua (And HScript) scripts via

### `songNameToTrigger(songName)`

This converts a song name to 'Triggers <Song Name>' to match the original Marios Madness trigger system
(Will default to a name formatted to the data path if not specified


### `doTrigger(songTrigger, strumTime, value1, value2)`

Actually triggers the.. trigger.

[Example lua file](https://github.com/CharGoldenYT/VS-Char-Revitilized-Dev-Branch/tree/1.0-PreRelease-Move/docs/exampleScript/triggers.lua)

[Example Hscript file](https://github.com/CharGoldenYT/VS-Char-Revitilized-Dev-Branch/tree/1.0-PreRelease-Move/docs/exampleScript/triggersHscript.hx)

