#include "settings.h"

#ifdef ARCADE

void() ApplyFriction;

void() ArcadePreThink =
{
	arrow_ = 0;
	makevectors(self.v_angle);

	test_forward = v_forward * (self.velocity - self.postvelocity);
	test_right = v_right * (self.velocity - self.postvelocity);

	self.velocity = self.postvelocity;	// FIXME: what if want to move?
	if (self.movetype == MOVETYPE_WALK)
		ApplyFriction();

	if (test_forward > 1)
		arrow_ = arrow_ | FORWARD;
	else if (test_forward < -1)
		arrow_ = arrow_ | BACK;

	if (test_right > 1)
		arrow_ = arrow_ | RIGHT;
	else if (test_right < -1)
		arrow_ = arrow_ | LEFT;

	self.arrow = arrow_;
};
#endif
