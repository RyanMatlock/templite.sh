#! /usr/bin/env bash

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
  # printf '%s\n' "$p"
  key=$(echo -n "$p" | sed -E 's/[[:space:]]*=.*//; s/[[:space:]]//g')
  value=$(echo -n "$p" | sed -E 's/^.*=[[:space:]]*//; s/[[:space:]]//g')
  # echo "key: ${key}, value: ${value}"
  sub_aarr["${key}"]="${value}"
done < $1

# for k in "${!substitutions[@]}"
# do
#   echo -e "key: ${k}\tvalue: ${substitutions[$k]}"
# done

delimiters='{% %}'
read -r begin end <<< "$delimiters"
# echo "begin: '${begin}'"
# echo "end: '${end}'"

# for k in "${!sub_aarr[@]}"
# do
#   echo -e "key: ${k}\tvalue: ${sub_aarr[$k]}"
# done

while read line
do
  # echo "$line"
  for k in "${!sub_aarr[@]}"
  do
    # echo -e "key: ${k}\tvalue: ${sub_aarr[$k]}"
    replacement="s/${begin}[[:space:]]*${k}[[:space:]]*${end}/${sub_aarr[$k]}/"
    # replacement="s/${begin} *${k} *${end}/${sub_aarr[$k]}/"
    line=$(echo "$line" | sed -E $replacement)
  done
  echo "${line}"
done < /dev/stdin
