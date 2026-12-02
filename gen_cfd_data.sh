#!/bin/bash
set -e

# Set the paths
HF_OWNER="neashton"
HF_PREFIX="ahmedml"

# Keep sudo alive
sudo -v
while true ; do
	sleep 60
	sudo -n true
done &

# Loop through the run folders from 1 to 500
seq 9 12 | while read i ; do
		RUN_DIR="run_$i"
		RUN_LOCAL_DIR="t_vol_ahmed_data_low/$RUN_DIR"

		# Create the run directory if it doesn't exist
		mkdir -p "$RUN_LOCAL_DIR"

		# Download the ahmed_i.stl file
		wget "https://huggingface.co/datasets/${HF_OWNER}/${HF_PREFIX}/resolve/main/$RUN_DIR/ahmed_$i.stl" -O "$RUN_LOCAL_DIR/ahmed_$i.stl"
		cp $RUN_LOCAL_DIR/ahmed_$i.stl constant/triSurface/wall.stl

		sudo rm -rf proc*
		echo $(date): Began run $i
		docker run --rm -v $(pwd):/case -w /case microfluidica/openfoam:2212 bash run

		if [ -d VTK ] ; then
			sudo chown -R $USER:$USER VTK
			mv -v VTK $RUN_LOCAL_DIR
		else
			echo "NO VTK Found"
			exit 1
		fi
done
