#include "settings.h"

#ifdef LETTERCODES
/*
============
LetterCodes

============
*/
void() LetterCodes =
{
	char_count = word_count = 0;

	if (!self.letter_index)
		self.letter_index = 32;

	msg_entity = self;

	WriteByte(MSG_ONE, MSG_PRINT);

	while (char_count < 45)
	{
		if (self.letter_index == 255)
		{
			self.letter_index = 0;
			char_count = 45;
		}
		else
		{
			char_count = char_count + 1;
			WriteByte(MSG_ONE, self.letter_index);
			WriteByte(MSG_ONE, space);
			NumberToString(MSG_ONE, self.letter_index);
			if (self.letter_index < 100)
				WriteByte(MSG_ONE, space);
			word_count = word_count + 1;
			if (word_count < 5)
			{
				WriteByte(MSG_ONE, space);
				WriteByte(MSG_ONE, space);
			}
			else if (char_count < 45)
			{
				WriteByte(MSG_ONE, enter);
				word_count = 0;
			}

			self.letter_index = self.letter_index + 1;
		}
	}
	WriteByte(MSG_ONE, enter);
	WriteByte(MSG_ONE, 0);
};
#endif
