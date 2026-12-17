#!/usr/bin/env bash

#Scripts to show variables

a=10
name="Walentin"
age=55

echo "My name is $name and age $age "

name="Paul"

echo "my name is $name"

#Var to store the output of a command

HOSTNAME=$(hostname)
echo "Name of is machine is $HOSTNAME"
