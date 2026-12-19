#include "settings.h"

#ifdef MAZE
void(float i, float j, float wall_number, float array_index1, float array_index2) ExtendMaze;
void(entity e) UpdateFrags;
void(float i, float j, float i1, float j1, float wall_number, float joinType) JoinMaze;

float BADDIE_NUMBER	= 4;

float MAZE_ROWS		= 25;	// odd number
float MAZE_COLUMNS	= 25;	// odd number

float MAZE_BLOCK		= 135;
float MAZE_FOOD		= 156;
float MAZE_PLAYER		= 42;
float MAZE_BADDIE		= 163;
float MAZE_GRAVE		= 88;

float LOW_BYTE			= 255;
float LOW_BYTE_FACTOR		= 256;

float MEM_FOOD			= 256;
float MEM_BLOCK			= 512;
float INFO_FACTOR			= 16384;

float FORE_MASK			= 255;
float MEM_MASK			= 16128;
float INFO_MASK			= 16776192;
float MEM_AND_FORE_MASK		= 16383;
float INFO_AND_MEM_MASK		= 16776960;


entity maze;

float mazeSpotsNumber;

float maze_last_row, maze_last_column;

float maze_between_columns;

float maze_block;
float maze_food;

float next_wall_number;

float maze_row, maze_column;

.vector maze_pos;
.vector old_maze_pos;

.float previous_arrow;

float x_;
float x1;
float y_;
float new_x_;
float i_, j_;
float coord_;
float rndMazeSpot;
float wall_number_;
float test_arrow;
vector new_maze_pos_;
vector test_maze_pos_;
vector initial_test_maze_pos_;
vector movedir_;
float join1, join2, join3, join4;
float joinNumber;
float sameWallNumber;
float rndJoin;
float hor_dist, ver_dist;
float maze_up, maze_down, maze_left, maze_right;
float tryLastMazeSpot;
vector saved_test_maze_pos_;
float saved_x_;
float check_hor_move;


void() CloserMazePos_apply =
{
	if (check_hor_move)
		test_maze_pos__x = test_maze_pos__x + rel_pos_x / hor_dist;
	else
		test_maze_pos__y = test_maze_pos__y + rel_pos_y / ver_dist;

	x_ = DoubleArrayFloat(maze, test_maze_pos__y, test_maze_pos__x);
};

void() CloserMazePos =
{
	rel_pos = self.enemy.maze_pos - test_maze_pos_;
	hor_dist = fabs(rel_pos_x);
	ver_dist = fabs(rel_pos_y);

	initial_test_maze_pos_ = test_maze_pos_;

	check_hor_move = (((hor_dist < ver_dist) && hor_dist) || !ver_dist);

	CloserMazePos_apply();

	if (x_ & MEM_BLOCK)
	if (hor_dist)
	if (ver_dist)
	{
		saved_test_maze_pos_ = test_maze_pos_;
		saved_x_ = x_;

		test_maze_pos_ = initial_test_maze_pos_;

		check_hor_move = !check_hor_move;

		CloserMazePos_apply();

		if (x_ & MEM_BLOCK)
		{
			test_maze_pos_ = saved_test_maze_pos_;
			x_ = saved_x_;
		}
	}
};

void() RotateLeft =
{
	if (movedir_ == '1 0 0')
		movedir_ = '0 -1 0';
	else if (movedir_ == '0 -1 0')
		movedir_ = '-1 0 0';
	else if (movedir_ == '-1 0 0')
		movedir_ = '0 1 0';
	else
		movedir_ = '1 0 0';
};

void() RotateRight =
{
	if (movedir_ == '1 0 0')
		movedir_ = '0 1 0';
	else if (movedir_ == '0 1 0')
		movedir_ = '-1 0 0';
	else if (movedir_ == '-1 0 0')
		movedir_ = '0 -1 0';
	else
		movedir_ = '1 0 0';
};

void() MazePickEnemy =
{
	test_enemy = first_client;
	best_score = 1000000;

	while (test_enemy)
	{
		if (!test_enemy.deadflag)
		{
			enemy_score = fabs(test_enemy.maze_pos_x - self.maze_pos_x);
			enemy_score = enemy_score + fabs(test_enemy.maze_pos_y - self.maze_pos_y);

			if (enemy_score < best_score)
			{
				best_score = enemy_score;
				self.enemy = test_enemy;
			}
		}
		test_enemy = test_enemy.next;
	}
};

/*
=================================================================================
CalcBaddieNewPos

1. Decide which wall is obstructing.
2. If hand on different wall then take hand off.
3. If no hand then try free move. If bump then put hand on wall at bump position.
4. If hand then do wall touch move.
=================================================================================
*/
void() CalcBaddieNewPos =
{
	test_maze_pos_ = self.maze_pos;

	CloserMazePos();

	new_maze_pos_ = test_maze_pos_;
	new_x_ = x_;

	while (!(x_ & MEM_BLOCK))
	{
		if (test_maze_pos_ == self.enemy.maze_pos)
			return;	// no wall obstructing

		CloserMazePos();
	}

	if (self.path_state)	// hand on wall
	{
		if ( self.state != ((x_ & INFO_MASK) / INFO_FACTOR) )
		{
			self.path_state = 0;	// different wall, so take hand off current wall
			MazePickEnemy();		// check new enemy
		}
	}

	if (!self.path_state)	// no hand on wall
	{
		if (!(new_x_ & MEM_BLOCK))
			return;	// free move works
		self.movedir = self.maze_pos - new_maze_pos_;	// subtle !
		if (random() < 0.5)	// pick either left or right hand to put on wall
			self.path_state = LEFT;
		else
			self.path_state = RIGHT;
		self.state = (new_x_ & INFO_MASK) / INFO_FACTOR;	// remember current wall
	}


// do wall touch move

	movedir_ = self.movedir = (-1) * self.movedir;

	do
	{
		if (self.path_state == LEFT)
			RotateLeft();
		else
			RotateRight();
		test_maze_pos_ = self.maze_pos + movedir_;
		x_ = DoubleArrayFloat(maze, test_maze_pos__y, test_maze_pos__x);
	} while (x_ & MEM_BLOCK);

	self.movedir = movedir_;
	new_maze_pos_ = test_maze_pos_;
};

void() MazeBaddieThink =
{
	self.frogbot_nextthink = self.frogbot_nextthink + 0.19 + (0.02 * random());
	if (self.frogbot_nextthink <= time)
		self.frogbot_nextthink = time + 0.2;
	self.nextthink = self.frogbot_nextthink;

	if (!markers_loaded)
		return;

	if (!(self.enemy.client_))
	{
		MazePickEnemy();
		return;
	}

	if (self.deadflag)
	{
		if (self.deadflag >= 10)
		{
			self.health = 100;
			self.maze_pos_x = floor(random() * maze_last_column * 0.5) * 2 + 1;
			self.maze_pos_y = floor(random() * maze_last_row * 0.5) * 2 + 1;
			self.deadflag = 0;
		}
		else
			self.deadflag = self.deadflag + 1;
	}
	else
	{
		x1 = DoubleArrayFloat(maze, self.maze_pos_y, self.maze_pos_x);

		if ((x1 & FORE_MASK) == MAZE_GRAVE)
			self.deadflag = 1;
		else
		{
			x1 = x1 & INFO_AND_MEM_MASK;

			if (x1 & MEM_FOOD)
				x1 = x1 + MAZE_FOOD;
			else
				x1 = x1 + space;

			CalcBaddieNewPos();

			SetDoubleArrayFloat(maze, self.maze_pos_y, self.maze_pos_x, x1);

			self.old_maze_pos = self.maze_pos;
			self.maze_pos = new_maze_pos_;

			x_ = DoubleArrayFloat(maze, new_maze_pos__y, new_maze_pos__x);

			if ((x_ & FORE_MASK) == MAZE_PLAYER)
			{
				self.deadflag = 1;
				test_enemy = first_client;
				while (test_enemy)
				{
					if (test_enemy.maze_pos == self.maze_pos)
					{
						test_enemy.deadflag = 1;
						x_ = MAZE_GRAVE + (x_ & INFO_AND_MEM_MASK);
						msg_entity = test_enemy;
						sound (CHAN_VOICE, "player/udeath.wav", 1, ATTN_NONE);
						test_enemy.frags = test_enemy.frags - 10;
					}
					test_enemy = test_enemy.next;
				}
			}
			else
				x_ = MAZE_BADDIE + (x_ & INFO_AND_MEM_MASK);

			SetDoubleArrayFloat(maze, new_maze_pos__y, new_maze_pos__x, x_);
		}
	}
};

void() MazePlayerThink =
{
	self.frogbot_nextthink = self.frogbot_nextthink + 0.095 + (0.01 * random());
	if (self.frogbot_nextthink <= time)
		self.frogbot_nextthink = time + 0.1;
	self.nextthink = self.frogbot_nextthink;

	if (!markers_loaded)
		return;

	if (self.deadflag)
	{
		if (self.deadflag >= 10)
		{
			self.health = 100;
			self.maze_pos_x = floor(random() * maze_last_column * 0.5) * 2 + 1;
			self.maze_pos_y = floor(random() * maze_last_row * 0.5) * 2 + 1;
			self.deadflag = 0;
		}
		else
			self.deadflag = self.deadflag + 1;
	}
	else
	{
		test_maze_pos_ = self.maze_pos;

		x_ = DoubleArrayFloat(maze, test_maze_pos__y, test_maze_pos__x);
		x_ = space + (x_ & INFO_AND_MEM_MASK);
		SetDoubleArrayFloat(maze, test_maze_pos__y, test_maze_pos__x, x_);

		test_arrow = self.arrow;

		if (!self.previous_arrow)
		{
			if (test_arrow == FORWARD || test_arrow == BACK || test_arrow == LEFT || test_arrow == RIGHT)
				self.previous_arrow = test_arrow;
		}

		if (self.button2_)
		{
			if (test_arrow & FORWARD)
				self.pos1_y = self.pos1_y - 8;
			else if (test_arrow & BACK)
				self.pos1_y = self.pos1_y + 8;
			if (test_arrow & LEFT)
				self.pos1_x = self.pos1_x - 8;
			else if (test_arrow & RIGHT)
				self.pos1_x = self.pos1_x + 8;
			test_arrow = 0;
		}
		else
			self.pos1 = '-15 -15 0';

		if (test_arrow - (test_arrow & self.previous_arrow))
			test_arrow = test_arrow - (test_arrow & self.previous_arrow);

		if (test_arrow == FORWARD_LEFT || test_arrow == FORWARD_RIGHT || test_arrow == BACK_LEFT || test_arrow == BACK_RIGHT)
			test_arrow = test_arrow & (LEFT | RIGHT);

		if (test_arrow == FORWARD)
			test_maze_pos__y = test_maze_pos__y - 1;
		else if (test_arrow == BACK)
			test_maze_pos__y = test_maze_pos__y + 1;
		else if (test_arrow == LEFT)
			test_maze_pos__x = test_maze_pos__x - 1;
		else if (test_arrow == RIGHT)
			test_maze_pos__x = test_maze_pos__x + 1;
		else
			test_arrow = 0;

		x_ = DoubleArrayFloat(maze, test_maze_pos__y, test_maze_pos__x);

		if ((x_ & MEM_BLOCK) || ((x_ & FORE_MASK) == MAZE_PLAYER))
		{
			if (self.arrow - test_arrow)
			{
				test_arrow = self.arrow - test_arrow;

				test_maze_pos_ = self.maze_pos;

				if (test_arrow == FORWARD)
					test_maze_pos__y = test_maze_pos__y - 1;
				else if (test_arrow == BACK)
					test_maze_pos__y = test_maze_pos__y + 1;
				else if (test_arrow == LEFT)
					test_maze_pos__x = test_maze_pos__x - 1;
				else if (test_arrow == RIGHT)
					test_maze_pos__x = test_maze_pos__x + 1;

				x_ = DoubleArrayFloat(maze, test_maze_pos__y, test_maze_pos__x);
			}
		}

		if ((x_ & MEM_BLOCK) || ((x_ & FORE_MASK) == MAZE_PLAYER))
		{
			test_maze_pos_ = self.maze_pos;
			x_ = DoubleArrayFloat(maze, test_maze_pos__y, test_maze_pos__x);
		}

		if (x_ & MEM_FOOD)
		{
			x_ = x_ - MEM_FOOD;
			msg_entity = self;
			sound(CHAN_ITEM, "items/health1.wav", 1, ATTN_NORM);
			self.frags = self.frags + 0.1;
			UpdateFrags (self);
		}

		if ((x_ & FORE_MASK) == MAZE_BADDIE)
		{
			self.deadflag = 1;
			x_ = MAZE_GRAVE + (x_ & INFO_AND_MEM_MASK);
			msg_entity = self;
			sound (CHAN_VOICE, "player/udeath.wav", 1, ATTN_NONE);
			self.frags = self.frags - 10;
		}
		else
			x_ = MAZE_PLAYER + (x_ & INFO_AND_MEM_MASK);

		SetDoubleArrayFloat(maze, test_maze_pos__y, test_maze_pos__x, x_);

		self.maze_pos = test_maze_pos_;

		self.previous_arrow = test_arrow;
	}

	msg_entity = self;
	PrintArray(maze, self.maze_pos_y + self.pos1_y, self.maze_pos_x + self.pos1_x, MAZE_ROWS, MAZE_COLUMNS, 31, 31);
};

void(float i, float j) AddMazeSpot =
{
	local float array_index1, array_index2;

	array_index1 = floor(mazeSpotsNumber / maze_between_columns);
	array_index2 = (mazeSpotsNumber - array_index1 * maze_between_columns) * 2 + 1;
	array_index1 = array_index1 * 2 + 1;

	SetDoubleArrayFloat(maze, array_index1, array_index2, i + j * LOW_BYTE_FACTOR);

	mazeSpotsNumber = mazeSpotsNumber + 1;
};

float(float i2, float j2, float wall_number) CheckDeadend =
{
	x_ = DoubleArrayFloat(maze, i2, j2);
	if (x_ & MEM_BLOCK)
	if ((x_ & INFO_MASK) / INFO_FACTOR == wall_number)
		sameWallNumber = sameWallNumber + 1;
};

float(float i, float j, float i1, float j1) Joinable2 =
{
	x_ = DoubleArrayFloat(maze, i, j);
	if (x_ & MEM_BLOCK)
	{
		wall_number_ = (x_ & INFO_MASK) / INFO_FACTOR;
		sameWallNumber = 0;
		CheckDeadend(i1 - 2, j1, wall_number_);
		CheckDeadend(i1 + 2, j1, wall_number_);
		CheckDeadend(i1, j1 - 2, wall_number_);
		CheckDeadend(i1, j1 + 2, wall_number_);
		if (sameWallNumber == 1)
		{
			joinNumber = joinNumber + 1;
			return wall_number_ + 1;
		}
	}
	return 0;
};

void(float i, float j) ExtendMaze2 =
{
	joinNumber = 0;
	join1 = Joinable2(i - 2, j, i, j);
	join2 = Joinable2(i + 2, j, i, j);
	join3 = Joinable2(i, j - 2, i, j);
	join4 = Joinable2(i, j + 2, i, j);

	if (joinNumber)
	{
		rndJoin = floor(random() * joinNumber);

		if (join1)
		{
			if (!rndJoin)
			{
				JoinMaze(i - 2, j, i, j, join1 - 1, 1);
				return;
			}
			rndJoin = rndJoin - 1;
		}

		if (join2)
		{
			if (!rndJoin)
			{
				JoinMaze(i + 2, j, i, j, join2 - 1, 1);
				return;
			}
			rndJoin = rndJoin - 1;
		}

		if (join3)
		{
			if (!rndJoin)
			{
				JoinMaze(i, j - 2, i, j, join3 - 1, 1);
				return;
			}
		}

		JoinMaze(i, j + 2, i, j, join4 - 1, 1);
		return;
	}

	next_wall_number = next_wall_number + 1;
	SetDoubleArrayFloat(maze, i, j, maze_block + next_wall_number * INFO_FACTOR);
	tryLastMazeSpot = TRUE;
};

float(float i1, float j1, float wall_number) Joinable =
{
	if (i1 >= 0 && i1 < MAZE_ROWS && j1 >= 0 && j1 < MAZE_COLUMNS)
	{
		if (!(DoubleArrayFloat(maze, i1, j1) & MEM_BLOCK))
		{
			sameWallNumber = 0;
			CheckDeadend(i1 - 2, j1, wall_number);
			CheckDeadend(i1 + 2, j1, wall_number);
			CheckDeadend(i1, j1 - 2, wall_number);
			CheckDeadend(i1, j1 + 2, wall_number);
			joinNumber = joinNumber + 1;
			return sameWallNumber;
		}
	}
	return 0;
};

void(float i, float j, float i1, float j1, float wall_number, float joinType) JoinMaze =
{
	AddMazeSpot(i1, j1);

	if (joinType != 1)
	{
		ExtendMaze2(i1, j1);
	}
	else
	{
		SetDoubleArrayFloat(maze, i1, j1, maze_block + wall_number * INFO_FACTOR);
		SetDoubleArrayFloat(maze, (i + i1) * 0.5, (j + j1) * 0.5, maze_block + wall_number * INFO_FACTOR);
	}
};

void(float i, float j, float wall_number, float array_index1, float array_index2) ExtendMaze =
{
	local float array_index3, array_index4;

	tryLastMazeSpot = FALSE;
	joinNumber = 0;
	join1 = Joinable(i - 2, j, wall_number);
	join2 = Joinable(i + 2, j, wall_number);
	join3 = Joinable(i, j - 2, wall_number);
	join4 = Joinable(i, j + 2, wall_number);

	if (joinNumber)
	{
		rndJoin = floor(random() * joinNumber);

		if (join1)
		{
			if (!rndJoin)
			{
				JoinMaze(i, j, i - 2, j, wall_number, join1);
				return;
			}
			rndJoin = rndJoin - 1;
		}

		if (join2)
		{
			if (!rndJoin)
			{
				JoinMaze(i, j, i + 2, j, wall_number, join2);
				return;
			}
			rndJoin = rndJoin - 1;
		}

		if (join3)
		{
			if (!rndJoin)
			{
				JoinMaze(i, j, i, j - 2, wall_number, join3);
				return;
			}
		}

		JoinMaze(i, j, i, j + 2, wall_number, join4);
		return;
	}

	// DeleteMazeSpot
	mazeSpotsNumber = mazeSpotsNumber - 1;

	array_index3 = floor(mazeSpotsNumber / maze_between_columns);
	array_index4 = (mazeSpotsNumber - array_index3 * maze_between_columns) * 2 + 1;
	array_index3 = array_index3 * 2 + 1;
	coord_ = DoubleArrayFloat(maze, array_index3, array_index4);
	SetDoubleArrayFloat(maze, array_index1, array_index2, coord_);
};

void() FinishCalcMaze =
{
	self.nextthink = 0.001;

	count_ = 10;

	while (count_)
	{
		if (maze_row < MAZE_ROWS)
		{
			array_sub_object_ = ArrayEntity(maze, maze_row);
			maze_column = 1;
			while (maze_column < MAZE_COLUMNS)
			{
				SetArrayFloat(array_sub_object_, maze_column, maze_food);

				maze_column = maze_column + 2;
			}
			maze_row = maze_row + 2;
		}
		else
		{
			markers_loaded = TRUE;
			remove_load();
			return;
		}

		count_ = count_ - 1;
	}
};

void() CalcMaze =
{
	local float array_index1, array_index2;

	self.nextthink = 0.001;

	count_ = 10;

	while (count_)
	{
		if (mazeSpotsNumber)
		{
			if (tryLastMazeSpot)
				rndMazeSpot = mazeSpotsNumber - 1;
			else
				rndMazeSpot = floor(random() * mazeSpotsNumber);

			array_index1 = floor(rndMazeSpot / maze_between_columns);
			array_index2 = (rndMazeSpot - array_index1 * maze_between_columns) * 2 + 1;
			array_index1 = array_index1 * 2 + 1;
			coord_ = DoubleArrayFloat(maze, array_index1, array_index2);
			i_ = coord_ & LOW_BYTE;
			j_ = (coord_ - i_) / LOW_BYTE_FACTOR;

			wall_number_ = (DoubleArrayFloat(maze, i_, j_) & INFO_MASK) / INFO_FACTOR;

			ExtendMaze(i_, j_, wall_number_, array_index1, array_index2);
		}
		else
		{
			maze_row = 1;
			dropper.think = FinishCalcMaze;
			set_load();
			return;
		}

		count_ = count_ - 1;
	}
};

void() ClearMaze2 =
{
	self.nextthink = 0.001;

	count_ = 10;

	while (count_)
	{
		if (maze_row < MAZE_ROWS)
		{
			array_sub_object_ = ArrayEntity(maze, maze_row);
			maze_column = 0;
			while (maze_column < MAZE_COLUMNS)
			{
				if (!( (maze_row & 1) && (maze_column & 1) ))
				{
					if (maze_row == 0 || maze_row == maze_last_row || maze_column == 0 || maze_column == maze_last_column)
					{
						x_ = maze_block;
						next_wall_number = 0;
						if (!((maze_row & 1) || (maze_column & 1)))
						if ( ((maze_row) && (maze_row != maze_last_row)) || ((maze_column) && (maze_column != maze_last_column)) )
							AddMazeSpot(maze_row, maze_column);
					}
					else
						x_ = maze_food;

					SetArrayFloat(array_sub_object_, maze_column, x_);
				}

				maze_column = maze_column + 1;
			}
			maze_row = maze_row + 1;
		}
		else
		{
			dropper.think = CalcMaze;
			set_load();
			return;
		}

		count_ = count_ - 1;
	}
};

void() ClearMaze =
{
	self.nextthink = 0.001;

	count_ = 10;

	while (count_)
	{
		if (maze_row <= MAZE_ROWS)
		{
			array_sub_object_ = malloc(MAZE_COLUMNS + 1);
			SetArrayEntity(maze, maze_row, array_sub_object_);
			maze_row = maze_row + 1;
		}
		else
		{
			maze_row = 0;
			dropper.think = ClearMaze2;
			set_load();
			return;
		}

		count_ = count_ - 1;
	}
};

void() StartMaze =
{
	get_arrow = TRUE;

	self.nextthink = 0.001;

	maze_last_row = MAZE_ROWS - 1;
	maze_last_column = MAZE_COLUMNS - 1;
	maze_between_columns = maze_last_column * 0.5;
	maze_block = MAZE_BLOCK + MEM_BLOCK;
	maze_food = MAZE_FOOD + MEM_FOOD;

	mazeSpotsNumber = 0;

	count_ = BADDIE_NUMBER;

	while (count_)
	{
		self = spawn();
		self.think = MazeBaddieThink;
		self.nextthink = self.frogbot_nextthink = time + random();
		self.maze_pos_x = floor(random() * maze_last_column * 0.5) * 2 + 1;
		self.maze_pos_y = floor(random() * maze_last_row * 0.5) * 2 + 1;
		count_ = count_ - 1;
	}

	maze = malloc(MAZE_ROWS + 1);

	maze_row = 0;

	dropper.think = ClearMaze;
	set_load();
};
#endif
