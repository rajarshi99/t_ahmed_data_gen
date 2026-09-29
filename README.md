# t ahmed data gen

I took the case setup files
from [AhmedML](https://huggingface.co/datasets/neashton/ahmedml) dataset.
Modified the following

1. `run` `system/decomposeParDict.ptscotch`: Moved from HPC setup to run on Desktop PC
2. `system/snappyHexMeshDict` Reduced Refinment
3. `system/controlDict`
Instead of running simulation till physical time of 80 seconds,
I am running till 5 seconds and saving the last 1 second.

Using `gen_cfd_data.sh` to download stl files and generating data.
