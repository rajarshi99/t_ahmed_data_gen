import numpy as np
import pyvista as pv
from pathlib import Path

fname_list = [
        "t_vol_ahmed_data/run_5/VTK/case.vtm.series",
        "t_vol_ahmed_data_low/run_5/VTK/case.vtm.series",
        ]

def get_slice(reader, t):
    reader.set_active_time_value(t)
    mesh = reader.read()[2]
    return mesh.slice(
            normal=(0, 0, 1),
            origin=(0, 0, 0.2)
            )

for fname in fname_list:
    print("="*80)
    reader = pv.get_reader(fname)
    times = reader.time_values

    out_path = "tmp/"
    for part_str in fname.split("/")[:-2]:
        out_path = out_path + "_" + part_str
    out_path = Path(out_path)
    out_path.mkdir(exist_ok=True)

    for i,t in enumerate(times):
        slc = get_slice(reader, t)

        ux = slc["U"][:, 0]
        print(fname, i, t, ux.mean(), ux.std())
        slc["ux_norm"] = (ux - ux.mean()) / ux.std()

        p = pv.Plotter(off_screen=True)
        p.add_mesh(
                slc,
                scalars="ux_norm",
                cmap="RdBu_r",
                clim=(-3,3)
                )
        p.view_xy()
        p.screenshot(out_path / f"frame_{i:04d}.png")
        p.close()
