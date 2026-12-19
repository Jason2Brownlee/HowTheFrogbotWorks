#include "settings.h"
#include "maps.h"

/*
============
InvalidMap

============
*/
void() InvalidMap =
{
	if (game_arcade)
		return;
	msg_entity = self;
	msg_level = PRINT_HIGH;
	sprint(mapname);
	sprint(" is not a supported map.\n");
	sprint("The list of supported maps is:\n");
	sprint("dm4, dm6, ztndm3.\n");
};

/*
============
LoadMap

Make sure InvalidMap is updated!!!
============
*/
void() LoadMap =
{
	load_frogbots = invalid_map = TRUE;

#ifdef MAZE
	if (game_arcade)
	{
		dropper.think = StartMaze;
		spawn_load();
	}
#endif

	if (!game_arcade)
	{
		item_marker_index = marker_index;

	#ifdef MAP_dm6
		if (mapname == "dm6")
		{
			map_dm6();
			return;
		}
	#endif

	#ifdef MAP_dm4
		if (mapname == "dm4")
		{
			map_dm4();
			return;
		}
	#endif

	#ifdef MAP_ztndm1
		if (mapname == "ztndm1")
		{
			map_ztndm1();
			return;
		}
	#endif

	#ifdef MAP_ztndm3
		if (mapname == "ztndm3")
		{
			map_ztndm3();
			return;
		}
	#endif

	#ifdef MAP_dm3
		if (mapname == "dm3")
		{
			map_dm3();
			return;
		}
	#endif

	#ifdef MAP_dm2
		if (mapname == "dm2")
		{
			map_dm2();
			return;
		}
	#endif

	#ifdef MAP_ztndm5
		if (mapname == "ztndm5")
		{
			map_ztndm5();
			return;
		}
	#endif

	#ifdef MAP_ukooldm2
		if (mapname == "ukooldm2")
		{
			map_ukooldm2();
			return;
		}
	#endif

	#ifdef MAP_aerowalk
		if (mapname == "aerowalk")
		{
			map_aerowalk();
			return;
		}
	#endif

	#ifdef MAP_e1m2
		if (mapname == "e1m2")
		{
			map_e1m2();
			return;
		}
	#endif

	#ifdef MAP_dm1
		if (mapname == "dm1")
		{
			map_dm1();
			return;
		}
	#endif

		// assertion: map is invalid
		StartItems();
	}
};
