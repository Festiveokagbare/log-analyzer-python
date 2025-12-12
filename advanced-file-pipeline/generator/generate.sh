#!/bin/sh

mkdir -p /data/input

for i in 1 2 3 4 5
do
  FILE="/data/input/file_$i.txt"
  > $FILE
  for j in $(seq 1 100)
  do
    echo $(( 1 + $RANDOM % 500 )) >> $FILE
  done
done

echo "Generated 5 files in /data/input"
