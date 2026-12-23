# Solar car with cam steering

**Beijing Special Prize · 2025 China College Students Engineering Practice and Innovation Ability Competition**

A mechanical cam converts distance travelled into a steering sequence. The rear wheel drives the cam through a 40:1 gear reduction. Changing the cam profile lets the car follow a different course while keeping the same gears.

![SOLIDWORKS 2024 showing the complete chassis, cam drive and rear axle](https://raw.githubusercontent.com/zcLin-03/solar-car-cam-steering/17e6c4967d28df93e512d003b392735e14543211/assembly.png)

| Top view · shaft layout | Side view · cam and follower |
|:---:|:---:|
| <img src="https://raw.githubusercontent.com/zcLin-03/solar-car-cam-steering/17e6c4967d28df93e512d003b392735e14543211/plan.png" width="600" alt="Perforated chassis with the front wheel on the left and rear axle on the right"> | <img src="https://raw.githubusercontent.com/zcLin-03/solar-car-cam-steering/17e6c4967d28df93e512d003b392735e14543211/drive.png" width="600" alt="Front fork and follower to the left of the cam"> |

*Screenshots from SOLIDWORKS 2024. The assembly shows the mechanical chassis only. The top view shows how the shafts span the frame. In the side view, the follower meets the left edge of the cam.*

[**Download the SOLIDWORKS assembly**](https://github.com/zcLin-03/solar-car-cam-steering/releases/download/cad-v1.0/solar-car-solidworks.zip) · [Release notes](https://github.com/zcLin-03/solar-car-cam-steering/releases/tag/cad-v1.0) · 3 assemblies and 27 parts

Extract the whole archive and open `SolarCar/车.SLDASM`. Keep the files together. eDrawings flagged potentially newer references. Check the mates before making changes.

## How the steering works

The left rear wheel drives a two-stage spur gear train. As the cam rotates, a translating follower turns the front wheel. The cam profile was calculated in MATLAB and the vehicle trajectory was simulated in SOLIDWORKS.

| Gear pair | Teeth | Speed reduction | Nominal shaft spacing |
|---|---:|---:|---:|
| First stage | 20 → 100 | 5:1 | 30.0 mm |
| Second stage | 30 → 240 | 8:1 | 67.5 mm |

Both pairs use module 0.5 mm. With a total reduction of 40:1, the cam advances **9° per input revolution**. The front wheel angle also depends on the cam radius and the linkage dimensions.

<p align="center"><img src="cam.jpg" width="370" alt="Final-round SOLIDWORKS cam profile with a central shaft bore and four mounting holes"></p>

*Final-round cam profile with a varying radius that sets the sequence of turns.*

## Energy and mass

The chassis uses aluminum shafts, locally reinforced lightweight structures and variable infill in printed parts. The car consumed **47.287 J per 12.164 m run** on average, or **3.887 J/m**. This measurement covers the complete vehicle. A controlled comparison would be needed to isolate the effect of each weight reduction.

Run `python drivetrain.py` to check the two center distances, cam rotation and energy calculation. The model assumes nominal, unshifted spur gears and uses the recorded mean run energy.

[All engineering projects](https://github.com/zcLin-03/robotics-portfolio)

