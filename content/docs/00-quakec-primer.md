---
title: "A Short QuakeC Primer"
weight: 8
---

QuakeC is the language in which id Software wrote Quake's game rules. It is compiled into a file called the *progs*, which the engine loads and runs. If you know C you can read most of it at once. This page covers the parts that would surprise you, with examples from the Frogbot. If you have written QuakeC, go straight to [the naming convention](#names).

## Functions and types {#functions}

There are few types: `float` for every number, `vector` for three of them, `string`, `entity` and `void`. A definition puts the return type and the parameters first and the name afterward. From `lists.qc`:

```c
entity(entity start_entity, float index_) EntityAt =
{
    test_enemy = start_entity;
    while (index_ > 0)
    {
        test_enemy = nextent(test_enemy);
        index_ = index_ - 1;
    }
    return test_enemy;
};
```

`EntityAt` takes an entity and a number and returns an entity. The variable `test_enemy` is declared nowhere in it because it is a global. Field uses globals heavily, both as scratch variables and to pass results between functions.

`nextent` is a *builtin*, a function that the engine supplies in C. Others that we will meet are `spawn`, which makes an entity, and `traceline`, which reports what a straight line hits.

## Entities and fields {#entities}

Everything in the game is an *entity*: a player, a rocket, a door, a waypoint. An entity variable is a reference, like a pointer to a struct. Assigning it copies the reference and not the thing.

All entities have the same *fields*, reached with a dot. A field is declared once for every entity in the game, so a door has an `.enemy` even if nothing ever uses it. When we write `.enemy`, with the dot and nothing before it, we mean the field itself on whatever entity is being discussed.

**`world` means "nothing".** The first entity is `world`, the level itself. A reference that has never been set refers to it, and it counts as false in a test. So `if (self.enemy)` asks whether there is an enemy, and setting `self.enemy = world` clears it. QuakeC has no other null reference.

**A field can hold a function.** Each item stores the function that prices it in `.desire`. The bot prices any item with one line. From `botai.qc`:

```c
goal_entity.desire();
```

This is how QuakeC manages without classes. The caller does not know, or need to know, which function it is running.

**There are no arrays.** Where C would use one, Field writes numbered names: the global entities `m1` to `m300` for waypoints, the fields `.P0` to `.P5` for a waypoint's links, `.G1_` to `.G24_` for goals. Code that would be a loop becomes a run of nearly equal lines, and a lookup by number becomes a stored function.

## Vectors {#vectors}

A vector constant is written in single quotes. `'0 0 22'` is a step of 22 units up. Vectors add and subtract as you would expect. A vector times a number is scaled, and a vector times a vector is their dot product, a number. The builtins `vlen` and `normalize` give a length and a unit vector. The parts of `.origin` can also be read as `.origin_x`, `.origin_y` and `.origin_z`.

## Callbacks: `self`, `other` and `think` {#callbacks}

A QuakeC program has no main loop. The engine calls into it, and before each call it sets some globals. `self` is the entity the call is about, and in a collision `other` is the entity it met. A function therefore often has no parameters. `StartFrame` is called at the start of each frame, an entity's `.touch` when something meets it, and its `.think` when its time comes.

An entity asks for a think by storing a function and a time. From `world.qc`:

```c
dropper.nextthink = time + 0.2;
dropper.think = InitFrogbots;
```

In 0.2 seconds the engine will set `self` to `dropper` and call `InitFrogbots`, once. To run again, a think has to set `.nextthink` again.

Code can also change `self` for a while in order to run a function on some other entity's behalf. Field does this often. When you read an excerpt, check who `self` is first.

## Field's names {#names}

Field copies a value that he will read many times into a global whose name ends in an underscore. Three similar names then mean different things.

| Written | Means |
|---|---|
| `.enemy` | the field, on any entity |
| `self.enemy` | that field on the current bot |
| `enemy_` | a global copy of `self.enemy`, made for speed |

*A change to the copy does not reach the bot until the code stores it back.*

The underscore is a habit and not a rule. In `.button0_`, `.client_`, `.Z_`, `.S_` and `.G1_` it is part of a field's own name. A dot before the name tells you that it is a field.

## One entity with four jobs {#dropper}

One name will keep turning up in places that seem unrelated. `dropper` is an entity with the size of a player that Field makes when the level starts. He reuses it wherever he needs a spare.

- Its think starts the bots' part of the program after the map has loaded ([§1.2](01-one-server-frame.md#sec-1-2)).
- In the route tables it stands for "no such place" ([Chapter 2](02-the-waypoint-graph.md)).
- When a bot has no enemy it can locate, `dropper` stands in as an opponent who has only the starting weapons ([Chapter 4](04-choosing-a-goal.md)).
- It is moved to a spot ahead of a running bot and dropped, to find out how far down the floor is ([Chapter 8](08-avoiding-hazards.md)).
