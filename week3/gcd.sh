#!/bin/bash
# GCD of two numbers

echo -n "Enter first number: "
read a
echo -n "Enter second number: "
read b

while [ $a -ne $b ]
do
    if [ $a -gt $b ]
    then
        a=$((a - b))
    else
        b=$((b - a))
    fi
done

echo "GCD is: $a"
