#include "settings.h"

#ifdef TALK

// self is the entity talking
void(string s) say;
void(string s, entity client, string s1) say2;
void(string s) say_team;
void(string s, entity client, string s1) say2_team;

/*
============
say

============
*/
void(float to, string s) say_apply =
{
	WriteByte(to, MSG_PRINT);
#ifndef QUAKE
	WriteByte(to, PRINT_HIGH);
#endif
	WriteByte(to, 1);
	WriteName(to, self);

	WriteByte(to, MSG_PRINT);
#ifndef QUAKE
	WriteByte(to, PRINT_HIGH);
#endif
	WriteByte(to, 1);
	WriteByte(to, colon);
	WriteByte(to, space);
	WriteString(to, s);
};

void(float to, string s) say_ =
{
	say_apply(to, s);

	WriteByte(to, MSG_PRINT);
#ifndef QUAKE
	WriteByte(to, PRINT_HIGH);
#endif
	WriteString(to, "\n");
};

void(float to, string s, entity client, string s1) say2_ =
{
	say_apply(to, s);

	WriteByte(to, MSG_PRINT);
#ifndef QUAKE
	WriteByte(to, PRINT_HIGH);
#endif
	WriteByte(to, 1);
	WriteName(to, client);

	WriteByte(to, MSG_PRINT);
#ifndef QUAKE
	WriteByte(to, PRINT_HIGH);
#endif
	WriteByte(to, 1);
	WriteString(to, s1);

	WriteByte(to, MSG_PRINT);
#ifndef QUAKE
	WriteByte(to, PRINT_HIGH);
#endif
	WriteString(to, "\n");
};

void(string s) say =
{
	say_(MSG_ALL, s);
};

void(string s, entity client, string s1) say2 =
{
	say2_(MSG_ALL, s, client, s1);
};

void(string s) say_team =
{
	msg_entity = world;
	while (msg_entity = find(msg_entity, classname, "player"))
	{
		if (msg_entity.realteam == self.realteam)
			say_(MSG_ONE, s);
	}
};

void(string s, entity client, string s1) say2_team =
{
	msg_entity = world;
	while (msg_entity = find(msg_entity, classname, "player"))
	{
		if (msg_entity.realteam == self.realteam)
			say2_(MSG_ONE, s, client, s1);
	}
};
#endif
