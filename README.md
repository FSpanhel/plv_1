- [About](#about)
- [Setup](#setup)
  - [Clone the Git repo](#clone-the-git-repo)
  - [Create the Python environment](#create-the-python-environment)
  - [Install the Jupyter nbextension inside the uv environment](#install-the-jupyter-nbextension-inside-the-uv-environment)
- [View the interactive presentation](#view-the-interactive-presentation)
- [Disclaimer](#disclaimer)


# About
This repository provides an interactive introduction to time series processes used for the module "Angewandte Zeitreihen" at the Munich University of Applied Sciences.

# Setup
## Clone the Git repo
To copy this remote repository to a local repository you need [Git] which should already be installed if you are using a unix-based OS.

If your OS is Windows you can use [WSL] or [Git For Windows] (WSL Is highly recommended!).

To clone the repo with **SSH** into the current working directory
- [Set up SSH keys to communicate with GitLab](https://docs.gitlab.com/ee/user/ssh.html).
- Run the following command in the terminal.
    ```sh
    git clone [INSERT SSH URI HERE]
    cd [REPO NAME]
    ```

## Create the Python environment
- This project uses [uv](https://docs.astral.sh/uv/) for managing Python and its dependencies.
- Follow the instructions on [this page](https://docs.astral.sh/uv/getting-started/installation/) to install `uv` for your operating system. **⚠️ Note:** Never use `uv` inside an already activated virtual environment. 
- Run `uv sync` to install the Python version and create the virtual environment.

## Install the Jupyter nbextension inside the uv environment
Run `uv run jupyter contrib nbextension install --sys-prefix`.

# View the interactive presentation
- Run `uv run --env-file nbconfig jupyter notebook` to start a notebook server that can be accessed via a browser.
- Open the notebook `zeitreihen.ipynb`.
- To start the RISE presentation press `alt + r`.
- Press `alt + r` again to exit the RISE presentation.

# Disclaimer
This material is intended exclusively for use in courses at Munich University of Applied Sciences and must not be made publicly available or distributed.
See also [LICENSE.txt](LICENSE.txt).

[Git]: https://git-scm.com/
[Git for Windows]: https://gitforwindows.org/
[WSL]: https://learn.microsoft.com/en-us/windows/wsl/install
