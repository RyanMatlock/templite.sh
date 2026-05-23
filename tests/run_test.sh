#! /usr/bin/env bash

result="$(diff <( cat test_conf_template.ini | "`
               `"../templite.sh test_conf.secrets) test_conf.ini)"
if [ -z "${result}" ]
then
  echo "all good ✅"
else
  echo "problem encountered ⚠️"
fi
