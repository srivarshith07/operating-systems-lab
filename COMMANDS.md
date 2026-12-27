# Lab commands

Use an interactive Linux Bash session. Start in the repository root.

## Experiment 1

Start a fresh Bash session in the repository root.

```bash
whoami
pwd
bash --version
python3 --version

mkdir -p ~/os-lab/s1
cd ~/os-lab/s1
pwd
mkdir notes backup
cd notes
pwd
cd ..
ls
cd /
pwd
cd ~/os-lab/s1

touch notes/a.txt
printf "Linux\nShell\nOS\n" > notes/a.txt
cp notes/a.txt backup/a.txt
mv notes/a.txt notes/report.txt
ls -l notes backup
cat notes/report.txt
mkdir empty
rmdir empty
rm -i backup/a.txt  # enter y

man ls  # press q to exit
# If man is unavailable:
ls --help | head -n 15

cd ~/os-lab/s1
cat notes/report.txt
more notes/report.txt
head -n 2 notes/report.txt
tail -n 1 notes/report.txt

date
cal
# If cal is unavailable:
python3 -m calendar "$(date +%Y)" "$(date +%m)"
who
whoami
echo "Hello OS"
clear
history 10
wc -l notes/report.txt
sort notes/report.txt
grep -n Shell notes/report.txt
find . -name "*.txt"

cd ~/os-lab/s1
date > log.txt
echo "Session 1 Completed" >> log.txt
cat log.txt
wc -l < log.txt
grep -n Shell notes/report.txt | wc -l
ls missing-file.txt 2> error.txt
cat error.txt

```

Practice exercise: Which line contains Shell? Check with grep -n.

## Experiment 2

Start a fresh Bash session in the repository root.

```bash
mkdir -p ~/os-lab/s2 && cp experiment-2/backup.sh ~/os-lab/s2/
mkdir -p ~/os-lab/s2
cd ~/os-lab/s2
printf "Permission demo\n" > access.txt
ls -l access.txt
chmod u=rw,g=r,o= access.txt
ls -l access.txt
chmod 640 access.txt
ls -l access.txt

chmod u+x access.txt
chmod go-w access.txt
chmod 600 access.txt
ls -l access.txt

cd ~/os-lab/s2
id
ls -l access.txt
chown "$(id -un):$(id -gn)" access.txt
ls -l access.txt

(umask 022; mkdir -p mask022; touch mask022/new.txt;
 ls -ld mask022; ls -l mask022/new.txt)
(umask 077; mkdir -p mask077; touch mask077/new.txt;
 ls -ld mask077; ls -l mask077/new.txt)

ps
ps -f
top -b -n 1 | head -n 12

sleep 120 &
jobpid=$!
ps -p "$jobpid"
jobs -l
fg  # press Ctrl+Z to suspend

jobs
bg
jobs
kill "$jobpid"
wait "$jobpid"
jobs

# backup.sh is included separately. Copy it into ~/os-lab/s2 first.
chmod u+x backup.sh
./backup.sh
ls backup
./backup.sh

```

Practice exercise: Run the backup twice. How many files were copied on the second run?

## Experiment 3

Start a fresh Bash session in the repository root.

```bash
mkdir -p ~/os-lab/s3 && cp experiment-3/*.py ~/os-lab/s3/
# Copy process_demo.py and copy_demo.py into ~/os-lab/s3 first.
cd ~/os-lab/s3
python3 process_demo.py

printf "Linux\nOperating Systems\n" > source.txt
python3 copy_demo.py source.txt destination.txt
cat destination.txt
cmp source.txt destination.txt && echo "Files match"

# Expected error tests
python3 copy_demo.py missing.txt another.txt
echo $?
python3 copy_demo.py source.txt destination.txt
echo $?
python3 copy_demo.py
echo $?

```

Practice exercise: What happens when the destination already exists? Check the exit code.
