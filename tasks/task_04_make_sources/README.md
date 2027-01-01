# Task Introduction

Please allow 20 minutes for this task.

Expected outputs from this task are also in the [presentation](https://slides.com/neutronics_workshop/neutronics_workshop/#/5).

In this task you will create point and ring sources, compare a [tokamak source](3_tokamak_source.ipynb) with two [stellarator sources](4_stellarator_source.ipynb) and follow neutron tracks through a geometry with OpenMC. You will also explore gamma sources and distribute particles over structured and unstructured meshes.

The stellarator notebook needs internet access to download the NCSX and W7-X equilibria from the VMEC++ and DESC repositories on GitHub.

**Learning Outcomes**

- OpenMC can be used to create neutron and gamma sources with different energy distributions for use in neutronics simulations.
- With `tokamak_source` from `openmc-plasma-source` the density and temperature of a plasma give where its neutrons are born, their energies and its fusion power.
- OpenMC samples a tokamak or stellarator source, and `openmc-plasma-source` works out what to sample: the fusion rate at each radius, the D-T, D-D and T-T neutrons and the shape of their energy peaks.
- A Gaussian is only an approximation of the D-T peak. The real peak is lopsided, which matters for neutron spectra and for reactions with a high energy threshold.
- The yamc transport code uses the same source physics, which makes it easier to compare with OpenMC.
- With `stellarator_source` you can do the same for the plasma shapes of VMEC and DESC equilibria.
- Particle tracks through a geometry can be tracked during a neutronics simulation.

[![Watch the video](https://img.youtube.com/vi/j9dT1Viqcu4/0.jpg)](https://www.youtube.com/watch?v=j9dT1Viqcu4)
