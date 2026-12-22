"""Yaw half of the Frogbot 0.12c emulated mouse, for a still bot and a still target."""

STEP = 360 / 256
FRICTION = 5400.0
CAP = 540.0


def mouse_accel(skill):
    return 2 + skill * 0.08


def stop_turn_speed(skill):
    return 135 + skill * 4.05


def rint(x):
    """QuakeC rint: halves go away from zero."""
    return float(int(x + 0.5) if x > 0 else int(x - 0.5))


def shown(yaw):
    return rint(yaw / STEP) * STEP


def wrap(angle):
    if angle >= 180:
        return angle - 360
    if angle < -180:
        return angle + 360
    return angle


def think(target, real_yaw, speed, accel_per_degree):
    """SetMouse: the turning acceleration held until the next think."""
    error = wrap(target - shown(real_yaw) - speed * 0.1)
    accel = error * accel_per_degree
    if accel > 0:
        accel += FRICTION
    elif accel < 0:
        accel -= FRICTION
    return accel


def turn(real_yaw, speed, accel, stop, dt):
    """One frame of the turning block. Returns yaw, mouse speed and whether the key is released."""
    speed += accel * dt
    friction = FRICTION * dt
    if speed > 0:
        speed = max(0.0, speed - friction)
    else:
        speed = min(0.0, speed + friction)
    total, released = speed, abs(speed) > stop
    if released:
        total = max(-CAP, min(CAP, total))
    return wrap(real_yaw + total * dt), speed, released


def trial(skill, target, dt, seconds, rng):
    """Frames after the first think: list of (elapsed at frame end, remaining error), and key-release time."""
    gain, stop = mouse_accel(skill), stop_turn_speed(skill)
    yaw = speed = accel = released_time = 0.0
    next_think = rng.random() * 0.2
    frame, first, path = 0, None, []
    while first is None or frame * dt - first < seconds:
        frame += 1
        now = frame * dt
        if now >= next_think:
            next_think += 0.19 + 0.02 * rng.random()
            if next_think <= now:
                next_think = now + 0.2
            if first is None:
                first = now
            accel = think(target, yaw, speed, gain)
        if first is None:
            continue
        yaw, speed, released = turn(yaw, speed, accel, stop, dt)
        released_time += dt * released
        path.append((now - first + dt, wrap(target - shown(yaw))))
    return path, released_time


def first_within(path, limit):
    return next((t for t, e in path if abs(e) <= limit), None)


def stays_within(path, limit):
    """Time from which the error never again exceeds limit; None if it does at the end."""
    settled = None
    for t, e in path:
        if abs(e) > limit:
            settled = None
        elif settled is None:
            settled = t
    return settled


def overshoot(path):
    """Largest error past a target to the left (positive turn)."""
    return max(0.0, max(-e for _, e in path))
