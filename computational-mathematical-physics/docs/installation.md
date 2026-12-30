# Installation

The course needs Python 3.11 or newer, about 1 GB of disk space and 1 GB of memory. No GPU is needed.

## With pip

Run these commands in the course folder (the one that contains `requirements.txt`).

```
python -m venv .venv
.venv\Scripts\activate          # Windows
source .venv/bin/activate       # Linux, macOS
pip install -r requirements.txt
jupyter lab
```

The last line of `requirements.txt` installs the course's own helper package from `src/`. It is linked, not copied, so updates to the course take effect immediately.

## With conda

```
conda env create -f environment.yml
conda activate comp-math-phys
jupyter lab
```

## On a JupyterHub

An administrator installs the packages of `requirements.txt` once in the shared environment. Students need only the course folder: if the helper package is not installed, the notebooks find it in `src/`, as long as the folder structure is unchanged. Plan for 1–2 CPU cores and 1 GB of memory per session. The lessons use at most 454 MB, the solutions at most 531 MB.

## Check the installation

```
pytest -m "not execution"
```

## Common problems

| Symptom | Solution |
|---|---|
| `No module named computational_physics` | Keep the notebook in its folder, or run `pip install -e .` in the course folder. |
| `No module named scipy`, although it is installed | The notebook uses another Python. Choose *Kernel → Change Kernel*, or start `jupyter lab` from the activated environment. |
| Sliders do not appear | Reload the browser page after installing `ipywidgets`. Every notebook is complete without them. |
| PowerShell refuses to run `activate` | Use the Command Prompt, or run `Set-ExecutionPolicy -Scope Process RemoteSigned` first. |
