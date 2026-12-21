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

[The tokamak notebook](../../tasks/task_04_make_sources/3_tokamak_source.ipynb) uses OpenMC's native `TokamakSource`. Specify the radii and Shafranov shift in cm and supply a relative emission density from the magnetic axis (`r_over_a=0`) to the edge (`r_over_a=1`). OpenMC handles the volume weighting.

```python
import numpy as np

r_over_a = np.linspace(0, 1, 21)
settings.source = openmc.TokamakSource(
    major_radius=906,
    minor_radius=292.258,
    elongation=1.557,
    triangularity=0.270,
    shafranov_shift=44.789,
    r_over_a=r_over_a,
    emission_density=(1 - r_over_a**2)**2,
    energy=openmc.stats.muir(e0=14.08e6, m_rat=5.0, kt=20_000),
)
```

The example above uses one spectrum throughout the plasma. To vary the spectrum with temperature, pass a list of energy distributions with one entry per radial grid point, as in the notebook.

## Stellarator source

[The stellarator notebook](../../tasks/task_04_make_sources/4_stellarator_source.ipynb) downloads the NCSX and W7-X equilibria from specific GitHub commits. Pass the downloaded paths to `openmc.StellaratorSource.from_vmec` and `openmc.StellaratorSource.from_desc`. Both readers convert lengths to cm. Pass one relative emission density per flux surface. The NCSX file has 16 surfaces evenly spaced in normalised toroidal flux, and `rho` is the square root of that flux.

```python
from urllib.request import urlretrieve

vmec_file, _ = urlretrieve(
    "https://raw.githubusercontent.com/proximafusion/vmecpp/"
    "c5b2a806acab91fb6a2e4ddc6f09c0eeccd4663c/"
    "src/vmecpp/cpp/vmecpp/test_data/wout_li383_low_res_reference.nc"
)
rho_ncsx = np.sqrt(np.linspace(0, 1, 16))
ncsx_emission = (1 - rho_ncsx**2)**2
settings.source = openmc.StellaratorSource.from_vmec(
    vmec_file,
    emission_density=ncsx_emission,
    energy=openmc.stats.muir(e0=14.08e6, m_rat=5.0, kt=20_000),
)
```

OpenMC uses `desc-opt` to read the [W7-X HDF5 file](https://github.com/PlasmaControl/DESC/blob/1bbb4c1986feb82698bb2535cc09f2900cb3ccb5/desc/examples/W7-X_output.h5). For DESC, use `n_rho` points evenly spaced in `rho`.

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
