# Task Introduction

Please allow 20 minutes for this task.

Expected outputs from this task are also in the [presentation](https://slides.com/neutronics_workshop/neutronics_workshop/#/5).

In this task you will create point and ring sources, compare a [tokamak source](3_tokamak_source.ipynb) with two [stellarator sources](4_stellarator_source.ipynb) and follow neutron tracks through a geometry with OpenMC. You will also explore gamma sources and distribute particles over structured and unstructured meshes.

**Learning Outcomes**

- OpenMC can be used to create neutron and gamma sources with different energy distributions for use in neutronics simulations.
- With `openmc.TokamakSource` you can vary the neutron emission density and energy spectrum across the plasma.
- With `openmc.StellaratorSource` you can sample neutron births from VMEC and DESC equilibria and see how the plasma cross section changes around the machine.
- Particle tracks through a geometry can be tracked during a neutronics simulation.

[![Watch the video](https://img.youtube.com/vi/j9dT1Viqcu4/0.jpg)](https://www.youtube.com/watch?v=j9dT1Viqcu4)
