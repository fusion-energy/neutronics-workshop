# Task Introduction

Please allow 20 minutes for this task.

Expected outputs from this task are also in the [presentation](https://slides.com/neutronics_workshop/neutronics_workshop/#/5).

In this task you will create point and ring sources, compare a [tokamak source](3_tokamak_source.ipynb) with two [stellarator sources](4_stellarator_source.ipynb) and follow neutron tracks through a geometry with OpenMC. You will also explore gamma sources and distribute particles over structured and unstructured meshes.

The stellarator notebook needs internet access to download the NCSX and W7-X equilibria from the VMEC++ and DESC repositories on GitHub.
The W7-X example requires `desc-opt`. On Windows, use [WSL2](../../docs/install_pip.md#install-with-pip-on-windows-wsl2) to run the full notebook.

**Learning Outcomes**

- OpenMC can be used to create neutron and gamma sources with different energy distributions for use in neutronics simulations.
- With `openmc.TokamakSource` you can vary the neutron emission density and energy spectrum across the plasma.
- With `openmc.StellaratorSource` you can compare neutron birth positions and energy spectra sampled from VMEC and DESC equilibria.
- Particle tracks through a geometry can be tracked during a neutronics simulation.

[![Watch the video](https://img.youtube.com/vi/j9dT1Viqcu4/0.jpg)](https://www.youtube.com/watch?v=j9dT1Viqcu4)
