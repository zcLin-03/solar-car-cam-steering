# Solar car with cam steering

**Beijing Special Prize · 2025 China College Students Engineering Practice and Innovation Ability Competition**

Our team built a solar-powered vehicle that steers through checkpoints using a mechanical cam. My work covered the cam profile in MATLAB, trajectory simulation in SOLIDWORKS, and lightweight chassis design. The course changed between rounds. Keeping the transmission ratio fixed let us adjust the steering schedule by changing the cam profile.

## How the steering works

The left rear wheel drives a two-stage spur gear train. As the cam rotates, a translating follower turns the front wheel. The wheel angle depends on the shape of the cam and linkage geometry.

| Gear pair | Teeth | Speed reduction | Nominal shaft spacing |
|---|---:|---:|---:|
| First stage | 20 → 100 | 5:1 | 30.0 mm |
| Second stage | 30 → 240 | 8:1 | 67.5 mm |

Both pairs use module 0.5 mm. With a total reduction of 40:1, the cam advances **9° per input revolution**. That angle describes the cam, not the front wheel.

<p align="center"><img src="cam.jpg" width="370" alt="Final-round SOLIDWORKS cam profile with a central shaft bore and four mounting holes"></p>

*Final-round cam profile from our competition report. Its varying radius encodes the turns.*

## Energy and mass

We used aluminum shafts, locally reinforced lightweight structures and variable infill in printed parts. The team recorded **47.287 J per 12.164 m run** on average, or **3.887 J/m**. This measurement covers the complete vehicle. A controlled comparison would be needed to isolate the effect of each weight reduction.

Run `python drivetrain.py` to check the two center distances, cam rotation and energy calculation. The model assumes nominal, unshifted spur gears and uses the recorded mean run energy.

[All engineering projects](https://github.com/2339608419/robotics-portfolio)

