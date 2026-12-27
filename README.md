# Operating Systems Lab

[Command guide and practice exercises](COMMANDS.md)


Operating Systems Lab (AM25417403), experiments 1–3.

| Experiment | Topic | Files |
| --- | --- | --- |
| 1 | Linux commands and file system navigation | `experiment-1/commands.txt` |
| 2 | File permissions, process commands and shell scripting | `experiment-2/commands.txt`, `backup.sh` |
| 3 | System calls using Python | `experiment-3/commands.txt`, `process_demo.py`, `copy_demo.py` |

## Running the experiments

Use a Linux terminal (Ubuntu, WSL, or another Linux environment) with Bash and Python 3. Run the commands in each `commands.txt` in order in an interactive terminal. They are for practice, not one-shot automated execution.

- Experiment 1 creates its working files under `~/os-lab/s1`. Press `q` to exit `man ls` and enter `y` when prompted by `rm -i`. If `man` or `cal` is unavailable, use the alternative shown in the commands.
- Experiment 2: from the repository root, run `mkdir -p ~/os-lab/s2 && cp experiment-2/backup.sh ~/os-lab/s2/`. Run the experiment commands. During `fg`, press Ctrl+Z to suspend the sleep job before running `bg`, `kill`, and `wait`.
- Experiment 3: from the repository root, run `mkdir -p ~/os-lab/s3 && cp experiment-3/*.py ~/os-lab/s3/`, then run the commands. Use a fresh working directory for the successful copy test, because `copy_demo.py` deliberately refuses to overwrite an existing destination.


Terminal output is recorded separately in the lab reports.
