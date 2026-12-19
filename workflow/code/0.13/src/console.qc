#include "settings.h"

#ifdef CONSOLE

float CONSOLE_ROWS	= 27;
float CONSOLE_COLUMNS	= 36;

float CURSOR = 11;

entity console;
float console_active;
float console_capitals;
float console_color;

entity consoleThink;

float console_row, console_column;

float cursor_state;

float printChar;


void() PrintChar =
{
	if (console_color)
		printChar = printChar + 128;
	SetDoubleArrayFloat(console, console_row, console_column, printChar);
};

void() DisplayConsole =
{
	self.frogbot_nextthink = self.frogbot_nextthink + 0.1;
	if (self.frogbot_nextthink <= time)
		self.frogbot_nextthink = time + 0.1;
	self.nextthink = self.frogbot_nextthink;

	if (cursor_state < 2)
		printChar = space;
	else
		printChar = CURSOR;
	PrintChar();

	cursor_state = cursor_state + 1;
	if (cursor_state == 5)
		cursor_state = 0;

	msg_entity = first_ent;
	PrintArray(console, 0, 0, CONSOLE_ROWS, CONSOLE_COLUMNS, 27, 36);
};

void() ClearConsole =
{
	self.nextthink = 0.001;

	count_ = 10;

	while (count_)
	{
		if (console_row < CONSOLE_ROWS)
		{
			array_sub_object_ = malloc(CONSOLE_COLUMNS);
			SetArrayEntity(console, console_row, array_sub_object_);
			console_column = 0;
			while (console_column < CONSOLE_COLUMNS)
			{
				SetArrayFloat(array_sub_object_, console_column, space);
				console_column = console_column + 1;
			}
			console_row = console_row + 1;
		}
		else
		{
			self.think = DisplayConsole;
			self.frogbot_nextthink = 0.001;
			console_row = console_column = cursor_state = console_capitals = console_color = 0;
			return;
		}

		count_ = count_ - 1;
	}
};

void() ToggleConsole =
{
	console_active = !console_active;
	get_arrow = console_active;
	msg_entity = first_ent;
	if (console_active)
	{
		consoleThink = spawn();
		consoleThink.think = ClearConsole;
		consoleThink.nextthink = 0.001;

		console = malloc(CONSOLE_ROWS);

		console_row = 0;

		stuffcmd("exec console1.cfg\n");
	}
	else
	{
		free(console);
		remove(consoleThink);
		stuffcmd("exec config.cfg\n");
	}
};

void() ConsoleImpulseCommands =
{
	impulse_ = impulse_ - 100;
	if (impulse_ >= space && impulse_ <= tilde)
	{
		printChar = impulse_;
		PrintChar();
		console_column = console_column + 1;
		if (console_column == CONSOLE_COLUMNS)
		{
			console_row = console_row + 1;
			console_column = 0;
		}
	}
	else if (impulse_ == enter)
	{
		printChar = space;
		PrintChar();
		console_row = console_row + 1;
		console_column = 0;
	}
	else if (impulse_ == backspace)
	{
		printChar = space;
		PrintChar();
		if (!console_column)
		{
			if (!console_row)
				return;
			console_row = console_row - 1;
			console_column = CONSOLE_COLUMNS;
		}
		console_column = console_column - 1;
	}
	else if (impulse_ == 132)
		console_color = !console_color;
	else if (impulse_ == 134)
	{
		console_capitals = !console_capitals;
		if (console_capitals)
			stuffcmd("exec console2.cfg\n");
		else
			stuffcmd("exec console1.cfg\n");
	}
};

#endif
