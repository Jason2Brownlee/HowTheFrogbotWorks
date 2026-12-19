#include "settings.h"

#ifdef MAZE
	#define ARRAY
#else
#ifdef CONSOLE
	#define ARRAY
#endif
#endif


#ifdef ARRAY
// Public

entity(float array_size) malloc;
void(entity array_object) free;
float(entity array_object, float array_index) ArrayFloat;
void(entity array_object, float array_index, float array_float) SetArrayFloat;
entity(entity array_object, float array_index) ArrayEntity;
void(entity array_object, float array_index, entity array_entity) SetArrayEntity;
float(entity array_object, float array_index1, float array_index2) DoubleArrayFloat;
void(entity array_object, float array_index1, float array_index2, float array_float) SetDoubleArrayFloat;
void(entity to_array_object, entity from_array_object) CopyArray;
void(entity array_object, float i_start, float j_start, float i_end, float j_end, float number_rows, float number_columns) PrintArray;
.float array_length;
#endif


//-------------------------------------------------------------------------------


// Private


float total_entity_count;
.float temp_entity;
entity spawn_entity;


entity() spawn_apply = #14;

entity() spawn =
{
	if (total_entity_count == 600)
		return world;
	total_entity_count = total_entity_count + 1;
	return spawn_apply();
};

void(entity e) remove_apply = #15;

void(entity e) remove =
{
#ifdef ARRAY
	if (e.array_length)
	{
		e.nextthink = e.solid = e.movetype = e.modelindex = 0;
		e.classname = e.target = e.targetname = e.model = "";
		e.temp_entity = TRUE;
	}
	else
	{
#endif
		total_entity_count = total_entity_count - 1;
		remove_apply(e);
#ifdef ARRAY
	}
#endif
};

void() remove_self =
{
	remove(self);
};

#ifdef ARRAY

.entity next_array_object;
.entity previous_array_object;


entity next_array_object_;


float ARRAY_SIZE = 16;

.float array_float0, array_float1, array_float2, array_float3;
.float array_float4, array_float5, array_float6, array_float7;
.float array_float8, array_float9, array_float10, array_float11;
.float array_float12, array_float13, array_float14, array_float15;

.entity array_entity0, array_entity1, array_entity2, array_entity3;
.entity array_entity4, array_entity5, array_entity6, array_entity7;
.entity array_entity8, array_entity9, array_entity10, array_entity11;
.entity array_entity12, array_entity13, array_entity14, array_entity15;


entity(float array_size) malloc =
{
	local entity array_object;
	local entity last_array_object_;

	array_object = last_array_object_ = world;

	while (array_size > 0)
	{
		do
		{
			if (next_array_object_)
			{
				next_array_object_ = nextent(next_array_object_);
				if (!next_array_object_)
				{
					next_array_object_ = spawn();
					next_array_object_.temp_entity = TRUE;
				}
			}
			else
				next_array_object_ = dropper;
		} while (next_array_object_.array_length);

		CopyArray(next_array_object_, world);

		if (last_array_object_)
		{
			last_array_object_.next_array_object = next_array_object_;
			next_array_object_.previous_array_object = last_array_object_;
		}
		else
			array_object = next_array_object_;

		last_array_object_ = next_array_object_;
		last_array_object_.array_length = array_size;

		array_size = array_size - ARRAY_SIZE;
	}

	return array_object;
};

void(entity array_object) free =
{
	local float array_size;
	local float i;
	local entity array_sub_object;

	array_size = array_object.array_length;

	i = 0;
	while (i < array_size)
	{
		array_sub_object = ArrayEntity(array_object, i);
		if (array_sub_object)
			free(array_sub_object);
		i = i + 1;
	}

	while (array_size > 0)
	{
		array_object.array_length = 0;
		if (array_object.temp_entity)
			remove(array_object);
		array_object = array_object.next_array_object;
		array_size = array_size - ARRAY_SIZE;
	}

	next_array_object_ = world;
};
/*
void(entity array_object, float array_size) remalloc =
{
	local float current_array_length;
	local float array_extra_size;
	local entity last_array_object_;

	current_array_length = array_object.array_length;
	array_extra_size = array_size - current_array_length;
	if (array_extra_size < 0)
		current_array_length = array_size;

	while (current_array_length > 0)
	{
		array_object.array_length = array_object.array_length + array_extra_size;
		last_array_object_ = array_object;
		array_object = array_object.next_array_object;
		current_array_length = current_array_length - ARRAY_SIZE;
	}

	if (array_extra_size < 0)	
	{
		free(array_object);
		last_array_object_.next_array_object = world;
	}
	else
	{
		array_object = malloc(array_extra_size + current_array_length);
		last_array_object_.next_array_object = array_object;
		array_object.previous_array_object = last_array_object_;
	}
};
*/
float(entity array_object, float array_index) ArrayFloat =
{
	while (array_index >= ARRAY_SIZE)
	{
		array_object = array_object.next_array_object;
		array_index = array_index - ARRAY_SIZE;
	}

	if (array_index < 8)
	{
		if (array_index < 4)
		{
			if (array_index < 2)
			{
				if (array_index < 1)
					return array_object.array_float0;
				else
					return array_object.array_float1;
			}
			else
			{
				if (array_index < 3)
					return array_object.array_float2;
				else
					return array_object.array_float3;
			}
		}
		else
		{
			if (array_index < 6)
			{
				if (array_index < 5)
					return array_object.array_float4;
				else
					return array_object.array_float5;
			}
			else
			{
				if (array_index < 7)
					return array_object.array_float6;
				else
					return array_object.array_float7;
			}
		}
	}
	else
	{
		if (array_index < 12)
		{
			if (array_index < 10)
			{
				if (array_index < 9)
					return array_object.array_float8;
				else
					return array_object.array_float9;
			}
			else
			{
				if (array_index < 11)
					return array_object.array_float10;
				else
					return array_object.array_float11;
			}
		}
		else
		{
			if (array_index < 14)
			{
				if (array_index < 13)
					return array_object.array_float12;
				else
					return array_object.array_float13;
			}
			else
			{
				if (array_index < 15)
					return array_object.array_float14;
				else
					return array_object.array_float15;
			}
		}
	}
};

void(entity array_object, float array_index, float array_float) SetArrayFloat =
{
	while (array_index >= ARRAY_SIZE)
	{
		array_object = array_object.next_array_object;
		array_index = array_index - ARRAY_SIZE;
	}

	if (array_index < 8)
	{
		if (array_index < 4)
		{
			if (array_index < 2)
			{
				if (array_index < 1)
				{
					array_object.array_float0 = array_float;
					return;
				}
				else
				{
					array_object.array_float1 = array_float;
					return;
				}
			}
			else
			{
				if (array_index < 3)
				{
					array_object.array_float2 = array_float;
					return;
				}
				else
				{
					array_object.array_float3 = array_float;
					return;
				}
			}
		}
		else
		{
			if (array_index < 6)
			{
				if (array_index < 5)
				{
					array_object.array_float4 = array_float;
					return;
				}
				else
				{
					array_object.array_float5 = array_float;
					return;
				}
			}
			else
			{
				if (array_index < 7)
				{
					array_object.array_float6 = array_float;
					return;
				}
				else
				{
					array_object.array_float7 = array_float;
					return;
				}
			}
		}
	}
	else
	{
		if (array_index < 12)
		{
			if (array_index < 10)
			{
				if (array_index < 9)
				{
					array_object.array_float8 = array_float;
					return;
				}
				else
				{
					array_object.array_float9 = array_float;
					return;
				}
			}
			else
			{
				if (array_index < 11)
				{
					array_object.array_float10 = array_float;
					return;
				}
				else
				{
					array_object.array_float11 = array_float;
					return;
				}
			}
		}
		else
		{
			if (array_index < 14)
			{
				if (array_index < 13)
				{
					array_object.array_float12 = array_float;
					return;
				}
				else
				{
					array_object.array_float13 = array_float;
					return;
				}
			}
			else
			{
				if (array_index < 15)
				{
					array_object.array_float14 = array_float;
					return;
				}
				else
				{
					array_object.array_float15 = array_float;
					return;
				}
			}
		}
	}
};

entity(entity array_object, float array_index) ArrayEntity =
{
	while (array_index >= ARRAY_SIZE)
	{
		array_object = array_object.next_array_object;
		array_index = array_index - ARRAY_SIZE;
	}

	if (array_index < 8)
	{
		if (array_index < 4)
		{
			if (array_index < 2)
			{
				if (array_index < 1)
					return array_object.array_entity0;
				else
					return array_object.array_entity1;
			}
			else
			{
				if (array_index < 3)
					return array_object.array_entity2;
				else
					return array_object.array_entity3;
			}
		}
		else
		{
			if (array_index < 6)
			{
				if (array_index < 5)
					return array_object.array_entity4;
				else
					return array_object.array_entity5;
			}
			else
			{
				if (array_index < 7)
					return array_object.array_entity6;
				else
					return array_object.array_entity7;
			}
		}
	}
	else
	{
		if (array_index < 12)
		{
			if (array_index < 10)
			{
				if (array_index < 9)
					return array_object.array_entity8;
				else
					return array_object.array_entity9;
			}
			else
			{
				if (array_index < 11)
					return array_object.array_entity10;
				else
					return array_object.array_entity11;
			}
		}
		else
		{
			if (array_index < 14)
			{
				if (array_index < 13)
					return array_object.array_entity12;
				else
					return array_object.array_entity13;
			}
			else
			{
				if (array_index < 15)
					return array_object.array_entity14;
				else
					return array_object.array_entity15;
			}
		}
	}
};

void(entity array_object, float array_index, entity array_entity) SetArrayEntity =
{
	while (array_index >= ARRAY_SIZE)
	{
		array_object = array_object.next_array_object;
		array_index = array_index - ARRAY_SIZE;
	}

	if (array_index < 8)
	{
		if (array_index < 4)
		{
			if (array_index < 2)
			{
				if (array_index < 1)
				{
					array_object.array_entity0 = array_entity;
					return;
				}
				else
				{
					array_object.array_entity1 = array_entity;
					return;
				}
			}
			else
			{
				if (array_index < 3)
				{
					array_object.array_entity2 = array_entity;
					return;
				}
				else
				{
					array_object.array_entity3 = array_entity;
					return;
				}
			}
		}
		else
		{
			if (array_index < 6)
			{
				if (array_index < 5)
				{
					array_object.array_entity4 = array_entity;
					return;
				}
				else
				{
					array_object.array_entity5 = array_entity;
					return;
				}
			}
			else
			{
				if (array_index < 7)
				{
					array_object.array_entity6 = array_entity;
					return;
				}
				else
				{
					array_object.array_entity7 = array_entity;
					return;
				}
			}
		}
	}
	else
	{
		if (array_index < 12)
		{
			if (array_index < 10)
			{
				if (array_index < 9)
				{
					array_object.array_entity8 = array_entity;
					return;
				}
				else
				{
					array_object.array_entity9 = array_entity;
					return;
				}
			}
			else
			{
				if (array_index < 11)
				{
					array_object.array_entity10 = array_entity;
					return;
				}
				else
				{
					array_object.array_entity11 = array_entity;
					return;
				}
			}
		}
		else
		{
			if (array_index < 14)
			{
				if (array_index < 13)
				{
					array_object.array_entity12 = array_entity;
					return;
				}
				else
				{
					array_object.array_entity13 = array_entity;
					return;
				}
			}
			else
			{
				if (array_index < 15)
				{
					array_object.array_entity14 = array_entity;
					return;
				}
				else
				{
					array_object.array_entity15 = array_entity;
					return;
				}
			}
		}
	}
};

float(entity array_object, float array_index1, float array_index2) DoubleArrayFloat =
{
	array_object = ArrayEntity(array_object, array_index1);
	return ArrayFloat(array_object, array_index2);
};

void(entity array_object, float array_index1, float array_index2, float array_float) SetDoubleArrayFloat =
{
	array_object = ArrayEntity(array_object, array_index1);
	SetArrayFloat(array_object, array_index2, array_float);
};
/*
float(entity array_object, float array_index) ArrayFloat2 =
{
	local float array_index1;

	array_index1 = floor(array_index / array_object.array_length);
	return DoubleArrayFloat(array_object, array_index1, array_index - array_index1 * array_object.array_length);
};

void(entity array_object, float array_index, float array_float) SetArrayFloat2 =
{
	local float array_index1;

	array_index1 = floor(array_index / array_object.array_length);
	SetDoubleArrayFloat(array_object, array_index1, array_index - array_index1 * array_object.array_length, array_float);
};
*/

void(entity to_array_object, entity from_array_object) CopyArray =
{
	local entity array_object;

	to_array_object.array_float0 = from_array_object.array_float0;
	to_array_object.array_float1 = from_array_object.array_float1;
	to_array_object.array_float2 = from_array_object.array_float2;
	to_array_object.array_float3 = from_array_object.array_float3;
	to_array_object.array_float4 = from_array_object.array_float4;
	to_array_object.array_float5 = from_array_object.array_float5;
	to_array_object.array_float6 = from_array_object.array_float6;
	to_array_object.array_float7 = from_array_object.array_float7;
	to_array_object.array_float8 = from_array_object.array_float8;
	to_array_object.array_float9 = from_array_object.array_float9;
	to_array_object.array_float10 = from_array_object.array_float10;
	to_array_object.array_float11 = from_array_object.array_float11;
	to_array_object.array_float12 = from_array_object.array_float12;
	to_array_object.array_float13 = from_array_object.array_float13;
	to_array_object.array_float14 = from_array_object.array_float14;
	to_array_object.array_float15 = from_array_object.array_float15;

	to_array_object.array_entity0 = from_array_object.array_entity0;
	to_array_object.array_entity1 = from_array_object.array_entity1;
	to_array_object.array_entity2 = from_array_object.array_entity2;
	to_array_object.array_entity3 = from_array_object.array_entity3;
	to_array_object.array_entity4 = from_array_object.array_entity4;
	to_array_object.array_entity5 = from_array_object.array_entity5;
	to_array_object.array_entity6 = from_array_object.array_entity6;
	to_array_object.array_entity7 = from_array_object.array_entity7;
	to_array_object.array_entity8 = from_array_object.array_entity8;
	to_array_object.array_entity9 = from_array_object.array_entity9;
	to_array_object.array_entity10 = from_array_object.array_entity10;
	to_array_object.array_entity11 = from_array_object.array_entity11;
	to_array_object.array_entity12 = from_array_object.array_entity12;
	to_array_object.array_entity13 = from_array_object.array_entity13;
	to_array_object.array_entity14 = from_array_object.array_entity14;
	to_array_object.array_entity15 = from_array_object.array_entity15;

	to_array_object.array_length = from_array_object.array_length;

	array_object = from_array_object.next_array_object;
	to_array_object.next_array_object = array_object;
	if (array_object)
		array_object.previous_array_object = to_array_object;

	array_object = from_array_object.previous_array_object;
	to_array_object.previous_array_object = array_object;
	if (array_object)
		array_object.next_array_object = to_array_object;
};

void(entity array_object, float i_start, float j_start, float i_end, float j_end, float number_rows, float number_columns) PrintArray =
{
	local float i, j, i1, j1;
	local entity array_sub_object;
	local float x;
	local float array_rows, array_columns;

	WriteByte(MSG_ONE, SVC_CENTERPRINT);

	i = 0;
	while (i < number_rows)
	{
		i1 = i_start + i;
		if (i1 >= 0)
		if (i1 < i_end)
		{
			array_sub_object = ArrayEntity(array_object, i1);

			j = 0;
			while (j < number_columns)
			{
				j1 = j_start + j;
				if (j1 >= 0 && j1 < j_end)
					x = ArrayFloat(array_sub_object, j1) & 255;
				else
					x = space;
				WriteByte(MSG_ONE, x);
				j = j + 1;
			}
		}
		WriteByte(MSG_ONE, enter);
		i = i + 1;
	}
	WriteByte(MSG_ONE, 0);

};
#endif
