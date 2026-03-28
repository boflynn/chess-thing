# Find the Checkmate

Simple web application to help players practice finding checkmates.

## About

I've been meaning to do this for a few years since my son got interested in
playing chess. Originally, I was going to make a C# library for parsing, but
after putting this off for so long, created it using Gemini 3.

The chess games are sourced from the [lichess.org Opene Database](https://database.lichess.org/).
From there, we look for games that end in a checkmate, render all but the last
move, then prompt the user to figure out the move that results in a checkmate.

## TODO

- [ ] Add a timer? Would need to be optional to not stress out players.
- [ ] Maybe show all moves up until the end; does that help?
- [ ] Theme; it's pretty boring looking now.
- [ ] Automate game download / parsing.
- [ ] Elo filter?
- [ ] Once a random shard is selected, stick with it
