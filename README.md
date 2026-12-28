## Description

An addon intended for users of Blender: a free, open-source 3D creation software. This addon
allows an animator to model the direct collision of two spheres with bounce according to
semi-realistic physics. The spheres travel in a straight path along the shortest line between their
centres without gravity or air resistance.

## Capabilities

Users can adjust:

- Independent speed of each ball (From 0-50 m/s)
- Independent size of each ball (Radius between 0-50 m, not equal to 0)
- Independent weight of each ball (Between 0-1000 kg, not equal to 0)
- Independent bounciness of each ball (From 0-1; the two values are averaged in a collision)

## What Happens in Blender

The user positions the balls. The user can then set their settings before pressing "start" in
Blender. If the settings and sphere arrangements are compatible with real-world physics (for
example, not having overlapping surfaces, speeds are not both 0), the spheres will move toward
each other along the shortest path between their centres according to the speed, size, weight,
and bounciness. They will collide and the user will be able to see each sphere bounce. The
animation continues until both spheres are at rest or too far away from each other (>10x the
starting distance between the centres), more than 20 seconds has passed, or when the user
manually stops the collision.

## Not in Version I

- Support for more than two spheres
- Gravity, air resistance, and friction
- Sphere squishing (introducing a "hardness" setting)
- Saving and loading previous sphere settings
- Collisions of other shapes
- Collisions along directions other than a straight line between centre points