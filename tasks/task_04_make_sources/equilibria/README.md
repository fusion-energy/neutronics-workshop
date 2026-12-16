# Stellarator equilibria

The [stellarator source notebook](../4_stellarator_source.ipynb) uses these files to run offline. The files describe the geometry. The notebook supplies the neutron emission profile and energy spectrum.

## NCSX

`wout_li383_low_res_reference.nc` is the unmodified [li383 reference output from VMEC++](https://github.com/proximafusion/vmecpp/blob/c5b2a806acab91fb6a2e4ddc6f09c0eeccd4663c/src/vmecpp/cpp/vmecpp/test_data/wout_li383_low_res_reference.nc), distributed under the [VMEC++ MIT licence](vmecpp-license.txt). OpenMC reads this file directly.

## Wendelstein 7-X

`w7x_geometry.npz` contains the geometry that OpenMC extracted from [DESC's W7-X example](https://github.com/PlasmaControl/DESC/blob/1bbb4c1986feb82698bb2535cc09f2900cb3ccb5/desc/examples/W7-X_output.h5), distributed under the [DESC MIT licence](desc-license.txt). It contains the radial grid, mode numbers, field period count and Fourier coefficients in centimetres.

To regenerate the file, run the notebook with `desc-opt` installed so that `w7x` comes from `openmc.StellaratorSource.from_desc`. Then run this cell in the notebook. The bundled copy was generated with `desc-opt` 0.17.4 and OpenMC 0.16.1.dev0.

```python
fields = ("rho", "mode_m", "mode_n", "rmnc", "zmns", "num_field_periods")
np.savez_compressed(
    "equilibria/w7x_geometry.npz",
    **{key: getattr(w7x, key) for key in fields},
)
```
