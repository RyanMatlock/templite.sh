#! /usr/bin/env bash

# templite.sh
# lightweight template processing

MIN_BASH_VERSION=4
if [ "${BASH_VERSION%%.*}" -lt "$MIN_BASH_VERSION" ]
then
  echo "bash major version must be >= $MIN_BASH_VERSION."
  echo "Current bash version is ${BASH_VERSION}."
  echo "Exiting."
  exit 2
fi

declare -A sub_aarr

while IFS="" read -r p || [ -n "$p" ]
do
  key=$(echo -n "$p" | sed -E 's/[[:space:]]*=.*//; s/[[:space:]]//g')
  value=$(echo -n "$p" | sed -E 's/^.*=[[:space:]]*//; s/[[:space:]]//g')
  sub_aarr["${key}"]="${value}"
done < $1

delimiters='{% %}'
read -r begin end <<< "$delimiters"

while read line
do
  for k in "${!sub_aarr[@]}"
  do
    replacement="s/${begin}[[:space:]]*${k}[[:space:]]*${end}/${sub_aarr[$k]}/"
    line=$(echo "$line" | sed -E $replacement)
  done
  echo "${line}"
done < /dev/stdin
