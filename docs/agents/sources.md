# Sources

Fusion neutronics is almost always **fixed-source** with a 14 MeV DT neutron source. The basic building block is `openmc.IndependentSource`, which combines independent `space`, `angle`, and `energy` distributions. (Older notebooks may use `openmc.Source` — that alias still works but `IndependentSource` is the current name.)

## The minimum 14 MeV DT point source

```python
import openmc

my_source = openmc.IndependentSource(
    space=openmc.stats.Point((0, 0, 0)),
    angle=openmc.stats.Isotropic(),
    energy=openmc.stats.Discrete([14.06e6], [1.0]),  # eV, single line
    particle='neutron',
)

settings = openmc.Settings(
    run_mode='fixed source',
    batches=10,
    particles=10_000,
    source=my_source,
)
```

`run_mode='fixed source'` is mandatory for fusion — the default is eigenvalue, which assumes a fissile system.

## Spatial distributions

```python
# Point
openmc.stats.Point((x, y, z))

# Ring source at major radius R on the z=0 midplane (approximate tokamak plasma)
import math
openmc.stats.CylindricalIndependent(
    r=openmc.stats.Discrete([600.0], [1.0]),         # fixed radius in cm
    phi=openmc.stats.Uniform(0, 2*math.pi),
    z=openmc.stats.Discrete([0.0], [1.0]),
    origin=(0.0, 0.0, 0.0),
)

# Box (uniform sampling)
openmc.stats.Box(lower_left=(-10, -10, -10), upper_right=(10, 10, 10))

# Mesh source — sample from a spatial distribution defined on a mesh
mesh = openmc.RegularMesh()
mesh.lower_left = (-300, -300, -300); mesh.upper_right = (300, 300, 300)
mesh.dimension = (30, 30, 30)
openmc.stats.MeshSpatial(mesh, strengths=flux_array)
```

## Energy distributions

```python
# Mono-energetic
openmc.stats.Discrete([14.06e6], [1.0])

# Watt fission spectrum — rarely relevant for fusion
# Maxwellian at DT plasma temperature (approximate)
openmc.stats.muir(e0=14.08e6, m_rat=5.0, kt=20_000.0)   # kT in eV, m_rat = DT mass ratio

# Tabulated arbitrary spectrum
openmc.stats.Tabular(x=energies, p=probs, interpolation='histogram')
```

Muir is the right choice for realistic DT thermal broadening of the 14.1 MeV peak; for most shielding/TBR work a `Discrete([14.06e6], [1.0])` peak is fine.

## Angular distributions

```python
openmc.stats.Isotropic()                              # the default choice for fusion
openmc.stats.Monodirectional((1, 0, 0))               # parallel beam (e.g. for benchmarking)
openmc.stats.PolarAzimuthal(...)                      # explicit mu, phi
```

## Tokamak source

[The tokamak notebook](../../tasks/task_04_make_sources/3_tokamak_source.ipynb) uses `tokamak_source` from [`openmc-plasma-source`](https://github.com/fusion-energy/openmc-plasma-source). Give the shape in cm, the ion density in m<sup>-3</sup> and the ion temperature in eV. It returns an `openmc.TokamakSource` that has the emission and the neutron energies (D-T, D-D and T-T) at each radius, with the plasma volume and the fusion power.

```python
from openmc_plasma_source import tokamak_source

result = tokamak_source(
    major_radius=906,
    minor_radius=292.258,
    elongation=1.557,
    triangularity=0.270,
    shafranov_factor=44.789,
    pedestal_radius=0.8 * 292.258,
    mode="H",
    fuel={"D": 0.5, "T": 0.5},
    ion_density_centre=1.09e20,
    ion_density_peaking_factor=1,
    ion_density_pedestal=1.09e20,
    ion_density_separatrix=3e19,
    ion_temperature_centre=45.9e3,
    ion_temperature_peaking_factor=8.06,
    ion_temperature_beta=6,
    ion_temperature_pedestal=6.09e3,
    ion_temperature_separatrix=0.1e3,
)
settings.source = result.source
print(result.plasma_volume, result.fusion_power)  # m3, MW
```

The strength of the source is the number of neutrons per second. OpenMC multiplies its tallies by it, so they are rates instead of values per source neutron. Set `result.source.strength = 1` for those.

The package supplies what `openmc.TokamakSource` has to be given: the emission at each radius from the density, temperature and fuel, the D-T, D-D and T-T neutrons with their share at each radius, and peaks with their lopsided shape instead of a Gaussian. At 20 keV a Gaussian has 14% too few D-T neutrons more than 3 standard deviations above the mean and 18% too many as far below it; this shows in spectra and changes reaction rates by 0.2% or less. Using one temperature for the whole plasma matters more: Fe54 (n,2n) is then 22% too low at 20 keV. The yamc transport code uses the same physics (`fusion_neutron_utils`) for its tokamak and stellarator sources, so the codes can be compared with the same neutrons. To give the emission density and the energies yourself, use `openmc.TokamakSource` directly.

## Stellarator source

[The stellarator notebook](../../tasks/task_04_make_sources/4_stellarator_source.ipynb) downloads the NCSX and W7-X equilibria from specific GitHub commits. `shape_from_vmec` reads a VMEC or VMEC++ `wout` file and `shape_from_desc` a DESC HDF5 file, without needing either code. `rotating_ellipse` makes a simple shape from four numbers. `stellarator_source` has the arguments of `tokamak_source`, with `shape` for the plasma shape and `pedestal_rho` for the normalised radius of the pedestal. It needs OpenMC 0.16.1 or newer.

```python
from urllib.request import urlretrieve

from openmc_plasma_source import shape_from_vmec, stellarator_source

vmec_file, _ = urlretrieve(
    "https://raw.githubusercontent.com/proximafusion/vmecpp/"
    "c5b2a806acab91fb6a2e4ddc6f09c0eeccd4663c/"
    "src/vmecpp/cpp/vmecpp/test_data/wout_li383_low_res_reference.nc"
)
result = stellarator_source(
    shape=shape_from_vmec(vmec_file),
    pedestal_rho=0.9,
    mode="H",
    fuel={"D": 0.5, "T": 0.5},
    ion_density_centre=1.5e20,
    ion_density_peaking_factor=1,
    ion_density_pedestal=1e20,
    ion_density_separatrix=2e19,
    ion_temperature_centre=20e3,
    ion_temperature_peaking_factor=1.5,
    ion_temperature_beta=2,
    ion_temperature_pedestal=4e3,
    ion_temperature_separatrix=0.1e3,
)
settings.source = result.source
```

## Inspecting / plotting sources

```python
from openmc_source_plotter import plot_source_position, plot_source_direction, plot_source_energy

plot_source_position(this=model, n_samples=2000).show()   # 3D scatter
plot_source_direction(this=model, n_samples=500).show()   # direction quivers
plot_source_energy(this=model, n_samples=50_000).show()   # energy histogram
```

Always plot a new source before running a long simulation — catches unit errors (m vs cm), wrong origin, and missing Shafranov shift.

## Biased / multi-particle sources

```python
# Photon source — useful for R2S second-stage transport and dose-from-gamma-source models
gamma_source = openmc.IndependentSource(
    space=openmc.stats.Point((0, 0, 0)),
    angle=openmc.stats.Isotropic(),
    energy=openmc.stats.Discrete([1.1732e6, 1.3325e6], [0.5, 0.5]),   # Co-60
    particle='photon',
)

# Multiple sources with strength weights
settings.source = [neutron_src, photon_src]        # equal strength by default
neutron_src.strength = 0.7; photon_src.strength = 0.3   # explicit
```

## Canonical notebooks

`tasks/task_04_make_sources/` — point, ring, tokamak, stellarator, gamma and mesh sources, with plots of the sampled particles.
