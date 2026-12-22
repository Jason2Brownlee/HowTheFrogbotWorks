# Run r01: how an emulated turn settles

**Question.** Chapter 6 says skill buys a view that turns faster. SetMouse raises only the turning acceleration per degree of error (`.mouse_accel`, 2 to 10). Does the emulated mouse of version 0.12c then bring the view to a still target sooner, and does it settle without overshoot?

**Prediction before the run.** An earlier throwaway model suggested that settling is not monotone in `.mouse_accel` and depends on the frame time. The run tests that suggestion.

**Model.** The yaw half of two blocks, retyped from the stored source: SetMouse's error, damping and offset (`botai.qc` 2150–2172) and the turning block of `PlayerPostThink_apply` (`client.qc` 1346–1378), with `mouse_friction` from `StartFrame` (`world.qc` 269), the think clock (`botai.qc` 1808–1810) and the two skill formulas (`botimp.qc` 55, 62). In each frame the think, if due, precedes the turn. The view the think reads is rounded to 1.40625 degrees.

**Assumptions.** Bot and target stand still, so the tracking terms are 0. The look target does not change. Yaw only. The frame time is constant. The view starts at rest and the first think that sees the target falls at a random phase of the think clock. Arithmetic is double precision, not the engine's single precision.

**Grid.** Skills 0, 25, 50, 75, 100; turns of 30, 90 and 170 degrees; frame times 1/72, 0.02, 0.03 and 0.05 s; 100 trials per cell, 5 simulated seconds after the first think. The only random inputs are the phase and length of the think steps.

**Measures.** From the start of the frame of the first think: time until the view is first within 10 degrees; time after which it stays within 10 and within 5 degrees; largest overshoot; time during which the turn releases the movement key. A trial that has not settled by the end is counted as a failure, never dropped.

**Checks.** `src/test_turn.py` compares single frames with hand arithmetic, checks left and right symmetry, the 540-degree cap, the braking rate and the rounding rule.

**Stopping rule.** One run. No further cell is added after seeing the result.

**Interpretation.** The run can refute "higher skill always settles a turn sooner" for this model. It cannot measure play, where targets move, look targets change, and firing does not wait for the view to settle.
